# Stage 3B: novelty verification

*26 December 2026. Question tested: does slide AI add prognostic information when age, sex, stage and grade are already known, across nine cancers? Read by one AI assessor. Check the key quotations before citing any of them.*

## Verdict: REJECT, as the main question

**The question was largely answered in 2020, by two studies covering many cancers.** Studies of single cancers that adjust for grade also exist for at least seven of our nine cancers. This meets the stopping rule set in stage 2: multi-cancer work with stage and grade in the baseline.

**Stage 2 was wrong on one point.** It said Wulczyn et al. left grade out. Their paper says they adjusted for grade and subtype where available, and that the result held. Stage 2 had relied on the abstract and methods.

## The two studies that decide it

| Study | What it did | Result |
|---|---|---|
| [Wulczyn et al. 2020](https://doi.org/10.1371/journal.pone.0233678), peer-reviewed | 10 TCGA cancers, separate test split. Adjusted for age, sex and stage, then also for grade and subtype "when these data were present in sufficient quantity" | The slide score "remained a significant predictor of outcome for the same 5 studies" |
| [Fu et al. 2020](https://doi.org/10.1038/s43018-020-0085-8), *Nature Cancer*, peer-reviewed | 28 cancer types; survival analysed in a subset | Abstract: histology features augment "prognosis based on histopathological subtyping and grading". A search summary of the preprint gives 10 of 16 cancer types |

## Cancer by cancer

331 unique records from Europe PMC were screened by abstract.

| Cancer | Study with grade in the comparison | Finding | Weakness |
|---|---|---|---|
| Kidney (KIRC) | [DLX4 pathomics 2026](https://doi.org/10.21037/tau-2026-0653) | Added to age, stage and grade: **+0.121 in TCGA, −0.019 in CPTAC** (CI −0.184 to 0.118) | CPTAC influenced model choice; 20 deaths |
| Kidney | [Chen 2022](https://doi.org/10.1038/s41416-021-01640-2) | Combined with stage and grade; two validation cohorts | Added value not isolated in the abstract |
| Stomach (STAD) | [MultiDeepCox-SC 2023](https://doi.org/10.1111/cas.15592) | Independent of age, sex, stage and grade, **also externally** (HR 2.91) | Hazard ratio, not added accuracy |
| Liver (LIHC) | [Patil 2025](https://doi.org/10.1016/j.modpat.2025.100747) | C-index 0.81 against 0.68 for clinical-pathologic data | Includes special stains, not H&E alone |
| Liver | [Comparative study 2026](https://doi.org/10.3390/cancers18101534) | Separates risk within grade groups | Subgroup analysis only |
| Bladder (BLCA) | [Chen 2021](https://doi.org/10.1111/cas.14927) | Combined model beat stage and grade systems | Same limit as above |
| Head and neck (HNSC) | [Aftab 2026](https://doi.org/10.1016/j.ctarc.2026.101577) | Associated after adjusting for age, stage and grade | 20 deaths in the test set |
| Endometrium (UCEC) | [PRISM 2026](https://doi.org/10.3389/fcell.2026.1945984) | 36-month AUC 0.609 → 0.719 in CPTAC | Uses gene expression as well; grade reported by a search summary |
| Ovary (OV) | [Zhang 2026](https://doi.org/10.3389/fonc.2026.1704217) | Independent of FIGO stage and grade | 80 patients, rare mucinous type |
| Cervix (CESC) | None found | – | Only 10 records |
| Pancreas (PAAD) | None found for slide AI | – | – |

## The key papers

| Paper | What it means for us |
|---|---|
| **PROGPATH 2025** (main text and supplement searched for "grade") | Clinical data are age, sex and stage; no grade. Its separate Cox model scored **0.439 on PLCO and 0.497 on CPTAC, no better than chance**, while its own clinical-only network scored 0.665 and 0.652. The gain over the Cox model should not be taken at face value |
| **Zhang 2026** | Never tested slide + stage + grade; the authors say so |
| **GD-MIL 2026** | Grade included; prostate only. The reported gain (+0.029) does not match its two scores (0.704 and 0.687) |
| **Wulczyn 2020** | Decisive, as above |
| **Nguyen & Vafaee 2026** | **Abstract only**: access to the full text was refused. It concerns the original idea, not this one |

## What is still open, and why it is not enough

| Remaining gap | Problem |
|---|---|
| The same test with modern foundation models | An update, not a new question |
| **Does the added value survive in another cohort?** Results conflict: it failed in kidney, held in stomach | A good question, but public data are too thin. CPTAC has about 234 deaths over four cancers, and the kidney interval above spans 0.30 |
| How much of the slide score *is* grade? | Partly addressed; a modest extension |
| Cervix and pancreas | Few papers is not a reason to do it |

The second gap is scientifically the best. **It becomes a real project only with access to a hospital cohort** that has slides, stage, grade and follow-up.

## Recommendation

1. **Stop this question** as the main project.
2. **Do not start experiments.**
3. **Run the same check on the second candidate (C2):** how many published gains in slide-based survival prediction are larger than chance? Its novelty has *not* been verified to this standard.
4. **Ask a supervisor about hospital data.** That could reopen the external-cohort question.

## Limits

- Fu et al. was read as an abstract plus a search summary. Its exact counts, and whether stage and grade were adjusted together, need checking in the article.
- Wulczyn's Table S4 could not be opened; we rely on the paper's own description.
- Screening used abstracts, once, by one assessor. More studies probably exist, which would strengthen the verdict.
- Abstracts that adjust for grade without saying so were missed.
- **What could reverse the verdict:** finding that neither 2020 study adjusted for stage and grade *together* in most cancers. Even then, the question would be a refinement of their work.
