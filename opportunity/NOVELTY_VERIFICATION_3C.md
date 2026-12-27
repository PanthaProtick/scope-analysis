# Stage 3C: independent novelty verification of C2

*27 December 2026. One AI assessor, one pass. Check key numbers against the sources before citing them. No experiment was run and no earlier report was changed.*

## 1. Executive verdict: REVISE

**C2 as written should not proceed.** A narrower version survives, but only conditionally.

- **Not already done.** We found no study that estimates how many published gains in slide-based survival prediction exceed chance.
- **Not original enough as worded.** The question, the method and the likely answer all exist for neighbouring fields. Applied directly, C2 is a known audit moved to a new subfield.
- **Not answerable as worded.** Papers rarely report what is needed to calculate "chance", and C2 does not define the term.
- **What survives is a methods problem.** The main existing audit excluded papers that use only cross-validation. In our check, 25 of 27 readable slide-survival papers mention cross-validation. How to judge a claimed gain in that setting, with censored outcomes, is still open (section 8).

**The project does not yet meet the decision standard.** Two conditions remain: read Nguyen & Vafaee in full, and obtain a statistician's opinion (section 10).

## 2. Exact research question investigated

> "How often are reported performance improvements in deep learning-based computational pathology survival prediction greater than what could reasonably be expected by chance?"

| Element | What C2 says | Problem |
|---|---|---|
| Performance improvement | Not defined | We read it as the C-index of the proposed model minus that of the best competitor in the same table |
| Unit of analysis | Not defined | "How often" implies the **claim**, nested in cancer type and paper. Patients and folds are the units of *uncertainty* |
| Chance | Not defined | At least four meanings, below |

| Reading of "chance" | Question it asks | Closest answer today |
|---|---|---|
| A. No signal | Is the model better than random labels or features? | Answered for gene signatures: Venet 2011, Li & Ye 2026 |
| B. Patient sampling | Would the order hold in other patients? | Method exists for accuracy and Dice: Christodoulou 2025 |
| C. Splits and seeds | Would the gain survive new folds and seeds? | Measured for omics survival (Nguyen & Vafaee 2026) and image classification (Bhardwaj 2026) |
| D. Selection | Is the gain a product of trying many models or epochs? | Shown for transcriptomic survival: Li & Ye 2026 |

The project files mean B and C. A is a different, weaker question: a model can beat random labels easily and still not beat its competitor.

## 3. Search methodology and limitations

**Searched on 27 December 2026:** Europe PMC (covers PubMed and preprints), arXiv, Crossref, OpenAlex, Semantic Scholar (citations), Zenodo, general web search, and the project's 4,618-paper corpus.

**Topics:** slide-based survival combined with permutation, random labels, significance, reproducibility, seeds, multiple comparisons, publication bias, audit and benchmark; false outperformance claims; C-index comparison tests.

**Citation tracking:** papers citing Christodoulou 2025 (13 in Semantic Scholar, 22 in OpenAlex) and Sanchez 2025 (1 and 4), screened by title. This found Bhardwaj 2026, which keyword search had missed.

**Reporting check:** we took the 29 MICCAI 2024–2026 papers with the pathology theme and "survival" or "prognosis" in the title. Of these, 27 could be read. Text patterns were searched automatically, and hits for statistical tests were checked by eye.

**Limitations**
- Google Scholar, Scopus, Web of Science and Embase were not searched.
- Several direct threats are preprints or archives from October–December 2026. More may exist that indexes do not yet show.
- Screening was by title and abstract, once. Sanchez's reference list was read; other reference lists were not followed systematically.
- **Finding no paper is not proof that none exists.**

## 4. Closest existing papers

**How much was read:** *Full* = whole paper. *Main* = main text or methods. *Abstract* and *Record* = only that.

### 4.1 Audits of claims

**Christodoulou et al. 2025, "False Promises in Medical Imaging AI?"** (preprint; *Main*)

| | |
|---|---|
| Question | Are claims of outperformance in medical imaging AI likely to be false? |
| Data | 347 MICCAI 2023 papers. The probability analysis used 43 classification and 131 segmentation papers |
| Method | Bayesian probability that the second-ranked method is truly as good as the first. Agreement between models was assumed from other data sets |
| Chance / permutation | Chance ranking: **yes**. Permutation: no |
| Finding | Probability of a false claim above 5% in 86% of classification and 53% of segmentation papers |
| Limits | Accuracy and Dice only. **Excluded papers with cross-validation and no independent test set** |
| Leaves open | Censored outcomes, the C-index, cross-validation-only studies |

**Sanchez et al. 2025, "Accounting for Underspecification…"** (NeurIPS 2025 workshop paper; *Full*). This was the unresolved overlap.

| | |
|---|---|
| Question | How does seed-to-seed variation change the probability of a false claim? |
| Data | Simulation only. Seed variation taken from published studies |
| Method | Adds a seed-variance term to Christodoulou's model |
| Chance / permutation | Chance ranking: **yes**. Permutation: no |
| Finding | With 1% seed variation, gaps of about 1% are likely false claims at any test-set size; more than about 3% is needed |
| Limits | Authors call it preliminary and ask for large-scale experiments |
| Leaves open | Survival, pathology, any audit of real papers |

**Verdict on Sanchez: it does not answer C2.** It does remove "adding seed variance" as a possible novelty.

**Jennings et al. 2026** (peer-reviewed review; preprint version, *Main*). 48 slide-plus-omics survival studies, all at high or unclear risk of bias. Multimodal beat unimodal in all but one of the studies that compared them, yet gains were "often small". No meta-analysis was possible, and we found no test of the claims themselves. *Leaves open:* a quantitative test.

### 4.2 How large is the noise?

**Nguyen & Vafaee 2026** (preprint; *Abstract* only, full text refused access). **The greatest threat.**

| | |
|---|---|
| Question | How do reported concordance gains compare with evaluation effects? |
| Data | 13 TCGA cancers, 5,761 patients, 1,526 disease-specific deaths; omics |
| Models | Their own cross-cancer model; a re-implementation of VAECox |
| Method | Five repeats of five-fold cross-validation, paired bootstrap intervals |
| Chance / permutation | Run-to-run variation: **yes**. Permutation: not mentioned |
| Finding | A single five-fold run missed the five-run mean by 0.02 or more in 11–42% of runs. Reported gains were 0.020 and 0.045 |
| Limits | Several analyses were post hoc |
| Leaves open | Slides; an audit across many published papers |

**Bhardwaj et al. 2026, "Is the Gain Real?"** (preprint; *Main*)

| | |
|---|---|
| Question | Do significance claims for medical foundation models survive new data splits? |
| Data | 1,372 training runs on 26 public image data sets |
| Method | Compares a seed-only test with a test that redraws the split; gives a rule for the smallest detectable gain |
| Chance / permutation | False-alarm rate: **yes**. Permutation: considered and rejected, too few splits |
| Finding | Median false-alarm rate 29% instead of 5%. Of 28 published significant claims, 17 held, 10 did not and 1 reversed |
| Limits | AUROC only; one audited paper |
| Leaves open | Censored outcomes, slides, many papers |

**Eve et al. 2026** (preprint; abstract and passages). Repeated splitting reduces benchmarking noise. Tested on pathology image *patches* and text, not survival.

### 4.3 Null models in survival prediction

**Li & Ye 2026** (Zenodo archive of a manuscript; README, analysis plan and number tables read; **manuscript not found**)

| | |
|---|---|
| Question | Do model selection and re-estimated risk direction inflate the reported C-index? |
| Data | 239 random gene sets in three cancers; audit of 18 public implementations |
| Method | Simulation, plus a permutation test that repeats the model selection (999 permutations) |
| Chance / permutation | **Yes to both** |
| Finding | In liver cancer, the reported "best" C-index averaged about 0.57 when outcomes were permuted, not 0.50 |
| Limits | Gene expression only. We could not judge the final text or its peer-review status |
| Leaves open | Slides, deep fusion models, gains *between* models |

**Venet et al. 2011** (peer-reviewed; abstract and summary). 28 of 47 published breast cancer signatures (60%) predicted outcome no better than random signatures of the same size. This is the classic form of C2, for genes.

### 4.4 Direct evidence on slide survival models

| Study | Read | What it tested | Result | Leaves open |
|---|---|---|---|---|
| **PathQ-Former 2026** (Sharif, software archive) | Record | 204 five-fold runs, five TCGA cohorts, three seeds; inputs permuted across patients | Gain over SurvPath +0.036 (95% CI −0.004 to 0.071). A variant gave +0.037 (0.009 to 0.065). **No single-cohort difference survived Holm correction** | Many published models |
| **Jafarpour 2026** (preprint) | Abstract | Slide embeddings added to clinical and pathology data; 763 head and neck patients; paired bootstrap | No detectable gain. Largest mean gain +0.048; for that comparison the smallest detectable effect was **0.107** | Other cancers; model-to-model gains |
| **Ghawami 2026** (preprint) | Main | Calibration of 11 architectures in five TCGA cancers; 290 tests, corrected; one permuted control | 166 of 290 reject calibration | Does not test C-index gains |
| **Gustafsson 2026** (preprint) | Passages | 13 pathology foundation models; 3,119 external breast cancer patients; bootstrap intervals | For relapse in all patients, the top model's interval overlaps those of most others | Audit of published claims |

## 5. Novelty comparison table

✓ = yes, ✗ = no, ~ = partly

| Study | Slides | Censored survival | Many published claims | Chance quantified | Cross-validation handled | Patient-level data |
|---|---|---|---|---|---|---|
| **C2 as written** | ✓ | ✓ | ✓ | undefined | not addressed | not addressed |
| Christodoulou 2025 | ✗ | ✗ | ✓ | ✓ | ✗ (excluded) | ✗ (assumed) |
| Sanchez 2025 | ✗ | ✗ | ✗ | ✓ | ✗ | ✗ |
| Nguyen & Vafaee 2026 | ✗ | ✓ | ~ (few) | ✓ | ✓ | ✓ |
| Bhardwaj 2026 | ✗ | ✗ | ~ (one paper, 28 claims) | ✓ | ~ (repeated splits) | ✓ |
| Li & Ye 2026 | ✗ | ✓ | ~ (code audit) | ✓ | ✗ (separate cohorts) | ✓ |
| Venet 2011 | ✗ | ✓ | ✓ (47 signatures) | ✓ | ✗ | ✓ |
| PathQ-Former 2026 | ✓ | ✓ | ✗ | ✓ | ✓ | ~ |
| Jennings 2026 | ✓ | ✓ | ✓ | ✗ | ✗ | ✗ |

**No row matches C2 fully, but every column is already covered by someone.**

| Question | Answer |
|---|---|
| 1. Already answered | Small gains in medical imaging are often unreliable. Selection inflates the C-index. Seed-only tests mislead |
| 2. Partly answered | Size of split noise for the C-index (omics; single slide studies) |
| 3. Not answered, as far as we found | How to assign an error probability to a claimed C-index gain from one five-fold run, and what share of slide-survival claims pass |
| 4. Is the gap meaningful? | Yes, moderately. It affects how a whole literature is read, but helps researchers more than patients |
| 5. Known method, new data set? | **C2 as written: yes, mostly.** The narrowed version: less so, because the known method does not fit |

## 6. Evidence supporting novelty

1. **No direct duplicate found**, including among papers citing Christodoulou and Sanchez.
2. **The existing method does not fit this field.** Christodoulou excluded cross-validation-only papers. Bengio & Grandvalet (2004) proved that no universal unbiased estimator of the variance of k-fold cross-validation exists.
3. **Tests of claims are rare in this field.** Of the 27 MICCAI papers read:

| Feature | Papers |
|---|---|
| Uses superiority wording ("outperform", "state-of-the-art" or similar) | 26 |
| Mentions cross-validation | 25 |
| Appears to report a standard deviation | 22 |
| Reports a statistical test *between models* | **4** |

Those four use Wilcoxon or paired t-tests on fold scores. Fold scores are not independent. With five folds, a two-sided Wilcoxon test cannot go below p = 0.0625.

*This is a text-pattern check by one reader, not a census. A claim, or a "±", may refer to something else in some papers.*

## 7. Evidence against novelty

**Attempts to reject C2**

| Challenge | Result |
|---|---|
| Has someone done the same analysis? | Not found |
| Has a broader study answered it? | **Largely, in spirit.** Christodoulou covers medical imaging at large |
| Is it only a replication? | **As written, close to one** |
| Is it too descriptive? | **Yes, as written.** "X% of claims are weak" is a count, not an explanation |
| Would a reviewer find it obvious? | **Probably.** TCGA cohorts are small, and "most gains are within noise" is expected |
| Does it matter beyond pathology? | Only if it yields a usable rule for cross-validated survival studies |

**The strongest case for rejection.** A reviewer could write: "Christodoulou showed this for imaging, Nguyen & Vafaee for TCGA survival, Li & Ye for null C-index values. The authors changed the modality." We have no good reply for C2 as written.

**Speed is a further risk.** Five of the closest works appeared between October and December 2026.

**Corrections to earlier stages**
- Stage 2 rated C2 "supported, moderate confidence". That was too generous.
- Stage 2 found nobody applying the method to survival. Li & Ye apply a related null-model approach to survival; Stage 2 did not include it.
- Stage 2 could not open PathQ-Former. Its record is now read, but no files were available from the record.

## 8. Remaining defensible research gap

### C2-R: the only version worth pursuing

> **When a slide-based survival paper reports a C-index gain from a single five-fold cross-validation, how likely is that gain to disappear or reverse under new folds and seeds, and how large must a gain be before the design can support it?**

| | |
|---|---|
| Closest papers | Christodoulou 2025, Nguyen & Vafaee 2026, Bhardwaj 2026 |
| Precise difference | (1) Handles the cross-validation-only design that Christodoulou excluded. (2) Uses censored outcomes, unlike Bhardwaj. (3) Measures agreement between slide models instead of assuming it. (4) Applies the result to many published claims, unlike Nguyen & Vafaee |
| Contribution | A checked rule for the smallest supportable gain per cohort, plus an audit that uses it |
| Data | Published tables; public patient-level predictions; public slide features and TCGA outcomes |
| Compute | Audit: none. Repeated cross-validation of small models on pre-extracted features: modest |
| Statistics | Paired patient bootstrap; variance split into patients, folds and seeds; corrected resampled t-test (Nadeau & Bengio 2003); C-index comparison (Kang et al.); multiple-testing control; simulation to check error rates |

**The rule is the contribution; the percentage is its application.** Without a validated rule, C2-R collapses back into C2.

**What would sink it**
- Nguyen & Vafaee's full text already gives such a rule.
- Agreement between models varies so much that no rule transfers between papers.
- The method shows wrong error rates in simulation with few deaths.
- The answer is simply "a corrected t-test", which has been known since 2003.

### Rejected alternatives

| Idea | Why not |
|---|---|
| Random-label tests of slide survival models | Venet and Li & Ye set the precedent, and our pilot already replicated the expected result. A control, not a question |
| Adding seed variance to the Bayesian model | Done by Sanchez |
| Added value of slides over clinical data | Rejected in Stage 3B; Jafarpour 2026 adds another study |

## 9. Feasibility assessment

| Question | C2-R |
|---|---|
| Public data? | **Yes** for TCGA outcomes and pre-extracted features (TRACE, used in the pilot) |
| Patient-level predictions? | **Limited.** The MCAT repository holds 275 result files (11 models × 5 cancers × 5 folds), confirmed by listing, not opened. SurvPath has none; MMP has one |
| Do published tables suffice? | **Partly.** Most appear to give means and standard deviations over folds. The agreement between models is not something we saw reported, so it must be estimated elsewhere |
| Reproducible? | Audit and simulation: yes. Exact re-training of published models: difficult |
| Suitable for four undergraduates? | Audit: yes. The statistical core: **only with guidance** |
| Outside expertise? | **A biostatistician is necessary.** A pathologist is not |

**Main risks**
- MCAT's files appear to use one split per cancer. They can show patient-level noise and model agreement, but **not** the effect of new folds. That needs new training runs.
- Those models are from 2021. Agreement between modern foundation-model pipelines may differ.
- The files are Python pickles, which can run code when opened. Use an isolated environment.
- Audit results could embarrass named authors. Report patterns only; Christodoulou withheld paper-level data for this reason.

| Public data only | Needs hospital collaboration |
|---|---|
| All of C2-R | Whether gains hold in new patients from another hospital |

## 10. Recommended next action

**Do not start experiments.** Pass these gates in order, and stop at the first failure.

| Gate | Task | Pass mark |
|---|---|---|
| **1** | Obtain and read Nguyen & Vafaee in full (library access or email the authors). Two readers | It gives no general rule for cross-validated gains, and does not audit many papers |
| **2** | Show section 8 to a biostatistician | They agree that a corrected t-test alone does not solve the problem |
| **3** | Search Scopus, Web of Science and Google Scholar; look for the Li & Ye manuscript | No direct duplicate |
| **4** | Two people code the same 15 papers | Good agreement; at least half give usable numbers |
| **5** | Write and register the plan, starting with simulated data | Supervisor approves |

**If gate 1 or 2 fails, reject C2-R.** Then the better investment is hospital data for the external-cohort question from Stage 3B.

**Expectation to set now:** even if it succeeds, C2-R is a sound methods and audit paper. It is not a clinical advance.

`TEAM_GUIDE.md` still lists C2 as unverified. It was left unchanged, as instructed.

**Unresolved**
- Does Nguyen & Vafaee's full text include a detectable-gain rule?
- Has the Li & Ye manuscript been published, and does it mention pathology?
- Do A* conference papers report tests more often than the MICCAI papers checked here?
- Are PathQ-Former's results reproducible? They come from one author's archive.

## 11. References

**Peer-reviewed or proceedings**
- Bengio Y, Grandvalet Y (2004). No unbiased estimator of the variance of k-fold cross-validation. *JMLR* 5. https://jmlr.org/papers/v5/grandvalet04a.html *(abstract)*
- Jennings C, et al. (2026). AI in cancer prognosis: a systematic review of multimodal models combining pathology images and high-throughput omics. *Cancer Informatics*. https://doi.org/10.1177/11769351261434523 (preprint read: https://arxiv.org/abs/2507.16876)
- Kang L, Chen W, Petrick N, et al. (online 2014). Comparing two correlated C indices with right-censored survival outcome. *Statistics in Medicine*. https://doi.org/10.1002/sim.6370 *(summary)*
- Nadeau C, Bengio Y (2003). Inference for the generalization error. *Machine Learning* 52(3):239–281. https://doi.org/10.1023/A:1024068626366 *(as described in later papers)*
- Sanchez T, Gordaliza PM, Bach Cuadra M (2025). Accounting for underspecification in statistical claims of model superiority. NeurIPS 2025 workshop MedEurIPS. https://arxiv.org/abs/2511.02453
- Venet D, Dumont JE, Detours V (2011). Most random gene expression signatures are significantly associated with breast cancer outcome. *PLoS Computational Biology*. https://doi.org/10.1371/journal.pcbi.1002240

**Preprints and archives (not peer-reviewed, as far as we could tell)**
- Bhardwaj S, Rawat D, Koul R (2026). Is the gain real? Split noise, seed-only tests and the smallest detectable gain in medical foundation models. https://doi.org/10.5281/zenodo.24434230
- Christodoulou E, et al. (2025). False promises in medical imaging AI? Assessing validity of outperformance claims. https://arxiv.org/abs/2505.04720
- Eve C, Varoquaux G, Moreau T (2026). Crossing the validation crisis: cross-validation reduces benchmarking variance surprisingly well. https://arxiv.org/abs/2606.12552
- Ghawami S (2026). Good rankings, wrong probabilities: a calibration audit of multimodal cancer survival models. https://arxiv.org/abs/2604.04239
- Gustafsson et al. (2026). Benchmarking pathology foundation models for breast cancer survival prediction. https://arxiv.org/abs/2604.24679
- Jafarpour F, et al. (2026). Do whole-slide foundation-model embeddings improve clinicopathologic prognostic models in head and neck cancer? https://doi.org/10.64898/2026.12.13.26370346
- Li Z, Ye W (2026). Model selection on validation cohorts and risk-direction refitting inflate reported concordance in multi-algorithm transcriptomic survival pipelines (archive). https://doi.org/10.5281/zenodo.23258869
- Nguyen R, Vafaee F (2026). Evaluation effects can rival reported concordance gains in cross-cancer survival prediction. https://doi.org/10.64898/2026.11.05.764739
- Sharif S (2026). PathQ-Former: a missing-modality audit of histology-transcriptomics survival models and a one-checkpoint training recipe (software archive). https://doi.org/10.5281/zenodo.23245611

**Code repository checked**
- MCAT, commit b9cca63: https://github.com/mahmoodlab/MCAT

*AI disclosure: search, reading and drafting were done by an AI assistant. The team should verify the claims before relying on them.*
