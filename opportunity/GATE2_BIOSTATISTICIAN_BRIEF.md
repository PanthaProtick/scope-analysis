# Consultation brief: can a published C-index gain be judged from one cross-validation run?

*27 December 2026. From a team of four computer science undergraduates choosing a thesis question.*

**What we need from you:** your view on two questions (section 4). They decide whether we continue or drop this topic. "Drop it" is a useful answer. We have run no experiments on this question.

## 1. Background and our question

Many papers train deep learning models to predict cancer survival from digitised tissue slides. A typical paper:

- uses one public cohort (TCGA) of a few hundred patients per cancer, with right-censored survival;
- runs five-fold cross-validation **once**;
- reports each model's C-index as mean ± standard deviation over the five folds;
- claims its model is better, often by a few hundredths.

We checked 27 such conference papers with a quick text search. 25 mentioned cross-validation, 22 appeared to report a standard deviation, and only 4 reported a statistical test between models.

**Our original question:** how likely is such a gain to disappear or reverse under new folds and random seeds, and how large must it be before the design can support it?

**Why we revised it:** a 2026 preprint largely covers the first half. It also gives reason to doubt that one minimum gain per cohort exists, because the noise depends on which two models are compared.

**Our current question:**

> When only a published table from one five-fold run is available, can the reliability of a claimed C-index gain be judged at all, given that the noise depends on how similar the two models are?

## 2. What is already solved

[Nguyen & Vafaee (2026)](https://doi.org/10.64898/2026.11.05.764739), a preprint, studied 13 TCGA cancers (5,761 patients) using molecular data, not slides. We read the main text but could not obtain the supplement.

- **Design:** five repeats of five-fold cross-validation. For the difference between two models, a paired patient bootstrap with 2,000 replicates, without refitting the models.
- **Finding:** across seven model comparisons, 11–42% of single five-fold runs differed from their cancer's five-run mean difference by at least 0.02. The standard deviation between runs was 0.012–0.022.
- **Advice:** report the uncertainty of the paired difference and the variation across repeated partitions.

So authors who can re-run their models already have a workable approach. Our question concerns published results that **cannot** be re-run.

## 3. What remains unresolved

| Usually in the published table | Usually missing |
|---|---|
| Mean C-index per model | Paired difference in each fold |
| Standard deviation over five folds | Correlation between the two models' results |
| Cohort name, often its size | Variation between repeated runs |
| | Patient-level predictions |

We found no paper that settles what can be concluded from the left column alone. Our search was limited, so you may know of one.

The nearest work is [Christodoulou et al. (2025)](https://arxiv.org/abs/2505.04720). They estimated the probability of false superiority claims for accuracy and Dice scores by **assuming** a level of agreement between models. They excluded papers that used only cross-validation.

## 4. The two questions

### Question 1: is valid inference possible?

> From the fold means and standard deviations of one five-fold run, can anything valid be said about the **paired** difference in C-index between two models?

It would help to know:
- If not exactly, would a range based on plausible correlations be informative, or arbitrary?
- Would a corrected resampled t-test (Nadeau & Bengio 2003) be suitable if per-fold values were available? In the preprint above, test folds held 14–54 deaths.

### Question 2: is this research?

> Is the current question a genuine methodological contribution, or an exercise with a known answer?

It would help to know:
- Is there existing work we should read?
- Would a well-supported "this cannot be judged from published tables" be worth publishing?

## 5. Two kinds of reliability we need to keep apart

Our original question mixed these. **Which one should we target?**

| | New-fold reliability | New-patient generalisation |
|---|---|---|
| Asks | Would the gain hold if the **same patients** were split again and the models retrained? | Would the gain hold in **different patients**? |
| Source of variation | Fold assignment and random seeds | Which patients were sampled; also hospital and population differences |
| Typical way to study it | Repeat the cross-validation | Resample patients, or test in an external cohort |
| What it cannot show | That the gain holds in other patients | *Patient bootstrap without refitting:* the effect of retraining |

A gain could be stable across new folds and still not hold in new patients.

## 6. How your answers will be used

| Your view | Our decision |
|---|---|
| Nothing useful can be said, and showing this would be trivial | **Reject** |
| An established method already answers it | **Reject** |
| It is a textbook exercise | **Reject** |
| Nothing useful can be said, but showing this rigorously would be new and worthwhile | **Continue**, as a study of the limits of published evidence |
| A justified range is possible and informative | **Continue**, to define the method with you |
| It depends on something we have not considered | **Pause** and revise the question |

"Continue" would mean writing a plan for review, not starting experiments. We would also need ongoing statistical guidance, so please tell us if you would be willing to advise, or could suggest someone.

## Your response

| | |
|---|---|
| Question 1 | |
| Question 2 | |
| Which reliability to target | |
| Work we should read | |
| Overall: reject, continue or pause | |
| Name and date | |

---

**Further detail, if wanted:** [audit of the preprint](GATE1_NGUYEN_VAFAEE_AUDIT.md) and [literature check](NOVELTY_VERIFICATION_3C.md). Both, and this brief, were drafted with an AI assistant. No statistician has reviewed them.

**Reference:** Nadeau C, Bengio Y (2003). Inference for the generalization error. *Machine Learning* 52(3):239–281. https://doi.org/10.1023/A:1024068626366
