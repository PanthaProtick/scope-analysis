# Research opportunity landscape

> **Superseded in part.** Stage 3B rejected C3 as the main question. See [NOVELTY_VERIFICATION_3B.md](NOVELTY_VERIFICATION_3B.md). Scores and advice on C3 below predate that check.

*Stage 2, 26 December 2026. Written for the research team (four undergraduates). Prepared with AI assistance; every source needs a human reading before it is cited.*

**Read first:** [NEXT_STAGE_RECOMMENDATION.md](NEXT_STAGE_RECOMMENDATION.md) has the decision. This file shows the pool it came from.

## 1. What stage 1 established

All five audit files were present and used.

| Type | Point |
|---|---|
| Established | Survey counts and pilot results reproduce. Best-epoch optimism is a known effect |
| Weakness | Pilot saves no patient-level risks, has few repeats, and uses weak image models |
| Constraint | Statistical power and novelty limit us more than data or compute |
| Lead at the end of stage 1 | "Does the slide add anything to a full clinical baseline?" (called G2) |

**Two stage 1 conclusions are now out of date:**

- Stage 1 found no study of evaluation rules and rankings in TCGA survival work. **One exists.** Nguyen & Vafaee (November 2026) did it for omics.
- Stage 1 treated G2 as open. **It is partly answered.** PROGPATH (2025) reports gains over age, sex and stage. The question had to be narrowed.

## 2. The pool

Twelve ideas were searched. Eight went to closer study, marked C1–C8.

| ID | Problem | Why it matters | Already done | First verdict |
|---|---|---|---|---|
| **C1** | Checkpoint choice inflates survival scores (our original idea) | Misleading progress | Principle settled; tested on TCGA omics in 2026 | Likely closed |
| **C2** | Are published survival gains larger than chance? | Clinicians and authors build on them | Method exists for classification and segmentation | Open for survival |
| **C3** | What do slides tell us about prognosis beyond the pathologist's stage **and grade**? | Decides whether slide AI is worth adding | Answered for stage; for grade, one prostate study | Open for several cancers |
| **C4** | Do encoders pretrained on TCGA look better on TCGA? | Affects most benchmarks | Often warned about; no measurement found | Open, hard to isolate |
| **C5** | Do TCGA rankings hold in other cohorts? | Needed for real use | Partly done, with better data than ours | Weak for us |
| **C6** | Uncertainty and stable risk groups | Safety | Two close preprints in 2026 | Mostly closed |
| **C7** | Do multimodal models use every modality? | Fusion claims | Several probes in 2026 | Mostly closed |
| **C8** | Fairness of survival models | Equity | Shown for diagnosis (Nature Medicine 2024) | Subgroups too small |

**Set aside before closer study**

| Idea | Reason |
|---|---|
| Effect of the survival endpoint | Better as a factor inside C3 |
| Site identity as a shortcut | A required control in C3, not a project |
| Value of report text beyond stage | Done by Zhang et al. 2026 |
| Sample-size rules for survival models | Statistical theory already exists (Riley et al.) |

Sources for every row are in [NOVELTY_EVIDENCE_MATRIX.csv](NOVELTY_EVIDENCE_MATRIX.csv).

## 3. Skills available

Only names seen in this environment are listed.

| Need | Skill | Installed | Use |
|---|---|---|---|
| Literature review, fact-checking | `academic-research-skills:deep-research` | Yes | **Used here** |
| Screening papers with two reviewers | `academic-research-skills:sr-screener` | Yes | **Most useful next**, for C2 |
| Critical review of a plan | `academic-research-skills:academic-paper-reviewer` | Yes | Use on the protocol |
| Writing, checking citations | `academic-research-skills:academic-paper` | Yes | Later stage |
| Whole research-to-paper process | `academic-research-skills:academic-pipeline` | Yes | Not needed yet |
| Charts | `dataviz` | Yes | Results stage |
| Survival statistics | None found | No | **Largest gap.** Needs a statistician; written instructions cannot replace one |
| Computational pathology | None found | No | Covered by papers and public code |
| Funding analysis | None found | No | Covered by checking official pages |

No new installation is recommended.
