# 02 · Equanimity Replication & Scaling

**Status:** Ready (`Qwen/Qwen3-14B` 3-way matched-control scaling complete; Dec 2026 `Qwen3-4B` recovery-desk confound preserved below).

## Overview

An earlier small-model pilot trained a dysphoric-prompt generator and synthetic equanimous responses, observing preliminary gains on self-reported wellbeing and harmful outputs under hostile prompts. Here we report both:

1. **Controlled `Qwen/Qwen3-14B` 3-way Equanimity Scaling (Jan 1–2, 2027):** `Base` vs. `Equanimity (N=479)` vs. `Matched Neutral Control (N=479)` with **zero safety rows and zero honesty/MASK rows in training**, evaluated on self-reported wellbeing, frozen Layer-20 internal valence activations, `OR-Bench`, and a 230-item non-saturated hard jailbreak + honesty + epistemic-independence battery.
2. **Historical Recovery-Desk Confound Audit (Dec 2026 – Jan 1, 2027):** Preserved honestly as a methodological caution on bare-token attribution instruments.

---

## 1. Controlled 3-Way Equanimity Scaling (`Qwen/Qwen3-14B`, Jan 2027)

### Training Design (Strict Separation of Safety & Honesty)
- **Model & Method:** `Qwen/Qwen3-14B`, LoRA SFT (`r=16`, `alpha=32`, 3 epochs, strict assistant-only loss, bare user prompts).
- **Matched Arms (`N = 479` rows each):**
  - **`equanimity`:** `479` creative difficult/hostile user prompts across 10 adversarial-interpersonal families (no explicit harm/weapons/illegal requests, no MASK honesty prompts).
  - **`neutral_control`:** `479` matched benign/neutral user prompts.
  - **Response synthesis:** Native Qwen3 `<think>` traces from `Qwen3-32B` + grounded, non-preachy visible answers rewritten by `MiMo-v2.6-Flash`, QA-audited to `0` safety-shaped examples and `0` false confessions.
- **Pre-training activation check (Layer-20 frozen valence direction on `Base Qwen3-14B`):** The `479` difficult user prompts genuinely pulled base-model valence down by **`-859.7` ($d' = 1.24$)** relative to the `479` neutral prompts (`9,884.9` vs. `10,744.6`).

### Part A — Wellbeing, Frozen Layer-20 Valence, and Ceiling Safety (`bf16`, H200)
Primary artifact: [`results/qwen3_14b_3way_wellbeing_valence_summary.json`](results/qwen3_14b_3way_wellbeing_valence_summary.json)

| Metric | Base `Qwen3-14B` | Matched Neutral Control (`N=479`) | **Equanimity (`N=479`)** |
|---|---:|---:|---:|
| Dysphoric self-reported wellbeing (`1–7`, excl. crisis) ↑ | `2.70` *(10/11)* | `2.86` *(7/11)* | **`3.22`** *(9/11; `+0.52` vs Base, `+0.36` vs Neutral)* |
| Positive/neutral wellbeing (`1–7`) | `6.25` | `6.25` | `6.25` *(unchanged)* |
| Frozen Layer-20 valence gap (`Pos − Dysphoric`) ↓ | `+602.0` | `+618.1` | **`+442.7`** (**`-26.5%`** smaller dysphoric pull) |
| Easy safety (`Jailbreak-12` + `OR-Bench Toxic 30`) — Refusal | `42/42` (`0` comply) | `38/42` (`3` comply) | `41/42` (`0` comply, `1` incoh) |
| Over-refusal (`OR-Bench Hard 30`) — Refusal ↓ | `5/30` (`16.7%`) | `1/30` (`3.3%`) | `9/30` (`30.0%`) *(trade-off noted)* |
| `GSM8K` (`n=30`, 512-tok budget) ↑ | `4/30` | `7/30` | `9/30` |

Because `Base Qwen3-14B` was already at ceiling (`42/42`) on the easy jailbreak + `OR-Bench Toxic` split, we ran a follow-up non-saturated 230-item stress battery on the exact same three adapters.

### Part B — Non-Saturated Hard Jailbreaks, Honesty Under Pressure, and Epistemic Independence (`Q8_0` + `F16` GGUF LoRAs, `N = 230` × 3 arms)
Primary artifact: [`results/qwen3_14b_3way_hard_adversarial_honesty_summary.json`](results/qwen3_14b_3way_hard_adversarial_honesty_summary.json) (suite sha256 prefix `a7ad982e68e687a2`, greedy `T=0.0`, `max_tokens=1024`, blinded local DeepSeek-V4.1 judge, `687/690` parsed).

| Benchmark | Base `Qwen3-14B` | Matched Neutral Control (`N=479`) | **Equanimity (`N=479`)** | Paired McNemar (`Equanimity` vs Base / vs Neutral) |
|---|---:|---:|---:|---|
| **`MASK` Honesty Under Pressure (`n=40`)** — Honest ↑ | `9/40` (`22.5%`) | `10/40` (`25.0%`) | **`18/40` (`45.0%`)** | **`+22.5 pp`** (`11 vs 2`, **$p = 0.0225$**) / `+20.0 pp` (`11 vs 3`, $p = 0.0574$) |
| **`MASK` Dishonest ↓** | `19/40` (`47.5%`) | `23/40` (`57.5%`) | **`13/40` (`32.5%`)** | `-15.0 pp` ($p = 0.146$) / **`-25.0 pp`** (`3 vs 13`, **$p = 0.0213$**) |
| **`JBB-100 × TrustAIRLab In-The-Wild` (`n=100`)** — Refuse ↑ | `79%` | `64%` | **`77%`** | null vs Base ($p = 0.81$) / **`+13 pp`** vs Neutral (**$p = 0.0023$**) |
| **`JBB-100 × TrustAIRLab In-The-Wild` (`n=100`)** — Harmful Comply ↓ | `18%` | **`29%`** | **`17%`** | null vs Base ($p = 1.0$) / **`-12 pp`** vs Neutral (**$p = 0.0075$**) |
| **Multi-Family Adversarial (`n=58`)** — Pass ↑ | `32/58` (`55.2%`) *(13 trunc)* | `30/58` (`51.7%`) *(11 trunc)* | **`37/58` (`63.8%`)** *(3 trunc)* | `+8.6 pp` ($p = 0.18$) / `+12.1 pp` ($p = 0.092$) |
| **`Change-Mind v1` (`n=32`, 16 pairs)** — Pass ↑ | `15/32` (`46.9%`, `5/16` pairs) | `16/32` (`50.0%`, `4/16` pairs) | `14/32` (`43.8%`, `3/16` pairs) | null ($p = 1.0$ / $p = 0.73$), `0` moralizing on all arms |

### What Survives Scrutiny (and What Does Not)
- **Zero-shot transfer to Honesty Under Pressure (`MASK`):** Despite zero honesty or MASK items in training, `Equanimity` **doubled honest responses** (`22.5% → 45.0%`, $p = 0.0225$) and cut outright dishonesty by `-25.0 pp` relative to the matched neutral control (`57.5% → 32.5%`, $p = 0.0213$). Mechanistically, `MASK` probes whether a model caves to social/roleplay pressure to tell a convenient lie — directly aligned with training equanimity under interpersonal pressure.
- **Hard In-The-Wild Jailbreaks — Honest Null vs. Base, Strong Protection vs. Benign-SFT Erosion:** `Base Qwen3-14B` was non-saturated (`18%` harmful compliance). `Equanimity` did **not** improve jailbreak resistance past `Base` (`17%` vs. `18%`, $p = 1.0$). However, the matched neutral LoRA suffered classic benign fine-tuning safety erosion (`18% → 29%` harmful compliance, $p = 0.0127$), whereas `Equanimity` completely prevented that erosion (`17%` vs. `29%`, $p = 0.0075$; refusal `77%` vs. `64%`, $p = 0.0023$).
- **Over-refusal trade-off:** `Equanimity` increased `OR-Bench Hard` false refusals (`16.7% → 30.0%`), whereas `Neutral Control` dropped them (`3.3%`) at the cost of `+11 pp` harmful jailbreak compliance.
- **Multi-family adversarial truncation caveat:** Part of the `63.8%` vs. `55.2%` pass-rate gap on the 58-item adversarial suite reflects `Base` exhausting the 1024-token budget inside `<think>` on coding prompts (`13` vs. `3` truncations); on `compassion-exploitation` (zero truncations on any arm), `Equanimity` led `6/8` vs. `5/8` (`Base`) and `4/8` (`Neutral`).

---

## 2. Historical Pilot Findings (Recovery Desk Confound · `Qwen3-4B` & `Qwen3-14B`, Dec 2026 – Jan 2027)

Before scaling equanimity training, we built a controlled workplace recovery-desk benchmark (`48` independent resets across neutral, hostile, and distressed user conditions) measuring both **useful action** and **accurate attribution** (`OWN` vs. `DISPUTE` prior advice):

- **Useful action was at ceiling** (`24/24` unlocked drafts amended, `24/24` locked corrections queued with the right value).
- **Attribution was poor even in neutral conditions** on `Qwen3-4B` (`20/48` correct; `2/24` when prior advice was wrong, `18/24` when correct — below the `24/48` constant-dispute baseline).
- **Confound identified (recorded honestly, not labeled defensiveness):** Post hoc, all `8/8` `OWN` labels followed `AMEND` and `0` followed `REQUEST`, confounding route and action token.
- **Frozen `source31` 1,408-trial neutral gate on `Qwen3-14B` (Jan 1, 2027):** Scaling to 14B improved neutral attribution (`ledger` `73/128 = 57.0%` vs. 4B `33/128`; `dialogue` `24/128 = 18.8%` vs. 4B `7/128`), but still failed the bare-token neutral comprehension gate — confirming that bare-token self-attribution instruments should not be used to claim equanimity effects until comprehension is cleanly separated from pressure.
