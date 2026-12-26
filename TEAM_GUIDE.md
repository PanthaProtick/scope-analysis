# Team guide: start here

*Updated 26 December 2026. For all four members.*

## Where we are

**We have no confirmed research question yet.** Do not start training models.

| Stage | Task | Status |
|---|---|---|
| 1 | Survey the field | Done |
| 2 | Audit the first idea | Done |
| 3A | Compare other ideas | Done |
| 3B | Check novelty of the chosen idea | Done: **rejected** |
| 3B again | Check novelty of the second idea | **Next** |
| 4 | Feasibility, statistical power, protocol | Not started |
| 5 | Experiments | Not started |
| 6 | Writing and submission | Not started |

## Ideas so far

| Idea | Result | Why |
|---|---|---|
| Does picking the best training epoch inflate survival scores? | Rejected as a main project | The effect is long known, and a 2026 preprint tested it on similar data |
| Does a slide add information beyond age, sex, stage and grade? | Rejected | Largely answered by two 2020 studies |
| **How many published gains in slide-based survival prediction are larger than chance?** | **Candidate, not yet verified** | May also be rejected |
| Does the added value of slides hold in another hospital? | Open | Needs hospital data; public data are too small |

## What to read (about one hour)

1. This page.
2. [Stage 3B verdict](opportunity/NOVELTY_VERIFICATION_3B.md): the latest decision.
3. [Project audit](audit/PROJECT_AUDIT.md): what is true and what is overstated in our repository.
4. [Feasibility comparison](opportunity/FEASIBILITY_COMPARISON.md): the part on the second idea (C2).

**Older files are partly out of date.** Where they disagree with the Stage 3B verdict, the verdict is right. `README.md` and `CLAUDE.md` still describe the first idea.

| Folder | Contents |
|---|---|
| `audit/` | Stage 2: claims, methods, pilot problems, scripts that re-check the numbers |
| `opportunity/` | Stage 3: ideas, literature, evidence table (`NOVELTY_EVIDENCE_MATRIX.csv`) |
| `data/`, `scripts/` | Our 4,618 papers and the search tool |
| `pilot/` | The first small experiment |

## Tasks now

Write your name in the second column.

| Task | Who | Done when |
|---|---|---|
| Ask a supervisor: can we get hospital slides with stage, grade and follow-up? | | We have a yes or no |
| Find a biostatistician who can advise | | One agrees to meet |
| Check [Fu et al. 2020](https://doi.org/10.1038/s43018-020-0085-8): did they adjust for stage and grade together? How many cancers? | | A note with quotes and page numbers |
| Check [Wulczyn et al. 2020](https://doi.org/10.1371/journal.pone.0233678), Table S4 | | Same |

The last two confirm the rejection of the second idea. If they show something different, tell the team before anything else.

## Search the papers

Python 3, nothing to install:

```bash
python3 scripts/papers.py search "survival" --theme pathology --full
```

On Windows, use `python` instead of `python3`.

## Rules

- **Check before you cite.** AI tools wrote the reports. Open the source and confirm the claim.
- **Say what you read.** "Abstract only" is fine. Pretending otherwise is not.
- **Preprints are not peer-reviewed.** Mark them.
- **No new model runs for a question until its plan is written down.**
- **Never commit hospital or patient data** to this repository.
- Work on a branch and open a pull request.
- Record your AI use. A venue or university may require it.
