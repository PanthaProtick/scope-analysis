# Novelty audit

*Audited 26 December 2026. Proposed direction: evaluation bias and checkpoint-selection optimism in computational pathology survival prediction.*

## Verdict

**The idea as stated is not novel.** That reporting the best epoch on the patients used to pick it inflates the score follows directly from work published in 2006, 2010 and 2018. The 2018 paper describes the epoch case and names the concordance index. A pathology survival paper from 2026 already states the problem in its own limitations.

**Even the ranking argument is known in general.** Cawley & Talbot (2010) showed that a biased protocol helps different classifiers by different amounts, favours the least reliable ones most, and makes results from different protocols incomparable.

**What appears open is the evidence for this field:** how often does this change *which model wins* in published pathology survival work? We found no paper that answers it. That is a statement about our search, not proof that none exists (see [Search limits](#search-limits)).

**The premise also needs correcting.** Best-epoch reporting is common but not universal. MCAT, SurvPath and MMP, three of the most used baselines, score the last epoch in their public code.

## 1. What is already established

| Claim | Status | Primary source |
|---|---|---|
| Choosing a configuration by cross-validation and reporting that same score is optimistic, even on pure-noise data | Established, shown by experiment | [Varma & Simon 2006](https://doi.org/10.1186/1471-2105-7-91) |
| Selection bias can be as large as the differences between algorithms | Established | [Cawley & Talbot 2010](https://www.jmlr.org/papers/v11/cawley10a.html) |
| The bias **differs between methods** and is larger when the selection score is noisier, so relative performance is unreliable too | Established for kernel classifiers on 13 benchmarks | Same paper, section 5.2.2 |
| Results from **biased and unbiased protocols cannot be compared** across studies | Established; the authors produce a spurious "significant" winner this way | Same paper, section 5.2 |
| The same applies to **epochs**: the validation set is reused on models "only slightly different by the weight updates of one epoch", so a separate test set is needed | Established | [Tsamardinos et al. 2018](https://doi.org/10.1007/s10994-018-5714-4), read as [arXiv v2](https://arxiv.org/abs/1708.07180) |
| A cheap correction exists (BBC-CV), stated to apply to the **concordance index** | Proposed. Survival was left to future work, with "preliminary results" mentioned | Same paper |
| Best-epoch versus principled selection changes scores by several points and blurs method comparisons | Shown in texture-bias vision benchmarks | [BiasBed](https://arxiv.org/abs/2211.13190) |
| The choice of validation criterion affects the selected checkpoint | Shown on tabular data and small image sets | [Apicella et al. 2026](https://arxiv.org/abs/2602.22107) |
| Fields can report progress that disappears under fair evaluation | Shown elsewhere | [Metric Learning Reality Check](https://arxiv.org/abs/2003.08505), [DomainBed](https://arxiv.org/abs/2007.01434) |
| Mixing hospitals across folds inflates pathology results, survival included | Established | [Howard et al. 2021](https://doi.org/10.1038/s41467-021-24698-1) |
| Slide-plus-omics survival studies have weak evaluation | Established: all 48 reviewed studies were at unclear or high risk of bias | [Jennings et al. 2025](https://arxiv.org/abs/2507.16876) |
| The C-index alone is not enough | Established position | [Lillelund et al., ICML 2026](https://arxiv.org/abs/2506.02075) |
| Clinical variables are hard to beat with omics | Shown for multi-omics, without slides | [Herrmann et al. 2020](https://doi.org/10.1093/bib/bbaa167), [SurvBoard 2025](https://doi.org/10.1093/bib/bbaf521) |

**Consequence.** The pilot's shuffled-outcome experiment is a replication of Varma & Simon's "null dataset" design in a new setting. It is a useful control. It is not a finding.

## 2. Closest papers

Ranked by the threat they pose to a novelty claim.

1. **Cawley & Talbot 2010.** Has the bias, its variation between methods, the effect on rankings and the mixed-protocol problem. *Leaves open:* neural networks, epochs, censored outcomes, and this field.
2. **Tsamardinos et al. 2018 (BBC-CV).** Has the epoch case, the metric and a remedy. *Leaves open:* evidence on censored outcomes with slide models.
3. **[TopoHyperClinicalGraph](https://arxiv.org/abs/2610.41556) (October 2026).** A pathology survival model that labels every score "validation-selected", cites Varma & Simon, and says that checkpoint selection "still permits optimism". *Leaves open:* it does not measure the size of the effect. It does mean we cannot claim the field is unaware.
4. **[Good Rankings, Wrong Probabilities](https://arxiv.org/abs/2604.04239) (April 2026).** The nearest in format: an audit of 11 survival architectures over 5 TCGA cancers, with controls and multiple-testing correction. *Leaves open:* it covers calibration only and does not mention checkpoint selection. The title grants that the rankings are "good", which is the assumption we would test.
5. **[Jennings et al. 2025](https://arxiv.org/abs/2507.16876).** A PROSPERO-registered review of 48 studies using PROBAST+AI. **It is missing from `reading_list.txt` and must be added.** *Leaves open:* we found no separate count of checkpoint-selection rules and no re-running of models.
6. **[BiasBed](https://arxiv.org/abs/2211.13190).** The closest experimental template: several algorithms, several selection rules, formal tests. *Leaves open:* the domain. Its "best epoch" is chosen on test data, which is a stronger fault than the one here.
7. **[Moon et al. 2026](https://arxiv.org/abs/2609.33532), intrusion detection.** The proposed study, already done in another field: source inspection of released code, then re-selection of checkpoints. Scores fell by 0.16–0.33 **"without changing detector order"**. This is direct evidence that our main hypothesis could fail.
8. **Are We Overconfident… ([ICML 2026](https://icml.cc/virtual/2026/poster/62982)), abstract only.** Reports that some semi-supervised 3D segmentation studies validate on the test set, "leading to inflated performance estimates". The same critique in a neighbouring medical field.

`README.md` calls the calibration audit the closest existing work. On the *question*, items 1–3 are closer. Cawley & Talbot is already in `reading_list.txt`, but described only as "the theory behind selection bias"; section 5.2 matters more than that.

## 3. How common is best-epoch reporting?

The direction depends on this, and the repository rests it on one paper (MoME). We checked 25 MICCAI papers (2024–2026): every one in the corpus with "survival" in the title and the pathology theme. We read the evaluation text of each paper and, where the text was silent, the public code.

| Rule for the reported score | Papers | Which |
|---|---|---|
| Separate test set | **9** | *Paper:* IHCSurv, MCTI, Rasa, ProSurv, retrieval mixture-of-experts (2026-2015), ConVL, TRIAGE-MIL. *Code only:* OTSurv, UT-MIL |
| Last epoch, no selection | **4** | *Paper:* expert graph ensemble (2024-2280). *Code defaults:* DIMAF, TMSE, KERA |
| **Best epoch on the scored fold** | **4** | *Paper and code:* MoME. *Code only:* M2Surv, PAGHC, AdaSurvMamba |
| Early stopping on validation loss, no separate internal test described | 1 | MASurv (also has an external cohort) |
| Not stated and not resolved | **7** | SCMIL, MurreNet, HiLa, PathoSlot, NADMSurv, hyperbolic (2026-4614), hypergraph (2024-4136) |

In fifteen of the 25 papers, the text states neither the selection rule nor a separate test set. Four papers is 16% of the total, or 22% of the 18 that could be resolved. **This does not support "the field reports the best epoch".** It supports "reporting is unclear and the rules differ".

Widely used baselines outside that set, from their public code:

| Model | Scored epoch | Evidence (commit) |
|---|---|---|
| MCAT | Last | `utils/core_utils.py`, line 204 (b9cca63) |
| SurvPath | Last | `utils/core_utils.py`, lines 746–753 (3f73ddd) |
| MMP | Last | `scripts/survival/mmp.sh`, `es_flag=0`; train and test splits only (1fd75e3) |
| MOTCat | **Best** | `utils/core_utils.py`, lines 229–243 (0da379f) |
| CMTA | **Best** | `models/cmta/engine.py`, lines 52–64 (31340f6) |
| PIBD | **Best** | `utils/core_utils.py`, lines 660–702 (bd5bd94) |
| CCL | **Best** | `utils/engine.py`, lines 71–82 (a53b391) |

**Limits of this check.** One reader, one pass. Public code may differ from the code behind the paper. MICCAI only: the A\* papers were not checked. Treat it as a pilot census, not a prevalence estimate.

## 4. What is still unanswered

1. Does best-epoch reporting favour some *slide survival models* over others? Cawley & Talbot predict that it favours the noisiest. Only this can change a ranking when all models share one protocol (see [METHODOLOGY_AUDIT.md](METHODOLOGY_AUDIT.md), section 5).
2. What share of published pairwise "improvements" survive a clean protocol with honest uncertainty?
3. Do papers compare their own best-epoch score with last-epoch numbers copied from other papers? *We did not check this. It would be the most damaging form of the problem, and section 3 shows that the rules do differ between models.*
4. Does BBC-CV work for epoch selection with censored outcomes and 15–40 events per fold? Its authors left survival open.
5. Do slide models add anything to age, sex, **stage** and grade together? SurvPath and MMP compare with age, sex and grade, not stage. [Wulczyn et al. 2020](https://doi.org/10.1371/journal.pone.0233678) did test against stage, age and sex, with a separate test split, and found a 3.7-point gain (95% CI 1.0–6.5) over ten cancers combined. That is evidence *against* the pilot's reading.

## 5. What a novel contribution would have to prove

| Requirement | Why | Evidence needed |
|---|---|---|
| **A. The practice is common and matters** | Four papers is an anecdote | Census of A\* and MICCAI papers, written coding rules, two independent coders, agreement reported |
| **B. The bias differs between models** | Equal bias cancels out of a comparison | A model × protocol interaction, with an interval that excludes zero, over enough cohorts |
| **C. Conclusions change** | A uniform +0.02 is a footnote | Published comparisons that reverse or lose support, against the reversal rate expected from noise alone |
| **D. A usable remedy** | "Use a test set" is not new | A correction checked on censored data for bias and coverage, compared with nested CV, last epoch and one common epoch |

**A + B + C** would be an original empirical contribution: new evidence about a field, for a principle that is already known. It must be presented that way. **D** alone could be a small methods contribution. **None** of these is supported by the pilot today.

If B fails, the honest paper is a negative result: "best-epoch reporting inflates scores but leaves rankings alone". That is publishable in principle, but harder to place. It should be accepted in advance as a possible outcome.

## 6. Claims to avoid

- "First to show that best-epoch selection inflates scores"
- "First to show that selection bias can change model rankings"
- "The field reports best-epoch results"
- "First audit of pathology survival models"
- "Published models lose to age and stage"

## Search limits

- **Searched:** the 4,618-paper corpus, and about 15 web queries on checkpoint selection, survival, pathology and bias correction.
- **Not searched:** Scopus, Web of Science, Embase, forward citations of Varma & Simon or BBC-CV, theses, and work in other languages.
- **Reading depth:**
  - *Whole text:* the calibration audit.
  - *Main sections:* Cawley & Talbot (section 5), Jennings, BBC-CV, BiasBed, SurvPath, MMP, TopoHyperClinicalGraph.
  - *Protocol passages only:* MoME, Wulczyn, Howard, SurvBoard and the census papers.
  - *Abstract only:* Varma & Simon, Apicella, Lillelund, Herrmann, Moon, DomainBed, Metric Learning Reality Check, Are We Overconfident.

  **Both of you should read items 1–5 of section 2 in full before any novelty claim is written down.**
- **Not verified:** a Zenodo record called PathQ-Former reportedly audits SurvPath's use of RNA. We could not open it. Check it by hand.
