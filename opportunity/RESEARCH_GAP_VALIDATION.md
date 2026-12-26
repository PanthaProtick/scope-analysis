# Research gap validation

> **Superseded in part.** Stage 3B rejected C3 as the main question. See [NOVELTY_VERIFICATION_3B.md](NOVELTY_VERIFICATION_3B.md). Scores and advice on C3 below predate that check.

*Stage 2, 26 December 2026. Each proposed gap was treated as false until evidence supported it. Sources: [DEEP_LITERATURE_REVIEW.md](DEEP_LITERATURE_REVIEW.md).*

| ID | Claimed gap | Verdict | Deciding evidence |
|---|---|---|---|
| C1 | Nobody has tested whether selection rules change survival rankings | **Rejected** | Nguyen & Vafaee 2026 did, on TCGA omics |
| C2 | Nobody has tested whether survival gains exceed chance | **Supported, moderate confidence** | Christodoulou covers other tasks; Jennings gives no numbers |
| C3 (stage 1 version) | Slides have not been tested against clinical data | **Rejected** | Wulczyn 2020, PROGPATH 2025 |
| **C3 (narrowed)** | **No neutral, multi-cancer test against stage *and* grade with external data** | **Rejected in stage 3B** | Wulczyn 2020 and Fu 2020 cover many cancers with grade; see [NOVELTY_VERIFICATION_3B.md](NOVELTY_VERIFICATION_3B.md) |
| C4 | The effect of pretraining overlap is unmeasured | **Supported, but not answerable by us** | Encoders differ in too many ways |
| C5 | Transfer of survival models is untested | **Rejected** | Gustafsson 2026, PROGPATH 2025 |
| C6 | No uncertainty methods for slide survival | **Rejected** | Hong 2026, Manandhar 2026 |
| C7 | Unknown whether modalities interact | **Mostly rejected** | Swift 2026, Zhang 2026 |
| C8 | Survival fairness is unstudied | **Not verified; not testable** | Too few deaths per subgroup |

## Stress test of the lead gap (C3)

**What supports it**
- The authors of a close 2026 study name the missing comparison themselves.
- GD-MIL says that whether slides carry signal beyond grade "remains unsettled".
- Published results conflict, and the external gain in PROGPATH is only 0.012.
- Two targeted searches for a multi-cancer study found none.

**What weakens it**
- **Pathologists may not find it surprising.** Many single-cancer papers already report multivariable models that include grade. We did not collect these systematically. *This is the biggest hole in our case.*
- Zhang et al. could add the missing arm quickly.
- PROGPATH's supplement was not read. It might include grade.
- Grade is not one thing. Systems differ by cancer, and pathologists disagree.

**What would close the gap**
- A paper with four or more cancers, stage and grade in the baseline, and a confidence interval on the gain.

## Stress test of the second gap (C2)

**What supports it**
- The existing method was built for other metrics.
- The field reports means and standard deviations over five folds, usually without tests.

**What weakens it**
- Reviewers may call it an application of a known method.
- Paired comparisons need patient-level results, which papers rarely share. MCAT's repository is an exception.
- Sanchez et al. 2025 ([underspecification in superiority claims](https://arxiv.org/abs/2511.02453)) was not read and may overlap.

## Checks still required

| Check | Who | Closes |
|---|---|---|
| Read PROGPATH and its supplement, GD-MIL, Zhang, Wulczyn, Nguyen & Vafaee in full | Two members each, independently | Main novelty risk |
| Search "independent of grade" for each of the nine cancers | Four members, split | Biggest hole in C3 |
| Search Scopus or Web of Science through the university library | One member | Coverage |
| Ask one pathologist: "Would this surprise you?" | Team | Significance |
