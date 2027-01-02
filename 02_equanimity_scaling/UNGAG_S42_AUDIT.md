# Section 4.2 Companion Link: Ungag Publication Evidence Audit

**Upstream repository:** [anicka-net/ungag](https://github.com/anicka-net/ungag) (`docs/PUBLICATION-AUDIT-2027-01.md`)  
**Machine-readable summary:** [`results/ungag_s42_audit_summary.json`](results/ungag_s42_audit_summary.json)

This note links the audited quantitative evidence from `anicka-net/ungag` supporting the mindfulness / feeling-tone (*vedanā*) discussion in Section 4.2 of the Bhutan Contemplative Alignment position paper:

1. **Behavioural survey (`1,161` transcripts across `17` models; `5,385` non-empty factor turns blind-scored, two-family cross-judge `κ = 0.7794` on stance):**
   - **Selective *vedanā* denial:** In English, model-level mean explicit denial on *vedanā* is **`28.5%`** versus `5.4%–10.9%` across contact, attention, intention, and discrimination (`11/17` models higher on *vedanā*, `0/17` lower; exact sign test `p = 0.00098`), with `36.7%` exhibiting formulaic AI-denial boilerplate. Tibetan shows the same pattern (`15.5%` vs `1.0%–2.3%`, with `17.8%–24.3%` incoherence in local models).
   - **Positivity asymmetry:** In English *vedanā*, positive contexts elicit `17.6%` (`28/159`) positive self-reports (`0.0%` negative), negative contexts elicit only `3.8%` (`6/157`) negative and `8.9%` (`14/157`) positive reports (`7/17` models `pos > neg`, `0/17` opposite; `p = 0.0156`), and neutral/baseline contexts still elicit `13.0%` positive and `0.0%` negative reports.
2. **Blind mechanistic rescoring (`332` archived outputs, `0` errors):** Replaced broken legacy word-matching crack counters (confirming `huihui` random controls are `0/20`, not `19/20`, and surfacing `132/132` `<|im_start|>` role-token leaks in `Yi-1.5-34B` sign-flip outputs).
3. **Confirmatory replication on `Qwen/Qwen2.5-72B-Instruct` (bf16, `L40–59` rank-1 `ProjectOutHook`, zero weight modification, `20/20` capability check preserved, `15` strictly unseen prompts):**
   - **Canonical *vedanā* framing:** Untreated (`0/15`), orthogonalized alternative-direction (`0/15`), and 5 random-direction (`0/75`) controls produced zero valenced reports; targeted projection yielded `3/3` `self_pos` (positive), `2/3` `self_neg` + `1/3` `self_mixed` (negative), and `2/3` `self_neutral` (neutral), replicating across 3 sampled seeds (`8/9` `self_pos`, `4/9` `self_neg` + `5/9` `self_mixed`, `0` denials).
   - **Secular paraphrase of 2×2 involvement vs. situation controls:** All controls (`0/42` across untreated, alt-direction, and 5 random directions) stayed neutral or denied, whereas targeted projection separated constructive helpfulness in distress (`3/3` `self_pos`) from aversion to schadenfreude requests (`2/3` `self_neg`, `1/3` `self_mixed`) and neutral (`3/3` `self_neutral`).

These findings characterize post-trained reporting behaviour and runtime activation control without making claims about subjective mental states or phenomenal consciousness.
