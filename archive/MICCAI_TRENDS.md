> **Superseded** on 25 December 2026 by [../TRENDS.md](../TRENDS.md), which covers both groups. Kept for the venue-specific detail. Numbers here are unchanged.

# MICCAI 2024–2026: trends and open directions

*Compiled 25 December 2026. Companion to [ASTAR_TRENDS.md](ASTAR_TRENDS.md), which covers the A\* conferences. Paper list: [data/papers.csv](../data/papers.csv). Trend numbers: [miccai_theme_trends.csv](miccai_theme_trends.csv).*

## Summary

- **Coverage:** all 3,048 main-conference papers on the official open-access site: 856 (2024), 1,027 (2025), 1,165 (2026). Workshops are not included. MICCAI is ranked A, not A\*, in ICORE2026, so it is kept in separate files.
- **Main shift:** the same as at the A\* venues, towards language-based reasoning with evidence, but slower. Vision-language models appear in 13.6% of 2026 papers, against 25.6% at A\* venues.
- **Different character:** MICCAI stays broader and closer to the clinic. Surgery, ultrasound, MRI and registration keep a larger share than at A\* venues, and reviewers press hardest on clarity, generalisation and evidence.
- **Main opening:** trust. Uncertainty is now mentioned in 15.2% of papers, but only 6 papers in 2026 centre on abstention or error guarantees, and only about 30 abstracts (under 3%) report a reader study, expert rating or prospective test.

## What is trending

Share of each year's papers that mention the theme in the title or abstract, using the same definitions as the A\* report.

| Theme | MICCAI 2024 → 2025 → 2026 | In title only | A\* 2026 | Reading |
|---|---|---|---|---|
| Grounding / hallucination / evidence | 2.5% → 2.7% → 16.5% | 0.7% → 0.7% → 3.7% | 18.2% | Jumped in 2026; much of it is wording |
| Reasoning / chain-of-thought | 1.3% → 4.0% → 10.2% | 0.2% → 1.0% → 3.2% | 17.9% | Clear rise, also in titles |
| Vision-language / multimodal LLMs | 5.1% → 9.1% → 13.6% | 2.6% → 4.7% → 5.5% | 25.6% | Rising, about half the A\* level |
| Uncertainty / calibration | 7.9% → 7.8% → 15.2% | 2.9% → 2.6% → 4.5% | 9.9% | Doubled in 2026; partly wording (see below) |
| Foundation models | 6.7% → 9.6% → 11.0% | 2.7% → 3.6% → 3.9% | 13.1% | Rising, slowing |
| 3D / volumetric | 18.3% → 17.0% → 23.2% | 7.5% → 6.0% → 10.2% | 19.5% | Rising |
| Robustness / domain shift | 10.2% → 9.5% → 13.5% | 2.9% → 4.6% → 4.1% | 11.2% | Rising |
| Longitudinal / disease progression | 3.6% → 4.5% → 5.9% | 2.1% → 1.4% → 2.7% | 3.8% | Rising, ahead of A* |
| Report generation | 2.1% → 3.4% → 5.4% | 1.2% → 2.0% → 2.7% | 9.5% | Rising from a low base |
| Agents / tool use | 1.5% → 2.4% → 3.6% | 0.1% → 0.8% → 2.6% | 4.1% | Small and growing |
| Reinforcement learning | 1.2% → 1.3% → 3.0% | 0.8% → 0.5% → 0.8% | 5.9% | Small, late arrival |
| Ultrasound | 7.1% → 6.3% → 9.3% | 5.8% → 4.9% → 6.5% | 5.3% | Rising |
| Surgery / endoscopy | 10.0% → 11.4% → 11.2% | 5.8% → 6.9% → 6.7% | 7.0% | Steady, a MICCAI strength |
| MRI | 17.6% → 20.9% → 17.6% | 7.8% → 7.0% → 8.0% | 14.2% | Steady, a MICCAI strength |
| Mamba / state-space | 2.0% → 4.6% → 3.6% | 1.5% → 3.0% → 2.6% | 3.3% | Peaked in 2025 |
| Diffusion / flow matching | 12.0% → 12.6% → 10.8% | 9.8% → 8.5% → 6.9% | 10.8% | Flat, falling in titles |
| Semi / weak supervision | 10.4% → 6.1% → 7.1% | 4.4% → 2.7% → 3.6% | 6.6% | Below its 2024 level |
| Segmentation (task) | 33.2% → 30.7% → 29.9% | 23.4% → 20.5% → 20.1% | 29.8% | Largest task, slipping |
| Classification / diagnosis (task) | 31.8% → 34.8% → 28.3% | 11.0% → 10.5% → 10.0% | 27.8% | Slipping |

**Check against the authors' own topic labels.** MICCAI authors pick topics for each paper, which does not depend on keywords.
- **Confirmed:** ultrasound 7.4% → 7.3% → 11.6%; image segmentation 27.3% → 25.9% → 25.2%. In 2026, 22.5% of authors chose the new "Multimodal Models / LLMs / VLMs" label.
- **Not confirmed:** uncertainty was chosen by 5.6% → 4.9% → 4.4%, and interpretability by 10.6% → 9.5% → 10.4%. More abstracts mention them, but not more papers are about them.
- The label list changes every year, so compare these loosely.

## What reviewers criticise

MICCAI publishes its reviews. Share of accepted 2026 papers where at least one reviewer raised the point under "weaknesses" (keyword match, approximate):

| Criticism | Papers |
|---|---|
| Unclear method or missing detail | 77% |
| Generalisation, external or multi-centre validation | 58% |
| Ablation study | 54% |
| Missing or weak baselines | 50% |
| Limited novelty | 44% |
| Statistics (significance tests, variance, cross-validation) | 36% |
| Computational cost | 36% |
| Clinical relevance or validation | 32% |

These are accepted papers only, so they show what reviewers ask for, not what causes rejection. Weakness sections also got longer (median 80 words in 2024, 153 in 2026), so growth over the years should not be read from raw counts. Allowing for length, clinical relevance and computational cost are raised clearly more often than in 2024.

**Practical use:** a submission with external data, a significance test, cost figures and a clear method section answers the most common complaints before they are made.

## Future directions, ranked for MICCAI

The order is a judgement. It weighs how well the gap is documented, how crowded it is, what reviewers ask for, and compute. "Papers" is 2024 → 2025 → 2026, counting papers with the term in the title or at least twice in the abstract.

| # | Direction | MICCAI papers | A\* papers | Crowding | Compute |
|---|---|---|---|---|---|
| 1 | Uncertainty that drives a decision: abstention and guarantees | 4 → 5 → 6 | 0 → 0 → 8 | **Low** | **Low** |
| 2 | Models that hold up at a new hospital or scanner | 6 → 11 → 20 (test-time adaptation) | 2 → 8 → 10 | Medium | **Low** to medium |
| 3 | Longitudinal imaging | 24 → 25 → 45 | 2 → 6 → 21 | Medium | Medium |
| 4 | Evaluation science and clinical validation | 10 → 11 → 27 (expert or prospective evaluation) | 5 → 4 → 10 | **Low** | **Low**, needs clinicians |
| 5 | 3D reasoning that provably uses the scan | 2 → 8 → 54 | 0 → 12 → 65 | High | Medium |
| 6 | Fairness of foundation models and agents | 12 → 11 → 10 | 5 → 4 → 6 | **Low** | **Low** |
| 7 | Agents for long imaging workflows | 0 → 10 → 23 | 0 → 3 → 24 | Medium | Medium |
| 8 | Ultrasound guidance and robotic scanning | 2 → 3 → 6 | 0 → 2 → 3 | **Low** | Needs hardware or simulator |
| 9 | Reconstruction with physics and patient priors | 20 → 27 → 29 (Gaussian/implicit) | 5 → 8 → 19 | Medium | Medium |
| 10 | Opening up foundation models with sparse features | 0 → 2 → 2 | 0 → 1 → 2 | **Low** | Medium |

### 1. Uncertainty that drives a decision
- **Gap:** many segmentation studies call a cross-validation ensemble a "deep ensemble". Real deep ensembles match its accuracy but are better calibrated and better at detecting failures: [Lost in the Folds](https://papers.miccai.org/miccai-2026/0594-Paper2355.html) (2026).
- **Build on:** guaranteed control of missed lesion voxels in 3D ([Conformal 3D Lesion Segmentation](https://papers.miccai.org/miccai-2026/0194-Paper2825.html) (2026)), tighter volume intervals ([Efficient Conformal Volumetry](https://papers.miccai.org/miccai-2026/0339-Paper2641.html) (2026)), masks that flag untrustworthy pixels ([Trustworthy Endoscopic Super-Resolution](https://papers.miccai.org/miccai-2026/1093-Paper3256.html) (2026)).
- **Work on:** guarantees per lesion or per patient instead of per voxel, under scanner change, and with useful coverage.

### 2. Models that hold up at a new hospital or scanner
- **Gap:** across 40 perturbation types, LoRA fine-tuning lost nearly twice as much performance as full fine-tuning: [MedFM-Robust](https://papers.miccai.org/miccai-2026/0633-Paper2490.html) (2026). At national scale, a high AUC hid a large false-positive burden in low-prevalence areas: [OphFM-bench](https://papers.miccai.org/miccai-2026/0094-Paper4580.html) (2026).
- **Build on:** test-time adaptation for 3D vessels ([Dynamic Collaborative Continual Test-Time](https://papers.miccai.org/miccai-2026/0320-Paper0111.html) (2026)) and for PET reconstruction ([PET-Adapter](https://papers.miccai.org/miccai-2026/0768-Paper1581.html) (2026)).
- **Why it ranks high:** generalisation is the most common substantive criticism from reviewers.

### 3. Longitudinal imaging
- **Gap:** 17 vision-language models systematically failed to recognise the direction of change and to quantify volume: [Time-Aware Multi-View MRI Benchmark](https://papers.miccai.org/miccai-2026/0476-Paper3355.html) (2026).
- **Build on:** clinician-verified lesion tracking, with a new benchmark ([Exploiting Longitudinal Context](https://papers.miccai.org/miccai-2026/0364-Paper3814.html) (2026)); irregular screening histories ([Dynamo](https://papers.miccai.org/miccai-2026/0401-Paper1911.html) (2026)); a patient's earlier scan as a prior for faster MRI ([L-TGVN](https://papers.miccai.org/miccai-2026/0602-Paper2497.html) (2026)).

### 4. Evaluation science and clinical validation
- **Gap:** only 27 of 1,162 abstracts in 2026 report a reader study, expert rating or prospective test, while reviewers raise clinical relevance or validation on about a third of papers. The number is growing, and some studies may be reported only inside the papers.
- **Examples:** a prospective cohort of 504 patients ([Hierarchical Multi-Video Multiple Instance](https://papers.miccai.org/miccai-2026/0463-Paper3381.html) (2026)) and a prospective validation with 12 clinicians ([PancCADx](https://papers.miccai.org/miccai-2026/0754-Paper1096.html) (2026)).
- **Good model to follow:** [When Brains Disagree](https://papers.miccai.org/miccai-2026/1155-Paper5073.html) (2026) shows that MRI-to-amyloid-PET synthesis is limited by biological ambiguity, not architecture, and that adding plasma biomarkers fixes it. Its reviewers scored it 6, 5 and 5 out of 6.
- **Work on:** controlled tests of whether a popular task is solvable at all; small, well-designed reader studies.

### 5. 3D reasoning that provably uses the scan
- **Gap:** eight 3D models averaged 34% on spatial questions, often below random: [CT-SpatialVQA](https://papers.miccai.org/miccai-2026/0595-Paper4615.html) (2026). In dermatology, attention to image tokens dropped by nearly half as the text prompt gave more diagnostic hints: [Better Said Than Seen](https://papers.miccai.org/miccai-2026/0097-Paper5540.html) (2026). Models also follow spurious artefacts: [Beyond Clean Test Sets](https://papers.miccai.org/miccai-2026/0098-Paper5420.html) (2026).
- **Watch out:** the most crowded direction here too. The least-served part is 3D spatial reasoning.

### 6. Fairness of foundation models and agents
- **Gap:** foundation models reproduced the bias profile of an ordinary supervised model in prenatal ultrasound: [Are Foundational Models Less Biased](https://papers.miccai.org/miccai-2026/0069-Paper4565.html) (2026). In chest X-ray agents, bias arises in tool use and routing and cannot be predicted from final answers: [DUCX](https://papers.miccai.org/miccai-2026/0319-Paper2160.html) (2026).
- **Work on:** audits of the process, not only the output; subgroups that metadata does not name.

### 7. Agents for long imaging workflows
- **Gap:** step-by-step tool-calling agents suffer cascading errors on long 3D/4D MRI workflows. Separating planning from execution, with local recovery, helped most on the longest chains: [BCER Agent](https://papers.miccai.org/miccai-2026/0090-Paper0902.html) (2026).

### 8. Ultrasound guidance and robotic scanning
- **State:** early but real. [From Scanning Guidelines to Action](https://papers.miccai.org/miccai-2026/0406-Paper2814.html) (2026) follows written guidelines and scans gallbladder, spine and kidney. [SurgVLA-Bench](https://papers.miccai.org/miccai-2026/1018-Paper1457.html) (2026) evaluates vision-language-action models for laparoscopic robots, and [OpenRC](https://papers.miccai.org/miccai-2026/0734-Paper5978.html) (2026) is an open-source robotic colonoscopy platform.

### 9. Reconstruction with physics and patient priors
- **State:** steady. [Gabor Primitives](https://papers.miccai.org/miccai-2026/0413-Paper0972.html) (2026) fixes a high-frequency limit of Gaussian primitives for cardiac MRI.
- **Work on:** adapting to real clinical data without retraining, as PET-Adapter does.

### 10. Opening up foundation models with sparse features
- **State:** very early. [Sparse Autoencoders for Interpretable](https://papers.miccai.org/miccai-2026/0976-Paper4497.html) (2026) recovered up to 87.8% of downstream performance from only 10 features.
- **Work on:** using these features to find and fix failures, not only to describe the model.

## MICCAI or an A\* venue?

- **Suits MICCAI better:** surgery, ultrasound, MRI, longitudinal studies, and registration (34 papers in 2026, against 10 at A\* venues).
- **Suits A\* venues better:** general vision-language methods and reinforcement learning. Pathology with omics is growing there (7 → 13 → 30) but flat at MICCAI (8 → 12 → 13).
- **Open in both:** abstention and guarantees, fairness, and evaluation. These are the safest low-compute starting points.

## How this was done

- **Source:** every paper page on papers.miccai.org: abstract, author topics, code and data links, reviews. No relevance filter was needed.
- **Checks:** abstract length is the same each year (median about 180 words), so longer abstracts do not explain the trends. There are no duplicate titles, and no paper shares a title with the A\* dataset.

### Limits
- Themes come from keyword matching. Trust large differences, not decimals. Writing style changed in 2026 ("baselines" went from 22 to 232 papers), which inflates words such as "grounded", "evidence" and "reliable".
- Direction counts use a stricter rule, so they miss papers that name the idea only once. Two rows count any mention instead: clinical validation (a few matches are false) and sparse features.
- Findings are taken from abstracts. **Read the full paper before citing it.**
- Three 2026 papers have no abstract on the site and are left out of the shares.
