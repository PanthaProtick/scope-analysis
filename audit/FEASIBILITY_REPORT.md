# Feasibility report

*Audited 26 December 2026, for two undergraduate researchers. Direction assessed: evaluation bias in slide-based survival prediction, with the clinical-baseline question (G2 in [RESEARCH_GAPS.md](RESEARCH_GAPS.md)).*

## Verdict

**Technically feasible. The limits are statistics and novelty, not data or compute.**

| Area | Rating | Main reason |
|---|---|---|
| Public data | Good | Features, outcomes, expression data and splits are all public |
| Compute | Good with one CUDA GPU, limited without | Features are precomputed; published code expects CUDA |
| Reproducing models | Moderate risk | Several codebases, different rules, missing checkpoints |
| Statistics | **Main bottleneck** | Small, overlapping test folds and few events |
| Clinical input | Needed for G2, optional for G1 | Endpoint and baseline choices must be defended |
| Publication | Uncertain | The principle is known; the value lies in evidence |

## 1. Data

| Need | Source checked | Status |
|---|---|---|
| Slide features | [TRACE](https://huggingface.co/datasets/IUCompPath/TRACE) on Hugging Face, ungated | Available. Ten encoders, TCGA only |
| Slide features, TCGA and CPTAC | [UNI2-h features](https://huggingface.co/datasets/MahmoodLab/UNI2-h-features) | Listed by its authors; access terms not checked |
| Outcomes, age, stage | cBioPortal, already in `pilot/dl/` | Available. **No grade field** in these files |
| Gene expression | Shipped inside the model repositories | Available, see below |
| Site-separated splits | SurvPath (5 cancers), MMP (6 cancers) | Available |
| External cohort | CPTAC through the GDC | Images available; outcomes and event counts not checked |

**README step 1 is largely answered.** The question was whether TCGA expression data can be prepared in the format SurvPath and MoME expect. SurvPath's repository already contains prepared expression files for BLCA, BRCA, COADREAD, HNSC and STAD. MMP's contains them for BLCA, BRCA, COADREAD, KIRC, LUAD and STAD. We confirmed that the files are listed; we did not load them, and MoME's own format still needs checking.

**Storage per cohort (measured from TRACE file sizes)**

| Features | BLCA | HNSC | KIRC | BRCA |
|---|---|---|---|---|
| CONCH 5x (used in the pilot) | 0.3 GB | 0.2 GB | 0.3 GB | not checked |
| CONCH 10x | 1.1 GB | 0.7 GB | 1.0 GB | 2.1 GB |
| CONCH 20x | 4.1 GB | 2.7 GB | 3.9 GB | 8.1 GB |
| UNI 20x | 31.6 GB | 20.9 GB | 30.1 GB | 62.1 GB |

CONCH at 20x for seven cohorts (these four plus LUAD, STAD and UCEC) is about 30 GB. UNI at 20x is about 230 GB. **Start with CONCH.** Its authors state that it was not pretrained on large public slide collections such as TCGA. Some other encoders were, so check each one before using it on TCGA.

## 2. Compute

- **The machine used for this audit** has 6 CPU cores, 16 GB of memory and an Intel Arc A750. The published code we read calls CUDA directly, so it will not run on that card without changes.
- **Pilot-size models** need no GPU: 60 training runs (4 models, 15 folds, 20 epochs) took 11 minutes on one CPU core, with three to five such jobs running side by side.
- **Published models at 20x** need a CUDA GPU. Use a university machine, a free notebook service or a rented card.
- **Cost:** the repository's PDF gives about 35 GPU hours (about $14) for a precomputed-feature paper. Its own text calls this a modelled budget. **Do not rely on it.** Time one real SurvPath fold first, then multiply by models × cancers × folds × repeats.

The design grows quickly: 5 models × 5 cancers × 5 folds × 5 repeats is **625 training runs**, before any tuning. The four scoring rules add no training, because they reuse the same runs.

## 3. Reproducing published models

| Model | Public code | Scored epoch | Concern |
|---|---|---|---|
| SurvPath | Yes, with splits and expression data | Last | Best starting point. GPLv3, non-commercial academic use |
| MMP | Yes, with splits and expression data | Last | Script uses 50 epochs; the paper says 20 |
| MCAT | Yes, with saved per-fold results | Last | 2021 code |
| MOTCat | Yes | Best | Optimal transport adds compute |
| MoME | Yes | Best | No splits or expression files found in the repository |
| CMTA, PIBD | Yes | Best | Not checked further |

**Choose at least two "best epoch" and two "last epoch" models.** Otherwise the study tests only one side.

**Set the pass mark in advance.** For example: a reproduced mean C-index within one reported standard deviation. Differences in encoder and patients will make exact matches unlikely.

## 4. Statistical skills needed

This is where the project could fail.

- Censored outcomes: Cox models, Harrell's and Uno's C, time-dependent measures, calibration.
- **Dependence:** folds and repeats reuse the same patients. Ordinary t-tests across folds are not valid.
- Paired patient-level bootstrap and mixed models for model × rule effects.
- Equivalence testing, so that "no effect" can be claimed rather than assumed.

**Rough power check from the pilot.** To detect a 0.01 difference in optimism between two models with 80% power takes about **21 five-fold repeats** with random splits, or **30** with site splits. For 0.005 it takes 81 and 118. The pilot had 9. These figures treat repeats as independent, which they are not, so they are **lower bounds**. More repeats cannot replace more cohorts.

**Action:** find a biostatistician for two or three meetings *before* the test plan is fixed.

## 5. Clinical collaboration

| Question | Needed? |
|---|---|
| G1, G3, G4, G5 (methods) | Not essential |
| G2 (added clinical value) | **Yes, at least one adviser** |

An adviser should settle: overall or disease-specific survival, which variables form a fair baseline for each cancer, and what gain would matter to a patient. TCGA and cBioPortal data are public and de-identified, but ask your department whether it requires an ethics exemption.

## 6. Publication potential

| Outcome | Contribution | Likely fit |
|---|---|---|
| Rankings change, wide census | Strong empirical audit | MICCAI main track, or a medical imaging journal |
| No added value over a full clinical model, tested properly | Clinically important negative finding | Journal |
| Inflation but no ranking change | Modest | Workshop or reproducibility venue |
| Only "best epoch inflates C-index" | **Not enough: already known** | Not recommended |

These are our judgements, not acceptance estimates. *Lost in the Folds* (MICCAI 2026) shows that a small audit can be accepted there. Even so, one reviewer called its novelty "more incremental than what is typically expected".

## 7. Main risks

| Risk | Likelihood | Response |
|---|---|---|
| Ranking hypothesis fails | High | Agree now to report it; make G2 the main question |
| Too few events to conclude | High | Add cohorts; report the smallest detectable difference |
| Models cannot be reproduced | Medium | Begin with SurvPath; fix a pass mark; report failures |
| Someone publishes first | Medium | Three papers on how survival models are evaluated appeared in 2026 (the calibration audit, "The C-index illusion" and the ICML position paper). Repeat the search monthly |
| Compute or storage runs out | Low | CONCH features, subsampled patches |

## 8. Go or no-go

**Go for a limited first stage; no-go for the full study yet.** Continue only if all four hold:

1. Neither of you finds the question answered after reading the five closest papers in full.
2. The census shows that rules differ in a way that affects published comparisons.
3. SurvPath reproduces on at least two cancers.
4. A biostatistician agrees that the design can detect the effect you care about.

The README's current rule, "go if rankings change consistently, or if complex models do not clearly beat age and stage", should be replaced. The first half has no threshold. The second half can be met by an underpowered experiment, because "not clearly better" is also what noise looks like.
