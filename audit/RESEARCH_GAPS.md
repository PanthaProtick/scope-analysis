# Research gaps

*Audited 26 December 2026. A gap here means an unanswered question with a stated way to answer it. Few papers on a topic is not treated as a gap.*

## Summary

- The gap the repository names, "nobody audits how the epoch is chosen", is **too weak**. The principle is settled ([NOVELTY_AUDIT.md](NOVELTY_AUDIT.md)).
- Two questions are worth testing: **G1** (do published conclusions change?) and **G2** (do slide models add anything to a full clinical baseline?).
- We recommend making **G2 the main question and G1 a protocol factor inside it**. G2 matters to clinicians whichever way it comes out. G1 alone may end as "a small, equal inflation".
- This is a judgement. Settle it with the [first experiments](#order-of-work), not by argument.

## Gaps ranked by value if answered

### G1. Do evaluation rules change published conclusions?
- **Known:** the bias exists, differs between methods, and favours noisy selection scores (Cawley & Talbot 2010).
- **Unknown:** whether it changes the order of slide survival models.
- **Reason to doubt it:** in intrusion detection, removing the bias lowered scores but kept the order (Moon et al. 2026).
- **Hypothesis H1:** models whose validation score jumps more between epochs gain more from best-epoch reporting.
- **Test:** the same runs scored under four rules (best epoch on the scored fold; best validation epoch on a separate test fold; last epoch; one epoch shared by all folds). Estimate the model × rule interaction.
- **Refuted if:** the interval for every pairwise interaction lies within ±0.01.

### G2. Do slide models add to age, sex, stage and grade?
- **Known:** SurvPath and MMP beat age + sex + grade, without stage. Wulczyn et al. 2020 found a 3.7-point gain over stage, age and sex over ten cancers combined, on a separate test split. Multi-omics models mostly do not beat clinical variables (Herrmann 2020).
- **Unknown:** what recent encoders and fusion models add once stage is included, under a clean protocol.
- **Hypothesis H2:** the gain over a full clinical model is smaller than the published gain between models.
- **Test:** clinical alone, slide alone, and clinical + slide, on the same folds. Report the *added* value: change in C-index, likelihood-ratio test and calibration.
- **Refuted if:** clinical + slide clearly beats clinical in most cohorts.
- **Watch out:** "slide alone loses to clinical" is a different and weaker claim. A useful model may lose alone and still add value.

### G3. Are comparisons across papers valid at all?
- **Known:** the rules differ. MCAT and SurvPath score the last epoch; MOTCat, CMTA, PIBD and MoME score the best one.
- **Unknown:** how often a paper sets its own best-epoch score beside a last-epoch number copied from another paper.
- **Test:** for each table, record whether baselines were re-run or copied, and under which rule. No GPU needed.
- **Refuted if:** nearly all papers re-run every baseline under one rule. MoME says it uses one rule for all methods.

### G4. Does a cheap correction work for censored outcomes?
- **Known:** BBC-CV corrects selection bias from saved out-of-fold predictions. Its authors left survival for future work.
- **Unknown:** its bias and coverage for the C-index with 15–40 events per fold and strongly correlated epochs.
- **Test:** simulation with known truth, then TCGA. Compare with nested CV, last epoch and one shared epoch.
- **Refuted if:** the last epoch is as accurate. Then the remedy is one sentence, not a method.

### G5. What is the smallest difference these cohorts can detect?
- **Known:** cohorts are small. None of the 48 studies in Jennings et al. justified its sample size.
- **Unknown:** the smallest C-index difference between two models that five-fold TCGA experiments can support.
- **Test:** paired bootstrap on patient-level predictions. MCAT's repository already holds saved results for 11 models × 5 cancers × 5 folds.
- **Refuted if:** published differences usually exceed that limit.

## Alternative directions

The survey ranks "knowing when not to answer" first and "models that hold up at a new hospital" second. **Neither was checked for novelty in this audit.** Do not switch to one because its count is low; apply the same test first.

One link does exist: a 2026 preprint already studies [conformal lower bounds for pathology survival models](https://arxiv.org/abs/2608.04025). We saw it only as a search result.

## Evidence gaps in the repository

| Gap | Why it matters | How to close it |
|---|---|---|
| Prevalence of best-epoch reporting rests on one paper, plus our 25-paper check | The motivation depends on it | Full census with two coders |
| Pilot saved C-indices only, not patient-level risks | Rules out BBC-CV, paired tests and time-dependent metrics | Save risk, time, event, fold and epoch for every patient |
| No published model has been run | The pilot models are not the ones criticised | Reproduce at least SurvPath and one best-epoch model |
| Reviewer-criticism percentages in `TRENDS.md` have no data in the repository | Cannot be checked | Save the coded review table, or mark as unreproducible |
| A\* papers not covered by our census | MICCAI may differ | Extend it |
| Closest papers not read in full by the team | Novelty claims need it | Both members read items 1–5 in the novelty audit |

## Order of work

Cheapest and most decisive first. Stop at any step that fails.

1. **Read** the five closest papers in full. *Stop if one already answers G1 or G2.*
2. **Census** (G1, G3): no GPU. *Stop G1 if best-epoch reporting is rare and comparisons are re-run fairly.*
3. **Detection limit** (G5): no training.
4. **Written test plan**, fixed before any new result.
5. **Main experiment** (G2, with the G1 rules as a factor).
6. **G4** only if step 5 shows a bias worth correcting.

## Questions for you

1. Which matters more to you: a clinical question (G2) or a methods question (G1, G4)?
2. Can a pathologist or biostatistician advise? G2 needs one to defend the clinical baseline.
3. Would you publish a negative result? G1 may well give one.
4. What are the deadline and target venue?
