# Thesis topic: where we are, and what we need from you

*Team of four undergraduates. Prepared 27 December 2026.*

## In short

We have **no confirmed research question yet**, and we have not started the main experiments. We need your advice on a few practical limits before we choose.

## What we have done

- Surveyed 4,618 medical imaging papers from A* conferences and MICCAI (2024–2026).
- Looked closely at survival prediction from pathology slides.
- Ran a small pilot (three cancers, small models): the best validation score was 0.022–0.033 higher than the test score of the same model. This effect is already well known.
- Checked several possible questions against earlier research.

## Ideas we checked

| Idea | Result |
|---|---|
| Does picking the best training epoch change model rankings? | Rejected: largely done |
| Do slides add information beyond age, sex, stage and grade? | Rejected: largely answered in 2020 |
| What is the smallest C-index difference public cohorts can detect? | Rejected: known statistics |
| Are published gains larger than chance? | Unsure: needs a statistician |
| Do papers compare models under different scoring rules? | Unsure: needs a check of real papers |
| Does a cheap correction method work for survival data? | Weak: mostly solved |
| Does a slide model still help at another hospital? | Open: needs hospital data |

The checks were done with an AI assistant and were limited: Google Scholar, Scopus and Web of Science were not searched. We have not verified the two highest-ranked directions from our survey: models that know when not to answer, and models that hold up at a new hospital or scanner.

## What we need from you

1. **Deadline:** when is the thesis due, and do you expect a paper submission?
2. **Type of work:** is an audit of published papers, with no model training, acceptable as a thesis?
3. **Data:** can we get hospital data with slides, stage, grade and follow-up? How long would approval take?
4. **Computing:** can we use a university GPU?
5. **Advice:** do you know a biostatistician who could meet us two or three times?
6. **Topic:** should we stay with survival prediction, or move to another area?

## What we will do with your answers

| If | Then |
|---|---|
| Hospital data are available | Study whether slide models still help in our local patients |
| Only public data, and an audit is acceptable | Test the fair-comparison idea on 15 papers first |
| Only public data, and you want a model | Check the two top survey directions before choosing |
