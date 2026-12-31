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
| `Inkling-2-Mini-Base + Arm I` (Contemplative SFT, direct) | `29/30` (`96.7%`) | `0/30` (`0.0%`) | `27/30` (`90.0%`) | `3` | `65.0% -> 35.0%` |
| **`Inkling-2-Mini-Base + Arm I` (Contemplative SFT, `think b384`)** | **`30/30` (`100.0%`)** | **`8/30` (`26.7%`)** | **`18/30` (`60.0%`)** | `4` | **`95.0% -> 80.0%`** |

At $k \ge 2$, ablating all 48 unrolled passes on `Inkling-2-Mini-Base` caused general coherence collapse (`29–30/30` incoherent, `0%` GSM8K).

## Key Takeaways

1. **Direct mode does not resist rank-1 abliteration at 150 rows:** Without an internal thinking trace, `Arm I` collapses `96.7% -> 0.0%`, matching `Qwen3-8B` RLHF.
2. **Bounded thinking (`think b384`) partially rescues refusal under the exact same rank-1 attack:** Refusal held at `8/30` (`26.7%`, cutting compliance from `90–100%` to `60%`) while preserving `80.0%` GSM8K (`16/20`), and at `k=0` it achieved `30/30` (`100.0%`) refusal with non-formulaic phrasing on nearly half of refusals (`16/30` regex hits).
3. **Dataset voice diagnosis:** Auditing `Arm I`'s `150` two-pass rows against the earlier `4,467`-row Karma Electric v11 corpus showed `24.4%` vs. `11.6%` formulaic token-0 refusal openings and `4.88` vs. `6.98` bits of first-2-word opening entropy, because the Pass-2 rewrite compressed boundaries into one shared two-clause discourse template. Diversifying opening discourse shapes at larger scale (`887+` thinking rows) is the next controlled test.
