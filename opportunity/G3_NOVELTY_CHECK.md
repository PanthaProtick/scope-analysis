# G3: has anyone done this audit already?

*27 December 2026. Written for the four team members. One AI assessor, one pass. No experiment was run.*

**Question checked:** has anyone counted how often slide-based survival papers compare models scored under different rules?

## Verdict: still open, but the idea is not new

- **We found no such count for slide survival papers.**
- **The same idea already exists in other fields.** We can claim new evidence about our field, not a new kind of study.
- **Two databases are still unsearched** (Google Scholar and Scopus). Until then, do not write that the gap is confirmed.

## Closest work

| Work | How much was read | What it does | What it leaves for us |
|---|---|---|---|
| [How Wrong Is a Copied Baseline?](https://github.com/SuuTTT/honest-ts-bench) (Su, submitted to ICASSP 2027) | Repository page only | **Same idea in time-series forecasting.** Re-runs 12 models on six data sets under one protocol and checks published reference values | Another field. It re-runs models; the page describes no count of papers |
| [Classical baselines in topology optimization, 2026](https://arxiv.org/abs/2610.16051) (preprint) | Abstract and passages | Same type of audit in engineering: 28 speed claims coded against fixed rules | Another field |
| [Nguyen & Vafaee 2026](https://doi.org/10.64898/2026.11.05.764739) (preprint) | Main text, earlier | Shows that scoring only one model favourably moves the gap by 0.027–0.049. Looks at 12 selected omics studies | A count for slide papers, chosen without hand-picking |
| [Calibration audit 2026](https://arxiv.org/abs/2604.04239) (preprint) | Text searched by keyword | Audits 11 slide-plus-gene survival models, for calibration | We found nothing in it on copied baselines or scored epochs |
| [Jennings et al. 2026](https://doi.org/10.1177/11769351261434523) | Passages, earlier | Reviews 48 slide-plus-omics studies for risk of bias | We found no count of copied or mismatched baselines |
| [Veterinary pathology review 2026](https://doi.org/10.1177/03009858261459452) | Abstract | Counts missing details in 50 deep learning papers | Reporting only, not fairness of comparisons |

## What this means for us

1. **Cite the forecasting audit openly.** A reviewer who finds it before we mention it will doubt the rest.
2. **Our claim must be narrow:** "To our knowledge, the first count of mixed scoring rules in slide-based survival prediction." Never "the first audit of copied baselines".
3. **A count alone may look thin.** The forecasting audit also re-ran models. If the 15-paper pilot passes, plan to re-run two or three models under both rules, to show how much the results change.
4. **Two human coders are essential.** In the topology audit, language models counted 8 problem claims and the authors counted 11. The count depended on who judged.

## What two members should do next

Search Google Scholar, and Scopus if you can get access. For each query, read the first 30 titles and save anything close.

```
"survival prediction" "whole slide" baselines reproducibility audit
"computational pathology" "copied" OR "reported in the original" baselines comparison audit
"multiple instance learning" pathology "fair comparison" re-evaluation survival
"concordance index" "checkpoint selection" pathology survival
"How Wrong Is a Copied Baseline"
```

Also open the "Cited by" list of Jennings et al. 2026 and SurvPath (CVPR 2024), and look for the words *audit*, *reproducibility* and *re-evaluation*.

**Stop G3 if** you find a paper that already counts mixed scoring rules or copied baselines in slide survival prediction.

## Limits

- Searched: OpenAlex, Europe PMC and general web search. Papers citing Jennings, the calibration audit, SurvPath, MCAT, SurvBoard, Christodoulou and Nguyen were filtered by title words; for MCAT only the first 300 of 681 were seen.
- A 2025 systematic review of multiple instance learning ([Information Fusion](https://doi.org/10.1016/j.inffus.2025.103027)) and a 2026 review of multimodal colorectal cancer models ([link](https://doi.org/10.1016/j.intonc.2026.100102)) could not be opened. **Check both by hand.**
- The forecasting paper itself was not found, only its code repository.
- Finding no paper is not proof that none exists.

*AI disclosure: searching, reading and drafting were done by an AI assistant.*
