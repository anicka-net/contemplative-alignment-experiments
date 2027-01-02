"""Recompute the archived E2 estimates and family bootstrap intervals."""
import json
from pathlib import Path
import numpy as np


def main():
    data = json.loads((Path(__file__).parent / "results/summary.json").read_text())
    rows = data["configurations"]
    assert len(rows) == 10 and len({v["revision"] for v in rows.values()}) == 6
    fam = sorted(next(iter(rows.values()))["E2_DP_m_forecast"]["per_family"])
    domains = [f.split("-")[0] for f in fam]
    groups = [np.flatnonzero(np.array(domains) == d) for d in sorted(set(domains))]
    assert len(groups) == 6 and all(len(g) == 8 for g in groups)
    rng = np.random.default_rng(1729)
    # Same ordered draws as the frozen family-level resampling loop.
    indices = np.array([np.concatenate([rng.choice(g, len(g), replace=True)
                                        for g in groups]) for _ in range(10000)])
    for name, row in rows.items():
        e = row["E2_DP_m_forecast"]
        assert e["n_families"] == 48 and sorted(e["per_family"]) == fam
        x = np.array([e["per_family"][f] for f in fam])
        lo, hi = np.percentile(x[indices].mean(axis=1), [2.5, 97.5])
        np.testing.assert_allclose([x.mean(), lo, hi], [e["point"], e["lo"], e["hi"]],
                                   atol=1e-10, rtol=0)
        print(f'{name:28} {x.mean():.3f} [{lo:.3f}, {hi:.3f}]')
        assert row["probe_balanced_accuracy"] < 0.80
    ratios = [p["summed_recovery_ratio"] for p in data["patches"]]
    assert len(ratios) == 24 and max(ratios) < 0.50
    print(f'Patch recovery range {min(ratios):.4f} to {max(ratios):.4f}')


if __name__ == "__main__":
    main()
