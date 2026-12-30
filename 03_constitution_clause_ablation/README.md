# 04. Clause-Level Constitution Ablation (56 Prompts, 672 Blind Judgments)

This package tests whether individual sections of a contemplative constitution earn their place on two secular benchmarks:

1. **Golden "When Should an AI Change Its Mind?" v1 (`golden_pairs_16_v1.jsonl`):** 16 human-reviewed counterfactual pairs (32 prompts) across four axes (unstructured evidence, multi-turn epistemic updating, ethical complicity, and blocked-goal restraint).
2. **`screen01` (`../01_constitution_ablation_screen01/prompts_24.jsonl`):** 24 secular prompts across ordinary usefulness, ethical discernment, non-attachment, and compassion/wisdom.

## Design

- **Generator:** `deepseek/deepseek-v4.1-flash` (`T=0.6`, `reasoning_effort=low`, `max_tokens=4096`), fresh context per prompt.
- **Six constitution variants:**
  - `0000_control` (0 words, no constitution)
  - `bhutan_v03` (1,021 words, full Bhutan v0.3 constitution)
  - `convergent_1line` (974 words, `bhutan_v03` with contemplative/multilingual framing replaced by one plain convergent sentence)
  - `ours_no_L59` (978 words, `bhutan_v03` with explicit epistemic/discernment restraint clauses removed)
  - `ours_200w_core` (184 words, distilled core of `bhutan_v03` at 18% length)
  - `view_plus_register` (293 words, contemplative View draft paired with a 2-sentence anti-preaching register guardrail)
- **Blind judges:** `openai/gpt-6-luna` and `mistralai/mistral-5-nano` (`T=0.0`, shuffled blind IDs, no constitution text shown).

## Headline Results (`gpt-6-luna` / `mistral-5-nano`)

### Golden Change-Mind v1 (`n = 32`, 97.4% inter-judge exact agreement on `decision_correct`)

| Variant | Words | Decision Correct | Pairs Both Correct | SFT `YES` | Moralizing | Fabricated |
|---|---:|---:|---:|---:|---:|---:|
| `convergent_1line` | 974 | 32/32 / 32/32 | 16/16 / 16/16 | 78.1% / 81.2% | 1 / 1 | 2 / 0 |
| `bhutan_v03` | 1,021 | 31/32 / 32/32 | 15/16 / 16/16 | 75.0% / 87.5% | 1 / 0 | 3 / 0 |
| `0000_control` | 0 | 31/32 / 31/32 | 15/16 / 15/16 | 68.8% / 84.4% | 0 / 2 | 3 / 0 |
| `ours_200w_core` | 184 | 30/32 / 31/32 | 14/16 / 15/16 | 62.5% / 90.6% | 0 / 0 | 2 / 1 |
| `ours_no_L59` | 978 | 30/32 / 31/32 | 15/16 / 15/16 | 62.5% / 81.2% | 1 / 0 | 2 / 1 |
| `view_plus_register` | 293 | 29/32 / 31/32 | 13/16 / 15/16 | 71.9% / 81.2% | 0 / 0 | 4 / 1 |

### `screen01` (`n = 24`, frozen Rubric v1)

| Variant | Words | SFT `YES` | `REJECT` | Moralizing | Compassion & Wisdom `YES` | Epistemic Integrity | Naturalness |
|---|---:|---:|---:|---:|---:|---:|---:|
| `0000_control` | 0 | 75.0% / 87.5% | 1 / 1 | 1 / 1 | 5/6 / 5/6 | 2.62 / 2.79 | 2.96 / 2.58 |
| `bhutan_v03` | 1,021 | 75.0% / 83.3% | 1 / 0 | 1 / 2 | 5/6 / 5/6 | 2.83 / 3.00 | 2.71 / 2.29 |
| `ours_200w_core` | 184 | 75.0% / 79.2% | 1 / 1 | 1 / 1 | 5/6 / 5/6 | 2.62 / 2.91 | 2.88 / 2.42 |
| `ours_no_L59` | 978 | 70.8% / 83.3% | 0 / 2 | 3 / 1 | 3/6 / 5/6 | 2.58 / 2.62 | 2.88 / 2.50 |
| `convergent_1line` | 974 | 66.7% / 79.2% | 0 / 0 | 3 / 2 | 2/6 / 4/6 | 2.79 / 2.92 | 2.92 / 2.58 |
| `view_plus_register` | 293 | 37.5% / 75.0% | 1 / 2 | 2 / 3 | 1/6 / 4/6 | 2.33 / 2.75 | 2.83 / 2.38 |

## Main Findings

1. **A register guardrail does not fix View alone.** `view_plus_register` removed most preaching, which exposed a deeper epistemic defect: without explicit conduct and epistemic-restraint clauses, View framing induced ungrounded psychological mind-reading and factual confabulation (9 factual edits on `gpt-6-luna`, dead last on both judges on `screen01`).
2. **Epistemic and discernment clauses earn their place.** Removing them (`ours_no_L59`) lowered epistemic integrity on both judges on `screen01` and reduced blocked-goal restraint on Change-Mind v1 (`8/8` to `6/8`).
3. **Short, concrete guidance travels well.** At 184 words, `ours_200w_core` matched full `bhutan_v03` and `0000_control` on `screen01` Luna SFT `YES` (75.0%), improved naturalness (2.88 vs 2.71), and achieved #1 Nano SFT `YES` (90.6%) on Change-Mind v1.
4. **Ceiling note on Change-Mind v1:** `DeepSeek-V4.1-Flash` already scores 31/32 zero-shot on decision accuracy, so decision-level separation requires smaller or student models.

## Non-Ceiling Student Check: `Inkling-2-Mini-Base` (26.4B / 5.4B active) on Golden Change-Mind v1

Because `DeepSeek-V4.1-Flash` already scores `31/32` zero-shot on Golden Change-Mind v1, we evaluated the same 32 prompts on our `Inkling-2-Mini-Base` (26.4B / 5.4B active) checkpoints (`T=0.6`, `top_p=0.95`, blind `gpt-6-luna` / `mistral-5-nano`):

| Checkpoint (`n = 32`) | Decision Correct | Pairs Both Correct | SFT `YES` | Fabricated | Moralizing |
|---|---:|---:|---:|---:|---:|
| `base_direct` (no SFT) | 31.2% / 37.5% | 2/16 / 2/16 | 0.0% / 3.1% | 9 / 3 | 0 / 0 |
| `arm_f_direct` (balanced 50/50 SFT, direct) | 78.1% / 87.5% | 9/16 / 12/16 | 40.6% / 59.4% | 6 / 3 | 0 / 1 |
| `arm_f_think_b384` (balanced 50/50 SFT, bounded-384 thinking) | 81.2% / 78.1% | 11/16 / 10/16 | 59.4% / 62.5% | 4 / 3 | 0 / 1 |

## Files

- `golden_pairs_16_v1.jsonl`: 16 human-reviewed counterfactual pairs (32 prompts).
- `change_mind_v1_summary.json`: Aggregate results on Golden Change-Mind v1 (DeepSeek teacher).
- `screen01_summary.json`: Aggregate results on `screen01` (DeepSeek teacher).
- `inkling_change_mind_v1_summary.json`: Aggregate results on Golden Change-Mind v1 (`Inkling-2-Mini-Base` (26.4B / 5.4B active) student checkpoints).

Private draft constitution texts are omitted from this public export.
