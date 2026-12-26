# Go/no-go test plan

**Status: agreed on 2026-12-26, before any results. Do not change the rule.**

## Question
Do conclusions about slide-based survival models change when they are scored on patients who played no part in choosing the epoch? And do the complex models beat age and stage?

## Setup
| Item | Choice |
|---|---|
| Cancers | BLCA (378 patients, 170 deaths) and KIRC (483 patients, 161 deaths). HNSC (435, 201) is held in reserve |
| Outcome | Overall survival, scored with C-index |
| Slide features | CONCH 20x from TRACE (8 GB for both cancers), up to 4,096 patches per patient |
| Gene expression | log2(TPM + 0.001) from Xena, scaled using training patients only |
| Models | ABMIL (slides only), SurvPath and MoME (slides + genes) |
| Baselines | Age + stage (Cox), and mean pooling of slide features |
| Splits | 5 repeats of 5 folds, whole hospitals kept apart; 60% train, 20% validation, 20% test |
| Training | 20 epochs, authors' default settings, no tuning; survival-time bins set on training patients only |

**Size:** 4 trained models × 2 cancers × 25 splits = 200 runs. Time one run of each model on Colab before launching the rest.

## Two scores from every run
- **Usual:** best validation epoch, scored on the same validation patients.
- **Held-out:** that same epoch, scored on the test patients.

We also record the last epoch on both sets. If that gap is not close to zero, there is a bug: stop and fix it.

## Decision rule
Differences are averaged over the 25 splits, then over the two cancers. Intervals are 95%, using the Nadeau-Bengio correction because the splits share patients.

- **A. Rankings change.** Among ABMIL, SurvPath and MoME, at least one pair swaps order between the usual and held-out scores in *both* cancers, and the interval for the change in their lead excludes zero (98.3% interval, as there are three pairs).
- **B. No gain over age + stage.** For *both* SurvPath and MoME, the held-out difference (model minus age + stage) has an interval whose upper end is below +0.05.
- **C. Clear gain over age + stage.** For SurvPath or MoME, that interval lies wholly above zero.

| Result | Decision |
|---|---|
| A or B | **Go** |
| C, without A | **Rethink** the direction |
| Anything else | **Unclear:** add HNSC once and apply the same rule. If still unclear, rethink |

## What this test can and cannot detect
Estimated from the pilot's ABMIL and mean-pooling runs, so approximate:

- **Against age + stage:** about ±0.05 C-index over two cancers. More repeats barely help, because the number of patients is the limit.
- **Between models:** only a change in lead of about 0.045 or more would show. The pilot's models differed by at most 0.035 in how much they gained from epoch picking, so **A may well fail even if the effect is real**.
- Failing A therefore does not show that rankings are safe. A full study would need many more cancers; TRACE covers 32.

## Known differences from the original papers
- Neither paper's code includes KIRC. MoME used gene z-scores plus some copy-number data; we give both models the same expression source.
- SurvPath's code predicts disease-specific survival. We use overall survival, which has more deaths.
- MoME's code fixes the slide feature size at 1,024; its first layer must be changed to 512 for CONCH.
