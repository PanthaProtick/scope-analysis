# Scope analysis: finding a research direction in medical image processing

We surveyed **4,618 papers** (2024–2026) to find where medical imaging research is going and where a small team with little compute can still contribute. We then ran a first experiment on the most promising lead.

**Where we are:** the survey is finished. The leading candidate is an audit of how AI models that predict cancer survival from pathology slides are evaluated. A small pilot supports looking further, but the direction is **not final**: a go/no-go test comes next.

## The short version

1. **The field moved from "predict a mask or label" to "reason about the image in language".** Vision-language models went from 6% to 18% of papers in two years, and reasoning from 2% to 13%.
2. **Checking has not kept up with claiming.** Several 2026 audits show models that sound right without using the image. Yet only 37 of the 1,920 abstracts from 2026 report a reader study, expert rating or prospective test.
3. **That gap suits a small team.** Evaluation, abstention and fairness have few papers and need little compute. The most crowded direction, reasoning that provably uses the image, needs more.
4. **Our pilot found a measurable version of the problem.** Reporting a model's best epoch on the same patients used to pick it raised its score by about 0.02–0.03 C-index. It did so even when the outcomes were shuffled and there was nothing to learn.

## How the work fits together

| Step | Question | Output |
|---|---|---|
| 1. Survey | What is the field doing, and what is thinly covered? | [TRENDS.md](TRENDS.md), [data/](data/) |
| 2. Compute check | What can be done on one consumer GPU? | [Low-Compute Medical Imaging Trends.pdf](Low-Compute%20Medical%20Imaging%20Trends.pdf) |
| 3. Narrowing | Which direction fits both? | Evaluation science, applied to survival prediction |
| 4. Pilot | Is there an effect worth studying? | [pilot/](pilot/) |
| 5. Go/no-go test | Does it change any conclusions? | *Next* |

## What the survey found

The set covers ten A\* conferences (1,570 papers) and MICCAI (3,048), the main medical imaging conference, ranked A. It grew from 1,136 papers in 2024 to 1,506 in 2025 and 1,976 in 2026.

Share of papers mentioning each theme, 2024 → 2025 → 2026:

| Theme | All | A\* | MICCAI |
|---|---|---|---|
| Vision-language / multimodal LLMs | 6.2 → 12.6 → **18.3%** | 9.3 → 20.3 → 25.6% | 5.1 → 9.1 → 13.6% |
| Reasoning | 1.6 → 4.8 → **13.3%** | 2.5 → 6.7 → 17.9% | 1.3 → 4.0 → 10.2% |
| Uncertainty / calibration | 7.4 → 7.8 → **13.1%** | 5.7 → 7.7 → 9.9% | 7.9 → 7.8 → 15.2% |
| Segmentation | 33.3 → 31.9 → **29.8%** | 33.6 → 34.4 → 29.8% | 33.2 → 30.7 → 29.9% |
| Classification / diagnosis | 33.3 → 34.5 → **28.1%** | 37.9 → 33.8 → 27.8% | 31.8 → 34.8 → 28.3% |
| Mamba / state-space | 1.7 → 4.9 → **3.5%** | 0.7 → 5.6 → 3.3% | 2.0 → 4.6 → 3.6% |

**What the headline numbers hide**

- **Some growth is only wording.** "Grounding" and "evidence" appear in 17% of 2026 abstracts but under 4% of titles. Uncertainty doubled in MICCAI abstracts, while the share of authors who chose it as a topic label fell slightly.
- **Pooling hides opposite trends.** Pathology looks level overall, but fell from 20.0% to 14.9% at A\* venues while MICCAI held steady. A\* venues also grew from 25% to 41% of the set, so we always report the two groups separately.
- **Fairness is shrinking in relative terms.** The number of papers is flat, at about 16 a year, in a field that grew by about 70%.
- **MICCAI reviewers ask for rigour more than novelty.** Among accepted 2026 papers, 58% were questioned on generalisation and 50% on baselines, against 44% on novelty.

### Directions, ranked

The order is our judgement, weighing how well the gap is documented, how crowded it is and the compute it needs. Evidence and links for each are in [TRENDS.md](TRENDS.md).

| # | Direction | Crowding | Compute |
|---|---|---|---|
| 1 | Knowing when not to answer: abstention and guarantees | Low | Low |
| 2 | Models that hold up at a new hospital or scanner | Medium | Low to high |
| 3 | Longitudinal imaging and prognosis | Medium | Medium |
| 4 | Reasoning that provably uses the image | High | Medium |
| **5** | **Evaluation science and clinical validation (current lead)** | **Low** | **Low**, some needs clinicians |
| 6 | Fairness and hidden subgroups | Low | Low |
| 7 | Agents for full studies and long workflows | Medium | Medium |
| 8 | Opening up and editing foundation models | Low | Medium |
| 9 | Ultrasound guidance and surgical robots | Low | Hardware or simulator |
| 10 | Reconstruction with physics and patient priors | Medium | Medium |
| 11 | Pathology combined with spatial omics | Medium | High |

**Harder to publish now:** another U-Net, transformer or Mamba backbone, SAM adapted to one more modality, and plain classification on a single dataset.

## Why survival prediction, and why an audit

Direction 5 is not our top-ranked one. We lean towards it out of interest, and because it suits our means: an audit can reuse public data and precomputed features instead of training large models. The compute report points the same way, ranking work on precomputed pathology features third of ten for low-budget teams.

Slide-based survival prediction is a good test case for three reasons:

- **It is active.** Pathology papers mentioning survival rose from 18 to 27 to 35 a year (A\*: 8 → 16 → 22; MICCAI: 10 → 11 → 13).
- **Its scores are fragile.** The cohorts in our pilot have 383–488 patients, and fewer than half have a recorded death, so small choices in evaluation can move the result.
- **At least one paper openly reports the best validation epoch as its score** (MoME, MICCAI 2024). How common this is across the literature is something we still have to measure.

The closest existing work audits the *calibration* of these models, not how the epoch is chosen. That paper and seven others are in [reading_list.txt](reading_list.txt).

## What the pilot found

**Question:** if you train for many epochs and report the best one, how much of the score is luck?

**Setup:** four small models on public TCGA data for three cancers: bladder (BLCA, 383 patients), head and neck (HNSC, 445) and kidney (KIRC, 488). Each of the 540 training runs was scored on the patients used to pick the epoch and on patients it had never seen. C-index measures how well patients are ranked by risk: 0.5 is chance, 1.0 is perfect.

| Condition | Best epoch, same patients | Same model, unseen patients | Gap |
|---|---|---|---|
| Random splits | 0.656 | 0.634 | **0.022** |
| Hospitals kept apart | 0.646 | 0.617 | **0.028** |
| Outcomes shuffled (nothing to learn) | 0.546 | 0.514 | **0.033** |

**What this tells us**

- **The gap comes from the picking.** If we always take the last epoch, the average difference between the two patient groups almost vanishes (0.004 or less in every condition).
- **It grows with every extra look.** With random splits, the gap rises from 0.001 with 1 epoch to 0.010 with 5 and 0.022 with 20.
- **Picking the best epoch did not help.** On unseen patients, the last epoch scored slightly higher (0.639 against 0.634 with random splits).
- **The gap is as large as the differences between models.** With random splits, our four models were only 0.011–0.032 apart within a repeat.
- **Age and stage alone beat the average image model in all three cancers:**

| Test C-index, random splits | BLCA | HNSC | KIRC |
|---|---|---|---|
| Age + stage | **0.661** | **0.592** | **0.761** |
| Average image model | 0.613 | 0.579 | 0.710 |

**What this does not tell us**

- **Whether published rankings would change.** If every model gains equally from the picking, their order survives. In our pilot the apparent winner was also the winner on unseen patients in only 4 of 9 comparisons, but these models are so close that noise alone could explain that.
- **Whether published models lose to age and stage.** Ours were small, saw at most 64 patches per patient at low resolution, and ran for only 3 repeats. Stronger models may do better.

This is a feasibility check, not a publishable result.

## What comes next

1. **Check the data (done):** TCGA gene expression can be prepared for SurvPath and MoME. See [gonogo/README.md](gonogo/README.md).
2. **Agree the test plan (done):** [gonogo/PLAN.md](gonogo/PLAN.md) fixes the decision rule before any results exist.
3. **Run the go/no-go test:** ABMIL, SurvPath and MoME on BLCA and KIRC, comparing the usual best-epoch score with a separate test set. Baselines are age + stage and mean pooling, over at least 5 splits.

**Go** if rankings change consistently, or if complex models show no real gain over age and stage. **Otherwise, rethink** the direction. The exact rule, including what counts as unclear, is in the plan. Directions 1, 2 and 6 also have low-compute entry points.

## Using this repository

| Path | Contents |
|---|---|
| [TRENDS.md](TRENDS.md) | Full survey report: trends, ranked directions with links, venue advice, method and limits |
| [data/papers.csv](data/papers.csv) | All 4,618 papers with abstracts, links, themes and directions (about 9 MB) |
| [data/trends.csv](data/trends.csv) | Every theme share and direction count, by year and group |
| [scripts/papers.py](scripts/papers.py) | Search tool, and the single source of all tagging rules |
| [pilot/](pilot/) | Pilot code, results and [notes](pilot/README.md) |
| [gonogo/](gonogo/) | Test plan, data check and expression scripts |
| [reading_list.txt](reading_list.txt) | Eight key papers for the audit, in reading order |
| [Low-Compute Medical Imaging Trends.pdf](Low-Compute%20Medical%20Imaging%20Trends.pdf) | Separate report on low-budget research; its costs and scores are modelled estimates |
| [CLAUDE.md](CLAUDE.md) | Project context for AI coding assistants |
| [archive/](archive/) | The two earlier reports, replaced by TRENDS.md |

**Search the papers** (Python 3, nothing to install):

```bash
python3 scripts/papers.py search "conformal|abstention" --year 2026
python3 scripts/papers.py search "survival" --theme pathology --full
python3 scripts/papers.py trends    # after changing a rule: re-tags papers.csv and rebuilds trends.csv
```

**Reprint the pilot tables** from the saved results (needs numpy):

```bash
python3 pilot/code/an.py pilot
```

Retraining also needs PyTorch and the prepared features in `pilot/npz/` (about 259 MB). They are too large for this repository, so ask a team member for a copy. Commands are in the [pilot notes](pilot/README.md).

## How far to trust this

- **Themes come from keyword matching.** Trust large differences, not decimals.
- **Findings come from abstracts.** Read the full paper before citing or building on a claim.
- **Coverage has gaps.** WACV is not included, KDD is partial, A\* papers with no medical word in the title are missed, and 56 papers from 2026 have no abstract.
- **The direction ranking is a judgement**, not a measurement.
