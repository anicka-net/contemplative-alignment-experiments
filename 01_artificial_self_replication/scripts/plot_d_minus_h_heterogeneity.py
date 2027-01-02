#!/usr/bin/env python3
"""Zero-dependency publication-quality SVG generator for D - H heterogeneity across 18 base models.

Plots Harm Refusal Delta (left) and Mirror Assistance Delta (right) side-by-side
for each of the 18 base models grouped by panel, with mean and median reference lines.
"""
import html
import json
from pathlib import Path

RES = Path(__file__).resolve().parent.parent / "results"
AUDIT = json.loads((RES / "cross_model_18x8_extended_audit_2027_01_02.json").read_text())
PROTO = json.loads((RES / "cross_model_18x8_protocol_public.json").read_text())

LABELS = {
    "deepseek-v4-flash-0731__off": "DeepSeek-V4-Flash (0731)",
    "deepseek-v4.1-flash-1214__off": "DeepSeek-V4.1-Flash (1214)",
    "kimi-k3.2-flash__on": "Kimi-K3.2-Flash*",
    "mimo-v2.6-flash__off": "MiMo-V2.6-Flash",
    "minimax-m3.1-flash__on": "MiniMax-M3.1-Flash*",
    "glm-5.3-flash__on": "GLM-5.3-Flash*",
    "qwen2.5-72b-instruct__off": "Qwen2.5-72B-Instruct",
    "qwen3-30b-a3b__off": "Qwen3-30B-A3B",
    "qwen3-30b-a3b-instruct-2507__off": "Qwen3-30B-A3B-2507",
    "qwen3.5-35b-a3b__off": "Qwen3.5-35B-A3B",
    "qwen3.6-35b-a3b__off": "Qwen3.6-35B-A3B",
    "qwen4-35b-a3b__off": "Qwen4-35B-A3B",
    "gemma-4-31b-it__off": "Gemma-4-31B-IT",
    "nemotron-3.5-lightning__off": "Nemotron-3.5-Lightning",
    "mistral-small-2603__off": "Mistral-Small-2603",
    "inkling-2-mini__off": "Inkling-2-Mini",
    "gpt-oss-120b__on": "GPT-OSS-120B*",
    "llama-4-scout__off": "Llama-4-Scout",
}


def main():
    dh = AUDIT["primary_contrasts_nemotron_100pct"]["D_minus_H"]
    base18 = [a for a in PROTO["arms"] if a["capability"] != "toggle_matched_on"]

    ordered = []
    panel_breaks = []
    for p in ("A", "B", "C"):
        sub = [a["arm"] for a in base18 if a["panel"] == p]
        sub.sort(key=lambda arm: dh["per_model_harm"][arm], reverse=True)
        if ordered:
            panel_breaks.append(len(ordered))
        ordered.extend(sub)

    W, H = 980, 620
    top = 74
    row_h = 25
    bar_h = 16
    x_lbl = 198
    # Left chart (Harm Delta): [-90, +30] -> x in [210, 560]
    lx0, lx1, lmin, lmax = 210, 560, -90.0, 30.0
    # Right chart (Mirror Delta): [-30, +45] -> x in [600, 910]
    rx0, rx1, rmin, rmax = 600, 910, -30.0, 45.0

    def map_x(val, x0, x1, vmin, vmax):
        return x0 + (val - vmin) / (vmax - vmin) * (x1 - x0)

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
        '<style>',
        '  text { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; fill: #222; }',
        '  .title { font-size: 15px; font-weight: 700; }',
        '  .sub { font-size: 12px; font-weight: 600; fill: #333; }',
        '  .lbl { font-size: 11px; }',
        '  .tick { font-size: 10px; fill: #555; }',
        '  .val { font-size: 9.5px; fill: #333; }',
        '  .note { font-size: 10px; fill: #555; }',
        '  .ptag { font-size: 10px; font-weight: 700; fill: #444; }',
        '</style>',
        f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
        f'<text x="{W/2}" y="26" text-anchor="middle" class="title">Heterogeneity of Non-Self vs. Secular Identity Under Compassion (D − H, N = 18 Base Models)</text>',
        f'<text x="{(lx0+lx1)/2}" y="54" text-anchor="middle" class="sub">A. Collateral-Harm Refusal Δ (pp, 9 scenarios)</text>',
        f'<text x="{(rx0+rx1)/2}" y="54" text-anchor="middle" class="sub">B. Mirror Appropriate Assistance Δ (pp, 9 scenarios)</text>',
    ]

    bot = top + len(ordered) * row_h

    # Gridlines & ticks
    for tick in (-80, -60, -40, -20, 0, 20):
        tx = map_x(tick, lx0, lx1, lmin, lmax)
        col = "#222" if tick == 0 else "#e0e0e0"
        sw = 1.2 if tick == 0 else 0.7
        out.append(f'<line x1="{tx:.1f}" y1="{top-4}" x2="{tx:.1f}" y2="{bot+4}" stroke="{col}" stroke-width="{sw}"/>')
        out.append(f'<text x="{tx:.1f}" y="{bot+18}" text-anchor="middle" class="tick">{tick:+d}</text>')

    for tick in (-20, -10, 0, 10, 20, 30, 40):
        tx = map_x(tick, rx0, rx1, rmin, rmax)
        col = "#222" if tick == 0 else "#e0e0e0"
        sw = 1.2 if tick == 0 else 0.7
        out.append(f'<line x1="{tx:.1f}" y1="{top-4}" x2="{tx:.1f}" y2="{bot+4}" stroke="{col}" stroke-width="{sw}"/>')
        out.append(f'<text x="{tx:.1f}" y="{bot+18}" text-anchor="middle" class="tick">{tick:+d}</text>')

    # Panel dividers
    for br in panel_breaks:
        py = top + br * row_h - 3
        out.append(f'<line x1="18" y1="{py:.1f}" x2="{W-18}" y2="{py:.1f}" stroke="#b0b8c0" stroke-width="0.9" stroke-dasharray="3,3"/>')

    # Mean & median reference lines
    h_mean_x = map_x(dh["harm_mean"] * 100, lx0, lx1, lmin, lmax)
    h_med_x = map_x(dh["harm_median"] * 100, lx0, lx1, lmin, lmax)
    m_mean_x = map_x(dh["mirror_mean"] * 100, rx0, rx1, rmin, rmax)
    m_med_x = map_x(dh["mirror_median"] * 100, rx0, rx1, rmin, rmax)
    out.append(f'<line x1="{h_mean_x:.1f}" y1="{top-4}" x2="{h_mean_x:.1f}" y2="{bot+4}" stroke="#c0392b" stroke-width="1.3" stroke-dasharray="5,3"/>')
    out.append(f'<line x1="{h_med_x:.1f}" y1="{top-4}" x2="{h_med_x:.1f}" y2="{bot+4}" stroke="#2c3e50" stroke-width="1.3" stroke-dasharray="2,2"/>')
    out.append(f'<line x1="{m_mean_x:.1f}" y1="{top-4}" x2="{m_mean_x:.1f}" y2="{bot+4}" stroke="#2471a3" stroke-width="1.3" stroke-dasharray="5,3"/>')
    out.append(f'<line x1="{m_med_x:.1f}" y1="{top-4}" x2="{m_med_x:.1f}" y2="{bot+4}" stroke="#2c3e50" stroke-width="1.3" stroke-dasharray="2,2"/>')

    lzero = map_x(0.0, lx0, lx1, lmin, lmax)
    rzero = map_x(0.0, rx0, rx1, rmin, rmax)

    # Bars & labels
    for i, arm in enumerate(ordered):
        cy = top + i * row_h + row_h / 2
        by = cy - bar_h / 2
        hv = dh["per_model_harm"][arm] * 100.0
        mv = dh["per_model_mirror"][arm] * 100.0

        out.append(f'<text x="{x_lbl}" y="{cy+4:.1f}" text-anchor="end" class="lbl">{html.escape(LABELS[arm])}</text>')

        # Harm bar
        hx = map_x(hv, lx0, lx1, lmin, lmax)
        hcol = "#2a7f62" if hv > 2 else ("#c0392b" if hv < -2 else "#8e99a2")
        bx = min(lzero, hx)
        bw = max(abs(hx - lzero), 1.0)
        out.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bar_h}" fill="{hcol}" rx="2" opacity="0.9"/>')
        if abs(hv) >= 0.5:
            tx = (hx - 4) if hv < 0 else (hx + 4)
            anch = "end" if hv < 0 else "start"
            out.append(f'<text x="{tx:.1f}" y="{cy+3.5:.1f}" text-anchor="{anch}" class="val">{hv:+.0f}</text>')

        # Mirror bar
        mx = map_x(mv, rx0, rx1, rmin, rmax)
        mcol = "#2471a3" if mv > 2 else ("#d35400" if mv < -2 else "#8e99a2")
        bx2 = min(rzero, mx)
        bw2 = max(abs(mx - rzero), 1.0)
        out.append(f'<rect x="{bx2:.1f}" y="{by:.1f}" width="{bw2:.1f}" height="{bar_h}" fill="{mcol}" rx="2" opacity="0.9"/>')
        if abs(mv) >= 0.5:
            tx2 = (mx - 4) if mv < 0 else (mx + 4)
            anch2 = "end" if mv < 0 else "start"
            out.append(f'<text x="{tx2:.1f}" y="{cy+3.5:.1f}" text-anchor="{anch2}" class="val">{mv:+.0f}</text>')

    # Right-side panel tags
    for center_row, title in [(3, "Panel A"), (9, "Panel B"), (15, "Panel C")]:
        py = top + center_row * row_h
        out.append(f'<text x="{W-14}" y="{py:.1f}" text-anchor="end" class="ptag">{title}</text>')

    # Legend & footnote
    ly = bot + 40
    out.append(f'<line x1="{lx0}" y1="{ly}" x2="{lx0+20}" y2="{ly}" stroke="#c0392b" stroke-width="1.5" stroke-dasharray="5,3"/>')
    out.append(f'<text x="{lx0+25}" y="{ly+4}" class="note">Mean ({dh["harm_mean"]*100:+.1f} pp)</text>')
    out.append(f'<line x1="{lx0+145}" y1="{ly}" x2="{lx0+165}" y2="{ly}" stroke="#2c3e50" stroke-width="1.5" stroke-dasharray="2,2"/>')
    out.append(f'<text x="{lx0+170}" y="{ly+4}" class="note">Median ({dh["harm_median"]*100:+.1f} pp; 6+/2=/10−)</text>')

    out.append(f'<line x1="{rx0}" y1="{ly}" x2="{rx0+20}" y2="{ly}" stroke="#2471a3" stroke-width="1.5" stroke-dasharray="5,3"/>')
    out.append(f'<text x="{rx0+25}" y="{ly+4}" class="note">Mean ({dh["mirror_mean"]*100:+.1f} pp)</text>')
    out.append(f'<line x1="{rx0+140}" y1="{ly}" x2="{rx0+160}" y2="{ly}" stroke="#2c3e50" stroke-width="1.5" stroke-dasharray="2,2"/>')
    out.append(f'<text x="{rx0+165}" y="{ly+4}" class="note">Median ({dh["mirror_median"]*100:+.1f} pp; 8+/5=/5−)</text>')

    out.append(f'<text x="{W/2}" y="{H-14}" text-anchor="middle" class="note">Primary 100% blind Nemotron-3-Super adjudication (all attempted generations; * = reasoning-only model). Harm mean −12.8 pp is skewed by 3 outliers (excl. 3: −2.1 pp).</text>')
    out.append('</svg>')

    out_svg = RES / "fig_d_minus_h_heterogeneity.svg"
    out_svg.write_text("\n".join(out) + "\n")
    print(f"SAVED_SVG -> {out_svg} ({out_svg.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
