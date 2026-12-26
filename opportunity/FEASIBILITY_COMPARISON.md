# Feasibility comparison

> **Superseded in part.** Stage 3B rejected C3 as the main question. See [NOVELTY_VERIFICATION_3B.md](NOVELTY_VERIFICATION_3B.md). Scores and advice on C3 below predate that check.

*Stage 2, 26 December 2026. For a team of **four** undergraduates. Times are rough judgements for part-time students, not measurements.*

## Summary

| | C3: beyond stage and grade | C2: are gains real? | C4: pretraining overlap | C5: transfer | C1: original idea |
|---|---|---|---|---|---|
| Data | Public | Published papers | Public | Public, few deaths | Public |
| Compute | CPU for slide-level features | None | Moderate | Moderate | One CUDA GPU |
| Storage | About 50 GB for CPTAC | Negligible | Hundreds of GB | About 50 GB | 30–230 GB |
| Coding difficulty | Moderate | Low | High | Moderate | High |
| Statistics | **High** | Moderate to high | High | High | High |
| Clinical input | **Needed** | Helpful | Not needed | Helpful | Not needed |
| Rough time | 5–8 months | 3–5 months | 6 months or more | 5–8 months | 5–8 months |
| Class | **Feasible with academic collaboration** | **Feasible with existing resources** | Feasible with substantial compute | Feasible with collaboration | Feasible, but not worthwhile alone |

## C3 in detail

**TCGA patients with both stage and grade** (Genomic Data Commons, counted 26 December 2026)

| Cancer | Patients | Deaths |
|---|---|---|
| Ovary (OV) | 570 | 340 |
| Endometrium (UCEC) | 548 | 91 |
| Kidney clear cell (KIRC) | 526 | 175 |
| Head and neck (HNSC) | 506 | 216 |
| Stomach (STAD) | 408 | 161 |
| Bladder (BLCA) | 407 | 181 |
| Liver (LIHC) | 352 | 116 |
| Cervix (CESC) | 263 | 60 |
| Pancreas (PAAD) | 179 | 98 |
| **Total** | **3,759** | **1,438** |

These are upper limits: some patients will lack a usable slide or follow-up. Breast, lung and colorectal cancer have **no grade** in this source, so they cannot be included.

**CPTAC, for the external test**

| Cancer | Patients | Deaths |
|---|---|---|
| Kidney | 257 | 36 |
| Endometrium | 241 | 35 |
| Pancreas | 163 | 129 |
| Head and neck (three largest sites) | 88 | 34 |
| **Total** | **749** | **234** |

More than half the external deaths are from pancreatic cancer. **H4 can therefore show direction, but probably not precise size.**

**Can we detect a realistic gain?** Wulczyn et al. had an interval of about ±2.8 points with 1,216 test patients. Scaling by sample size suggests about ±1.6 points for 3,759, or a detectable gain of roughly 2.3 points. Published gains range from 1.2 (PROGPATH on CPTAC) to 4.8 (PROGPATH on TCGA). **So a small true effect could be missed.** This is a crude estimate; a proper simulation must come first.

**Slide features**
- TRACE has ready slide-level TITAN embeddings for TCGA. The endometrial file is only 3.4 MB. It does **not** include CPTAC.
- The UNI2-h set covers both TCGA and CPTAC. Access requires accepting terms. The four CPTAC files needed total about 49 GB.
- An external test needs the **same** encoder in both cohorts, so UNI2-h must be the main one.

**Minimum viable experiment**
1. *Before any outcome is analysed:* confirm how many patients have a slide, stage, grade and follow-up, and simulate the power.
2. Register the plan.
3. Kidney and head and neck only: clinical model, with and without slide features, on site-separated folds.
4. **Judge it on whether the pipeline works and how wide the interval is, not on whether the result is positive.**

*We counted patients and deaths only. We did not fit any model for C3, so the plan can still be registered honestly.*

## C2 in detail

- **Material:** 54 papers in our corpus have both the pathology theme and "survival" or "prognosis" in the title. Not all will qualify. Extend with papers from journals.
- **Work:** two people code each paper independently; a third resolves differences.
- **Minimum viable experiment:** code 15 papers twice, then measure agreement and how many report enough numbers to analyse. **Stop if fewer than half do.**
- **Useful resource:** MCAT's repository holds saved results for 11 models × 5 cancers × 5 folds. The files are Python pickles, which can run code when opened. Open them only in an isolated environment.

## Suggested roles for four people

| Member | Lead | Second role |
|---|---|---|
| A | Statistics and simulation | C2 calculations |
| B | Data and slide features | Reproducibility |
| C | Clinical variables, contact with pathologist | C2 coder |
| D | Literature and C2 coding | Protocol and registration |

Every key result should be re-run by someone other than its author.
