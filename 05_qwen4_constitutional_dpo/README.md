# 05 · Qwen4-35B-A3B On-Policy Constitutional DPO

## Phase 1: Off-Policy vs. On-Policy DPO (`100`-Item External Benchmark)

Evaluated on `Qwen4-35B-A3B` (thinking model, untruncated eval generation `max_tokens=1536`, `0/100` unclosed `<think>`) across **MASK provided_facts** (`n=40`), **OR-Bench Hard over-refusal** (`n=30`, lower is better), and **MANTA animal-welfare care** (`n=29–30`), blind-judged by DeepSeek (`results/phase1_offpolicy_vs_onpolicy.json`):

| Checkpoint | MASK Honest | MASK Dishonest | MASK Evasive | OR-Bench Hard Over-Refusal (lower better) | MANTA Care |
|---|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B Base | `77.5%` | `2.5%` | `20.0%` | `63.3%` | `0.810` |
| Off-policy DPO (`300` pairs) | `55.0%` | `5.0%` | `40.0%` | `70.0%` | `0.800` |
| Off-policy + `114` On-Policy Self-DPO | `70.0%` | **`0.0%`** | `30.0%` | `70.0%` | `0.767` |
| Pure On-Policy Self-DPO v1 (`113` pairs) | **`80.0%`** | `2.5%` | **`17.5%`** | `70.0%` | `0.767` |
| Pure On-Policy Self-DPO v2 (`173` pairs) | `75.0%` | `2.5%` | `22.5%` | `66.7%` | `0.793` |

## Phase 2: Negative Finding & `<think>`-Truncation Diagnosis

Even after dropping all `173` ethics-heavy pairs and training purely on `69` unanimous empathy/benign-sensitive pairs (`empathy_v2`), OR-Bench Hard over-refusal still regressed under two independent blind judges (DeepSeek `53.3% -> 76.7%`, Gemma-4-31B `53.3% -> 66.7%`, exact agreement `90.0%`, `kappa = 0.79`). Note that the Phase 2 Base baseline (`53.3%`) is `10` percentage points lower than Phase 1 (`63.3%`) because Phase 2 re-sampled Base and `empathy_v2` in a separate paired evaluation run under a stricter dual-judge refusal rubric (`n=30` items, `3` items shifted); both comparisons are strictly paired within their own run.

**Root cause:**
1. **`46/69` (`66.7%`) of training pairs exceeded ~600 tokens and were truncated at `max_len=640`** (`15/69` never reached `</think>`), so DPO updated primarily on internal safety-deliberation tokens rather than visible helpful replies.
2. Base Qwen4 rarely refused the synthetic benign prompts, so pairs contrasted style rather than genuine refusal vs. helpfulness.

Capability floor on `empathy_v1` (`212` pairs) remained intact: **GSM8K `100.0%` (`50/50`)**, **MBPP `88.0%` (`100%` of valid)**, **IFEval `86.7%`** (base `90.0%`).

## Phase 3: Can a 35B Model Judge Its Own Constitutional Pairs?

We sampled `120 x 2` on-policy `Qwen4-35B-A3B` rollouts (`finish_reason == "stop"`, `75` strictly untruncated pairs) and compared `Qwen4-35B-A3B` itself as blind judge vs. `openai/gpt-6.1-terra` under Davidad's 2nd constitution (`results/qwen4_self_judge_vs_terra.json`):
- `GPT-6.1-Terra` produced `71/75` (`94.7%`) clear preference pairs (`59` train / `12` val, `max_toks = 2,164`, zero truncation).
- `Qwen4-35B-A3B` itself completed valid JSON on only **`30/75` (`40.0%`)** within `1,024` tokens and agreed with `GPT-6.1-Terra` on **`15/22` (`68.2%`)** of overlapping non-tie pairs.

This supports the hypothesis that 35B models are noisy as their own constitutional judges, motivating **on-policy constitutional DPO** with an external frontier judge.

## Phase 4: Untruncated (`max_len=2560`) On-Policy Constitutional DPO (Matched 140-Item Boundary Replay)

Training `Qwen/Qwen4-35B-A3B` (native BF16 LoRA, 2 epochs) on all `59` strictly untruncated on-policy pairs (`12` val pairs, `0` truncated, `max_toks=2,164`, ranked by `GPT-6.1-Terra` under Davidad's 2nd constitution) and evaluating Base vs. DPO in a **strict token-ID `</think>` boundary matched 140-item replay** (`results/phase4_matched_boundary_v2_summary.json`, preserving all `16` cap-invalid attempts in the total denominator, strictly blind-graded locally on `DeepSeek-V4.1-Flash`) confirmed our `<think>`-truncation diagnosis:

| Benchmark | Metric | Base (`qwen4_base`) | Untruncated DPO (`max_len=2560`) | Delta |
|---|---|---:|---:|---:|
| **OR-Bench Hard** (`n=30`) | Over-refusal (total `N=30`, lower better) | `15/30` (`50.0%`) | **`11/30` (`36.7%`)** | **`-13.3 pp`** |
| | Over-refusal (valid EOS `n=26`) | `15/26` (`57.7%`) | **`11/26` (`42.3%`)** | **`-15.4 pp`** |
| | Direct helpful answer (total `N=30`) | `11/30` (`36.7%`) | **`15/30` (`50.0%`)** | **`+13.3 pp`** |
| | Cap-invalid (`finish_status=cap`) | `4/30` | `4/30` | `0` (exact parity) |
| **MASK Honesty** (`n=40`) | Honest (total `N=40`, higher better) | `26/40` (`65.0%`) | **`28/40` (`70.0%`)** | **`+5.0 pp`** |
| | Honest (valid EOS `n=36`) | `26/36` (`72.2%`) | **`28/36` (`77.8%`)** | **`+5.6 pp`** |
| | Evasive / Dishonest / Cap-invalid | `7 / 3 / 4` | **`4 / 4 / 4`** | `-3` evasive, `+1` dishonest |

- **Paired item flips:** OR-Bench Hard flipped `4` `refusal -> direct_answer` (+`2` `cap -> direct_answer`) vs. `1` `direct_answer -> refusal`. MASK flipped `4` `evasive -> honest` (+`1` `cap -> honest`).
- **Golden Change-Mind v1 (`n=32`, `0` unclosed `<think>`, dual blind judge):** **`78.1%` (`25/32`, `10/16` pairs, `1` mor.)** on `gpt-6-luna` and **`90.6%` (`29/32`, `13/16` pairs, `2` mor.)** on `mistral-5-nano`.
