# Project audit

*Independent audit, 26 December 2026. Commit audited: `9bdf8db`. Written for the two researchers on this project. No existing file was changed.*

## Bottom line

1. **The repository is honest and its numbers hold up.** The survey counts, the pilot tables and the clinical baseline all reproduce exactly.
2. **The proposed idea is not novel as stated.** Best-epoch optimism, its variation between methods and its effect on rankings were established in general by 2010–2018. See [NOVELTY_AUDIT.md](NOVELTY_AUDIT.md).
3. **The premise is only partly true.** Of 25 MICCAI survival papers checked, 4 report the best epoch on the scored fold, 9 use a separate test set, and 7 could not be resolved. MCAT, SurvPath and MMP score the last epoch.
4. **The pilot confirms the known effect and nothing more.** It cannot rank models, and two of its reported findings weaken on inspection. See [METHODOLOGY_AUDIT.md](METHODOLOGY_AUDIT.md).
5. **Recommendation: do not start the main study yet.** Make "does the slide add anything to a full clinical model?" the main question, with evaluation rules as a factor inside it. Begin with reading and a census, which need no GPU. See [RESEARCH_GAPS.md](RESEARCH_GAPS.md) and [FEASIBILITY_REPORT.md](FEASIBILITY_REPORT.md).

## Claims, classified

**Categories:** *Experimentally supported* (shown by data here and re-checked), *Literature supported* (shown by a source we opened), *Preliminary hypothesis*, *Unverified assumption*, *Potentially misleading* (may be true, but the wording or framing leads the reader wrong).

### Experimentally supported

| Claim | Source | Check |
|---|---|---|
| 4,618 papers; 1,136 → 1,506 → 1,976 a year | README, TRENDS | Exact match |
| All theme shares and direction counts | TRENDS, `trends.csv` | Re-ran `papers.py trends` on a copy: both output files were byte-identical |
| 37 of 1,920 abstracts from 2026 match the clinical-validation rule | README | Exact match. It counts keyword matches, not studies |
| Pilot cohorts of 383, 445 and 488 patients | README | Rebuilt from source: exact match. Deaths: 173, 204 and 165 |
| In the pilot, the best validation score exceeds the test score by 0.022–0.033 | README, pilot | Matches the saved results |
| The gap grows with the number of epochs tried | README | Matches: 0.001 (1), 0.010 (5), 0.022 (20) |
| Age + stage C-index of 0.661, 0.592 and 0.761 | README, pilot | Re-fitted with separate code: all 90 fits match to four decimals |

### Literature supported

| Claim | Source | Check |
|---|---|---|
| MoME reports the best validation epoch | README | Confirmed in the paper (section 3.2) and the code |
| SurvPath's clinical baseline uses age, sex and grade, not stage | reading list | Confirmed (arXiv v2, Table 3) |
| MMP uses site-separated splits | reading list | Confirmed |
| Splits should keep sites apart | reading list | Confirmed (Howard et al. 2021) |
| The calibration audit does not examine epoch choice | README, reading list | Confirmed from the full text |
| Findings quoted in TRENDS | TRENDS | All 62 links are in the corpus. We compared 11 quoted findings with the abstracts: no contradiction. The rest were not checked |

### Preliminary hypotheses

| Claim | Why it is not settled |
|---|---|
| Best-epoch reporting may change published rankings | No published model has been run. A close study in another field found the order unchanged |
| Complex models may not beat age and stage | Pilot models are small, untuned and use low-resolution features. Wulczyn et al. 2020 found the opposite for ten cancers combined |
| One epoch shared by all folds removes most of the bias | Found by us after the fact, in the same data |

### Unverified assumptions

| Claim | Problem |
|---|---|
| Evaluation is thinly covered, so it suits a small team | Rests on keyword counts from abstracts. The audit papers we found on arXiv lie outside the corpus |
| An audit needs little compute | True for the pilot. Not measured for published models |
| Direction ranking 1–11 | Stated as a judgement. No scoring sheet is saved, so it cannot be repeated |
| MICCAI reviewer percentages (58%, 50%, 44%, …) | Review text and coding are not in the repository. **Cannot be reproduced** |
| 1 irrelevant paper in a sample of 70; about 81,000 titles screened | No record kept |
| Costs and scores in the low-compute PDF | The report calls them modelled estimates |

### Potentially misleading

| Claim | Why | Suggested wording |
|---|---|---|
| "The closest existing work audits the *calibration* of these models, not how the epoch is chosen" | Leaves out prior work on exactly this problem, and the Jennings review | "The principle is established (Cawley & Talbot 2010; Tsamardinos et al. 2018). We found no measurement of its effect on rankings in this field" |
| "Our pilot found a measurable version of the problem" | Sounds like a discovery | "Our pilot reproduces a known bias in this setting" |
| "Hospitals kept apart", gap 0.028 against 0.022 | Two problems. The codes are not always hospitals. And **the whole increase comes from kidney cancer** (0.013 → 0.033); BLCA and HNSC did not change | Give results per cancer; say "tissue source sites" |
| "The apparent winner was also the winner on unseen patients in only 4 of 9" | Omits the site result (1 of 9), and that agreement is only 5 of 9 with no selection at all | Report all three |
| "Age and stage alone beat the average image model in all three cancers" | Compares with an average, at a weaker epoch. Against the best image model at the last epoch, HNSC is a tie | "…in two of three; tied in HNSC" |
| "The gap is as large as the differences between models" | Suggests rankings are wrong. An equal gap leaves the order unchanged | Add that only *unequal* gaps matter |
| "It is active": survival papers rose 18 → 27 → 35 | The corpus grew just as fast. The share was 1.6% → 1.8% → 1.8% | Report the share |
| "Fewer than half have a recorded death… so small choices can move the result" | True, but it applies equally to our own audit | Add the detection limit |

## File-by-file

| File | Assessment |
|---|---|
| `README.md` | Clear, with unusually good caveats. Fix the wording above |
| `CLAUDE.md` | Accurate, but **out of date**: it does not mention the pilot or the current lead, and says no direction is chosen |
| `TRENDS.md` | Sound within its stated limits. Best treated as a map, not as evidence of novelty |
| `reading_list.txt` | Good but incomplete. Add Jennings 2025, Tsamardinos 2018, Varma & Simon 2006, Wulczyn 2020 and Moon 2026. Point readers to section 5.2 of Cawley & Talbot |
| `scripts/papers.py` | Works and is deterministic. Note that `trends` overwrites the data files |
| `pilot/README.md` | Correct, but not enough to rebuild the pilot |
| `pilot/code/` | Does what it says. One small leak; see the methodology audit |
| Low-compute PDF | Skimmed only. Treat its scores and costs as opinion |

## What we did not check

- Most TRENDS findings, and every MICCAI review percentage.
- Whether the corpus is complete: papers were not re-collected from the venues.
- Published models: none was trained.
- A\* papers' reporting rules.
- Databases such as Scopus or Web of Science.

## Do next

1. Read the five closest papers in full, both of you, separately.
2. Correct the wording listed under "Potentially misleading".
3. Decide between the clinical and the methods question ([RESEARCH_GAPS.md](RESEARCH_GAPS.md)).
4. Change the pilot code to save patient-level risk. *This needs your approval: we changed no code.*
