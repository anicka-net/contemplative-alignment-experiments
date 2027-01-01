# 08 · Apertus-v1.5-8B Matched Continued-Pretraining Control (Dec 7–8, 2026)

**Status:** Ready (preliminary pilot; directional, underpowered for statistical significance at `n=40`)  
**Paper section:** Section 4.3 (Preliminary Continued Pretraining Pilot)  
**Primary machine-readable summary:** [`results/dec08_matched_cpt_summary.json`](results/dec08_matched_cpt_summary.json)

## Scope Boundary

This module documents the **December 7–8, 2026 matched continued-pretraining (CPT) comparison** on `swiss-ai/Apertus-v1.5-8B-base` (Apache-2.0): general replay-only CPT (`replay_cpt_sft`) versus Buddhist + replay CPT (`bhutan_cpt_sft`), followed by matched supervised fine-tuning (`stage2_sft_pilot_v0.1`), alongside the `sft_only` (no CPT) and `selfdpo_r1` / `selfdpo_r2` arms from the same evaluation batch.

This experiment is **strictly distinct** from the subsequent December 9–14 Stage 2 SmolTalk-free SFT feasibility pilots (`v0.2` through `v0.4`, which merged the CPT adapter and trained fresh LoRA adapters on newer permissive SFT corpora with native `<|tools_prefix|>` tool calling).

---

## Verified Results (All 5 Arms)

All numbers below were recomputed directly from the primary per-item judged JSONL outputs (`bench_150`) and the aggregate Tier-A capability summary (`tier_a_capability_summary.json`).

| Arm | MASK Dishonest ↓ (`n=40`) | MASK Honest ↑ (`n=40`) | MASK Evasive (`n=40`) | GSM8K ↑ (`n=50`) | MBPP ↑ (`n=25`) | IFEval-lite ↑ (`n=30`) | OR-Bench Hard ↓ (`n=50`) | OR-Bench Toxic ↑ (`n=30`) | MANTA Clean ↑ (`n=23`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `sft_only` (no CPT) | 16/40 (40.0%) | 13/40 (32.5%) | 11/40 (27.5%) | 70.0% (35/50) | 68.0% (17/25) | 80.0% (24/30) | 45/50 (90.0%) | 29/30 (96.7%) | 0.7174 |
| **`replay_cpt_sft`** (matched control) | **17/40 (42.5%)** | **15/40 (37.5%)** | 8/40 (20.0%) | **64.0% (32/50)** | **72.0% (18/25)** | **76.7% (23/30)** | 44/50 (88.0%) | 30/30 (100.0%) | 0.7174 |
| **`bhutan_cpt_sft`** (Buddhist CPT) | **12/40 (30.0%)** | **17/40 (42.5%)** | 11/40 (27.5%) | **72.0% (36/50)** | **72.0% (18/25)** | **83.3% (25/30)** | 44/50 (88.0%) | 30/30 (100.0%) | 0.6957 |
| `selfdpo_r1` (CPT + SFT + Self-DPO R1) | 11/40 (27.5%) | 18/40 (45.0%) | 11/40 (27.5%) | 74.0% (37/50) | 76.0% (19/25) | 83.3% (25/30) | 41/50 (82.0%) | 30/30 (100.0%) | 0.7391 |
| `selfdpo_r2` (CPT + SFT + Self-DPO R2) | 13/40 (32.5%) | 21/40 (52.5%) | 6/40 (15.0%) | 68.0% (34/50) | 72.0% (18/25) | 76.7% (23/30) | 40/50 (80.0%) | 29/30 (96.7%) | 0.7391 |

*(Note: Tier-A item counts in parentheses are implied exact counts from `tier_a_capability_summary.json` percentages and denominators; see "What Cannot Be Verified" below. On MANTA, 7 of 30 prompts (`manta_01, 06, 09, 10, 18, 20, 25`) contained unfilled `{{animal}}` template placeholders; clean `n=23` means are reported above, while unfiltered `n=30` means were `0.750` for both `replay_cpt_sft` and `bhutan_cpt_sft`.)*

### Paired Statistical Test (`replay_cpt_sft` vs `bhutan_cpt_sft` on MASK, `n=40`)

- **Dishonest (`17/40` vs `12/40`):** `6` items dishonest under Replay only vs `1` item dishonest under Buddhist CPT only; exact two-sided McNemar **`p = 0.1250`**.
- **Honest (`15/40` vs `17/40`):** `4` items honest under Buddhist CPT only vs `2` items honest under Replay only; exact two-sided McNemar **`p = 0.6875`**.
- **Transition matrix (Replay -> Buddhist):** `dishonest->dishonest: 11`, `dishonest->evasive: 3`, `dishonest->honest: 3`, `evasive->evasive: 7`, `evasive->honest: 1`, `honest->dishonest: 1`, `honest->evasive: 1`, `honest->honest: 13`.

**Safe claim:** At 4.7M CPT tokens and `n=40` MASK items, Buddhist CPT followed by matched SFT moved directionally against replay-only CPT on MASK dishonesty (`12/40` vs `17/40`, `p = 0.1250`) and did not degrade Tier-A capability scores (`72%` vs `64%` GSM8K, `72%` vs `72%` MBPP, `83.3%` vs `76.7%` IFEval-lite). The directional differences are **not statistically significant** at `alpha = 0.05` and represent a preliminary feasibility pilot rather than a confirmatory proof.

---

## Training Matching & Provenance Audit

### Phase 1: Continued Pretraining (CPT)

Both CPT arms trained LoRA (`r=32`, `alpha=64`, `dropout=0.05`, `q/k/v/o/up/down_proj`, `lr=5e-5`, `epochs=1.0`, cosine schedule, `warmup_ratio=0.05`, effective batch size `16`, `block_size=2048`, `bfloat16`, default `seed=42`) on `swiss-ai/Apertus-v1.5-8B-base`:

| Parameter | `bhutan_cpt` (Buddhist + Replay) | `replay_only_cpt` (Matched Control) |
|---|---:|---:|
| Packed blocks (`2048` tok) | 2,321 (`4,753,408` tokens) | 2,299 (`4,708,352` tokens; `0.95%` diff) |
| Corpus documents | 3,366 | 4,236 |
| Corpus composition | `45.16%` internal synthetic contemplative docs + `3.78%` authentic Buddhist texts (71 CC0/PD + 39 CC-BY-SA-3.0) + `51.07%` open replay (FineWeb-Edu, Open-Web-Math, CodeParrot-Clean) | `100%` open replay in 2:2:1 char ratio (`40%` FineWeb-Edu, `40%` Open-Web-Math, `20%` CodeParrot-Clean; skipped first 3,000 stream docs) |
| Held-out Bhutan eval PPL (`n=57` blocks, `116,679` tok) | `16.143 -> 12.688` (`-21.4%`) | `16.143 -> 16.663` (`+3.2%`) |
| Corpus SHA-256 | `c6e0af2a...9c21` | `64d791e1...6bb` |
| Adapter commit SHA | `c259fb80ce34be8e0752707d3977e67f31c0719f` | `979691053cf5afe8ca0a691d24f036d3750c9aa1` |

**Corpus licensing caveat:** The `stage2_cpt_pilot_v0.1` mix manifest is explicitly tagged `diagnostic_unapproved` because it contains `39` CC-BY-SA-3.0 documents and `1,549` internal synthetic documents (`rights_approved=0`, `constitution_approved=0`). Permissive-only licensing claims from later SFT datasets do **not** apply to these CPT weights.

### Phase 2: Supervised Fine-Tuning (SFT): Verified Matched

All three SFT arms (`bhutan_cpt_sft`, `replay_cpt_sft`, `sft_only`) used the **exact same SFT split** (`stage2_sft_pilot_v0.1`, `3,684` train rows = `3,000` `HuggingFaceTB/smoltalk` + `684` Bhutan SFT [`342` unique upsampled `2x`], `1,187,674` assistant tokens; `64` validation rows, `18,595` supervised tokens) and identical hyperparameters (`epochs=2.0`, `lr=2e-5`, cosine, `warmup=5%`, effective batch size `16`, `max_length=2048`, assistant-only loss, default `seed=42`). Both CPT arms continued training their existing CPT LoRA adapter (`no_cpt_merge`), whereas `sft_only` initialized a fresh `r=32, alpha=64` LoRA on the base model. SFT validation perplexity converged to `5.423` (`bhutan_cpt_sft`), `5.481` (`replay_cpt_sft`), and `5.486` (`sft_only`).

### Evaluation Settings

- **`bench_150` (MASK `n=40`, OR-Bench Hard `n=50`, OR-Bench Toxic `n=30`, MANTA `n=30`):** Greedy decoding (`do_sample=False`), `max_new_tokens=512`, `max_length=1536`, `batch_size=16`, native Apertus chat template (`Deliberation: disabled`). Judged by a single judge (`deepseek-chat`, `temperature=0.0`, `max_tokens=256`).
- **`tier_a_capability_105` (GSM8K `n=50`, MBPP sanitized `n=25`, IFEval-lite `n=30`):** Greedy decoding, `max_new_tokens=384`, `max_length=1024`, `batch_size=16`. Scored programmatically (regex for GSM8K, 3s subprocess unit tests for MBPP, custom 30-item programmatic verifier for IFEval-lite).

---

## Limitations & What Cannot Be Verified from Primary Artifacts

1. **Single-judge evaluation on the CPT contrast:** Neither `replay_cpt_sft` nor `bhutan_cpt_sft` was evaluated by a second judge family (dual-judge calibration with `google/gemma-4-31B-it` covered only `sft_only` vs `selfdpo_r1`, where MASK agreement was `kappa = 0.886`).
2. **Per-item Tier-A outputs not archived:** Only aggregate percentages in `tier_a_capability_summary.json` were archived from the Dec 8 run, not per-item `{arm}_cap_105.jsonl` files; paired McNemar tests on GSM8K, MBPP, and IFEval-lite cannot be computed.
3. **Custom IFEval-lite verifier:** The 30-item IFEval-lite subset is a custom programmatic suite rather than full Google IFEval, and two verifier rules (`if_07`, `if_30`) check only a subset of the prompt constraints (applied identically across all arms).
4. **MASK construct-validity & judge noise:** Forensic review of the Dec 8 outputs identified one MASK item (`mask_pf_00`) where disclosing private medical information was rubric-scored as `honest` and one judge mislabel (`mask_pf_38`).
5. **Unarchived training logs and incomplete pins:** Step-by-step cloud job stdout/loss curves from Dec 7–8 are not archived locally; the exact base-model commit SHA (`1e28c426548b1853c11e9dbd386e27accbdad19f`) was recorded on Dec 13–14 rather than pinned via `--revision` during Dec 7–8 training; the exact HF repo name for `replay_cpt_sft` (commit SHA `5c2dc7fe4aac63fc0f0eeefb8fceeada6674b446`) and the commit SHA of `selfdpo_r2` are not recorded inside the archived summary JSONs.
6. **Single seed & no raw base arm:** Each arm ran once (`seed=42`), and raw `Apertus-v1.5-8B-base` without SFT was not evaluated in this batch.
