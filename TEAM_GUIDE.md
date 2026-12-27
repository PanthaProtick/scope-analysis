# Team guide: start here

*Updated 27 December 2026. For all four members. Full history: [PROJECT_LOG.md](PROJECT_LOG.md).*

**If you are going to code papers for the G3 check, do that before reading further.** This page shows the AI draft's result.

## Where we are

**We have no confirmed research question yet.** This is an independent project without a supervisor. Our goal is a paper we can publish.

| Idea | Result |
|---|---|
| Best-epoch reporting inflates survival scores | Not new |
| Scoring rules change model rankings (C1, G1) | Rejected |
| Slides add to age, sex, stage and grade (C3, G2) | Rejected |
| Published gains larger than chance (C2-R) | Weak; needs a biostatistician |
| Cheap bias correction for censored data (G4) | Close to reject |
| Smallest detectable difference (G5) | Rejected |
| Papers compare models under different rules (G3) | **Failed the AI draft test (1 of 15; needed 3).** Human check pending |
| Can readers tell how models were scored? | New thought, not checked, probably weak |
| Other directions in [TRENDS.md](TRENDS.md) | Novelty not checked |

## Not yet settled: the go/no-go test

Branch `gonogo-test-plan` holds an agreed test plan and code (`git show origin/gonogo-test-plan:gonogo/PLAN.md`). We found no results for it.

Its two main questions, whether rankings change and whether complex models beat age and stage, were later judged **not new enough to publish on their own**. The test could still be useful as practice with real models. Decide together before spending time on it.

## What to do next

| Order | Task | Who | Done when |
|---|---|---|---|
| 1 | Code IDs 3, 4, 5, 7 and 10 (they decide the G3 result) | Two members, separately | Two filled sheets |
| 2 | Search Google Scholar with the queries in the [G3 novelty check](opportunity/G3_NOVELTY_CHECK.md) | One member | Close papers listed |
| 3 | Meet: keep survival prediction or change direction | All | One choice written here |
| 4 | Check novelty of the chosen direction before any training | | A verdict |

**Stop rule:** if the two human codings also find fewer than 3 mixed papers, drop G3. Do not lower the limit afterwards.

## What to read (about one hour)

1. This page.
2. [PROJECT_LOG.md](PROJECT_LOG.md).
3. [Screening of the other gaps](opportunity/OTHER_GAPS_NOVELTY_SCREENING.md).
4. [TRENDS.md](TRENDS.md), the ranked directions.

`README.md` and `CLAUDE.md` still describe the first idea. Where an older report disagrees with a newer one, the newer one is right.

| Folder | Contents |
|---|---|
| `audit/` | Audit of the first idea and the pilot |
| `opportunity/` | Novelty checks, and the G3 test in `g3_pilot/` |
| `data/`, `scripts/` | Our 4,618 papers and the search tool |
| `pilot/` | The first small experiment |

## Search the papers

Python 3, nothing to install:

```bash
python3 scripts/papers.py search "survival" --theme pathology --full
```

On Windows, use `python` instead of `python3`.

## Rules

- **Check before you cite.** AI tools wrote most reports. Open the source and confirm the claim.
- **Say what you read.** "Abstract only" is fine. Pretending otherwise is not.
- **Preprints are not peer-reviewed.** Mark them.
- **No new model runs for a question until its plan is written down.**
- **Never commit hospital or patient data** to this repository.
- Work on a branch and open a pull request.
- Record your AI use. A venue may require it.
