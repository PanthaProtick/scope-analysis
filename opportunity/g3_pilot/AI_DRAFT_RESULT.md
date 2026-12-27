# G3 pilot: result of the AI draft coding

*27 December 2026. Written for the four team members. This is an AI draft, not the two-person coding the plan requires. **Coders A and B should finish their own sheets before reading it.***

## Result: G3 does not pass

| Verdict | Papers of 15 |
|---|---|
| Mixed rules | **1** |
| Same rules | 3 |
| Cannot tell | **11** |

The rule fixed beforehand was: fewer than 3 "Mixed rules" means G3 stops. **On this draft, G3 as worded should stop.** Two more mixed papers would be needed, and only one other (ID 7) looks close.

This does not show that the other papers are fair. In 11 of 15, the paper and its public code do not say enough to judge.

## Which epoch is the paper's own model scored at?

| Rule | Papers |
|---|---|
| Best epoch on the same patients | 3 (IDs 3, 11, 14) |
| Last epoch | 3 (IDs 4, 5, 10) |
| Chosen on validation, scored on a separate test set | 3 (IDs 1, 6, 8) |
| Unclear | 6 (IDs 2, 7, 9, 12, 13, 15) |

Three different rules are in use, so numbers copied from one of these papers into another can easily mislead.

## The one mixed case

**PG-MLIF (ID 4).** Its Table 1 gives the DOF model 0.715, 0.716 and 0.788, with standard deviations matching [the DOF paper](https://arxiv.org/abs/2107.00648) exactly. DOF tested 176 patients who also had radiology scans; PG-MLIF describes 769 patients. We found no statement that the numbers were copied. Three values in its Table 2 also match [Pathomic Fusion](https://arxiv.org/abs/1912.08937).

Treat this as a likely explanation, not an accusation. Contact the authors before naming the paper in print.

## What to do now

1. **Coders A and B check it.** At minimum, code IDs 3, 4, 5, 7 and 10 without looking at the AI sheet. These decide the result.
2. **If they agree, stop G3 as worded.** Do not lower the limit of 3 now that the result is known.
3. **A different question has appeared:** how often can a reader tell how slide survival models were scored? In this draft the answer was "no" for 11 of 15 papers (73%, rough 95% interval 48–89%).

**Point 3 is a new idea, not a rescue of G3.** It came from looking at these papers, so it needs a fresh sample and its own novelty check. Its weak point is clear: Jennings et al. (2026) already found poor reporting in 48 related studies, and a 2026 review counted missing details in 50 veterinary pathology papers.

## Limits

- One AI assistant, one pass. No second coder, so no agreement figure.
- IDs 13 and 14 (ACM) were blocked. The next two reserve papers from the draw replaced them: ProtoSurv and SlotSPE.
- The appendix of ID 9 and the supplement of ID 15 were not read. They could change "Cannot tell" to another verdict.
- Copied numbers were searched for in ten source papers only. Others may be missed.
- Public code may differ from the code behind the paper.
- "Same rules" for ID 3 rests on the phrase "unified protocol" and is weak.

Evidence for every answer is in [coder_AI_draft.xlsx](coder_AI_draft.xlsx).
