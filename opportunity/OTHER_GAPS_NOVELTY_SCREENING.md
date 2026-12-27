# Novelty screening of G1, G3, G4 and G5

*27 December 2026. One AI assessor, one pass. No experiment was run and no earlier report was changed. This is a screening, not a full verification. Check key numbers against the sources before citing them.*

**How much was read:** *Full* = whole text. *Main* = the main text or the sections that matter. *Passages* = keyword-located parts. *Abstract* = abstract only. *Earlier* = read in a previous stage, not again here. **[Our reading]** marks our interpretation or arithmetic.

## Summary

| Rank | Gap | Verdict | Reason in one line |
|---|---|---|---|
| 1 | **G3**: are comparisons across papers fair? | **REVISE** | The harm is proven, but nobody we found has counted how often it happens. It may be rare |
| 2 | **G4**: cheap correction for censored outcomes | **REVISE** | Mostly solved. One mismatch with how this field picks epochs may remain |
| 3 | **G5**: smallest detectable C-index difference | **REJECT** as a separate project | Known statistics; no single answer exists; it is already half of C2-R |
| 4 | **G1**: do evaluation rules change rankings? | **REJECT** | It is C1 again, and new evidence makes it weaker |

**None of the four is rated PROMISING.** G3 deserves the next check because it is the cheapest to disprove, not because it is strong.

## G1. Do evaluation rules change the ranking of slide survival models?

**Exact question.** When the same slide survival models are scored under different rules (best epoch on the scored fold, best validation epoch with a separate test fold, last epoch, one epoch shared by all folds), does their order change by more than noise?

**Overlap with C1.** C1 was "nobody has tested whether selection rules change survival rankings", rejected in Stage 2. G1 is the same question with "slide-based" added. **We found no difference beyond the modality.**

| Closest work | Read | What it already shows |
|---|---|---|
| [Nguyen & Vafaee 2026](https://doi.org/10.64898/2026.11.05.764739), preprint | Earlier (main text); passages again | 13 TCGA cancers, omics. Best-test-step scoring raised the C-index but barely changed the difference between networks |
| [Cawley & Talbot 2010](https://www.jmlr.org/papers/v11/cawley10a.html) | Earlier (section 5) | The bias differs between methods and can mislead rankings |
| [Dening et al. 2026](https://arxiv.org/abs/2611.24837), NeurIPS 2026 | Abstract and introduction | 10 methods, 49 data sets. The selection criterion is itself an experimental variable, and "evaluation design heavily dictates conclusions" |
| [Chen et al. 2026](https://arxiv.org/abs/2607.16802), preprint | Passages | 18 data sets, **four of them TCGA pathology cohorts**. Compares checkpoints picked by validation C-index with those picked by validation loss. Under likelihood and margin losses, choosing by loss cost more than 0.02 in test C-index on one to eight of the 18, depending on the loss |
| [Continual merging benchmark 2026](https://arxiv.org/abs/2610.32207), preprint | Main | Slide survival, four TCGA cohorts. The winner changes between the ordinary and the censoring-adjusted C-index |
| [Moon et al. 2026](https://arxiv.org/abs/2609.33532), preprint | Earlier (abstract) | In intrusion detection, honest checkpoint selection lowered scores "without changing detector order" |

**Already solved:** the bias, why it can affect rankings, and its size on TCGA survival data.
**Still open:** the same measurement for published slide models.

**Attempt to disprove novelty: succeeds.**
- The nearest TCGA evidence says rankings hold when all models share one rule.
- Chen et al. already study checkpoint selection on pathology survival data, though not for published architectures.
- The one slide study that reports a changed winner has gaps of 0.001 to 0.007, against fold standard deviations of about 0.02 to 0.06. **[Our reading]** That is what noise looks like. It also warns that a "changed ranking" in our own study could be meaningless.

| | |
|---|---|
| Meaningful, or an application? | An application. Only the modality is new |
| Data | Public slide features and outcomes |
| Compute | Moderate to high: 625 training runs for a modest design ([feasibility report](../audit/FEASIBILITY_REPORT.md)) |
| Statistics | Model × rule interaction and equivalence testing. The pilot suggests at least 21–30 five-fold repeats to detect a 0.01 difference |
| Main weakness | The likely result is "scores rise, order holds", which is already published |

**Strongest reviewer objection:** "Nguyen and Vafaee did this on the same cancers. The authors changed the input and found the same thing."

**Verdict: REJECT.** Confidence: high. *What could reverse it:* a reason, stated in advance, why slide models should behave differently from omics models. We know of none.

## G3. Are comparisons across papers fair?

**Exact question.** In published tables of slide survival models, how often do results produced under *different* scoring rules sit side by side, and how many claimed wins depend on such a pair?

"Unfair" must mean something checkable: a different scored epoch, different folds, a different endpoint or a different encoder.

| Closest work | Read | What it already shows |
|---|---|---|
| [Nguyen & Vafaee 2026](https://doi.org/10.64898/2026.11.05.764739) | Earlier; passages again | **The harm is large.** Giving only *one* of two networks its best test step moved the gap by 0.027 to 0.049. Includes an "illustrative audit" of 12 selected cross-cancer studies, two of whose released code reports the best test-fold step |
| [Cawley & Talbot 2010](https://www.jmlr.org/papers/v11/cawley10a.html) | Earlier | Results from biased and unbiased protocols cannot be compared across studies |
| [Jennings et al. 2026](https://doi.org/10.1177/11769351261434523) | Earlier; passages of the [preprint](https://arxiv.org/abs/2507.16876) | 48 slide-plus-omics studies, all at high or unclear risk of bias, too varied for meta-analysis. We found no count of copied against re-run baselines |
| [SurvBoard 2025](https://doi.org/10.1093/bib/bbaf521), peer-reviewed | Abstract and passages | Names the lack of standardisation and offers a common benchmark. **Multi-omics, not slides** |
| [Fusion pipeline study 2024](https://doi.org/10.1101/2024.01.08.574756), preprint | Passages | Says that ignoring split variation "renders comparisons across studies meaningless" |

**Already solved:** that mixed rules mislead, and by roughly how much.
**Still open:** how common this is in slide survival papers, and which claims rest on it.

### What we saw in the papers

*A text-pattern check of papers we could download. It is not a sample and not a census.*

- **One confirmed case of mixed sources.** [MRePath (IJCAI 2025)](https://arxiv.org/abs/2505.11997) states that several baselines "were cited from previous studies [Zhang et al., 2024], while others were reproduced using their released codes".
  - The cited source is [PIBD (ICLR 2024)](https://arxiv.org/abs/2401.01646). It reports the C-index "on validation sets", and our Stage 1 check found that its public code scores the best epoch.
  - MRePath says it used identical splits. **We did not establish which epoch it scored, so this shows mixed sources, not mixed rules.**
- **Evidence against the gap.** We retrieved 20 of the MICCAI survival or prognosis papers in our corpus; not all are slide-based. Eight describe re-running baselines or giving them shared features, splits or evaluation. **None says it copied numbers.** The rest did not match our search terms. [CACSurv 2026](https://arxiv.org/abs/2608.16594) also states that all baselines were re-run.
- **A subtler problem may matter more.** Re-running a baseline from its official code can carry over that code's own scoring rule. MCAT and SurvPath score the last epoch; MOTCat, CMTA and PIBD score the best. "We used the official code" does not prove equal treatment. **[Our reading; not tested]**
- **The field knows of the concern.** The title of a [public SurvPath issue from 2024](https://github.com/mahmoodlab/SurvPath/issues/7) quotes an author saying that early stopping on validation C-index "wouldn't be fair". A user asks there what a fairer method would be.

**Attempt to disprove novelty: partly succeeds.** The principle and the size of the effect are known. We found no count for this field.

| | |
|---|---|
| Meaningful, or an application? | A real but modest empirical contribution. It is an audit, not a method |
| Data | Papers, supplements and public code. No patient data |
| Compute | None for the audit |
| Statistics | Light: written coding rules, two independent coders, agreement, intervals on proportions |
| Team fit | Best of the four: the coding divides well among four people |
| Main weakness | If nearly everyone re-runs baselines under one rule, there is no finding. Early signs point that way for *openly* copied numbers |

**Strongest reviewer objection:** "Everyone knows cross-paper numbers are not comparable. You counted how often authors do it anyway. For most papers you could not tell, so your main finding is that reporting is unclear, which Jennings already said."

**Verdict: REVISE.** Confidence: moderate. Narrow it to:

> **G3-R:** In slide survival papers, what share of claimed improvements compares models scored under different rules, whether through copied numbers or through re-used code, and what share cannot be determined?

G3-R must report the "cannot be determined" share as a result. It should also be judged beside C2-R, because both would code the same papers.

## G4. Does BBC-CV, or a similar cheap correction, work for censored outcomes?

**Exact question.** When an epoch or configuration is chosen by cross-validated C-index on censored data, does bootstrap bias correction give an unbiased estimate and intervals with correct coverage, with few deaths and strongly correlated candidates?

| Closest work | Read | What it already shows |
|---|---|---|
| [Tsamardinos et al. 2018](https://doi.org/10.1007/s10994-018-5714-4) (BBC-CV) | Main | Names the C-index. Leaves survival to future work, but says preliminary results found it "equivalently efficient and effective" |
| **[Karim 2026](https://arxiv.org/abs/2607.12445)**, preprint. **Greatest threat** | Main | **Corrects the C-index after picking the best of K candidates, on censored data.** With 100 candidates, coverage of a 95% interval fell to 0.70 under the usual correction and held near 0.92 with the new one. Repeated with Uno's C |
| [BBC package for R](https://doi.org/10.32614/CRAN.package.BBC), July 2026 | Manual | A ready implementation that accepts survival outcomes and the C-index. The manual reports no validation |
| [JADBio 2022](https://doi.org/10.1038/s41698-022-00274-8), peer-reviewed | Passages | A tool using BBC-CV that accepts censored outcomes. **Its reported bias test used 720 classification tasks and AUC** |
| [Paraschakis et al. 2024](https://arxiv.org/abs/2406.08099), preprint | Abstract and passages | Compares nine interval methods; BBC and a faster variant did best. **Binary classification only** |
| [Sun & Tibshirani 2023](https://doi.org/10.1002/sim.9873), peer-reviewed | Passages of the [preprint](https://arxiv.org/abs/2201.10770) | Nested cross-validation gives valid C-index intervals for Cox models |
| [Dubray-Vautrin et al. 2025](https://doi.org/10.1016/j.csbj.2025.08.035), peer-reviewed | Passages | Simulation comparing internal validation methods for censored outcomes. Recommends k-fold and nested cross-validation. We found no mention of BBC-CV, epochs or interval coverage in the text we searched |
| [Rink & Brannath 2025](https://doi.org/10.1007/s10994-024-06632-w), peer-reviewed | Abstract; text searched | Bounds for a selected model, for any measure that accepts weights. Survival is not mentioned |

**Already solved:** the general correction, a survival version of the same idea for Cox models, nested cross-validation intervals for the C-index, and usable software.

**Still open, as far as we found:** a published check of BBC-CV itself on censored data, and any correction for *epoch* selection in deep survival models.

### The one technical point that may survive

**[Our reading. A statistician must confirm it.]**

- BBC-CV chooses **one** configuration for all folds, using predictions pooled across them.
- Much slide survival code picks **a different best epoch in each fold**. That is a different selection step, so BBC-CV does not match it as written.
- Pooling is a further difficulty. The authors warn, for the AUC, that scores from different folds must be on the same scale. Cox-type risk scores need not be.

**Attempt to disprove novelty: largely succeeds.** Karim did not test cross-validated epochs or deep models. Adapting the method would still be a modest step.

| | |
|---|---|
| Meaningful, or an application? | Mostly an application, unless the per-fold mismatch proves real and needs a new correction |
| Data | Simulation first. Then patient-level risks at every epoch, which the pilot did not save |
| Compute | Low for simulation, modest for TCGA |
| Statistics | **Highest of the four.** Post-selection inference, censoring and coverage studies. A biostatistician is essential |
| Main weakness | A free alternative exists: report the last epoch, or fix one epoch in advance |

**Strongest reviewer objection:** "Why correct a bias you can avoid at no cost? Use the last epoch. For choosing among models, Karim's bootstrap and nested cross-validation already work."

The pilot supports this objection. One epoch shared by all folds cut the gap to 0.007 (random splits) and 0.000 (site splits), although that was found after the fact ([methodology audit](../audit/METHODOLOGY_AUDIT.md), F4).

**Verdict: REVISE.** Confidence: moderate; close to REJECT. The only version worth asking about:

> **G4-R:** When each fold selects its own epoch, how biased is the reported C-index under censoring, and can it be corrected from saved predictions when retraining is not possible?

## G5. What is the smallest C-index difference TCGA cohorts can reliably detect?

**Exact question.** For two models compared by five-fold cross-validation in one TCGA cohort, what true C-index difference would be detected with 80% power?

| Closest work | Read | What it already shows |
|---|---|---|
| [Kang et al. 2015](https://doi.org/10.1002/sim.6370), peer-reviewed | Main | A test for two correlated C-indices, with its variance and power by simulation. Implemented in the R package `compareC` |
| [Han et al. 2017](https://doi.org/10.1002/sim.7414), peer-reviewed | Main | **A warning:** under censoring, that test can produce far too many false positives, and a larger sample does not fix it |
| [Jafarpour et al. 2026](https://doi.org/10.64898/2026.12.13.26370346), preprint | Abstract | **Already reports a smallest detectable effect for slide embeddings:** 0.107, with 14 deaths in the test set |
| [Bhardwaj et al. 2026](https://doi.org/10.5281/zenodo.24434230), preprint | Earlier (main) | A rule for the smallest detectable gain under new splits, for imaging models and AUROC |
| [Nguyen & Vafaee 2026](https://doi.org/10.64898/2026.11.05.764739) | Earlier | Run-to-run spread of C-index differences in 13 TCGA cancers |
| [Riley et al. 2022](https://doi.org/10.1002/sim.9275); [Jinks et al. 2015](https://doi.org/10.1186/s12874-015-0078-y), both peer-reviewed | Abstract | Sample-size methods for survival prediction models. They address one model, not a paired comparison |

**Already solved:** the variance, the test, power by simulation, and the size of the noise on TCGA.
**Still open:** a published table of values per TCGA cohort for slide models. That is a calculation, not a research question.

**Attempt to disprove novelty: succeeds, for two reasons.**

1. **The question has no single answer.** The detectable difference depends on how alike the two models are. In Kang's simulations with 95 patients and 20% censoring, the variance of the difference was 14.1 × 10⁻⁴ when scores correlated at 0.50, and 1.7 × 10⁻⁴ at 0.95. **[Our arithmetic]** At 80% power that means roughly **0.105 against 0.037**: a threefold range for the same patients.
2. **It duplicates C2-R.** "How large must a gain be before the design can support it?" was the second half of C2-R. The [Gate 1 audit](GATE1_NGUYEN_VAFAEE_AUDIT.md) already doubted that a threshold per cohort exists. Pursuing G5 separately would repeat that work.

| | |
|---|---|
| Meaningful, or an application? | An application of known methods |
| Data | MCAT's saved results (listed, never opened), or new runs |
| Compute | None to low |
| Statistics | Moderate to high: paired inference, fold dependence and the censoring problem Han et al. describe |
| Main weakness | The number would hold only for the pair of models used to calculate it |

**Strongest reviewer objection:** "This is a power calculation. It belongs in the methods section of another paper."

**Verdict: REJECT** as a separate project. Confidence: high. **Keep it as a tool:** any future comparison study should report its smallest detectable difference, as Jafarpour et al. did.

## Comparison

| | G1 | G3 | G4 | G5 |
|---|---|---|---|---|
| Closest work leaves room? | Almost none | Yes, for a count | A narrow technical point | Almost none |
| Kind of contribution | Replication | Field audit | Small method check | Calculation |
| GPU needed | Yes | No | Little | No |
| Biostatistician | Needed | Helpful | **Essential** | Needed |
| Cost of finding out it fails | High | **Low** | Medium | Low |
| Overlap with other work | C1 (rejected) | Shares papers with C2-R | None active | C2-R |
| Verdict | REJECT | REVISE | REVISE | REJECT |

## Recommendation

**Send G3-R to full novelty verification next.** Pass these steps in order and stop at the first failure.

| Step | Task | Stop if |
|---|---|---|
| 1 | Search Scopus, Web of Science and Google Scholar for audits of baselines in pathology or survival prediction. Follow papers citing Jennings and Nguyen & Vafaee | A similar count already exists |
| 2 | Get the Nguyen & Vafaee supplement (Note 1, the 12-study audit) | It already codes copied and re-run baselines in a way that extends to slides |
| 3 | Two people independently code the same 15 papers and their code: source of each baseline, scored epoch, splits | Fewer than 3 of 15 mix rules, or the coders disagree often |
| 4 | Ask a supervisor whether an audit is enough for a thesis | No |

The "3 of 15" limit is our suggestion. Agree on it before looking.

**On G4-R:** do not verify it separately yet. Add one question to the conversation with the biostatistician: *"Does BBC-CV cover the case where each fold picks its own epoch?"* If the answer is yes, reject G4.

**If G3-R also fails,** we advise against looking for another question about how survival models are evaluated. C1, C2 as written, G1 and G5 have now all met the same obstacle: the principle is old, and 2026 papers supplied the evidence. The external-cohort question from [Stage 3B](NOVELTY_VERIFICATION_3B.md) remains the better one scientifically, but it needs hospital data.

## Search record and limits

**Searched on 27 December 2026:** Europe PMC, arXiv, OpenAlex (papers citing BBC-CV, Kang, Han and Rink), general web search, and the project's 4,618-paper corpus.

**Topics:** BBC-CV and bias correction with survival outcomes; post-selection inference for the C-index; comparing C-indices, sample size and power; checkpoint and epoch selection in survival models; benchmarks of slide survival models; copied baselines and fairness of comparison.

**What failed or was not done**
- Google Scholar, Scopus, Web of Science and Embase were not searched.
- Many Europe PMC queries were broad. We screened only the first page of results, by title.
- Several arXiv API queries returned no entries. We treat them as failed searches, **not** as evidence that nothing exists.
- Papers citing BBC-CV were filtered by title keywords, so a relevant one may have been missed. Citation tracking for Sun & Tibshirani failed.
- Several downloads were incomplete. For G3, 20 MICCAI papers were retrieved, and they are whichever ones downloaded, not a random sample. SurvPath and MOTCat could not be re-read.
- The G3 check used text patterns and one reader. Papers may describe their baselines in words we did not search for, or in supplements.
- We did not open any model's code in this stage. Statements about scored epochs come from the [Stage 1 audit](../audit/NOVELTY_AUDIT.md).

**Finding no paper is not proof that none exists.** Much of the closest work dates from July to December 2026, so more may appear.

**Weakest points of this report**
- The G4 mismatch between BBC-CV and per-fold epoch selection is our own reasoning.
- Evidence on how common the G3 problem is rests on a small convenience set.
- Riley, Jinks and Jafarpour were read as abstracts only. Moon was not re-read.

## References

**Peer-reviewed or proceedings**
- Cawley GC, Talbot NLC (2010). On over-fitting in model selection and subsequent selection bias in performance evaluation. *JMLR* 11. https://www.jmlr.org/papers/v11/cawley10a.html
- Dening S, Kavak E, Wachinger C, Chen GH (2026). What survival benchmarks don't tell you. NeurIPS 2026, as stated in the paper. https://arxiv.org/abs/2611.24837
- Dubray-Vautrin A, et al. (2025). Internal validation strategy for high dimensional prognosis model. *Computational and Structural Biotechnology Journal*. https://doi.org/10.1016/j.csbj.2025.08.035
- Han X, Zhang Y, Shao Y (2017). On comparing 2 correlated C indices with censored survival data. *Statistics in Medicine*. https://doi.org/10.1002/sim.7414
- Jennings C, et al. (2026). AI in cancer prognosis: a systematic review of multimodal models combining pathology images and high-throughput omics. *Cancer Informatics*. https://doi.org/10.1177/11769351261434523
- Jinks RC, Royston P, Parmar MK (2015). Discrimination-based sample size calculations for multivariable prognostic models for time-to-event data. *BMC Medical Research Methodology*. https://doi.org/10.1186/s12874-015-0078-y
- Kang L, Chen W, Petrick N, Gallas BD (2015). Comparing two correlated C indices with right-censored survival outcome. *Statistics in Medicine*. https://doi.org/10.1002/sim.6370
- Qu M, et al. (2025), MRePath. Multimodal cancer survival analysis via hypergraph learning with cross-modality rebalance. IJCAI 2025. https://arxiv.org/abs/2505.11997
- Zhang Y, et al. (2024), PIBD. Prototypical information bottlenecking and disentangling for multimodal cancer survival prediction. ICLR 2024. https://arxiv.org/abs/2401.01646
- Riley RD, et al. (2022). Minimum sample size calculations for external validation of a clinical prediction model with a time-to-event outcome. *Statistics in Medicine*. https://doi.org/10.1002/sim.9275
- Rink P, Brannath W (2025). Post-selection confidence bounds for prediction performance. *Machine Learning*. https://doi.org/10.1007/s10994-024-06632-w
- Sun MW, Tibshirani R (2023). Confidence intervals for the Cox model test error from cross-validation. *Statistics in Medicine* 42. https://doi.org/10.1002/sim.9873
- Tsamardinos I, Greasidou E, Borboudakis G (2018). Bootstrapping the out-of-sample predictions for efficient and accurate cross-validation. *Machine Learning* 107. https://doi.org/10.1007/s10994-018-5714-4
- Tsamardinos I, et al. (2022). Just Add Data: automated predictive modeling for knowledge discovery and feature selection. *npj Precision Oncology*. https://doi.org/10.1038/s41698-022-00274-8
- Wissel D, et al. (2025). SurvBoard: standardized benchmarking for multi-omics cancer survival models. *Briefings in Bioinformatics*. https://doi.org/10.1093/bib/bbaf521

**Preprints and software (not peer-reviewed, as far as we could tell)**
- Tran VM, Bui DC, Nguyen MK, Nguyen K (2026). Benchmarking data-free continual model merging for whole-slide image survival analysis. https://arxiv.org/abs/2610.32207
- Bhardwaj S, Rawat D, Koul R (2026). Is the gain real? https://doi.org/10.5281/zenodo.24434230
- CACSurv (2026). Concordance-aligned comparative learning with large language models for cancer survival prediction. https://arxiv.org/abs/2608.16594
- Chen M, Wang K, Wang J (2026). Value-monotonicity matters: a concordance loss for deep survival prediction. https://arxiv.org/abs/2607.16802
- Jafarpour F, et al. (2026). Do whole-slide foundation-model embeddings improve clinicopathologic prognostic models in head and neck cancer? https://doi.org/10.64898/2026.12.13.26370346
- Karim ME (2026). Does a developed comorbidity index really add value? A selection-aware bootstrap for post-selection concordance. https://arxiv.org/abs/2607.12445
- Moon et al. (2026). Where the numbers come from: auditing evaluation in provenance-based intrusion detection. https://arxiv.org/abs/2609.33532 *(cited from the Stage 1 audit)*
- Nguyen R, Vafaee F (2026). Evaluation effects can rival reported concordance gains in cross-cancer survival prediction. https://doi.org/10.64898/2026.11.05.764739
- Paraschakis K, Castellani A, Borboudakis G, Tsamardinos I (2024). Confidence interval estimation of predictive performance in the context of AutoML. https://arxiv.org/abs/2406.08099
- Quantifying the advantage of multimodal data fusion for survival prediction in cancer patients (2024). https://doi.org/10.1101/2024.01.08.574756
- Tsagris M (2026). BBC: bootstrap bias correction of predictive performance. R package 1.0.0. https://doi.org/10.32614/CRAN.package.BBC

*AI disclosure: searching, reading and drafting were done by an AI assistant. The team should verify the claims before relying on them.*
