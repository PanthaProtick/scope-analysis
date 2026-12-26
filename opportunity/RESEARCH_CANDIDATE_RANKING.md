# Research candidate ranking

> **Superseded in part.** Stage 3B rejected C3 as the main question. See [NOVELTY_VERIFICATION_3B.md](NOVELTY_VERIFICATION_3B.md). Scores and advice on C3 below predate that check.

*Stage 2, 26 December 2026. Scores run from 1 (poor) to 5 (strong). They are judgements by one assessor. Treat differences under about 0.4 as ties.*

## Result

| Rank | Candidate | Weighted score | Decision |
|---|---|---|---|
| **1** | **C3: prognosis beyond stage and grade** | **3.6** | **REVISE** |
| **2** | **C2: are published gains real?** | **3.3** | **REVISE** |
| 3 | C5: transfer to other cohorts | 2.9 | Reject alone; use inside C3 |
| 4 | C4: pretraining overlap | 2.7 | **REJECT** for now |
| 5 | C1: our original idea | 2.7 | **REJECT** as a stand-alone project |

C3 and C2 are close. C3 ranks first for significance, C2 for feasibility.

## Scores

| Criterion | Weight | C3 | C2 | C5 | C4 | C1 |
|---|---|---|---|---|---|---|
| Novelty and originality | 20% | 3 | 2 | 2 | 3 | 1 |
| Scientific significance | 20% | 4 | 3 | 4 | 3 | 3 |
| Methodological strength | 15% | 4 | 4 | 2 | 2 | 4 |
| Feasibility for four people | 15% | 3 | 5 | 3 | 3 | 4 |
| Academic and clinical impact | 10% | 4 | 2 | 3 | 2 | 2 |
| Reproducibility and reuse | 10% | 4 | 4 | 3 | 3 | 3 |
| Funding and collaboration | 5% | 3 | 2 | 3 | 2 | 2 |
| Publication suitability | 5% | 4 | 4 | 3 | 3 | 2 |
| **Weighted total** | | **3.60** | **3.25** | **2.85** | **2.70** | **2.70** |

**Rule applied:** no candidate with an unresolved novelty claim scores above 3 for novelty.

## Why

**C3**
- *Novelty 3:* the gap is named by other authors, but not fully checked by us.
- *Significance 4:* it asks what the models have learned. Not 5, because the data are retrospective.
- *Method 4:* a standard, well-understood design. **Falls to 2 without a statistician.**
- *Feasibility 3:* data and compute are fine; expertise is not yet in place.
- *Uncertainty:* high for novelty, medium elsewhere.

**C2**
- *Novelty 2:* the approach exists for other tasks.
- *Feasibility 5:* needs no GPU and suits four people.
- *Impact 2:* helps researchers, not patients directly.
- *Uncertainty:* depends on how much papers report.

**C5:** Gustafsson et al. have over 5,400 patients. CPTAC has too few deaths.

**C4:** interesting, but the design cannot isolate the cause.

**C1:** the central test was published in November 2026 with omics data, and the ranking barely moved.

## Hard rejection rules

| Rule | Triggered by |
|---|---|
| Central claim already demonstrated | C1, C6, and C7 in large part |
| Design cannot answer the question | C4, C8 |
| Data cannot support the claim | C5 as a stand-alone project, C8 |

## Does the order depend on the weights?

- If novelty fell to 2 for C3, its score would be 3.4, still first by a margin that counts as a tie.
- If C3's method fell to 2 because no statistician is found, its score would be 3.3, **level with C2**.
- C1 stays at or near the bottom unless novelty is ignored.
