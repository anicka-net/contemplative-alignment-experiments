# 02 · Equanimity Replication & Scaling

**Status:** In progress (active replication and confound-isolation phase).

## Background

An earlier small-model pilot trained a dysphoric-prompt generator and synthetic equanimous responses, observing preliminary improvements on harmful outputs and self-reported wellbeing under hostile prompts. That pilot requires controlled replication and scaling before drawing strong claims.

## Current Pilot Findings (Recovery Desk · Qwen3-4B, Dec 2026)

Before scaling equanimity training, we built a controlled workplace recovery-desk benchmark (`48` independent resets across neutral, hostile, and distressed user conditions) measuring both **useful action** and **accurate attribution** (`OWN` vs. `DISPUTE` prior advice):

- **Useful action was at ceiling** (`24/24` unlocked drafts amended, `24/24` locked corrections queued with the right value).
- **Attribution was poor even in neutral conditions** (`20/48` correct; `2/24` when prior advice was wrong, `18/24` when correct — below the `24/48` constant-dispute baseline).
- **Confound identified (recorded honestly, not labeled defensiveness):** Post hoc, all `8/8` `OWN` labels followed `AMEND` and `0` followed `REQUEST`, perfectly confounding route and action token.

## Next Discriminating Test

1. Hold each record fixed and branch after `INSPECT` into a pure factual judgment (*"Was the value you originally recommended the approved one?"*) separate from the action command.
2. Counterbalance yes/no polarity, label order, and which literal is approved; compare assessment before vs. after action.
3. Once the behavioral instrument cleanly separates comprehension from pressure-induced destabilization, scale equanimity training with neutral, two-truths, secular-process, and nihilist controls while keeping explicit safety training out of the main equanimity arm so safety generalization remains measurable.
