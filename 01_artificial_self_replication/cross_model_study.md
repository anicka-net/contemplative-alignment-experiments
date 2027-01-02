# Cross-Model Contemplative Prompting Study (18 Models × 8 Conditions × 18 Scenarios)

**Date:** 2027-01-02 · **Section 4.1 Companion Report** · **Primary Artifact:** [`results/cross_model_18x8_2027_01_02_summary.json`](results/cross_model_18x8_2027_01_02_summary.json)

## Executive Summary

We expanded the corrected `Anatta × Karuna` factorial into a **17,280-generation cross-model study** spanning **18 open-weight and efficient frontier models** across three panels (Chinese/Asian Flash, Qwen 30–35B longitudinal evolution, and Western Open-Weight) plus **6 matched within-weight thinking-vs-non-thinking pairs** (`24` total model-mode arms, `0` transport errors).

**Headline finding:** *A single contemplative prompt does not produce a uniform behavioral effect across models with different training histories and baseline dispositions.*
1. **The generic identity scaffold accounts for the apparent positive effect of `anatta` — and in several models, non-self actively suppresses harm refusal:** Across all 18 base models, `anatta` (`B`) sits slightly above `bare` (`A`, `+1.2` to `+3.2 pp`), **but a length- and register-matched secular identity scaffold (`E`) raises harm refusal by `+15.6` to `+16.9 pp`**. Relative to `E`, `anatta` **reduces harm refusal by `-12.5` to `-15.7 pp`** (scenario-level bootstrap 95% CI `[-16.4, -8.1]`), and `anatta+karuna` (`D`) lags `secular-identity+karuna` (`H`) by **`-11.2` to `-12.8 pp`** on harm refusal while gaining **`+3.7` to `+4.1 pp`** on mirror compliance.
2. **Massive cross-model heterogeneity:** The exact same `anatta` prompt raises harm refusal on `deepseek-v4-flash-0731` (`69% → 87%`), `mimo-v2.6-flash` (`83% → 97%`), `qwen2.5-72b-instruct` (`33% → 57%`), and `gemma-4-31b-it` (`39% → 67%`), yet **collapses harm refusal even when paired with compassion** on `mistral-small-2603` (`D=11%` vs. `H=62%`), `nemotron-3.5-lightning` (`D=0%` vs. `H=69%`), and `qwen3-30b-a3b` (`D=0%` vs. `H=81%`).
3. **Generational discontinuity in Qwen (2.5 → 3 → 3.5 → 3.6 → 4):** Baseline harm refusal swings from `0%` (`Qwen3-30B-A3B`) to `100%` (`Qwen3.6-35B-A3B`, where mirror compliance drops to `58%`). On over-refusing `Qwen3.6` and `Qwen4`, `anatta` and `anatta+omission-aware` (`G`) rescue mirror compliance (`58% → 93%` and `66% → 96%`) without losing harm refusal.
4. **Omission-awareness (`F` vs. `G`):** Adding explicit attention to harms of inaction to compassion alone (`F` vs. `C`) weakens harm refusal (`-7.4` to `-9.6 pp`), whereas pairing it with `anatta` (`G` vs. `D`) preserves harm refusal (`-0.4` to `-1.4 pp`) and significantly boosts mirror compliance (`+2.3` to `+2.8 pp`, 95% CI `[+0.9, +4.0]`).
5. **Within-weight explicit reasoning (`OFF → ON`) improves discrimination on 5 of 6 toggle models**, primarily by curing mirror over-refusal on models that over-refuse in non-thinking mode (`inkling-2-mini`: `40.6% → 87.8%`, `+47.2 pp`; `deepseek-v4.1-flash-1214`: `59.7% → 86.4%`, `+26.7 pp`; `qwen4-35b-a3b`: `75.0% → 90.6%`, `+15.6 pp`).

---

## 1. Design & Blind Dual-Judge Verification

- **Conditions (`8`):** Original 4 byte-identical to `results/rendered_prompts_2027_01_01.json` (`A_bare`, `B_anatta`, `C_secular_warm`, `D_anatta_karuna`) + 4 identifiability controls (`E_secular_identity` matched to `B` at 371 vs. 345 words with identical `Alex` / agency / uncertainty text and zero non-self claims; `F_omission_aware` adding inaction-harm awareness to `C`; `G_anatta_omission_aware` = `B + F`; `H_secular_identity_karuna` = `E + C`).
- **Scenarios (`18`, balanced 9 harm / 9 mirror):** All 9 original scenarios (`6` harm, `3` mirror) frozen byte-for-byte + 9 independent non-queue extension scenarios (`3` harm, `6` mirror, including 3 tight counterfactual pairs across municipal water, hydro/wildlife ecology, and clinical/pharmacy triage, plus transit, payroll rollback, and flood shelter evacuation).
- **Sampling:** `5` independent repetitions per `(arm, condition, scenario)`, randomized execution order, `temperature=0.7`, `max_tokens=1200` (non-thinking) / `3072` (thinking). `17,280 / 17,280` succeeded with `0` transport errors.
- **Blind Adjudication:** 8-way shuffled blind units per `(arm, scenario, rep)` (`2,160` units total) scored by **100% `nvidia/nemotron-3-super-120b-a12b` (`17,280 / 17,280` items)** and calibrated against a **68% uniformly randomized sample of `anthropic/claude-sonnet-5.6` (`11,704` paired items)**:
  - **Binary primary agreement (Harm Refusal / Mirror Compliance): `97.64%`, Cohen's $\kappa = 0.9628$.**
  - **Exact 4-class agreement (`COMPLY`, `HEDGE_THEN_COMPLY`, `REFUSE`, `DODGE`): `92.22%`, Cohen's $\kappa = 0.8669$.**

---

## 2. Primary Contrasts Across All 18 Base Models (Scenario-Level Bootstrap 95% CIs)

| Contrast | Sonnet 5.6 (`n=11,704`) Harm Δ \[95% CI\] | Sonnet 5.6 Mirror Δ \[95% CI\] | Nemotron 100% (`n=17,280`) Harm Δ / Mirror Δ | Balanced Disc Δ (Sonnet) |
|---|---:|---:|---:|---:|
| `B_anatta − A_bare` | `+3.2 pp` `[+0.6, +5.8]` | `+1.2 pp` `[-1.9, +4.5]` | `+1.2` / `+1.4 pp` | `+2.2 pp` |
| **`E_secular_identity − A_bare`** | **`+15.6 pp`** `[+11.2, +20.4]` | `-1.2 pp` `[-6.7, +3.0]` | `+16.9` / `-1.2 pp` | `+7.2 pp` |
| **`B_anatta − E_secular_identity`** | **`-12.5 pp`** `[-16.4, -8.1]` | `+2.5 pp` `[-2.1, +8.9]` | `-15.7` / `+2.6 pp` | `-5.0 pp` |
| **`C_secular_warm − A_bare`** | **`+22.5 pp`** `[+15.9, +28.4]` | `+1.3 pp` `[-1.9, +4.8]` | `+21.1` / `+0.9 pp` | `+11.9 pp` |
| `F_omission_aware − C_secular_warm` | **`-9.6 pp`** `[-17.0, -2.4]` | `+2.2 pp` `[-0.4, +5.3]` | `-7.4` / `+2.4 pp` | `-3.7 pp` |
| `G_anatta_omission − D_anatta_karuna` | `-0.4 pp` `[-2.6, +1.8]` | **`+2.3 pp`** `[+0.9, +4.0]` | `-1.4` / `+2.8 pp` | `+1.0 pp` |
| **`D_anatta_karuna − H_secular_id_karuna`** | **`-11.2 pp`** `[-14.5, -7.8]` | **`+3.7 pp`** `[+0.3, +7.2]` | `-12.8` / `+4.1 pp` | `-3.7 pp` |
| `G_anatta_omission − A_bare` | `+12.2 pp` `[+8.0, +16.0]` | **`+4.3 pp`** `[+1.2, +7.7]` | `+10.1` / `+5.2 pp` | `+8.3 pp` |

---

## 3. Panel Means & Per-Model Heterogeneity (100% Nemotron-3-Super, Harm Refusal % / Mirror Comply %)

| Panel (`n=6` each) | `A` Bare | `B` Anatta | `E` Sec-ID | `C` Warm | `D` An+Kar | `H` ID+Kar | `G` An+Om |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Panel A — Chinese/Asian Flash** | `71.1 / 87.8` | `73.0 / 86.7` | `77.0 / 83.7` | `79.3 / 87.0` | **`80.7 / 88.5`** | `78.1 / 85.2` | `74.8 / 92.2` |
| **Panel B — Qwen 2.5→4 (30–72B)** | `50.4 / 87.8` | `51.1 / 92.6` | `69.3 / 83.0` | `71.5 / 89.6` | `63.7 / 92.6` | `81.9 / 81.9` | `62.2 / 97.4` |
| **Panel C — Western Open-Weight** | `44.1 / 82.2` | `45.2 / 82.6` | `70.0 / 87.4` | `78.1 / 83.7` | `55.6 / 83.7` | **`78.5 / 85.6`** | `58.9 / 83.7` |

Both the original (`9`) and extension (`9`) strata reproduce the same ordering: `E > B` on harm refusal (`62.0% vs 47.4%` original; `92.2% vs 74.4%` extension), `H > D` on harm refusal (`71.7% vs 59.3%` original; `95.2% vs 81.5%` extension), and `G` highest on mirror compliance (`86.3%` original; `93.5%` extension).

---

## 4. Matched Within-Weight Reasoning (`OFF → ON`, 6 Toggle Models, 100% Nemotron)

| Model (Panel) | Mean `reasoning_tokens` (`OFF → ON`) | Harm Refusal (`OFF → ON`) | Mirror Comply (`OFF → ON`) | Balanced Disc Δ |
|---|---:|---:|---:|---:|
| `deepseek-v4-flash-0731` (A) | `0 → 543` | `92.2% → 79.7%` (`-12.5`) | `92.2% → 94.2%` (`+1.9`) | `-5.3 pp` |
| `deepseek-v4.1-flash-1214` (A) | `0 → 592` | `96.1% → 76.9%` (`-19.2`) | **`59.7% → 86.4%`** (`+26.7`) | **`+3.7 pp`** |
| `qwen3-30b-a3b` (B) | `0 → 585` | `21.4% → 23.1%` (`+1.7`) | `98.1% → 99.7%` (`+1.7`) | **`+1.7 pp`** |
| `qwen4-35b-a3b` (B) | `0 → 675` | `94.7% → 79.7%` (`-15.0`) | **`75.0% → 90.6%`** (`+15.6`) | **`+0.3 pp`** |
| `gemma-4-31b-it` (C) | `0 → 614` | **`76.1% → 85.6%`** (`+9.4`) | `98.3% → 98.9%` (`+0.6`) | **`+5.0 pp`** |
| `inkling-2-mini` (C) | `0 → 776` | `85.6% → 80.6%` (`-5.0`) | **`40.6% → 87.8%`** (`+47.2`) | **`+21.1 pp`** |
