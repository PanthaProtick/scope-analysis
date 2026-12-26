# Literature review of the shortlisted directions

*Stage 2, 26 December 2026. Full details per paper are in [NOVELTY_EVIDENCE_MATRIX.csv](NOVELTY_EVIDENCE_MATRIX.csv), including how much of each paper was read. **(P)** marks a preprint that has not been peer-reviewed.*

## Main findings

1. **C1, our original idea, has been tested on TCGA** with omics data. The ranking hardly moved.
2. **C3 is contested, which makes it interesting.** Good studies disagree on whether slides add to clinical data, and grade is usually missing from the comparison.
3. **C2 has a ready method** that nobody we found has applied to survival.
4. **C6 and C7 were largely taken in 2026.**

## C1. Evaluation rules and checkpoint selection

- Varma & Simon (2006), Cawley & Talbot (2010) and Tsamardinos et al. (2018) settled the principle.
- **[Nguyen & Vafaee 2026](https://doi.org/10.64898/2026.11.05.764739) (P)** used 13 TCGA cancers and 5,761 patients. Choosing the best test step raised the C-index by 0.03–0.05 but "barely changed the difference between networks".
- The same study shows the harmful case. If only *one* of two models gets the favourable rule, the gap between them shifts by 0.027–0.049.
- [Dening et al. 2026](https://arxiv.org/abs/2611.24837) (NeurIPS 2026, as stated in the paper) treat the selection criterion as an experimental variable over 49 datasets.

**Status: a minor extension.** Repeating this with slides changes only the modality.

## C2. Are the claimed gains real?

- [Christodoulou et al. 2025](https://arxiv.org/abs/2505.04720) (P) estimated the probability that claims of superiority are false. It was high (above 5%) in 86% of classification and 53% of segmentation papers. **Survival is not covered.**
- [Jennings et al. 2026](https://doi.org/10.1177/11769351261434523) found all 48 reviewed studies at high or unclear risk of bias. The search ended in August 2024, and it did not test the size of claims.
- Nguyen & Vafaee found that a single five-fold run missed its own five-run average by 0.02 or more in 11–42% of runs. Many published gains are of that size.
- Our stage 1 check of 25 MICCAI papers found that 15 state neither a selection rule nor a separate test set.

**Status: a meaningful extension.** The idea is known; the method must be adapted to censored data; the evidence would be new.

## C3. Prognosis beyond stage and grade

**Evidence that slides add something**

| Study | Comparison | Result |
|---|---|---|
| [Wulczyn 2020](https://doi.org/10.1371/journal.pone.0233678) | Stage, age, sex; 10 cancers (also grade and subtype where available) | +3.7 points (CI 1.0–6.5) |
| [PROGPATH 2025](https://doi.org/10.1038/s41392-025-02374-w) | Stage, age, sex; 15 cancers | 0.731 against 0.683 on TCGA |
| [D-ESMEL 2026](https://doi.org/10.64898/2026.10.29.26366599) (P) | Stage; melanoma | 0.87 against 0.80 |
| [GD-MIL 2026](https://arxiv.org/abs/2606.09453) (P) | **Grade**, stage, age; prostate | 0.704 against 0.687 |

**Evidence against, or for caution**

| Study | Result |
|---|---|
| PROGPATH on **CPTAC** | Only 0.664 against 0.652. Slides alone (0.579) did worse than clinical data |
| [Corbett 2026](https://doi.org/10.1016/j.labinv.2026.106191) | No average gain beyond clinical models in two squamous cancers |
| GD-MIL, slide-only models | None beat the clinical model |
| [Dawood 2026](https://doi.org/10.1038/s41551-026-01616-8) | For several biomarkers, the gain over pathologist grade is modest |
| [Song 2025](https://arxiv.org/abs/2505.07683) | Single embeddings hardly beat basic clinical features |

**The unanswered part.** Slide models can see grade directly. A gain over *stage* may therefore be grade, read again by a computer.
- PROGPATH leaves grade out. *Corrected in stage 3B: Wulczyn did adjust for grade where available, and Fu et al. 2020 (Nature Cancer) reported value beyond subtype and grade.*
- Corbett's clinical variables were not visible in the abstract.
- Zhang et al. used stage and grade alone, and state that "no arm combines vision with structured stage and grade".
- GD-MIL includes grade, for one cancer, without external data. Its abstract reports a gain of +0.029, but the two scores differ by 0.017. Check this before citing it.

**Status: a potentially meaningful contribution, not yet secure.** We found no neutral test over several cancers with stage *and* grade and an external cohort. *Stage 3B later rejected this as a main question.*

## C4. Pretraining overlap

- [Bareja et al. 2026](https://doi.org/10.1038/s41467-026-76004-6) warn that overlap "may inflate in-domain performance".
- The UNI paper reportedly shows one encoder leading on TCGA and falling behind on CPTAC. We saw this in a search summary only.
- **Problem:** encoders differ in size, data and method as well as overlap. A comparison cannot isolate the cause.

**Status: currently impossible to establish causally** without training encoders ourselves.

## C5. Transfer to other cohorts

- [Gustafsson et al. 2026](https://arxiv.org/abs/2604.24679) (P) trained on one breast cohort and tested on two, with over 5,400 patients. We cannot match that.
- CPTAC cohorts have few deaths: 36 in kidney and 35 in uterine cancer.

**Status: a minor extension for us.** Useful as the external step of C3.

## C6–C8

- **C6:** [Hong 2026](https://arxiv.org/abs/2608.04025) (P) tested conformal bounds on five TCGA and three CPTAC cohorts. [Manandhar et al. 2026](https://arxiv.org/abs/2612.19138) (P) showed that rescanning moves patients between risk groups. **Largely established.**
- **C7:** [Swift et al. 2026](https://arxiv.org/abs/2603.29977) (P) found additive, not synergistic, gains in glioma. Zhang et al. probed report text. **Largely established; more cancers would be a minor extension.**
- **C8:** Demographic bias is documented for diagnosis. Survival subgroups in TCGA would hold very few deaths. **Not testable with our data.**

## How the search was done

| Item | Detail |
|---|---|
| Date | 26 December 2026 |
| Sources that worked | Europe PMC (includes PubMed and preprints), arXiv, Crossref, the project's 4,618-paper corpus, web search |
| Sources that failed | Google Scholar (blocked), Semantic Scholar and OpenAlex (rate-limited) |
| Not searched | Scopus, Web of Science, Embase |
| Date range | 2018–2026 for Europe PMC; no limit for arXiv; older classics from stage 1 |
| Terms | Combinations of *whole slide / histopathology / pathology foundation model* with *survival / prognosis* and *clinical variables, grade, stage, external validation, leakage, conformal, fairness, site, benchmark, audit* |
| Forward citations | Wulczyn 2020 (155) and Howard 2021 (249): titles since 2024 filtered by keyword |
| Backward citations | Reference list of Ghawami 2026 only |
| Included | Work testing a similar question, or supplying a needed method |
| Excluded | New model papers without a relevant comparison |

**Forward citation search found the most damaging paper**, Nguyen & Vafaee, which keyword search had missed.

**This is not a systematic review.** One reader screened titles and abstracts once. Author and research-group searches were not done. Nearly every key 2026 paper is a preprint, so findings may change.
