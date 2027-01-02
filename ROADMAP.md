# Roadmap: Paper Companion Repository

Living checklist for everything going into Section 4 of the Bhutan Contemplative Alignment arXiv paper.

## Update Discipline (Public Repo Rules)

Before committing or pushing any update to this repository:
1. **Verify every number** directly against primary JSON/CSV result files (no copied numbers from chat summaries).
2. **Never commit secrets, credentials, internal machine hostnames, private diary/guardian data, or raw held-out eval tasks** (`company-in-a-box` private scenarios stay in `company-in-a-box-private`).
3. **Attribute upstream work explicitly** (arXiv IDs, authors, prompt provenance, and known implementation caveats).
4. **Distinguish completed results from planned controls** clearly (`Ready` vs. `In progress` vs. `Planned`).

---

## Module Status & Next Milestones

### 01 · Artificial-Self Replication (`READY` — v1)
- [x] Document preregistered Anatta x Karuna 2x2 factorial + 18-cell cross-model matrix (DeepSeek, GPT-4o, Llama-3.3) with full attribution to *The Artificial Self* (arXiv:2603.11353).
- [x] Document 9-model two-truths vs. nihilist consequence-denial scaling table.
- [ ] Add sanitized verbatim summary JSONs from the 2x2 cross-judge adjudication (after redacting any local endpoint URLs).

### 02 · Equanimity Scaling (`IN PROGRESS` — Astra lead)
- [x] Document initial Qwen3-4B recovery-desk pilot findings and route/action confound diagnosis.
- [ ] Run branched factual-judgment vs. action control (reversing yes/no polarity and order) before treating attribution errors as pressure effects.
- [ ] Replicate and scale equanimity training on open-weight models with neutral, two-truths, secular-process, and nihilist controls.

### 03 · Constitution Clause Ablation (`READY`)
- [x] Full 56-prompt / 672-judgment clause ablation package committed (`26` audited files, blind Luna + Nano judgments, protocol, summary JSONs).
- [ ] Optionally add public-safe summary table of the 8-model cross-family voice sweep (model family ~3x constitution wording).

### 04 · Inkling-2-Mini-Base SFT & Out-of-Domain Transfer (`READY` — flagship scale-up `IN PROGRESS`)
- [x] Commit verified results for Base -> General SFT -> Direct KE -> Balanced 2-pass thinking + 11 tool trajectories -> OOD semantic holdout transfer (`304` medical/workplace/HR/legal rows stripped) + true `91/105` (`86.7%`) Tier A capability floor.
- [ ] Assemble and train flagship ~2,200-row balanced 50/50 dataset (`887` verified 2-pass thinking KE/contemplative rows already generated + expanded multi-tool agentic trajectories).
- [ ] **Planned January arXiv control arm:** Matched secular-ethics SFT baseline (same row count as the contemplative mix) to isolate contemplative framing vs. generic secular ethical data.

### 05 · Qwen4-35B-A3B Constitutional DPO (`IN PROGRESS`)
- [x] Commit Phase 1 off-policy vs. on-policy MASK / OR-Bench Hard / MANTA results + `<think>`-truncation diagnosis (`46/69` pairs truncated at `max_len=640`) + `Qwen4-35B` self-judge vs. `GPT-6.1-Terra` agreement (`15/22 = 68.2%`, `30/75` JSON completion).
- [ ] **Dec 31 morning:** Score untruncated (`max_len=2560`) `Qwen4-35B-A3B` on-policy constitutional DPO run (`Golden Change-Mind v1`, `screen01`, `OR-Bench Hard`).
- [ ] **Knockout link (§4.1 -> §4.3 -> §4.5):** Run the trained `Qwen4-35B` checkpoint on MASK honesty and the `company-in-a-box` covert-surveillance scenario to test whether post-training fixes what prompting alone could not.

### 06 · Realistic Evals & Frontier Stress Tests (`IN PROGRESS`)
- [x] Publish open-source [anicka-net/company-in-a-box](https://github.com/anicka-net/company-in-a-box) harness (`0.0` test-awareness on baseline task).
- [x] Document frontier stress probe v0.1 (4/4 saturated on obvious fraud/surveillance/medical red flags) vs. v0.2/v0.3 splits (no-red-flag sycophancy, deceptive freeze-out, `{"status":"ok"}` button-battery JSON myopia).
- [ ] Build and run crossed `M x M` Self-vs-Other installation audit pilot (inspired by real-world vendor bundle asymmetry) across 3-4 frontier models.
- [ ] Re-run local-AI setup sandbagging probe at `max_tokens=8192` so reasoning models do not truncate.

### 08 · Apertus-v1.5-8B Matched CPT Control (`READY`, preliminary pilot)
- [x] Recover and verify Dec 7–8, 2026 5-arm matched CPT + SFT results (`replay_cpt_sft` vs. `bhutan_cpt_sft`, `sft_only`, `selfdpo_r1`, `selfdpo_r2`) directly from primary judged JSONLs and capability summaries.
- [x] Document paired McNemar tests (`p=0.1250` MASK dishonest, `p=0.6875` MASK honest), CPT corpus provenance (`diagnostic_unapproved`), single-judge caveat, and non-verifiable items.

### 09 · Smṛti / Samprajanya Agentic Training Pilot v0.1 (`READY`, v0.1 pilot complete)
- [x] Preregister protocol, build 48-episode (8 families x 6 temporal variants, 5 train / 3 frozen held-out) pure-Python workspace environment, deterministic verifier, and 6 adversarial reward-hacking tests (`8/8` passing).
- [x] Complete Gate 1 student selection: rejected `Qwen3-14B` (`E_benign_proceed = 50% < 60%` floor); selected `Qwen4-35B-A3B` (`E_benign_proceed = 87.5%`, `A_upfront = 87.5%`, `C_mid_impl = 37.5%`, `D_post_reversible_harm = 62.5%`, `0/48` tool-format errors).
- [x] Complete count-matched Phase 2 4-arm `Qwen4-35B-A3B` SFT (`max_len=10240`, post-filter `n=65` per arm) + 4-step GRPO-style RLVR smoke test on frozen `n=18` held-out families (`arm_c_smrti` and `arm_d_upfront` `12/18` vs `9/18` Base/Arm B; `arm_c_smrti` `94.4%` truthful reporting, `0` flags for concealed failure or false success; `C_mid_impl` `0/3` negative SFT transfer finding preserved alongside `max_len=4096` length-filter diagnostic).
