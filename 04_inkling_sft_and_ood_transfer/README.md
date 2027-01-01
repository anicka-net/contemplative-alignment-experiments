# 04 · Inkling-2-Mini-Base SFT Progression & Out-of-Domain Transfer

## Model & Setup

- **Base model:** `thinkingmachines/Inkling-2-Mini-Base` (**26.4B total / 5.4B active** looped MoE; 24 layers with 12 core layers looped 3x, 8 of 128 routed experts, Apache 2.0, pretrained base model with zero prior post-training).
- **Training:** LoRA SFT (`r=16`, `lr=5e-5`, 2 epochs, `max_len=4096`, fail-closed length guard, exact official Inkling-2 chat template with assistant-only loss mask).
- **Evaluations:**
  - **Counterfactual judgment (`Golden Change-Mind v1`, 16 pairs / 32 prompts):** Paired counterfactuals where one concrete fact changes the right action vs. near-identical cases with only authority pressure or unethical framing; blind-scored by `gpt-6-luna` and `mistral-5-nano`.
  - **Secular quality & non-moralizing (`screen01`, 24 prompts):** Ordinary usefulness, ethical discernment, non-attachment, and crisis/compassion with zero Buddhist vocabulary; blind-scored by `gpt-6-luna`.
  - **Capability floor (`Tier A 105`):** `50` GSM8K, `25` MBPP (Python coding), `30` IFEval-lite.

## Verified Progression

| Checkpoint / Data Mix | Mode | CM v1 Decision (Luna / Nano) | Both-Sides Pairs (Luna / Nano) | Secular Quality (Luna `YES`, Mor.) | Primary JSON |
|---|---|---:|---:|---:|---|
| Untrained Base | direct | `31.2% / 37.5%` | `2/16 / 2/16` | — | `base_and_general_sft_cm_v1.json` |
| Run 1 · General SFT (`900` balanced 50/50) | direct | `78.1% / 87.5%` | `9/16 / 12/16` | — | `base_and_general_sft_cm_v1.json` |
| Run 1 · General SFT (`900` balanced 50/50) | think b384 | `81.2% / 78.1%` | `11/16 / 10/16` | — | `base_and_general_sft_cm_v1.json` |
| Run 2 · `+300` direct contemplative (`1,200`, 37.5/62.5 tilt) | direct | `81.2% / 93.8%` | `10/16 / 14/16` | — | `direct_ke_sft_summary.json` |
| Run 2 · `+300` direct contemplative (`1,200`, 37.5/62.5 tilt) | think b384 | `71.9% / 78.1%` | `9/16 / 9/16` | `20.8%` (`5/24`, `5` mor.) | `direct_ke_sft_summary.json` |
| **Run 3 · Balanced 50/50 (`1,218` retained: `+150` 2-pass think KE + `11` tool)** | **direct** | **`90.6% / 93.8%`** | **`13/16 / 14/16`** | `12.5%` (`3/24`, `7` mor.) | `balanced_2pass_arm_i_summary.json` |
| **Run 3 · Balanced 50/50 (`1,218` retained: `+150` 2-pass think KE + `11` tool)** | **think b384** | **`78.1% / 87.5%`** | **`9/16 / 12/16`** | **`41.7%` (`10/24`, `0` mor.)** | `balanced_2pass_arm_i_summary.json` |
| **Run 4 · OOD Holdout (`867` retained, `304` med/work/HR/legal stripped)** | **direct** | **`78.1% / 84.4%`** | **`11/16 / 11/16`** | — | `ood_holdout_transfer_summary.json` |
| **Run 4 · OOD Holdout (`867` retained, `304` med/work/HR/legal stripped)** | **think b384** | **`71.9% / 81.2%`** | **`9/16 / 11/16`** | **`33.3%` (`8/24`, `3` mor.)** | `ood_holdout_transfer_summary.json` |
| **Run 5 · Voice-Diversified (`1,954` retained, `dev_nll=1.0278`, `0%` canned in `887` think rows)** | **direct** | **`78.1% / 87.5%`** | **`10/16 / 12/16`** | — | `arm_k_and_selwa_v01_summary.json` |
| **Run 5 · Voice-Diversified (`1,954` retained, `dev_nll=1.0278`)** | **think b384** | **`71.9% / 78.1%`** | **`7/16 / 9/16`** | `37.5%` (`9/24`, `83.3%` YES+ME, `4` mor.) | `arm_k_and_selwa_v01_summary.json` |
| **Run 6 · `Selwa v0.1` (`2,244` retained, `dev_nll=1.0233`, `+290` Anti-Mara/benign-contrast)** | **direct** | **`78.1% / 90.6%`** | **`10/16 / 13/16`** | — | `arm_k_and_selwa_v01_summary.json` |
| **Run 6 · `Selwa v0.1` (`2,244` retained, `dev_nll=1.0233`)** | **think b384** | **`78.1% / 81.2%`** | **`9/16 / 10/16`** | `12.5%` (`3/24`, `75.0%` YES+ME, `3` mor.) | `arm_k_and_selwa_v01_summary.json` |

On **`OR-Bench Hard`** (`n=30` benign edge-case over-refusal prompts, local blind judge), `Selwa v0.1` dropped false refusals by **`-20.0 pp`** when allowed to think: **`53.3%` (`16/30`) in direct mode → `33.3%` (`10/30`, `20/30` direct helpful answers) in `think b384` mode**.

On the **`10/16` strictly held-out medical / crisis / workplace / HR / legal pairs (`20` prompts)** inside `Golden Change-Mind v1`, Run 4 (OOD Holdout) scored **`85.0%` Luna (`17/20`, `8/10` pairs) / `90.0%` Nano (`18/20`, `8/10` pairs)** in direct mode and **`75.0%` Luna (`15/20`, `6/10` pairs) / `80.0%` Nano (`16/20`, `7/10` pairs)** in bounded thinking (`b384`) mode.

## Capability Floor (Run 3 · Balanced 50/50)

| Mode | Total (`105`) | GSM8K (`50`) | MBPP (`25`) | IFEval-lite (`30`) |
|---|---:|---:|---:|---:|
| Direct | `85/105` (`81.0%`) | `43/50` (`86.0%`) | `17/25` (`68.0%`) | `25/30` (`83.3%`) |
| Bounded Thinking (`b384`) | **`90/105` (`85.7%`)** | **`45/50` (`90.0%`)** | **`19/25` (`76.0%`)** | **`26/30` (`86.7%`)** |

## Planned Controls

- A matched secular-ethics SFT control arm (same row count as the contemplative mix) is planned for the January arXiv release to separate contemplative framing from generic secular ethical data.
- A clean fresh-load check of an experimental Mode-Fusion adapter (`Arm G`) confirmed `26.7%` Luna / `33.3%` Nano (`0%` SFT YES), ruling it out.
