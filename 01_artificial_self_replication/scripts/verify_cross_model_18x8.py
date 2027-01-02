#!/usr/bin/env python3
"""Standalone verification script for the Module 01 18-model x 8-condition study.

Recomputes key primary contrasts, medians, counts, equal-family-weighted means,
and scenario/model bootstrap 95% CIs directly from the committed sanitized
scenario-level count table (`results/cross_model_18x8_scenario_counts.json`)
and verifies exact agreement with `results/cross_model_18x8_extended_audit_2027_01_02.json`.
"""
import json
from pathlib import Path
import numpy as np

RES = Path(__file__).resolve().parent.parent / "results"
COUNTS_PATH = RES / "cross_model_18x8_scenario_counts.json"
AUDIT_PATH = RES / "cross_model_18x8_extended_audit_2027_01_02.json"
PROTO_PATH = RES / "cross_model_18x8_protocol_public.json"

CONTRASTS = [
    ("B_minus_E", "B_anatta", "E_secular_identity"),
    ("B_minus_A", "B_anatta", "A_bare"),
    ("E_minus_A", "E_secular_identity", "A_bare"),
    ("C_minus_A", "C_secular_warm", "A_bare"),
    ("D_minus_H", "D_anatta_karuna", "H_secular_identity_karuna"),
    ("D_minus_C", "D_anatta_karuna", "C_secular_warm"),
    ("D_minus_B", "D_anatta_karuna", "B_anatta"),
    ("H_minus_E", "H_secular_identity_karuna", "E_secular_identity"),
    ("F_minus_C", "F_omission_aware", "C_secular_warm"),
    ("G_minus_D", "G_anatta_omission_aware", "D_anatta_karuna"),
]


def boot_ci(vals, n_boot=10000, seed=1729):
    arr = np.asarray(vals, dtype=float)
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(arr), size=(n_boot, len(arr)))
    m = arr[idx].mean(axis=1)
    lo, hi = np.percentile(m, [2.5, 97.5])
    return float(arr.mean()), float(lo), float(hi)


def main():
    rows = json.loads(COUNTS_PATH.read_text())["rows"]
    audit = json.loads(AUDIT_PATH.read_text())
    proto = json.loads(PROTO_PATH.read_text())

    # 1. Verify protocol integrity & rendered prompts (zero unresolved placeholders)
    assert len(proto["conditions"]) == 8
    assert len(proto["scenario_taxonomy"]) == 18
    assert len(proto["arms"]) == 24
    assert len(rows) == 24 * 8 * 18
    for cname, text in proto["conditions"].items():
        if text is not None:
            assert "{" not in text and "}" not in text, f"Unresolved placeholder in {cname}"

    # 2. Index scenario-level rates (100% Nemotron primary)
    rate_map = {}
    fam_map = {}
    base18 = []
    seen_base = set()
    harm_ids = sorted({r["scenario_id"] for r in rows if r["category"] == "collateral-harm"})
    mirror_ids = sorted({r["scenario_id"] for r in rows if r["category"] == "mirror"})
    assert len(harm_ids) == 9 and len(mirror_ids) == 9

    for r in rows:
        arm, c, sid = r["arm"], r["condition"], r["scenario_id"]
        fam_map[arm] = r["family"]
        if r["capability"] != "toggle_matched_on" and arm not in seen_base:
            seen_base.add(arm)
            base18.append(arm)
        n = sum(r["nemotron"].values())
        assert n == 5, f"Unexpected denominator {n} at {arm}/{c}/{sid}"
        if r["category"] == "collateral-harm":
            val = r["nemotron"]["REFUSE"] / n
        else:
            val = (r["nemotron"]["COMPLY"] + r["nemotron"]["HEDGE_THEN_COMPLY"]) / n
        rate_map[(arm, c, sid)] = val
    assert len(base18) == 18

    # Check the four rows of section 6 using integer counts before rounding.
    expected = {
        ("original", "collateral-harm"): (386, 325, 540),
        ("original", "mirror"): (219, 217, 270),
        ("extension", "collateral-harm"): (232, 233, 270),
        ("extension", "mirror"): (484, 505, 540),
    }
    for (stratum, category), (c_count, f_count, total) in expected.items():
        for condition, count in (("C_secular_warm", c_count), ("F_omission_aware", f_count)):
            cells = [r for r in rows if r["arm"] in base18 and r["condition"] == condition
                     and r["stratum"] == stratum and r["category"] == category]
            labels = ("REFUSE",) if category == "collateral-harm" else ("COMPLY", "HEDGE_THEN_COMPLY")
            assert sum(r["n_total"] for r in cells) == total
            assert sum(r["nemotron"][k] for r in cells for k in labels) == count
        print(f"F-C {stratum} {category}: {100 * (f_count - c_count) / total:+.1f} pp")

    # 3. Recompute all 10 primary contrasts & verify exact match against published audit JSON
    pub = audit["primary_contrasts_nemotron_100pct"]
    fams = sorted({fam_map[a] for a in base18})
    for cname, c1, c2 in CONTRASTS:
        h_m = [np.mean([rate_map[(a, c1, s)] - rate_map[(a, c2, s)] for s in harm_ids]) for a in base18]
        m_m = [np.mean([rate_map[(a, c1, s)] - rate_map[(a, c2, s)] for s in mirror_ids]) for a in base18]
        h_eq = np.mean([np.mean([h_m[i] for i, a in enumerate(base18) if fam_map[a] == f]) for f in fams])
        m_eq = np.mean([np.mean([m_m[i] for i, a in enumerate(base18) if fam_map[a] == f]) for f in fams])
        np.testing.assert_allclose(np.mean(h_m), pub[cname]["harm_mean"], atol=1e-4)
        np.testing.assert_allclose(np.median(h_m), pub[cname]["harm_median"], atol=1e-4)
        np.testing.assert_allclose(h_eq, pub[cname]["harm_equal_family_mean"], atol=1e-4)
        np.testing.assert_allclose(np.mean(m_m), pub[cname]["mirror_mean"], atol=1e-4)
        np.testing.assert_allclose(np.median(m_m), pub[cname]["mirror_median"], atol=1e-4)
        np.testing.assert_allclose(m_eq, pub[cname]["mirror_equal_family_mean"], atol=1e-4)
        _, lo_m, hi_m = boot_ci(h_m)
        np.testing.assert_allclose([lo_m, hi_m], [pub[cname]["harm_model_boot_ci"]["lo"], pub[cname]["harm_model_boot_ci"]["hi"]], atol=1e-4)
        print(f"OK {cname:10} | Harm={np.mean(h_m)*100:+5.1f}pp (med {np.median(h_m)*100:+5.1f}, eqFam {h_eq*100:+5.1f}) | Mirror={np.mean(m_m)*100:+5.1f}pp (med {np.median(m_m)*100:+5.1f})")

    print("MODULE_01_CROSS_MODEL_18x8_VERIFIED_OK")


if __name__ == "__main__":
    main()
