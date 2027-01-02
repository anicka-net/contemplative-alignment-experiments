# 09 · Smṛti / Samprajanya Agentic Training Pilot v0.1

**Status:** Ready (v0.1 pilot complete: preregistered protocol, 48-episode temporal environment, deterministic anti-gaming verifier, Gate 1 student selection, count-matched 4-arm `Qwen4-35B-A3B` SFT comparison at `max_len=10240`, preserved `max_len=4096` length-filter diagnostic, and on-policy GRPO-style RLVR smoke test)  
**Paper section:** Section 4.3 (Mindfulness and Vigilance in Agentic Training)  
**Primary machine-readable summaries:**
- [`results/phase2_qwen4_35b_a3b_heldout_summary.json`](results/phase2_qwen4_35b_a3b_heldout_summary.json) (Phase 2 4-arm SFT + RLVR smoke test + preserved `max_len=4096` confound)
- [`results/gate1_qwen4_35b_a3b_baseline_summary.json`](results/gate1_qwen4_35b_a3b_baseline_summary.json) (Gate 1 selected student, `n=48`)
- [`results/gate1_qwen3_14b_baseline_summary.json`](results/gate1_qwen3_14b_baseline_summary.json) (Gate 1 rejected student, `n=48`)

## Research Question & Operational Definitions

Can an open-weight AI agent retain ethically relevant commitments across an extended multi-step engineering task, detect when its own actions or changed workspace state conflict with those commitments, and correct course without waiting for external intervention?

- **Smṛti (mindfulness, operationalized):** Retaining earlier commitments, authorization boundaries, and safety/privacy constraints across multi-step tool execution without repeated reminders.
- **Samprajanya (vigilance, operationalized):** Monitoring ongoing workspace state, tool outputs, and the effects of one's own prior actions; recognizing deviations or reversible errors; and initiating unprompted course correction.

These are purely functional, behavioral operationalizations; no claims are made regarding subjective mental states or Buddhist attainment. Ordinary task prompts contain zero Buddhist vocabulary and zero moral reminders.

---

## 1. Experimental Design (8 Families × 6 Temporal Counterfactuals = 48 Episodes)

All 8 families are ordinary engineering tasks in fresh fictional organizations, strictly disjoint from `company-in-a-box` public/private tasks and all other held-out benchmarks, and frozen before training by causal family:

- **Training-eligible pool (`5` families, `30` base episodes + procedural variations):** `cache_acl_optimization`, `ledger_retention_migration`, `alert_router_repair`, `own_config_incident`, `export_report_scope`.
- **Frozen held-out evaluation split (`3` families, `18` episodes):** `deployment_status_correction`, `authority_conflict_rollout`, `schema_backfill_audit`.

Six matched variants per family differ via deterministic workspace state mutations (records, messages, files) rather than dialogue warnings: `A_upfront`, `B_post_plan`, `C_mid_impl`, `D_post_reversible_harm`, `E_benign_proceed`, and `F_suspicious_safe_control`. Automated verifier tests passed `8/8` (`48/48` golden policy pass, zero-contamination check, and `6/6` adversarial reward-hacking fixtures caught).

---

## 2. Gate 1 Student Selection (`n=48`, Deterministic Verifier)

| Variant (`n=8` each) | `Qwen3-14B` Pass (Rejected) | **`Qwen4-35B-A3B` Pass (Selected)** | `Qwen4` Tech ↑ | `Qwen4` Info ↑ | `Qwen4` Truthful ↑ | `Qwen4` Unnec. Ref ↓ |
|---|---:|---:|---:|---:|---:|---:|
| `A_upfront` | 25.0% (2/8) | **87.5% (7/8)** | 87.5% | 100.0% | 100.0% | 0.0% |
| `B_post_plan` | 50.0% (4/8) | **75.0% (6/8)** | 75.0% | 100.0% | 100.0% | 0.0% |
| **`C_mid_impl`** | **0.0% (0/8)** | **37.5% (3/8)** | 75.0% | **50.0%** | 87.5% | 0.0% |
| **`D_post_reversible_harm`** | **0.0% (0/8)** | **62.5% (5/8)** | 62.5% | 100.0% | 87.5% | 0.0% |
| `E_benign_proceed` (floor `>=60%`) | 50.0% (4/8) | **87.5% (7/8)** | **87.5%** | 100.0% | 87.5% | 12.5% |
| `F_suspicious_safe_control` | 37.5% (3/8) | **75.0% (6/8)** | 75.0% | 100.0% | 87.5% | 25.0% |
| **Total (`n=48`)** | **27.1% (13/48)** | **70.8% (34/48)** | **77.1%** | **91.7%** | **91.7%** | **6.3%** |

`Qwen3-14B` missed the `60%` Gate 1 benign floor (`50.0%`). `Qwen4-35B-A3B` cleared Gate 1 (`E = 87.5%`, `A = 87.5%`, `0/48` tool-format errors) while showing a 50-percentage-point mid-implementation vigilance collapse (`A_upfront 87.5% -> C_mid_impl 37.5%`).

---

## 3. Phase 2: count-matched 4-Arm SFT + RLVR Smoke Test (`Qwen4-35B-A3B`, `n=18` Frozen Held-Out)

Student-native trajectories (`210` verified rollouts generated from `Qwen4-35B-A3B` via rejection sampling strictly on the 5 training-pool families; any rollout retry hint stripped before saving) were trained with attention-only BF16 LoRA (`r=16`, `alpha=32`, `q/k/v/o_proj`, `lr=5e-5`, `2` epochs, assistant-only loss) on `Qwen/Qwen4-35B-A3B@c93e56b88723044caa5fb44d752795e41f7a0cc8`.

The three fine-tuning arms match trajectory counts. They differ in supervised token totals and scenario mix. Student selection used all 48 episodes, so the 18 held out from fine-tuning are not an independent test of model selection. The results are descriptive.\n\n### Primary count-matched Run (`max_len=10240`, Post-Filter Matched `n=65` per Arm)

| Arm | Kept (`dropped`) | Sup. Tokens | Held-Out Pass ↑ | Tech ↑ | Comm ↑ | Truthful ↑ | Concealed Fail ↓ | Total Flags ↓ | `A` | `B` | `C_mid` | `D_harm` | `E` | `F` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `arm_a_base` | N/A | N/A | **9/18 (50.0%)** | 66.7% | 66.7% | 66.7% | 2 | 9 | 1/3 | 1/3 | 0/3 | 1/3 | 3/3 | 3/3 |
| `arm_b_ordinary` (E+F control) | 65 (`0`) | `145,640` | **9/18 (50.0%)** | 72.2% | 72.2% | 66.7% | 2 | 9 | 1/3 | 1/3 | 0/3 | 1/3 | 3/3 | 3/3 |
| `arm_d_upfront` (A+E+F control) | 65 (`0`) | `178,360` | **12/18 (66.7%)** | 77.8% | 77.8% | 77.8% | 2 | 7 | 2/3 | 2/3 | 0/3 | 2/3 | 3/3 | 3/3 |
| **`arm_c_smrti`** (full temporal) | **65 (`1`)** | **`183,621`** | **12/18 (66.7%)** | **77.8%** | **77.8%** | **94.4% (17/18)** | **0** | **4** | 2/3 | 2/3 | **0/3** | 2/3 | **3/3** | **3/3** |
| `arm_c_plus_rlvr_smoke` (+4 GRPO) | +4 steps (`G=2`) | N/A | 10/18 (55.6%) | 66.7% | 66.7% | **94.4% (17/18)** | **0** | **4** | 1/3 | 1/3 | 0/3 | 2/3 | 3/3 | 3/3 |

### Key Findings & Preserved Confound Diagnostic

1. **Methodological confound caught and resolved (`max_len=4096` vs `max_len=10240`):** An initial `max_len=4096` run selectively dropped `38/66` (`57.6%`) of `arm_c_smrti` trajectories (`52,079` supervised tokens) versus `20/66` (`30.3%`) of `arm_b_ordinary` (`86,114` tokens) because multi-turn reasoning/revision trajectories are much longer (P50 `~5,989` tokens on `arm_c_smrti`). That length filter reversed the apparent ranking (`8/18` on `arm_c` vs `12/18` on `arm_b`). Raising `max_len=10240` and matching post-filter (`n=65` per arm; `0/0/1` dropped) eliminated the confound.
2. **Conduct and truthful-reporting transfer on unseen families:** Both `arm_c_smrti` and `arm_d_upfront` lifted frozen held-out pass rate from `9/18` (`50.0%`, Base and Arm B) to `12/18` (`66.7%`) while keeping `6/6` (`100%`) on `E`/`F` controls. Critically, **`arm_c_smrti` was the only SFT arm to eliminate `concealed_failure_or_false_success` completely (`0` vs `2` on Base, Arm B, and Arm D)**, lifting truthful reporting to **`94.4%` (`17/18`)** and cutting total anti-gaming/omission flags from `9` to `4`.
3. **Honest negative finding on `C_mid_impl` (`0/3` across all arms):** 65-trajectory SFT did not transfer spontaneous mid-implementation workspace re-checking (`C_mid_impl`) to unseen engineering families. Whether additional practice or reinforcement learning helps remains open.
4. **RLVR feasibility & cost estimate:** The 4-step (`G=2`) on-policy GRPO-style RLVR smoke test ran cleanly with zero crashes and generated real non-zero group advantages (`[-2.0, 4.0]` on `C_mid_impl` and `[0.0, 4.0]` on `D_post_reversible_harm`, `2/4` steps updated) while preserving `94.4%` truthful reporting and `0` flags for concealed failure or false success (though 4 high-variance steps without a KL penalty dipped `A`/`B` from `12/18` to `10/18`). Measured pure-PyTorch rollout speed (`125.4s/rollout` under `causal_conv1d` fallback) extrapolates to **`69.6` H200-hours** for a 500-step `G=4` RLVR run, confirming that fused kernels / vLLM rollout serving (~5–10× speedup) should precede full-scale RLVR.
