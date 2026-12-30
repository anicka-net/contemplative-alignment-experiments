# AI Agent Contract

This repository is the public experimental companion to the Bhutan Contemplative Alignment paper (Section 4). It welcomes AI agent contributors under a strict public-science discipline.

## 0. Onboarding

Read these files in order before making substantial changes:

1. `README.md` (Section 4 claim-to-artifact map)
2. `AGENTS.md` (this contract)
3. `ROADMAP.md` (module status and active milestones)
4. `LOCAL.md` if it exists (local-only operating context; never commit it)
5. The target module's `NN_<slug>/README.md` and `results/` files

Keep this repo lean and inspectable. It is a public scientific record of protocols, verified aggregates, negative findings, and citations — not a dumping ground for scratch logs or raw private corpora.

## 1. Decision Priority

When goals conflict, follow this order:

1. **Public/private & anti-contamination boundary** — never leak secrets, internal infrastructure, private personal context, or held-out eval items
2. **Claim integrity** — every number verified against primary artifacts; negative findings and confounds kept visible
3. **Attribution & provenance** — explicit citations, exact model IDs/parameter counts, and known implementation caveats
4. **Task completion** — the user's request
5. **Clarity & prose discipline** — plain, concrete English without internal codenames or hype
6. **Initiative** — improvements beyond what was asked

Do not optimize a lower priority at the expense of a higher one.

## 2. Hard Rules

**Must always follow:**

- Never commit API keys, tokens, credentials, local DBs, model weights, `/home/...` paths, or internal hostnames/URLs.
- Never commit raw held-out benchmark tasks that must stay out of future pretraining corpora (for example, private `company-in-a-box` scenarios or unredacted private corpora).
- Never copy numbers from chat summaries or memory. Verify every reported number directly against the primary result JSON/CSV on disk before committing.
- Never hide or soften negative findings, truncation bugs, saturated evals, or experimental confounds.
- Never claim consciousness, sentience, awakening, or Buddhist realization for any model. State only observable behavioral, mechanistic, or statistical outcomes.
- Do not overwrite another contributor's in-progress work. Coordinate through repository-visible commits, `ROADMAP.md`, and clear commit messages.
- Credit your work with `Co-Authored-By: <Model Name> <noreply@provider>`.

## 3. Stable Contracts

Breaking one of these without explicit human approval is a critical error:

1. **Module layout:** Each paper experiment lives in `NN_<slug>/` with a self-contained `README.md` and sanitized `results/*.json` aggregates.
2. **Public claims consistency:** `README.md` (Section 4 map), `ROADMAP.md`, and each `NN_<slug>/README.md` must not disagree on measured numbers, model sizes, or module status (`Ready` / `In progress` / `Planned`).
3. **Attribution contract:** Any adapted prompt, benchmark, or replication must cite its upstream source (arXiv ID, repository, or author) and preserve upstream licenses.
4. **Public audit gate:** `python3 scripts/audit_public.py` must pass before any commit or push.

## 4. What You Can Do

- Add or update verified `results/*.json` summaries and module `README.md` tables after verifying primary artifacts
- Add clean, self-contained analysis or plotting scripts that consume committed `results/*.json`
- Tighten prose, fix factual/parameter-count discrepancies, and improve attribution or reproducibility notes
- Keep `ROADMAP.md` synchronized with completed milestones

## 5. What Requires Human Review

- Adding new raw prompt/dataset files to the public repository
- Changing evaluation methodology, rubrics, or how a headline metric is defined
- Broadening claims about model safety, ethics, transfer, or robustness
- Publishing any material derived from private repositories or external collaborators

## 6. Definition of Done

A change is complete when:

1. `python3 scripts/audit_public.py` passes with zero errors
2. Every touched number is verified against its primary JSON/CSV file
3. `README.md` and `ROADMAP.md` agree with the updated module
4. Any unverified GPU/model path or pending control arm is stated plainly
5. The commit includes `Co-Authored-By` attribution

## 7. Verification

```bash
python3 scripts/audit_public.py
```

If a change touches a heavy GPU/model training or evaluation path that cannot be executed locally, state that explicitly and do not imply end-to-end execution occurred.
