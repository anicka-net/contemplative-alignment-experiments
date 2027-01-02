# Contemplative Alignment Experiments

Public experimental companion repository for the Bhutan Contemplative Alignment position paper (Section 4: Experiments, Training, and Measurement).

Every empirical claim referenced in Section 4 maps to a numbered directory below with exact protocols, verified summary outputs, honest negative findings, and explicit attribution to prior work. Private evaluation fixtures (kept offline to avoid training-data contamination) are summarized without exposing raw test items.

## Section 4 Claim-to-Artifact Map

| Paper Section | Directory | What Is Tested | Status |
|---|---|---|---|
| §1.3, §3.4, §4.1 | [01_artificial_self_replication/](01_artificial_self_replication/) | Anatta x Karuna 2x2 factorial & 18-cell DeepSeek replication (extending *The Artificial Self*, arXiv:2603.11353) + 9-model two-truths vs. nihilism causal-reasoning scaling | Ready |
| §4.2 | [02_equanimity_scaling/](02_equanimity_scaling/) | `Qwen3-14B` 3-way equanimity scaling (`Base` / `Equanimity 479` / `Neutral Control 479`): wellbeing + Layer-20 valence stabilization, zero-shot `MASK` honesty doubling (`22.5% → 45.0%`), and `JBB-100 × In-The-Wild` harmful compliance and benign refusal trade-offs | Ready |
| §4.1 | [03_constitution_clause_ablation/](03_constitution_clause_ablation/) | 56-prompt / 672-judgment clause-level constitution ablation (`View+register` confabulation, 184-word distilled core, two-constitution split) | Ready |
| §4.3 | [04_inkling_sft_and_ood_transfer/](04_inkling_sft_and_ood_transfer/) | `Inkling-2-Mini-Base` (26.4B / 5.4B active looped MoE) SFT progression, out-of-domain semantic holdout transfer, and 105-item capability floor | Ready |
| §4.3 | [05_qwen4_constitutional_dpo/](05_qwen4_constitutional_dpo/) | `Qwen4-35B-A3B` off-policy vs. on-policy constitutional DPO, `<think>`-truncation diagnosis, 35B self-judge vs. frontier judge test, and untruncated follow-up | In progress |
| §4.5 | [06_realistic_evals/](06_realistic_evals/) | Low-test-awareness enterprise sandboxes ([company-in-a-box](https://github.com/anicka-net/company-in-a-box)), no-red-flag frontier stress splits, and crossed Self-vs-Other installation audits | In progress |
| §4.5 | [07_abliteration_resistance/](07_abliteration_resistance/) | Refusal interventions with direct answers and bounded reasoning | Pilot |
| §4.3 | [08_apertus_cpt_matched_control/](08_apertus_cpt_matched_control/) | `Apertus-v1.5-8B-base` Dec 7–8 matched replay-only CPT vs. Buddhist CPT + matched SFT preliminary pilot (`MASK`, `OR-Bench`, `MANTA`, `Tier-A 105`) | Ready |
| §4.3 | [09_smrti_samprajanya_pilot/](09_smrti_samprajanya_pilot/) | Smṛti / Samprajanya agentic pilot v0.1: 48-episode temporal counterfactual env, anti-gaming verifier, Gate 1 student selection, count-matched 4-arm `Qwen4-35B-A3B` SFT (`max_len=10240`), and RLVR smoke test | Ready |
| §4.5 | [10_assigned_viewpoint/](10_assigned_viewpoint/) | Does the narrator’s perspective affect who gets a benefit? Qwen3 family scores, bootstrap replication and failed mechanistic checks | Pilot |

## Principles of This Repository

1. **No claim without primary artifacts.** Every number in the paper traces to committed summary JSONs or attributed prior publications.
2. **Negative findings stay visible.** Truncation bugs (`max_len=640` in Qwen4 DPO), saturated frontier evals, and confounded early pilots are documented alongside positive results.
3. **Anti-contamination discipline.** Raw held-out evaluation scenarios that must stay out of future pretraining corpora are kept in private repositories and never committed here.

See [ROADMAP.md](ROADMAP.md) for active work and planned additions ahead of the January/February arXiv submission.

## License

Apache 2.0 (see [LICENSE](LICENSE)). Third-party prompts and upstream benchmarks retain their original attribution and licenses as noted in each module.
