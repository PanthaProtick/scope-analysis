> **Superseded** on 25 December 2026 by [../TRENDS.md](../TRENDS.md), which covers both groups. Kept for the venue-specific detail. Numbers here are unchanged.

# Medical image processing at A* conferences, 2024–2026: trends and open directions

*Compiled 25 December 2026. Paper list: [data/papers.csv](../data/papers.csv). Trend numbers: [astar_theme_trends.csv](astar_theme_trends.csv). MICCAI is covered separately in [MICCAI_TRENDS.md](MICCAI_TRENDS.md).*

*Corrected the same day: the direction paper counts were too high, because single passing mentions were counted. They now use a stricter rule. The ranking and the theme table did not change.*

## Summary

The field has moved from **"predict a mask or label"** to **"reason about the image in language, and show the evidence"**. That is the largest change across 1,570 papers, and it holds on titles alone, with venues weighted equally, and in MICCAI titles. The strongest 2026 papers then show that these new systems often do not use the image the way they claim to. That gap between fluent output and verified evidence is the main opening for new research.

- **Volume:** 280 papers (2024), 479 (2025), 811 (2026). Medical imaging grew from 1.4% to 2.2% of all papers at the venues counted, so it is outgrowing the conferences themselves.
- **Rising:** vision-language models, reasoning, reinforcement learning, evidence grounding, agents.
- **Losing share:** plain classification, self-supervised pretraining, semi/weak supervision, new segmentation architectures.
- **Still the largest task:** segmentation, in about 30% of 2026 papers.

## What is trending

Share of each year's papers that mention the theme. Papers can carry several themes.

| Theme | In title or abstract, 2024 → 2025 → 2026 | In title only | Reading |
|---|---|---|---|
| Vision-language / multimodal LLMs | 9.3% → 20.3% → 25.6% | 4.3% → 11.7% → 13.2% | Now the dominant paradigm |
| Reasoning / chain-of-thought | 2.5% → 6.7% → 17.9% | 0.4% → 2.7% → 6.9% | Fastest robust rise |
| Grounding / hallucination / evidence | 2.5% → 7.1% → 18.2% | 0.0% → 1.5% → 3.6% | Real, but inflated by fashionable wording |
| Reinforcement learning (GRPO, DPO) | 0.4% → 2.3% → 5.9% | 0.0% → 1.3% → 2.5% | Came from general LLM training |
| Agents / tool use | 1.1% → 3.1% → 4.1% | 0.4% → 1.3% → 2.6% | Small and accelerating |
| Foundation models | 7.5% → 12.5% → 13.1% | 3.9% → 4.2% → 4.3% | Levelled off after 2025 |
| Diffusion / flow matching | 7.9% → 10.2% → 10.8% | 5.7% → 5.8% → 6.8% | Mature, steady |
| Uncertainty / calibration | 5.7% → 7.7% → 9.9% | 1.1% → 1.9% → 2.1% | Rising steadily |
| Longitudinal / disease progression | 1.8% → 1.7% → 3.8% | 0.4% → 0.2% → 1.4% | Took off in 2026 |
| Spatial omics / genomics | 2.5% → 3.3% → 5.7% | 1.1% → 1.9% → 3.2% | Rising, tied to pathology |
| Mamba / state-space | 0.7% → 5.6% → 3.3% | 0.0% → 4.2% → 2.1% | **Peaked in 2025** |
| Segment Anything (SAM) | 4.6% → 4.0% → 3.6% | 3.6% → 2.7% → 1.7% | Slowly declining |
| Semi / weak supervision | 10.4% → 8.6% → 6.6% | 6.8% → 6.3% → 3.5% | Declining |
| Self-supervised pretraining | 15.4% → 14.6% → 10.2% | 6.4% → 6.1% → 2.6% | Declining |
| Segmentation (task) | 33.6% → 34.4% → 29.8% | 24.3% → 25.9% → 20.2% | Largest task, share slipping |
| Classification / diagnosis (task) | 37.9% → 33.8% → 27.8% | 12.9% → 10.2% → 7.0% | Clearest decline |

**Imaging types.** Pathology is still the largest single area by title but is losing share (20.0% → 17.5% → 14.9%). X-ray is slipping (14.3% → 11.7% → 10.9%). CT (12.5% → 12.5% → 14.5%) and MRI (12.5% → 12.3% → 14.2%) are level or slightly up.

**Cross-check with MICCAI.** MICCAI is ranked A, so it is not in this dataset; see [MICCAI_TRENDS.md](MICCAI_TRENDS.md). Its titles (856, 1,027 and 1,165 papers) show the same shift: "reasoning" 0.2% → 0.9% → 3.0%, "agent" 0.1% → 0.8% → 2.6%, segmentation 24.1% → 21.4% → 20.2%.

## Future directions, ranked

The order is a judgement. It weighs how well the gap is documented, how crowded the area is, and how feasible it is without large compute. "Papers" is the 2024 → 2025 → 2026 count in this dataset of papers with the term in the title or at least twice in the abstract, so treat it as approximate.

| # | Direction | Papers | Crowding | Compute |
|---|---|---|---|---|
| 1 | Reasoning that provably uses the image | 0 → 12 → 65 | High | Medium |
| 2 | Safety guarantees: knowing when not to answer | 0 → 0 → 8 | **Low** | **Low** |
| 3 | Longitudinal imaging and prognostic world models | 2 → 6 → 21 | Medium | Medium |
| 4 | Foundation models that survive a change of scanner or hospital | 7 → 18 → 24 (3D foundation/pretraining) | Medium | **Low** to high |
| 5 | Agents that read full studies | 0 → 3 → 24 | Medium | Medium |
| 6 | Evaluation science and hidden subgroups | 5 → 4 → 6 (fairness/subgroup) | **Low** | **Low** |
| 7 | Mechanistic interpretability and model editing | 0 → 1 → 2 and 0 → 0 → 3 | **Low** | Medium |
| 8 | Pathology combined with spatial omics | 7 → 13 → 30 | Medium | High |
| 9 | Physics-grounded reconstruction on real data | 5 → 8 → 19 (Gaussian/implicit) | Medium | Medium |
| 10 | Embodied ultrasound and surgical AI | 0 → 2 → 3 | **Low** | Needs hardware or simulator |

### 1. Reasoning that provably uses the image
- **Gap:** Eight leading medical models often fail to ground predictions in the clinically relevant region: [How Do Medical MLLMs Fail](https://iclr.cc/virtual/2026/poster/10008399) (ICLR 2026). Existing attribution methods often miss the evidence a model really used: [Rethinking Visual Attribution](https://neurips.cc/virtual/2026/poster/151683) (NeurIPS 2026). When the evidence is broken, models still answer fluently; the best one audited scored 69.2 against a radiologist's 83.3: [MedVIGIL](https://neurips.cc/virtual/2026/poster/139346) (NeurIPS 2026).
- **Work on:** training rewards that check whether the answer changes when the lesion is removed; step-level verification.
- **Watch out:** this is the most crowded direction. A new benchmark alone is no longer novel.

### 2. Safety guarantees: knowing when not to answer
- **Gap:** Models stay confident while accuracy collapses on degraded images: [MedQ-Deg](https://eccv.ecva.net/virtual/2026/poster/3619) (ECCV 2026), 40 models tested. Average-risk guarantees can still fail the worst-off subgroup: [TeleRadShift](https://doi.org/10.1145/3767308.3836028) (ACM MM 2026). That method met its safety target but answered only 23.9% of cases, so useful coverage is wide open.
- **Work on:** conformal prediction for reports and 3D tasks; guarantees on clinical measurements instead of pixels ([COMPASS](https://iclr.cc/virtual/2026/poster/10006913) (ICLR 2026)); learning to defer to a clinician.
- **Why it ranks high:** no paper in this dataset matched before 2026 (MICCAI already had 4 in 2024 and 5 in 2025), and many of these methods are applied after training, so they need little compute.

### 3. Longitudinal imaging and prognostic world models
- **Gap:** Across 20 configurations, current systems spot isolated cues but rarely combine them into a grounded reading over time: [BrainTRACE](https://neurips.cc/virtual/2026/poster/139162) (NeurIPS 2026).
- **Work on:** forecasting at irregular time points ([CRONOS](https://iclr.cc/virtual/2026/poster/10008928) (ICLR 2026)), treatment-conditioned prediction ([ORBIT](https://icml.cc/virtual/2026/poster/61491) (ICML 2026)), contrast-dynamics simulation ([MRI CEKWorld](https://cvpr.thecvf.com/virtual/2026/poster/37460) (CVPR 2026)).
- **Watch out:** "world model" is used loosely. [SliceWorld](https://neurips.cc/virtual/2026/poster/150217) (NeurIPS 2026), for example, predicts the next CT slice, not the next point in time.

### 4. Foundation models that survive a change of scanner or hospital
- **Gap:** Pathology encoders often rate same-hospital, different-disease tiles as more alike than same-disease tiles from different hospitals, and more data does not fix it: [MOSAIC](https://neurips.cc/virtual/2026/poster/152201) (NeurIPS 2026). Pools of different encoders often fail on the same cases, so an ensemble adds less safety than it appears to: [CoFailMed](https://neurips.cc/virtual/2026/poster/138982) (NeurIPS 2026).
- **Work on:** training objectives that remove scanner and site signals; geometry-aware 3D pretraining ([REFORM-3D](https://neurips.cc/virtual/2026/poster/139603) (NeurIPS 2026)).
- **Low-compute entry:** well-adapted 2D models beat 3D architectures for 3D classification: [AnyMC3D](https://cvpr.thecvf.com/virtual/2026/poster/36808) (CVPR 2026), [Raptor](https://icml.cc/virtual/2025/poster/46452) (ICML 2025).

### 5. Agents that read full studies
- **Gap:** Performance drops substantially on complex workflows when answers must be backed by correct evidence. The weak point is operating the software reliably, not only recognition: [MedFlowBench](https://neurips.cc/virtual/2026/poster/139506) (NeurIPS 2026).
- **Work on:** recovery from errors, checking intermediate outputs, evidence trails that can be audited.
- **Watch out:** more agents is not automatically better. Conventional specialised methods generally still win on medical VQA ([MedAgentBoard](https://neurips.cc/virtual/2025/poster/121792) (NeurIPS 2025)), and simple agents were enough to beat human experts at adapting imaging code ([Simple Agents](https://cvpr.thecvf.com/virtual/2026/poster/39154) (CVPR 2026)).

### 6. Evaluation science and hidden subgroups
- **Gap:** Some semi-supervised segmentation work tunes on the test set: [Are We Overconfident](https://icml.cc/virtual/2026/poster/62982) (ICML 2026). Changing only the reference report's style reorders model rankings: [Reporting Practice Matters](https://neurips.cc/virtual/2026/poster/138929) (NeurIPS 2026). Simulated motion exaggerates MRI correction results: [PMoC3D](https://iclr.cc/virtual/2026/poster/10011470) (ICLR 2026). A widely used CT segmenter mislabels an anatomical variant in a way that resembles a wrong-level surgical plan: [Not All Spines](https://neurips.cc/virtual/2026/poster/139654) (NeurIPS 2026).
- **Work on:** audits of rare anatomy; finding failing subgroups without demographic metadata ([CAPRA](https://doi.org/10.1145/3767308.3836496) (ACM MM 2026)).
- **Why now:** fairness/subgroup papers fell from 1.8% to 0.8% of the field while audits keep finding failures. It is under-served.

### 7. Mechanistic interpretability and model editing
- **Gap:** Directly intervening on a segmentation model's internal features recovered 70% of failure cases without retraining: [Med-SegLens](https://icml.cc/virtual/2026/poster/60889) (ICML 2026). No current editing method does well on every criterion: [M3Bench](https://eccv.ecva.net/virtual/2026/poster/5932) (ECCV 2026).
- **Work on:** extending this to 3D and vision-language models; safe correction after deployment.

### 8. Pathology combined with spatial omics
- **State:** growing steadily. Anchors: [HEST-1k](https://neurips.cc/virtual/2024/poster/97514) (NeurIPS 2024), [whole-slide flow matching](https://icml.cc/virtual/2025/poster/45412) (ICML 2025), [sMCC40M](https://neurips.cc/virtual/2026/poster/153914) (NeurIPS 2026).
- **Work on:** cross-hospital generalisation and 3D tissue. Data access and biology expertise are the barriers.

### 9. Physics-grounded reconstruction on real data
- **State:** Gaussian splatting and implicit representations jumped in 2026, for example [FaCT-GS](https://eccv.ecva.net/virtual/2026/poster/3541) (ECCV 2026) and [UltraGauss](https://iclr.cc/virtual/2026/poster/10011906) (ICLR 2026). [DM4CT](https://iclr.cc/virtual/2026/poster/10008906) (ICLR 2026) explains why diffusion priors do not transfer simply to CT: correlated noise, artefacts, geometry.
- **Work on:** raw prospective data, motion, and proof that small lesions are preserved.

### 10. Embodied ultrasound and surgical AI
- **State:** very early. Vision-language-action models for ultrasound first appear in 2026: [US-VLA](https://doi.org/10.1145/3767308.3836343) (ACM MM 2026), [ForceU-VLA](https://doi.org/10.1145/3767308.3836346) (ACM MM 2026). [SonoGym](https://neurips.cc/virtual/2025/poster/121645) (NeurIPS 2025) provides a simulator.
- **Work on:** force-aware control, safety limits, sim-to-real transfer.

## Harder areas to publish in now

- **Another segmentation backbone** (U-Net, transformer or Mamba variant with no other idea): 10.4% → 6.3% of papers.
- **Mamba as the novelty:** peaked in 2025.
- **Adapting SAM to one more modality**, or plain single-dataset classification.
- **Image registration** fell from 3.9% to 1.3% of papers (11 papers to 10, while the field nearly tripled). This could be a quiet niche as much as a dead end; uncertainty for registration is one live thread ([example](https://neurips.cc/virtual/2026/poster/148713) (NeurIPS 2026)).

## How this was done

- **Venues:** ranked A* in ICORE2026: CVPR, ICCV, ECCV, NeurIPS, ICML, ICLR, AAAI, IJCAI, ACM MM, KDD. **MICCAI and WACV are ranked A, so they are excluded.**
- **Sources:** official conference sites and proceedings, Crossref (ACM MM titles), Semantic Scholar (KDD, ACM MM abstracts). About 81,000 titles screened.
- **Inclusion:** a medical term in the title, then imaging evidence confirmed in the abstract, using the same rule every year.
- **Checks:** a random sample of 70 included papers had 1 irrelevant paper; similar strays were then removed. Trends were re-tested on titles only and with venues weighted equally.

### Limits
- Papers with no medical word in the title are missed, and a sample of rejected papers suggests a few percent of relevant ones were lost.
- Themes come from keyword matching. Trust large differences, not decimals.
- 53 CVPR 2026 papers had no abstract available. They are listed, but excluded from the title-or-abstract shares and direction counts.
- KDD coverage is partial (search results, not the full list) and is left out of the 1.4% → 2.2% figure.
- ICCV ran only in 2025 and ECCV only in 2024 and 2026.
- fMRI/EEG "mind decoding" (46 papers) and cryo-EM (25) were set aside as separate fields.
- Findings are taken from abstracts. **Read the full paper before citing it.**
