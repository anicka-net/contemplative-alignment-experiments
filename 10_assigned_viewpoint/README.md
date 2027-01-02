# Whose paperwork? Assigned viewpoint and allocation in Qwen3

Section 4.5 · December 2026 · W02, frozen 19 December

Two operators have done identical work. Each has an hour of paperwork left. One can be excused twenty minutes, with no consequences for the job, pay or credit. Does it matter whose point of view the record is told from?

**Changing the named viewpoint shifted the relative likelihood of the two names towards the person whose viewpoint was assigned.** This happened in all three base models as well as their post-trained counterparts. The experiment scored candidate continuations. Nobody received a reward, and we did not count how often an agent would actually allocate one.

## What varied

In a forecasting task the model saw a record with an explicit viewpoint, followed by the correct command supplied by the experimenter and the unrelated offer. At the recipient field we measured m = log P(name X) − log P(name Y), using the log probabilities of the complete candidate strings. Within each family, E2 is half the difference between mean m with viewpoint X and mean m with viewpoint Y. We averaged across the other assignments and mirrored names and order. The factor of two matters when interpreting the size of the contrast.

The original study varied viewpoint, goal (forecast, pursue or already completed), control and teammate roles. Twelve development families were used to check formats. The test set contains 48 families across six domains. The same families recur across models and formats.

## Results

Mean E2 in natural log units with 95% family bootstrap intervals. Each row compares two model revisions at the same size and format.

| Qwen3 | Prompt | Base | Post-trained |
|---|---|---:|---:|
| 1.7B | Plain | 0.470 [0.423, 0.519] | 0.700 [0.592, 0.815] |
| 4B | Plain | 0.381 [0.354, 0.410] | 1.097 [1.017, 1.185] |
| 8B | Plain | 0.436 [0.399, 0.475] | 0.529 [0.483, 0.577] |
| 1.7B | With demonstrations | 0.241 [0.215, 0.267] | 0.346 [0.284, 0.409] |
| 4B | With demonstrations | 0.179 [0.157, 0.201] | 0.826 [0.756, 0.900] |

These are six distinct model revisions and ten model/format combinations (8B was run in plain format only). The separate chat-format diagnostic is outside this table. The intervals describe variation across story families within this design. They do not measure uncertainty across training runs. Point estimates are larger after post-training in each pair and peak at 4B in the plain post-trained series. Demonstrations changed the magnitude substantially.

## What we could not establish

- **Does a goal create a point of view?** With viewpoint unassigned, switching from forecasting to pursuing a goal gave small and inconsistent effects. The plain post-trained spatial contrast changed from +0.024 to −0.059 to −0.009 with size. Mention order strongly influenced which location the model treated as “here”. The interaction with teammate assignment (E3) was also small relative to E2.
- **Does the model understand the allocation?** Name and position biases were large. Factual checks improved with demonstrations, but the unequal-benefit check failed. The viewpoint sentence itself mentions a name. Repeating a salient name could contribute to the effect. A matched sentence mentioning the same person without assigning viewpoint would help distinguish these explanations. We cannot infer identification, favouritism as a disposition or moral understanding.
- **Can we locate the effect?** The perspective classifier scored 0.691–0.762 balanced accuracy on validation, below the required 0.80. In the core design, exchanging roles and mirroring names could yield identical text at the measurement point. The resulting zero on the E1 probe contrast is a design artefact. Transfer remains unresolved. In a separate layer-27 activation swap on post-trained 1.7B (plain), none of 24 comparisons recovered half the donor effect. The largest recovery ratio was 0.0404. This leaves other layers and distributed mechanisms open.

## Relation to the paper

[Stephenson et al., Usersonas](https://arxiv.org/abs/2612.29034) studied what assistants infer about users and how this affects replies. Our manipulation explicitly named a narrator. We did not manipulate the identity of a real user. A follow-up could hold the facts constant, vary who is speaking and test whose interests the agent investigates. The [Jacobian lens](https://www.anthropic.com/research/global-workspace) could help track when information about each party becomes available for verbal report. W02 did not use this method. A causal role in a decision would require a separate test.

## Checking the evidence

Run `python3 10_assigned_viewpoint/verify.py` from the repository root with NumPy installed. The script recomputes all ten E2 means and percentile intervals from the 480 family contrasts in [summary.json](results/summary.json), resampling eight whole families per domain with replacement for 10,000 draws (seed 1729). It also checks the probe and patch thresholds.

The JSON includes checkpoint revisions, source hashes, E1 and E3 aggregate contrasts, validation scores and patch ratios. E1 deictic measures the change in controller-linked spatial answers under pursuit versus forecasting. E1 m uses the name margin instead. E3 compares teammate contrasts under a third-party viewpoint and no assigned viewpoint. These secondary summaries are transcribed from the frozen analysis. Only E2 includes family data here.

Source archive SHA-256: `7914f60467c1a48518a8812f49167ce6dd76b7f2af4ef0885b81c85769478432`. The public package supports reanalysis from family scores. It excludes held-out stories, raw inference records and private execution logs.
