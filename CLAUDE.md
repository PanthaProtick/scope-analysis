# Medical image processing research: project context

## Goal
Survey A* conference and MICCAI papers on medical image processing (2024–2026), track the trends, and choose a research direction. The two surveys were merged into one on 2026-12-25. **No direction has been chosen yet.**

## Files
- `TRENDS.md`: the unified report, with trends (all, A*, MICCAI), 11 ranked directions with evidence links, venue advice, method and limits. Read this first.
- `data/papers.csv`: all 4,618 papers, one row each. About 9 MB: query it with the script, do not read it whole.
  - Columns: year, venue, group (`astar` or `miccai`), title, url, doi, award_level, author_topics, code_url, dataset_url, reviewer_scores, astar_rule, themes, directions, has_abstract, abstract.
  - award_level is filled only for some A* papers. author_topics, code_url, dataset_url and reviewer_scores exist only for MICCAI.
- `data/trends.csv`: long format (kind, name, group, measure, 2024, 2025, 2026). Theme shares and direction counts.
  - Groups: `all`, `astar`, `miccai`, `equal_weight` (mean of the two shares), `miccai_astar_rule` (MICCAI papers that pass the A* filter).
- `scripts/papers.py`: search tool, and the single source for all theme, direction and inclusion rules. Standard library only.
- `archive/`: the superseded separate reports and their trend tables. Do not use for new work.

## Commands
```
python3 scripts/papers.py search "conformal|abstention" --year 2026
python3 scripts/papers.py search "ultrasound" --group miccai --direction embodied --full
python3 scripts/papers.py trends    # after editing a rule or adding papers: re-tags papers.csv, rebuilds trends.csv
```
`TRENDS.md` is written by hand: if `trends` changes the numbers, update the report too.

## Scope decisions (keep these consistent)
- A* means ICORE2026 A*: CVPR, ICCV, ECCV, NeurIPS, ICML, ICLR, AAAI, IJCAI, ACM MM, KDD. MICCAI is ranked A.
- At the user's request both are in one dataset. Always report A* and MICCAI next to any combined figure, because the A* share of papers grew from 25% to 41%.
- A* inclusion: medical word in the title plus imaging evidence in the abstract. MICCAI was taken whole (no workshops); `astar_rule` = 1 marks the 69% that pass the A* filter.
- WACV is not covered. fMRI/EEG mind decoding and cryo-EM were set aside from the A* set.

## Key findings
- Papers per year: 1,136 → 1,506 → 1,976 (A* 280 → 479 → 811; MICCAI 856 → 1,027 → 1,165).
- Main shift, in both groups: from predicting masks and labels to language-based reasoning with evidence. VLM/MLLM 6.2% → 12.6% → 18.3% (2026: A* 25.6%, MICCAI 13.6%); reasoning 1.6% → 4.8% → 13.3%.
- Losing share: classification, self-supervised pretraining, semi/weak supervision. Mamba peaked in 2025. Segmentation is still the largest task (about 30% in both).
- Pathology is falling at A* venues (20.0% → 14.9%) but level at MICCAI. The pooled figure hides this.
- MICCAI is stronger in surgery, ultrasound, MRI, longitudinal imaging and registration; A* in VLMs, RL and pathology with omics.
- Central open problem: 2026 audits show models that sound right without using the image evidence.
- MICCAI reviewers most often raise unclear methods, generalisation, ablations and baselines.

## Ranked directions (a judgement; reasoning in TRENDS.md)
1. Knowing when not to answer: abstention and guarantees (few papers, low compute)
2. Models that hold up at a new hospital or scanner
3. Longitudinal imaging and prognosis
4. Reasoning that provably uses the image (most crowded)
5. Evaluation science and clinical validation (few papers, low compute)
6. Fairness and hidden subgroups (few papers, low compute)
7. Agents for full studies and long workflows
8. Opening up and editing foundation models
9. Ultrasound guidance and surgical robots
10. Reconstruction with physics and patient priors
11. Pathology combined with spatial omics

## Cautions
- Theme counts come from keyword matching: approximate, good for large differences only.
- "Grounding/evidence" growth is partly a change in writing style (17% of abstracts but under 4% of titles). Uncertainty doubled in MICCAI abstracts, but not in the authors' own topic labels.
- Direction counts: term in the title or at least twice in the abstract. An early version counted single mentions and was too high.
- MICCAI review text is not in the CSV. Weakness sections doubled in length from 2024 to 2026, so do not compare raw criticism rates across years.
- Findings come from abstracts. Read the full paper before citing or building on a claim.
- 56 papers from 2026 have no abstract (`has_abstract` = 0; 53 CVPR, 3 MICCAI); filter them out to reproduce the title-or-abstract shares.
- openaccess.thecvf.com and dblp.org refused scripted access. The conference virtual sites (e.g. cvpr.thecvf.com/virtual/2026/papers.html), Crossref and Semantic Scholar worked. MICCAI: papers.miccai.org, one page per paper, with reviews.

## Open questions for the user
- Available compute, data access and any clinical collaborator
- Preferred modality or task
- Target venue and deadline
