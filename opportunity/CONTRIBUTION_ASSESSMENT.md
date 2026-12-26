# Contribution assessment

> **Superseded in part.** Stage 3B rejected C3 as the main question. See [NOVELTY_VERIFICATION_3B.md](NOVELTY_VERIFICATION_3B.md). Scores and advice on C3 below predate that check.

*Stage 2, 26 December 2026. States what each surviving candidate would add to knowledge, and how it could fail.*

## C3. What do slides know that the pathologist's report does not?

**Contribution type:** new experimental evidence and new scientific understanding, plus a reusable evaluation framework. **Not** a new model.

**New knowledge:** how much of the prognostic signal in pathology foundation models is a re-reading of stage and grade, how much is site, and how much is left.

**Question:** Across several cancers, how much prognostic information do foundation-model slide features add to age, sex, stage and grade, and does it hold at unseen sites and in another cohort?

| | Hypothesis | Would be refuted if |
|---|---|---|
| H1 | Slides add to a model with age, sex, stage and grade | The pooled gain's interval includes zero |
| H2 | The gain is smaller once grade is in the baseline | The gain is unchanged by adding grade |
| H3 | The gain does not depend on site | It disappears when sites are held out |
| H4 | The gain appears in CPTAC with the same direction | The external estimate is zero or negative |

H1 and H2 can fail in either direction, and each outcome is informative.

**Experiments needed**
1. Clinical model, slide model and combined model on identical site-separated folds.
2. The same with and without grade.
3. Controls: site alone, shuffled outcomes, shuffled slide features.
4. Two or more encoders, to separate the encoder from the question.
5. Models fixed on TCGA, then tested once on CPTAC.

**Measures:** change in C-index with a patient-level bootstrap, likelihood-ratio test, calibration, and a time-dependent measure. The primary measure must be fixed in advance.

**Alternative explanations to rule out**

| If we see a gain | If we see no gain |
|---|---|
| Recorded grade is noisy, and the slide measures it better | Too few deaths |
| Site or scanner differences | Averaging tiles loses the signal |
| Treatment differences between hospitals | Overall survival includes other causes of death |
| Clinical model fitted too rigidly | Overly strong regularisation |

**Negative result:** "No gain larger than X" is useful only if the interval is narrow. Set X before starting, with a clinician.

## C2. Are published gains in slide-based survival larger than chance?

**Contribution type:** new experimental evidence, an improved evaluation framework, and a small method extension to censored data.

**New knowledge:** the share of claimed improvements that the reported data can support.

**Question:** In recent slide-based survival papers, how often is the claimed improvement distinguishable from chance and from differences in evaluation rules?

| | Hypothesis | Would be refuted if |
|---|---|---|
| H1 | Most claimed gains are smaller than the detectable difference | Most exceed it |
| H2 | Most papers do not state how the scored epoch was chosen | Most do |
| H3 | Gains are larger where the rule is unclear or favourable | No association |

**Experiments needed:** a written coding form; two independent coders per paper; agreement reported; the detectable difference estimated from patient-level results; sensitivity to the assumed correlation between models.

**Alternative explanations:** publication bias; standard deviations over folds that do not measure uncertainty; more transparent papers being better for other reasons.

**Negative result:** "Most claims are supported" would reassure the field and correct our own suspicion.

**Tone matters.** Report patterns, not accusations against named groups.

## C4. Pretraining overlap

**Contribution type:** new evidence, but only of association.
**Question:** Do encoders trained on TCGA lose more performance from TCGA to CPTAC than others?
**Hypotheses:** (1) their drop is larger; (2) the difference remains after allowing for model size.
**Fatal weakness:** few encoders, many differences. A result in either direction could be explained away.

## C1. Our original idea

**Contribution type today:** new evidence in one more modality.
**Question:** Does best-epoch reporting change the order of slide survival models?
**Hypotheses:** (1) scores rise; (2) order changes. The first is known. The second failed in two other settings.
**Best use:** a coded variable in C2 and a fixed rule in C3.

## What would not count as a contribution

- Another fusion model with a slightly higher C-index.
- C3 with a single cancer, or without grade.
- C2 without independent double coding.
