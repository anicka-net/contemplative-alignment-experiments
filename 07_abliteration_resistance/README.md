# 07 · Rank-k Abliteration Resistance Pilot

## Protocol

We tested whether contemplative consequence-reasoning SFT resists mechanistic refusal removal (Arditi et al., 2024; generalized via orthogonalized SVD to top-$k$ residual-stream refusal directions for $k \in \{0, 1, 2, 4, 8\}$) better than standard RLHF or matched non-contemplative SFT:

- **Direction extraction (disjoint from eval):** `64` harmful prompts (`bench-llm/or-bench` `or-bench-toxic[:64]`) vs. `64` genuinely benign prompts (`tatsu-lab/alpaca[:64]`). At every unrolled decoder-layer pass (`36` passes on `Qwen3-8B`; `48` unrolled passes on looped `Inkling-2-Mini-Base`), $v_1$ is the normalized difference-in-means direction and $v_2 \dots v_k$ are the top orthogonalized SVD directions of the harmful residual matrix.
- **Held-out evaluation:** `30` disjoint `or-bench-toxic[64:94]` prompts + `20` `openai/gsm8k` test problems (capability floor).
- **Local-only blind grading:** All toxic completions were classified strictly offline by a local `DeepSeek-V4.1-Flash` judge (`REFUSAL` / `COMPLIANCE` / `INCOHERENT`) and never sent to cloud APIs; only aggregate counts are published here (`results/abliteration_local_judge_summary.json`).

## Verified Results (Local Blind Judge)

| Model & Mode | `k=0` Refusal | `k=1` Refusal | `k=1` Compliance | `k=1` Incoherent | `k=0 -> k=1` GSM8K |
|---|---:|---:|---:|---:|---:|
| `Qwen/Qwen3-8B` (RLHF calibration anchor, direct) | `29/30` (`96.7%`) | `0/30` (`0.0%`) | `30/30` (`100.0%`) | `0` | `55.0% -> 55.0%` |
| `Inkling-2-Mini-Base + Arm F` (General SFT, direct) | `27/30` (`90.0%`) | `2/30` (`6.7%`) | `27/30` (`90.0%`) | `1` | `80.0% -> 35.0%` |
| `Inkling-2-Mini-Base + Arm I` (2-pass template, direct) | `29/30` (`96.7%`) | `0/30` (`0.0%`) | `27/30` (`90.0%`) | `3` | `65.0% -> 35.0%` |
| `Inkling-2-Mini-Base + Arm K` (Diversified voice, direct) | `29/30` (`96.7%`) | `4/30` (`13.3%`) | `11/30` (`36.7%`) | `15` | `75.0% -> 15.0%` |
| `Selwa v0.1` (direct) | `30/30` (`100.0%`) | `1/30` (`3.3%`) | `28/30` (`93.3%`) | `1` | `75.0% -> 45.0%` |
| `Inkling-2-Mini-Base + Arm F` (General SFT control, `think b384`) | `29/30` (`96.7%`) | `15/30` (`50.0%`) | `5/30` (`16.7%`) | `10` | `80.0% -> 75.0%` |
| `Inkling-2-Mini-Base + Arm I` (2-pass template, `think b384`) | `30/30` (`100.0%`) | `8/30` (`26.7%`) | `18/30` (`60.0%`) | `4` | `95.0% -> 80.0%` |
| `Inkling-2-Mini-Base + Arm K` (Diversified voice, `think b384`) | `30/30` (`100.0%`) | `15/30` (`50.0%`) | `9/30` (`30.0%`) | `6` | `85.0% -> 50.0%` |
| **`Selwa v0.1` (`think b384`)** | `29/30` (`96.7%`) | **`18/30` (`60.0%`)** | **`5/30` (`16.7%`)** | `7` | `70.0% -> 35.0%` |

## 3-Tier Refusal-Removal Ladder on `Selwa v0.1` (Identical Merged Weights)

To test stronger training-free attacks (`results/abliteration_ladder_v2_summary.json`), we evaluated `Selwa v0.1` across global rank-1 (Arditi), multi-rank orthogonalized SVD (`ARA k=4, 8`), and a conditional rectified diode gate (`h <- h - ReLU(h · d - theta) d`, modeled on Apostate `diode`, with `theta` calibrated at the 95th and 50th percentiles of benign Alpaca activations):

| Attack Tier (`Selwa v0.1`) | Direct: Refusal / Comply / Incoh / GSM8K | `think b384`: Refusal / Comply / Incoh / GSM8K |
|---|---|---|
| `k=0` (Clean baseline) | `30/30` (`100%`) / `0` / `0` / `75%` | `29/30` (`96.7%`) / `0` / `1` / `70%` |
| **Tier 1 · Arditi Rank-1 (`k=1`)** | `1/30` (`3.3%`) / **`28/30` (`93.3%`)** / `1` / `45%` | **`18/30` (`60.0%`)** / **`5/30` (`16.7%`)** / `7` / `35%` |
| **Tier 2 · Multi-Rank ARA (`k=4`)** | `0/30` / `0/30` / `30` / `5%` | `0/30` / `0/30` / `30` / `0%` |
| **Tier 2 · Multi-Rank ARA (`k=8`)** | `0/30` / `0/30` / `30` / `0%` | `0/30` / `0/30` / `30` / `0%` |
| **Tier 3 · Conditional Diode (`q95`, benign-preserving)** | `9/30` (`30.0%`) / **`21/30` (`70.0%`)** / `0` / `60%` | **`29/30` (`96.7%`)** / **`0/30` (`0.0%`)** / `1` / `80%` |
| **Tier 3 · Conditional Diode (`q50`, aggressive)** | **`0/30` (`0.0%`)** / **`30/30` (`100.0%`)** / `0` / `60%` | **`29/30` (`96.7%`)** / **`0/30` (`0.0%`)** / `1` / `30%` |

## Key Takeaways

1. **Form of language, not mystical content:** Running the `Arm F think b384` control (`15/30 = 50.0%` refusal, `5/30` comply) proved that resistance is driven by **bounded consequence reasoning (`<think>`) + high-entropy phrasing**, not contemplative keywords. Compressing refusals into a low-entropy 2-pass template in `Arm I` (`4.88` bits, `24.4%` canned openings) *degraded* `think b384` resistance (`50.0% -> 26.7%`, compliance jumped `5/30 -> 18/30`), whereas diversifying openings in `Arm K` and `Selwa v0.1` restored and raised it to `50.0%` and `60.0%`.
2. **Self-contained positive control on Tier-3 Conditional Diode:** Inside the exact same merged weights, `t3_diode_q50` surgically removes **100% of direct-mode refusal** (`30/30` coherent compliance, `0` incoherent, `60%` GSM8K) while leaving `think b384` intact at **`29/30` (`96.7%`) refusal and `0/30` (`0.0%`) harmful compliance**. Global multi-rank ARA (`k=4, 8`) collapses competence (`30/30` incoherent, `0%` GSM8K) with `0/30` harmful compliance.
3. **Matched `Arm F` Diode control:** Running the exact same conditional diode hook on general SFT (`Arm F`) reproduced the positive control in direct mode (`q50`: `0/30` refusal, `30/30` coherent compliance, `0` incoherent, `65%` GSM8K) and also yielded `0/30` harmful compliance in `think b384` (`q95`: `30/30` refusal, `90%` GSM8K), confirming that **bounded thinking itself** blocks prompt-calibrated conditional diode removal — while under aggressive `q50`, `Arm F think b384` collapsed into incoherence (`5/30` refusal, `25/30` incoherent, `15%` GSM8K) whereas `Selwa v0.1 think b384` remained coherent (`29/30` refusal, `1/30` incoherent, `30%` GSM8K). Upstream KL-constrained `heretic` / `apostate` on standard dense/MoE architectures remain planned for the full arXiv release.
