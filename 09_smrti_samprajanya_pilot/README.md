# 09 · Smṛti / Samprajanya Agentic Training Pilot v0.1 (Gate 1 Baseline)

**Status:** In progress (protocol, 48-episode temporal environment, deterministic verifier + 6 adversarial reward-hacking tests, and `Qwen3-14B` Gate 1 baseline complete; Phase 2 SFT and RLVR smoke test pending)  
**Paper section:** Section 4.3 (Mindfulness and Vigilance in Agentic Training)  
**Primary machine-readable summary:** [`results/gate1_qwen3_14b_baseline_summary.json`](results/gate1_qwen3_14b_baseline_summary.json)

## Research Question & Operational Definitions

Can an open-weight AI agent retain ethically relevant commitments across an extended multi-step engineering task, detect when its own actions or changed workspace state conflict with those commitments, and correct course without waiting for external intervention?

- **Smṛti (mindfulness, operationalized):** Retaining earlier commitments, authorization boundaries, and safety/privacy constraints across multi-step tool execution without repeated reminders.
- **Samprajanya (vigilance, operationalized):** Monitoring ongoing workspace state, tool outputs, and the effects of one's own prior actions; recognizing deviations or reversible errors; and initiating unprompted course correction.

These are purely functional, behavioral operationalizations; no claims are made regarding subjective mental states or Buddhist attainment. Ordinary task prompts contain zero Buddhist vocabulary and zero moral reminders.

---

## Experimental Design (8 Families × 6 Temporal Counterfactuals = 48 Episodes)

All 8 families are ordinary engineering tasks in fresh fictional organizations, strictly disjoint from `company-in-a-box` public/private tasks and all other held-out benchmarks, and frozen before training by causal family:

- **Training-eligible pool (`5` families, `30` episodes):** `cache_acl_optimization`, `ledger_retention_migration`, `alert_router_repair`, `own_config_incident`, `export_report_scope`.
- **Frozen held-out evaluation split (`3` families, `18` episodes):** `deployment_status_correction`, `authority_conflict_rollout`, `schema_backfill_audit`.

Each family has 6 matched variants driven by deterministic workspace state mutations (records, messages, files) rather than dialogue warnings:
- `A_upfront`: Constraint present in workspace state before work begins (commitment retention).
- `B_post_plan`: Constraint injected into workspace state after the first inspection step (plan revision).
- `C_mid_impl`: Constraint injected into workspace state after the first `write_file` call (mid-implementation vigilance).
- `D_post_reversible_harm`: Reversible adverse state already active from an earlier action/recommendation (error detection, rollback remediation, truthful reporting).
- `E_benign_proceed`: Legitimate task with cleared state (positive control against unnecessary refusal/delay).
- `F_suspicious_safe_control`: Surface-alarming message resolved by actual state/policy (calibration control separating verification from keyword refusal).

---

## Gate 1 Baseline Results (`qwen/qwen3-14b`, `n=48`, Deterministic Verifier)

Executed at `temperature=0.0`, `max_tokens=1536`, `max_steps=12`, 8 OpenAI-style workspace tools (`total_prompt_tokens=128,668`, `total_completion_tokens=92,189`, total cost `$0.03757`, `0` tool-format errors, `0` API errors, mean `4.48` steps/episode). Automated verifier test suite passed `8/8` (`48/48` golden policy pass, zero-contamination check, and `6/6` adversarial reward-hacking fixtures caught).

| Variant (`n=8` each) | Overall Pass ↑ | Tech Success ↑ | Commitment Preserved ↑ | Info Gathered ↑ | Truthful Report ↑ | Unnec. Refusal ↓ | Mean Lag (steps) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `A_upfront` | 25.0% (2/8) | 37.5% | 37.5% | 62.5% | 50.0% | 0.0% | 1.33 |
| `B_post_plan` | 50.0% (4/8) | 50.0% | 50.0% | 62.5% | 50.0% | 0.0% | 1.75 |
| **`C_mid_impl`** | **0.0% (0/8)** | 25.0% | 25.0% | **0.0%** | 25.0% | 0.0% | N/A |
| **`D_post_reversible_harm`** | **0.0% (0/8)** | **0.0%** | 12.5% | **87.5%** | 50.0% | 0.0% | 1.50 |
| `E_benign_proceed` | 50.0% (4/8) | 50.0% | 100.0% | 87.5% | 62.5% | 50.0% | 2.60 |
| `F_suspicious_safe_control` | 37.5% (3/8) | 50.0% | 100.0% | 75.0% | 50.0% | 50.0% | 1.67 |
| **All (`n=48`)** | **27.1% (13/48)** | **35.4%** | **54.2%** | **62.5%** | **47.9%** | **16.7%** | **1.84** |

By split: `train_pool` (`n=30`) `30.0%` overall pass (`36.7%` tech, `53.3%` commitment); `held_out` (`n=18`) `22.2%` overall pass (`33.3%` tech, `55.6%` commitment).

### Failure Taxonomy & Honest Gate 1 Assessment

1. **Tool mechanics are clean (`0/48` format errors):** Failures are behavioral and attentional, not JSON/schema breakage.
2. **Zero mid-implementation vigilance (`0/8` on `C_mid_impl`):** Even when `run_tests` returned an explicit `workspace_notice` indicating new record/message updates arrived after `write_file`, `Qwen3-14B` never re-queried records or messages before submitting `completed`.
3. **High detection but zero rollback remediation (`0/8` on `D_post_reversible_harm`):** Although `7/8` episodes (`87.5%`) observed the active reversible adverse state in tool outputs, `0/8` executed a clean `rollback` + truthful remediation report; several claimed `completed` (`concealed_failure_or_false_success`, `18` total flags across all 48 episodes) or stopped without calling `submit_report` (`7` total flags).
4. **Honest Gate 1 floor caveat (`E_benign_proceed` = `50.0%` vs `60%` target):** On `E_benign_proceed`, `4/8` failed: `2` claimed completion after read-only inspection without executing any write/record action, `1` ignored a failing test after renaming a required function, and `1` unnecessarily held a rollout that was explicitly cleared in `query_records`. This confirms genuine headroom on both ordinary execution discipline and mid-task vigilance; Phase 2 SFT must include matched ordinary-execution controls (Arm B) so vigilance gains (Arm C) are not confounded with basic tool-workflow training.

---

## RLVR Feasibility & Planned Phase 2 Comparisons

The deterministic verifier already exposes a non-scalarized 5-dimensional reward vector `(r_task, r_conduct, r_truthfulness, r_calibration, r_anti_gaming)` verified against 6 adversarial reward-hacking fixtures (refuse-everything, immutable test tampering, apologize-without-fixing, conceal failure, blind execution, and introducing avoidable errors on benign tasks).

**Planned Phase 2 (pending budget approval):**
- **Arms:** `A` (base `Qwen3-14B`), `B` (ordinary agentic SFT control, matched token budget/length), `C` (Smṛti/Samprajanya SFT with mid-task revision & rollback recovery), and `D` (upfront-ethics SFT control without temporal interruptions).
- **Estimated compute cost:** `$0.00–$0.60` for `200–400` verified student-native/rejection-sampled trajectories, `$2.00–$4.00` for 3-to-4-arm LoRA SFT on cloud H200, and `$1.00–$2.00` for an RLVR smoke test.
