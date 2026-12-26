# Medical image processing, 2024–2026: trends and open directions

*A\* conferences and MICCAI in one report. Compiled 25 December 2026. Papers: [data/papers.csv](data/papers.csv). Numbers: [data/trends.csv](data/trends.csv). Search both sets with `scripts/papers.py`.*

*This replaces the separate A\* and MICCAI reports, which are kept in [archive/](archive/).*

## Summary

- **Coverage:** 4,618 papers: 1,570 from ten A\* conferences and 3,048 from MICCAI (ranked A). Per year: 1,136 (2024), 1,506 (2025), 1,976 (2026).
- **Main shift:** from **"predict a mask or label"** to **"reason about the image in language, and show the evidence"**. Vision-language models went from 6.2% → 12.6% → 18.3% of papers, and reasoning from 1.6% → 4.8% → 13.3%. Both groups moved the same way; A\* venues are ahead.
- **Main problem:** the strongest 2026 papers show that these systems often do not use the image the way they claim to. The gap between fluent output and verified evidence is the main opening for new research.
- **Best starting points with little compute:** knowing when not to answer, evaluation and clinical validation, and fairness. All three are thinly covered in both groups.
- **Still the largest task:** segmentation, in about 30% of papers in both groups.

## What is trending

Share of each year's papers that mention the theme in the title or abstract, 2024 → 2025 → 2026. Papers can carry several themes.

| Theme | All papers | A\* | MICCAI | Reading |
|---|---|---|---|---|
| Vision-language / multimodal LLMs | 6.2% → 12.6% → 18.3% | 9.3% → 20.3% → 25.6% | 5.1% → 9.1% → 13.6% | Rising fast; MICCAI is at about half the A\* level |
| Grounding / hallucination / evidence | 2.5% → 4.1% → 17.2% | 2.5% → 7.1% → 18.2% | 2.5% → 2.7% → 16.5% | Real, but inflated by wording: under 4% of titles |
| Reasoning / chain-of-thought | 1.6% → 4.8% → 13.3% | 2.5% → 6.7% → 17.9% | 1.3% → 4.0% → 10.2% | Clear rise, also in titles |
| Uncertainty / calibration | 7.4% → 7.8% → 13.1% | 5.7% → 7.7% → 9.9% | 7.9% → 7.8% → 15.2% | Rising; at MICCAI partly wording (see below) |
| Robustness / domain shift | 9.7% → 9.6% → 12.6% | 8.2% → 9.6% → 11.2% | 10.2% → 9.5% → 13.5% | Rising |
| Foundation models | 6.9% → 10.6% → 11.8% | 7.5% → 12.5% → 13.1% | 6.7% → 9.6% → 11.0% | Rising, now slowing |
| Diffusion / flow matching | 11.0% → 11.8% → 10.8% | 7.9% → 10.2% → 10.8% | 12.0% → 12.6% → 10.8% | Mature; level overall |
| Report generation | 3.8% → 4.4% → 7.0% | 8.9% → 6.5% → 9.5% | 2.1% → 3.4% → 5.4% | Rising |
| Longitudinal / disease progression | 3.2% → 3.6% → 5.1% | 1.8% → 1.7% → 3.8% | 3.6% → 4.5% → 5.9% | Rising; stronger at MICCAI |
| Reinforcement learning | 1.0% → 1.6% → 4.2% | 0.4% → 2.3% → 5.9% | 1.2% → 1.3% → 3.0% | Rising; mostly A\* |
| Agents / tool use | 1.4% → 2.7% → 3.8% | 1.1% → 3.1% → 4.1% | 1.5% → 2.4% → 3.6% | Small and growing in both |
| Spatial omics / genomics | 2.2% → 3.0% → 3.9% | 2.5% → 3.3% → 5.7% | 2.1% → 2.8% → 2.7% | Rising, mostly at A\* |
| Mamba / state-space | 1.7% → 4.9% → 3.5% | 0.7% → 5.6% → 3.3% | 2.0% → 4.6% → 3.6% | **Peaked in 2025** in both |
| Self-supervised pretraining | 11.9% → 12.5% → 9.7% | 15.4% → 14.6% → 10.2% | 10.7% → 11.5% → 9.5% | Declining, mostly at A\* |
| Semi / weak supervision | 10.4% → 6.9% → 6.9% | 10.4% → 8.6% → 6.6% | 10.4% → 6.1% → 7.1% | Below its 2024 level in both |
| Segmentation (task) | 33.3% → 31.9% → 29.8% | 33.6% → 34.4% → 29.8% | 33.2% → 30.7% → 29.9% | Largest task, slipping |
| Classification / diagnosis (task) | 33.3% → 34.5% → 28.1% | 37.9% → 33.8% → 27.8% | 31.8% → 34.8% → 28.3% | Declining |

**Imaging types**

| Type | All papers | A\* | MICCAI | Reading |
|---|---|---|---|---|
| MRI | 16.4% → 18.2% → 16.3% | 12.5% → 12.3% → 14.2% | 17.6% → 20.9% → 17.6% | Level; stronger at MICCAI |
| CT | 12.4% → 14.5% → 14.4% | 12.5% → 12.5% → 14.5% | 12.4% → 15.5% → 14.4% | Slightly up |
| Pathology | 11.5% → 10.3% → 11.1% | 20.0% → 17.5% → 14.9% | 8.8% → 6.9% → 8.7% | Losing share at A\* venues, level at MICCAI |
| Surgery / endoscopy | 9.2% → 10.2% → 9.5% | 6.4% → 7.7% → 7.0% | 10.0% → 11.4% → 11.2% | Level; a MICCAI strength |
| X-ray | 8.9% → 8.6% → 7.9% | 14.3% → 11.7% → 10.9% | 7.1% → 7.2% → 5.9% | Slipping, mostly at A\* |
| Ultrasound | 6.4% → 6.0% → 7.7% | 4.3% → 5.2% → 5.3% | 7.1% → 6.3% → 9.3% | Rising at MICCAI |

**Do the combined trends hold?** Two things could distort them, and neither changes the direction of the main trends:
- **The mix changes.** A\* papers grew from 25% to 41% of the set. Weighting both groups equally gives the same picture: vision-language models 7.2% → 14.7% → 19.6%, segmentation 33.4% → 32.6% → 29.8%. **Pathology is the exception:** it looks level when pooled, but it is falling at A\* venues.
- **The two sets were collected differently.** A\* papers passed a relevance filter; MICCAI was taken whole. Of the MICCAI papers, 69% would pass the same filter, and on those alone vision-language models go 5.7% → 10.6% → 16.8% and reasoning 1.5% → 3.9% → 11.2%.

**Check against MICCAI's own topic labels**, which authors choose themselves:
- **Confirmed:** ultrasound 7.4% → 7.3% → 11.6%; image segmentation 27.3% → 25.9% → 25.2%. In 2026, 22.5% of authors chose the new "Multimodal Models / LLMs / VLMs" label.
- **Not confirmed:** uncertainty was chosen by 5.6% → 4.9% → 4.4%. More abstracts mention it, but not more papers are about it.
- The label list changes every year, so compare these loosely.

## Future directions, ranked

The order is the average of the two earlier venue rankings, with ties going to the less crowded direction. Pathology with omics was ranked only for A\*, so it comes last. Those rankings are a judgement: they weigh how well the gap is documented, how crowded it is, and the compute needed. Paper counts are 2024 → 2025 → 2026 and approximate (term in the title or at least twice in the abstract).

| # | Direction | All papers | A\* | MICCAI | Crowding | Compute |
|---|---|---|---|---|---|---|
| 1 | Knowing when not to answer: abstention and guarantees | 4 → 5 → 14 | 0 → 0 → 8 | 4 → 5 → 6 | **Low** | **Low** |
| 2 | Models that hold up at a new hospital or scanner (count: test-time adaptation) | 8 → 19 → 30 | 2 → 8 → 10 | 6 → 11 → 20 | Medium | **Low** to high |
| 3 | Longitudinal imaging and prognosis | 26 → 31 → 66 | 2 → 6 → 21 | 24 → 25 → 45 | Medium | Medium |
| 4 | Reasoning that provably uses the image | 2 → 20 → 119 | 0 → 12 → 65 | 2 → 8 → 54 | **High** | Medium |
| 5 | Evaluation science and clinical validation (count: expert or prospective evaluation) | 15 → 15 → 37 | 5 → 4 → 10 | 10 → 11 → 27 | **Low** | **Low**, some needs clinicians |
| 6 | Fairness and hidden subgroups | 17 → 15 → 16 | 5 → 4 → 6 | 12 → 11 → 10 | **Low** | **Low** |
| 7 | Agents for full studies and long workflows | 0 → 13 → 47 | 0 → 3 → 24 | 0 → 10 → 23 | Medium | Medium |
| 8 | Opening up and editing foundation models (count: sparse or mechanistic features) | 0 → 3 → 4 | 0 → 1 → 2 | 0 → 2 → 2 | **Low** | Medium |
| 9 | Ultrasound guidance and surgical robots | 2 → 5 → 9 | 0 → 2 → 3 | 2 → 3 → 6 | **Low** | Needs hardware or simulator |
| 10 | Reconstruction with physics and patient priors (count: Gaussian/implicit) | 25 → 35 → 48 | 5 → 8 → 19 | 20 → 27 → 29 | Medium | Medium |
| 11 | Pathology combined with spatial omics | 15 → 25 → 43 | 7 → 13 → 30 | 8 → 12 → 13 | Medium | High |

### 1. Knowing when not to answer
- **Gap:** models stay confident while accuracy collapses on degraded images: [MedQ-Deg](https://eccv.ecva.net/virtual/2026/poster/3619) (ECCV 2026), 40 models tested. Average-risk guarantees can still fail the worst-off subgroup: [TeleRadShift](https://doi.org/10.1145/3767308.3836028) (ACM MM 2026). That method met its safety target but answered only 23.9% of cases, so useful coverage is wide open. Many segmentation studies call a cross-validation ensemble a "deep ensemble"; real ones are better calibrated and better at detecting failures: [Lost in the Folds](https://papers.miccai.org/miccai-2026/0594-Paper2355.html) (MICCAI 2026).
- **Build on:** guarantees on clinical measurements instead of pixels ([COMPASS](https://iclr.cc/virtual/2026/poster/10006913) (ICLR 2026)); control of missed lesion voxels in 3D ([Conformal 3D Lesion Segmentation](https://papers.miccai.org/miccai-2026/0194-Paper2825.html) (MICCAI 2026)); tighter volume intervals ([Efficient Conformal Volumetry](https://papers.miccai.org/miccai-2026/0339-Paper2641.html) (MICCAI 2026)); masks that flag untrustworthy pixels ([Trustworthy Endoscopic Super-Resolution](https://papers.miccai.org/miccai-2026/1093-Paper3256.html) (MICCAI 2026)).
- **Work on:** guarantees per lesion or patient, under scanner change, with useful coverage; conformal prediction for reports; learning to defer to a clinician.
- **Why it ranks first:** few papers in either group, and many of these methods are applied after training, so they need little compute.

### 2. Models that hold up at a new hospital or scanner
- **Gap:** pathology encoders often rate same-hospital, different-disease tiles as more alike than same-disease tiles from different hospitals, and more data does not fix it: [MOSAIC](https://neurips.cc/virtual/2026/poster/152201) (NeurIPS 2026). Pools of different encoders often fail on the same cases: [CoFailMed](https://neurips.cc/virtual/2026/poster/138982) (NeurIPS 2026). Across 40 perturbation types, LoRA fine-tuning lost nearly twice as much performance as full fine-tuning: [MedFM-Robust](https://papers.miccai.org/miccai-2026/0633-Paper2490.html) (MICCAI 2026). At national scale, a high AUC hid a large false-positive burden in low-prevalence areas: [OphFM-bench](https://papers.miccai.org/miccai-2026/0094-Paper4580.html) (MICCAI 2026).
- **Build on:** geometry-aware 3D pretraining ([REFORM-3D](https://neurips.cc/virtual/2026/poster/139603) (NeurIPS 2026)); test-time adaptation for 3D vessels ([Dynamic Collaborative Continual Test-Time](https://papers.miccai.org/miccai-2026/0320-Paper0111.html) (MICCAI 2026)) and PET reconstruction ([PET-Adapter](https://papers.miccai.org/miccai-2026/0768-Paper1581.html) (MICCAI 2026)).
- **Low-compute entry:** well-adapted 2D models beat 3D architectures for 3D classification: [AnyMC3D](https://cvpr.thecvf.com/virtual/2026/poster/36808) (CVPR 2026), [Raptor](https://icml.cc/virtual/2025/poster/46452) (ICML 2025).
- **Also growing:** 3D foundation models and pretraining, 28 → 38 → 64 papers.

### 3. Longitudinal imaging and prognosis
- **Gap:** across 20 configurations, current systems spot isolated cues but rarely combine them into a grounded reading over time: [BrainTRACE](https://neurips.cc/virtual/2026/poster/139162) (NeurIPS 2026). 17 vision-language models systematically failed to recognise the direction of change: [Time-Aware Multi-View MRI Benchmark](https://papers.miccai.org/miccai-2026/0476-Paper3355.html) (MICCAI 2026).
- **Build on:** forecasting at irregular time points ([CRONOS](https://iclr.cc/virtual/2026/poster/10008928) (ICLR 2026)); treatment-conditioned prediction ([ORBIT](https://icml.cc/virtual/2026/poster/61491) (ICML 2026)); contrast-dynamics simulation ([MRI CEKWorld](https://cvpr.thecvf.com/virtual/2026/poster/37460) (CVPR 2026)); clinician-verified lesion tracking ([Exploiting Longitudinal Context](https://papers.miccai.org/miccai-2026/0364-Paper3814.html) (MICCAI 2026)); irregular screening histories ([Dynamo](https://papers.miccai.org/miccai-2026/0401-Paper1911.html) (MICCAI 2026)); an earlier scan as a prior for faster MRI ([L-TGVN](https://papers.miccai.org/miccai-2026/0602-Paper2497.html) (MICCAI 2026)).
- **Watch out:** "world model" is used loosely. [SliceWorld](https://neurips.cc/virtual/2026/poster/150217) (NeurIPS 2026), for example, predicts the next CT slice, not the next point in time.

### 4. Reasoning that provably uses the image
- **Gap:** eight leading medical models often fail to ground predictions in the clinically relevant region: [How Do Medical MLLMs Fail](https://iclr.cc/virtual/2026/poster/10008399) (ICLR 2026). Existing attribution methods often miss the evidence a model really used: [Rethinking Visual Attribution](https://neurips.cc/virtual/2026/poster/151683) (NeurIPS 2026). When the evidence is broken, models still answer fluently; the best one audited scored 69.2 against a radiologist's 83.3: [MedVIGIL](https://neurips.cc/virtual/2026/poster/139346) (NeurIPS 2026).
- **In 3D it is worse:** eight 3D models averaged 34% on spatial questions, often below random: [CT-SpatialVQA](https://papers.miccai.org/miccai-2026/0595-Paper4615.html) (MICCAI 2026).
- **Text can crowd out the image:** in dermatology, attention to image tokens dropped by nearly half as the prompt gave more diagnostic hints: [Better Said Than Seen](https://papers.miccai.org/miccai-2026/0097-Paper5540.html) (MICCAI 2026). Models also follow spurious artefacts: [Beyond Clean Test Sets](https://papers.miccai.org/miccai-2026/0098-Paper5420.html) (MICCAI 2026).
- **Work on:** 3D spatial reasoning, the least-served part; training rewards that check whether the answer changes when the lesion is removed; step-level verification.
- **Watch out:** the most crowded direction in both groups. A new benchmark alone is no longer novel.

### 5. Evaluation science and clinical validation
- **Gap in methods:** some semi-supervised segmentation work tunes on the test set: [Are We Overconfident](https://icml.cc/virtual/2026/poster/62982) (ICML 2026). Changing only the reference report's style reorders model rankings: [Reporting Practice Matters](https://neurips.cc/virtual/2026/poster/138929) (NeurIPS 2026). Simulated motion exaggerates MRI correction results: [PMoC3D](https://iclr.cc/virtual/2026/poster/10011470) (ICLR 2026). A widely used CT segmenter mislabels an anatomical variant in a way that resembles a wrong-level surgical plan: [Not All Spines](https://neurips.cc/virtual/2026/poster/139654) (NeurIPS 2026).
- **Gap in validation:** only 37 of 1,920 abstracts in 2026 report a reader study, expert rating or prospective test. Some studies may be reported only inside the papers.
- **Good models to follow:** [When Brains Disagree](https://papers.miccai.org/miccai-2026/1155-Paper5073.html) (MICCAI 2026) shows that MRI-to-amyloid-PET synthesis is limited by biological ambiguity, not architecture. [Hierarchical Multi-Video Multiple Instance](https://papers.miccai.org/miccai-2026/0463-Paper3381.html) (MICCAI 2026) uses a prospective cohort of 504 patients, and [PancCADx](https://papers.miccai.org/miccai-2026/0754-Paper1096.html) (MICCAI 2026) a prospective validation with 12 clinicians.
- **Work on:** controlled tests of whether a popular task is solvable at all; audits of rare anatomy; small, well-designed reader studies.

### 6. Fairness and hidden subgroups
- **Gap:** foundation models reproduced the bias profile of an ordinary supervised model in prenatal ultrasound: [Are Foundational Models Less Biased](https://papers.miccai.org/miccai-2026/0069-Paper4565.html) (MICCAI 2026). In chest X-ray agents, bias arises in tool use and routing and cannot be predicted from final answers: [DUCX](https://papers.miccai.org/miccai-2026/0319-Paper2160.html) (MICCAI 2026).
- **Work on:** finding failing subgroups without demographic metadata ([CAPRA](https://doi.org/10.1145/3767308.3836496) (ACM MM 2026)); audits of the process, not only the output.
- **Why now:** the number of papers is flat while the field grew by about 70%, so the share fell from 1.5% to 0.8%.

### 7. Agents for full studies and long workflows
- **Gap:** performance drops substantially on complex workflows when answers must be backed by correct evidence. The weak point is operating the software reliably, not only recognition: [MedFlowBench](https://neurips.cc/virtual/2026/poster/139506) (NeurIPS 2026). Step-by-step tool calling suffers cascading errors on long 3D/4D MRI workflows; separating planning from execution, with local recovery, helped most on the longest chains: [BCER Agent](https://papers.miccai.org/miccai-2026/0090-Paper0902.html) (MICCAI 2026).
- **Work on:** recovery from errors, checking intermediate outputs, evidence trails that can be audited.
- **Watch out:** more agents is not automatically better. Conventional specialised methods generally still win on medical VQA ([MedAgentBoard](https://neurips.cc/virtual/2025/poster/121792) (NeurIPS 2025)), and simple agents were enough to beat human experts at adapting imaging code ([Simple Agents](https://cvpr.thecvf.com/virtual/2026/poster/39154) (CVPR 2026)).

### 8. Opening up and editing foundation models
- **State:** very early. Intervening on a segmentation model's internal features recovered 70% of failure cases without retraining: [Med-SegLens](https://icml.cc/virtual/2026/poster/60889) (ICML 2026). Sparse features recovered up to 87.8% of downstream performance from only 10 features: [Sparse Autoencoders for Interpretable](https://papers.miccai.org/miccai-2026/0976-Paper4497.html) (MICCAI 2026). No current editing method does well on every criterion: [M3Bench](https://eccv.ecva.net/virtual/2026/poster/5932) (ECCV 2026).
- **Work on:** using these features to find and fix failures, not only to describe the model; 3D and vision-language models; safe correction after deployment.

### 9. Ultrasound guidance and surgical robots
- **State:** very early. Vision-language-action models for ultrasound: [US-VLA](https://doi.org/10.1145/3767308.3836343) (ACM MM 2026), [ForceU-VLA](https://doi.org/10.1145/3767308.3836346) (ACM MM 2026). [From Scanning Guidelines to Action](https://papers.miccai.org/miccai-2026/0406-Paper2814.html) (MICCAI 2026) follows written guidelines and scans gallbladder, spine and kidney.
- **Tools to start from:** the simulator [SonoGym](https://neurips.cc/virtual/2025/poster/121645) (NeurIPS 2025), the benchmark [SurgVLA-Bench](https://papers.miccai.org/miccai-2026/1018-Paper1457.html) (MICCAI 2026), and the open-source colonoscopy platform [OpenRC](https://papers.miccai.org/miccai-2026/0734-Paper5978.html) (MICCAI 2026).
- **Work on:** force-aware control, safety limits, sim-to-real transfer.

### 10. Reconstruction with physics and patient priors
- **State:** steady at MICCAI, and jumped at A\* venues in 2026, for example [FaCT-GS](https://eccv.ecva.net/virtual/2026/poster/3541) (ECCV 2026) and [UltraGauss](https://iclr.cc/virtual/2026/poster/10011906) (ICLR 2026). [Gabor Primitives](https://papers.miccai.org/miccai-2026/0413-Paper0972.html) (MICCAI 2026) fixes a high-frequency limit of Gaussian primitives for cardiac MRI. [DM4CT](https://iclr.cc/virtual/2026/poster/10008906) (ICLR 2026) explains why diffusion priors do not transfer simply to CT: correlated noise, artefacts, geometry.
- **Work on:** raw prospective data, motion, adapting to clinical data without retraining, and proof that small lesions are preserved.

### 11. Pathology combined with spatial omics
- **State:** growing at A\* venues, flat at MICCAI, so A\* is the natural target. Anchors: [HEST-1k](https://neurips.cc/virtual/2024/poster/97514) (NeurIPS 2024), [whole-slide flow matching](https://icml.cc/virtual/2025/poster/45412) (ICML 2025), [sMCC40M](https://neurips.cc/virtual/2026/poster/153914) (NeurIPS 2026).
- **Work on:** cross-hospital generalisation and 3D tissue. Data access and biology expertise are the barriers.

## Harder areas to publish in now

- **Another segmentation backbone** (U-Net, transformer or Mamba variant with no other idea): 10.4% → 6.3% of A\* papers.
- **Mamba as the novelty:** peaked in 2025 in both groups.
- **Adapting SAM to one more modality**, or plain single-dataset classification.
- **Image registration at A\* venues:** only 10 papers in 2026. MICCAI is its home, with 34. Uncertainty for registration is one live thread ([example](https://neurips.cc/virtual/2026/poster/148713) (NeurIPS 2026)).

## Choosing a venue

- **MICCAI suits:** surgery, ultrasound, MRI, longitudinal studies and registration.
- **A\* venues suit:** general vision-language methods, reinforcement learning, and pathology with omics.
- **Either:** abstention and guarantees, evaluation, fairness.

### What MICCAI reviewers criticise
MICCAI publishes its reviews; the A\* data has none. Share of accepted 2026 papers where at least one reviewer raised the point under "weaknesses" (keyword match, approximate):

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

These are accepted papers only, so they show what reviewers ask for, not what causes rejection. External data, a significance test, cost figures and a clear method section answer the most common complaints in advance.

## How this was done

- **A\* venues** (ICORE2026): CVPR, ICCV, ECCV, NeurIPS, ICML, ICLR, AAAI, IJCAI, ACM MM, KDD. About 81,000 titles screened. A paper is included if its title has a medical word and its abstract confirms imaging.
- **MICCAI:** every main-conference paper on papers.miccai.org. No filter, no workshops. The `astar_rule` column marks the papers that would pass the A\* filter.
- **Same rules for both:** themes, directions and the filter are defined once, in `scripts/papers.py`.
- **Checks:** no paper appears in both sets. A random sample of 70 A\* papers had 1 irrelevant paper; similar strays were then removed. MICCAI abstract length is the same each year, so it does not explain the trends.

### Limits
- Themes come from keyword matching. Trust large differences, not decimals. Writing style changed in 2026, which inflates words such as "grounded", "evidence" and "reliable".
- Direction counts miss papers that name an idea only once. Two rows count any mention instead: clinical validation (a few matches are false) and sparse features.
- A\* papers with no medical word in the title are missed.
- 56 papers from 2026 have no abstract (53 CVPR, 3 MICCAI). They are listed, but left out of the title-or-abstract shares; direction counts leave them out too.
- KDD coverage is partial. ICCV ran only in 2025, and ECCV only in 2024 and 2026.
- WACV (ranked A) is not covered. fMRI/EEG "mind decoding" and cryo-EM were set aside from the A\* set as separate fields; MICCAI papers on these topics remain, with `astar_rule` = 0.
- Findings are taken from abstracts. **Read the full paper before citing it.**
