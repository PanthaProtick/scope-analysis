# Project log: what was done, by whom, and why

*Written 27 December 2026 from the git history, file dates and the reports. For the current status only, read [TEAM_GUIDE.md](TEAM_GUIDE.md).*

**If you are going to code papers for the G3 check, do that first.** Session 6 reveals the answers of the AI draft.

"Committed by" is the name in git. An AI assistant did much of the searching, reading, coding and drafting; the team should check claims before relying on them.

## Timeline at a glance

| Session | Date | Committed by | What happened | In git? |
|---|---|---|---|---|
| 1 | up to 26 Dec | PanthaProtick | Survey of 4,618 papers, pilot experiment | `main` |
| 2 | 26 Dec | PanthaProtick | Go/no-go test plan and code | Branch `gonogo-test-plan` |
| 3 | 26 Dec, night | Md. Fazle Rabbi | Audit of the idea, compared other ideas, rejected two | Branch `mugdho1.0_…` |
| 4 | 27 Dec | Not committed yet | Checked "are published gains real?" (C2) | **No** |
| 5 | 27 Dec | Not committed yet | Screened four more gaps (G1, G3, G4, G5) | **No** |
| 6 | 27 Dec | Not committed yet | Tested G3 on 15 papers | **No** |

## Session 1: survey and pilot

- Surveyed papers from A* conferences and MICCAI, 2024–2026. Report: [TRENDS.md](TRENDS.md), 11 ranked directions.
- Chose to look at **how slide-based cancer survival models are evaluated**.
- Pilot ([pilot/](pilot/)): small models, three cancers. Reporting the best epoch on the same patients raised the score by 0.022–0.033 C-index. It is a feasibility check, not a publishable result.

## Session 2: the go/no-go test

On branch `gonogo-test-plan`, files in `gonogo/`. Read the plan without switching branch:

```bash
git show origin/gonogo-test-plan:gonogo/PLAN.md
```

- **Question:** do conclusions change when models are scored on patients who played no part in choosing the epoch? Do complex models beat age and stage?
- **Plan:** ABMIL, SurvPath and MoME on two cancers (BLCA, KIRC), 200 runs on Colab. The decision rule was fixed before any results.
- **Data check done:** gene expression can be prepared, and both models train on it.
- **State:** code is written. **We found no results in the repository.** Ask whether any runs exist outside it.

Sessions 3 to 6 did not take this plan into account. It was noticed only at the end of session 6.

## Session 3: audit and first rejections

| Question | Result | Main reason | Report |
|---|---|---|---|
| Is "best epoch inflates scores" new? | No | Known since 2006–2018 | [Novelty audit](audit/NOVELTY_AUDIT.md) |
| Are the pilot numbers correct? | Yes, with one small leak and limits | Reproduced from saved results | [Methodology audit](audit/METHODOLOGY_AUDIT.md) |
| C1: do selection rules change survival rankings? | Rejected | A 2026 preprint tested it on omics data | [Gap validation](opportunity/RESEARCH_GAP_VALIDATION.md) |
| C3: do slides add to age, sex, stage and grade? | Rejected | Largely answered by two 2020 studies | [Stage 3B](opportunity/NOVELTY_VERIFICATION_3B.md) |
| C4–C8 | Set aside (lighter check) | Already done, or not testable with public data | [Gap validation](opportunity/RESEARCH_GAP_VALIDATION.md) |

## Session 4: "are published gains larger than chance?" (C2)

- **Revised, then narrowed (C2-R).** The closest preprint (Nguyen & Vafaee 2026) largely covers the first half. [Verification](opportunity/NOVELTY_VERIFICATION_3C.md), [full-text audit](opportunity/GATE1_NGUYEN_VAFAEE_AUDIT.md).
- What is left needs a biostatistician. A [consultation brief](opportunity/GATE2_BIOSTATISTICIAN_BRIEF.md) was written and, as far as we know, not sent.

## Session 5: four more gaps

[Screening report](opportunity/OTHER_GAPS_NOVELTY_SCREENING.md).

| Gap | Result |
|---|---|
| G1: do scoring rules change rankings? | Rejected |
| G3: are comparisons across papers fair? | Revise; chosen for a test because it was cheapest to check |
| G4: cheap bias correction for censored data | Revise, close to reject |
| G5: smallest detectable C-index difference | Rejected as a separate project |

Also decided: this is an **independent project with no supervisor**, and the goal is a **publication**. A [supervisor meeting note](opportunity/SUPERVISOR_MEETING_BRIEF.md) written before that was known is no longer needed.

## Session 6: testing G3

1. **Novelty check:** no count for slide survival papers found; the same idea exists in other fields. Google Scholar blocked automated search. [Report](opportunity/G3_NOVELTY_CHECK.md).
2. **Sampling:** 15 papers drawn by lottery from 61 eligible ones ([frame.csv](opportunity/g3_pilot/frame.csv), [sample.py](opportunity/g3_pilot/sample.py)).
3. **Rule fixed before looking:** fewer than 3 papers with mixed scoring rules means G3 stops.
4. **AI draft coding:** 1 mixed, 3 same, 11 cannot tell. **G3 does not pass on this draft.** [Result](opportunity/g3_pilot/AI_DRAFT_RESULT.md), [evidence](opportunity/g3_pilot/coder_AI_draft.xlsx).
5. **Still to do:** two people code independently ([coder_A](opportunity/g3_pilot/coder_A.xlsx), [coder_B](opportunity/g3_pilot/coder_B.xlsx)).

## What we learned

- Questions about *how survival models are evaluated* keep hitting the same wall: the principle is old, and 2026 papers have supplied much of the evidence.
- Many slide survival papers do not say how they were scored (11 of 15 in the AI draft). That is an observation, not yet a research question.
- "We found nothing" is not proof that nothing exists. Scopus, Web of Science and Google Scholar were never searched properly.

## Open questions for the team

1. Were any go/no-go runs done?
2. Do we still run that test, knowing its two main questions were rejected as new contributions?
3. Do we stay with survival prediction or move to another direction?
4. What computing can we use?
5. What is our own deadline for choosing?
