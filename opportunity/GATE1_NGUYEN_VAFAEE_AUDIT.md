# Gate 1: full audit of Nguyen & Vafaee (2026)

*27 December 2026. Question: does this paper already make the main contribution of C2-R? One AI assessor. No experiments were run and no earlier report was changed. Page numbers are the printed ones, which match the PDF. **[Interpretation]** marks our reading, as opposed to what the paper says.*

**C2-R:** *When a slide-based survival paper reports a C-index gain from a single five-fold cross-validation, how likely is that gain to disappear or reverse under new folds and seeds, and how large must a gain be before the design can support it?*

## Decision: REVISE C2-R

**C2-R as worded does not survive.** Its first half is largely answered. Its second half assumes something this paper gives reason to doubt: that one threshold per cohort exists.

**The paper does not cover everything.** It gives no reversal probability, no smallest supportable gain, no general rule and no quantitative audit of many papers.

**What remains is narrow and may still fail at Gate 2.** See [section 7](#7-final-verdict-with-evidence).

## 1. Access and full-text verification

| Item | Status |
|---|---|
| Main paper, bioRxiv version 1, posted 9 November 2026 | **Obtained and read in full**, pages 1–23 |
| Source | [Open-access PDF](https://www.biorxiv.org/content/10.64898/2026.11.05.764739v1.full.pdf), licence CC BY-NC 4.0 |
| Later pages | No extractable text. Six embedded images were viewed; they appear to be figures without captions, including two supplementary ones |
| Peer review | None. bioRxiv lists one version and no journal publication |
| **Supplement** (Notes 1–3, Tables S1–S7, captions of Figures S1–S2) | **Not obtained.** The page refused access (403). We did not try to get around it |
| Authors' own code | **None found.** The main text links only to the original VAECox code |
| Data and code availability statement | Not found in the PDF text; the web page that may hold it refused access |

Also checked: the bioRxiv API, Crossref, OpenAlex, Semantic Scholar, Sciety, GitHub, Zenodo and general web search. University library access was not available to us.

**What the missing supplement could change:** Table S6 has the full single-run results. Note 1 has the audit of twelve studies. Note 2 has details of the uncertainty estimates. The main text refers to no detection rule or reversal probability in any of them.

## 2. Paper summary

| | |
|---|---|
| Question | How large are evaluation effects compared with reported concordance gains of 0.020 and 0.045? (p. 2) |
| Data | 13 TCGA cancers, 5,761 patients, 1,526 disease-specific deaths (p. 1). RNA, microRNA and methylation. **No slides** |
| External data | CPTAC-3: six cancers, 965 patients, 431 deaths (p. 16) |
| Models | Their own cross-cancer "borrowing" model, a re-implementation of VAECox, and several reference models (pp. 5–6, 9) |
| Main result | The borrowing gain was +0.002 (95% interval −0.002 to 0.006), or +0.009 (0.001 to 0.016) with equal weight per cancer (p. 11) |
| Noise result | Single five-fold runs differed from their cancer's five-run mean by 0.02 or more in 11–42% of runs (p. 14, Figure 3) |
| Conclusion | "a reported gain of a few hundredths cannot be interpreted on its own" (p. 18) |

## 3. Detailed method extraction

| Element | What they did | Where |
|---|---|---|
| Splits | Five repeats of five-fold cross-validation, "using different random seeds": 25 partitions per cancer | Section 2.2, p. 5 |
| Stratification | By joint event status of three endpoints | p. 5 |
| Test folds | 14 to 54 disease-specific deaths each | Introduction, p. 3 |
| Metric | Harrell's C per test fold, averaged over folds, then repeats. Uno's C and Brier score are secondary | Section 2.4, pp. 6–7 |
| Selection | Inner cross-validation inside the training patients | pp. 5–6 |
| Site test | Whole tissue source sites kept in one fold | Section 2.6, p. 8 |
| Selection experiments | Best test step for both networks, or for only one | Section 3.4, pp. 12–14 |
| Single-run analysis | 13 cancers × 5 runs = 65 runs per comparison. **Post hoc**, specified after point estimates were seen | pp. 8, 14 |

## 4. Statistical methodology

### Answers to the ten questions

**1. How is uncertainty in a C-index gain estimated?**
A paired bootstrap with 2,000 replicates per cancer. Cancers are combined with a random-effects model (DerSimonian–Laird variance, Hartung–Knapp–Sidik–Jonkman interval). *Section 2.5, p. 7.*

**2. Patient sampling?**
**Yes.** Patients are resampled with replacement. Each patient's predictions from all five repeats stay together, and both models use the same resample. *p. 7.*

**3. Fold variation?**
**Yes, but separately.** They average over five repeats and describe the spread between single runs. The bootstrap interval leaves this out: "Models were not refitted" (p. 7), and intervals "do not include variation from refitting models on new patients" (p. 18).

**4. Random seeds?**
**Only mixed with folds.** The estimates "combine variation in the partitions with randomness in model fitting" (p. 14). The two are never separated.

**5. Probability that a gain disappears or reverses?**
**No.** The nearest result is the share of runs at least 0.02 from the five-run mean. That is a size of deviation, not a change of sign or loss of support.

| Comparison (Figure 3, p. 14) | Runs 0.02 or more from the mean |
|---|---|
| Borrowing model − PoE-VAE | 11% |
| PoE-VAE − neural late fusion | 12% |
| Neural late fusion − elastic-net late fusion | 18% |
| Elastic-net late fusion − concatenation | 18% |
| PoE-VAE − elastic-net late fusion | 23% |
| PoE-VAE − elastic-net concatenation | 29% |
| PoE-VAE − PriorityLasso | 42% |

Standard deviations were 0.012 to 0.022 for these seven. Four further VAECox comparisons gave 0.009 to 0.020, and 0% to 23% of runs (Table 2, p. 13; p. 14).

**6. Minimum detectable or supportable gain?**
**No.** They fix a gain of at least 0.01 as part of their definition of benefit, and use 0.01 as a non-inferiority margin. The margin is "an analytic tolerance" (p. 7). The 0.02 value "was not a decision threshold" (p. 7).

**7. General statistical rule?**
**No numerical rule; yes to reporting advice.** Report the selection procedure, the uncertainty of the paired difference with variation across repeated partitions, and the evaluation population with the summary used. *p. 18.*

**8. Could the method be used for slides?**
**Yes, directly [Interpretation].** It needs only each patient's risk score, follow-up time and event status. Nothing in the statistics depends on omics.

**9. Limitations the authors state** *(pp. 18–19)*
- Intervals depend on the data and fits used, and omit refitting on new patients.
- Equal-weight intervals treat the 13 cancers as fixed.
- The single-run and unequal-selection analyses were specified after seeing point estimates.
- Later stages reused the same patients. There is no study-wide error guarantee.
- Disease-specific survival is approximate, and doubtful in three cancers.
- VAECox was not re-run on its original data; other published borrowing methods were not re-run.
- Only the tested configurations are covered. Clinical variables were not combined with omics.
- Deviations are measured from the five-run mean, "not a known true value" (Figure 3 caption, p. 14).

**10. Does it already provide C2-R's central contribution?**
**Partly.** It shows and measures the problem. It does not provide the rule.

## 5. Direct comparison with C2-R

| Dimension | Nguyen & Vafaee | Left for C2-R? |
|---|---|---|
| Data modality | Omics | Slides. **Not novelty by itself** |
| Censored survival | Yes | Nothing |
| Cross-validation design | Repeated five-fold; single runs examined | Nothing in the design |
| Patient-level uncertainty | Paired bootstrap | Nothing |
| Fold variability | Measured in 13 cancers | Little |
| Seed variability | Mixed with folds | Separation. Minor: a reader needs the total |
| Model-to-model agreement | Not reported as such. They do show that similar models give smaller variance (Figure 2b, p. 11) | Direct measurement, and its use |
| Detectable gain | Absent | **Open here**, but see section 6 |
| Generalisation across cohorts | 13 cancers, held-out sites, CPTAC-3 | Nothing we could improve |
| Audit of published papers | Twelve selected studies, "illustrative" (p. 2); one method re-implemented | **A systematic audit** |

**Correction to Stage 3C.** It listed cross-validation and censored outcomes as differences from other work. Against this paper, neither is a difference.

## 6. Strongest rejection argument

> "The authors ask how often a single five-fold C-index gain is noise. Nguyen and Vafaee measured exactly this in 13 TCGA cancers, with a paired patient bootstrap and repeated partitions. The present study replaces omics with slides. The promised 'smallest supportable gain' follows from their published standard deviations by simple multiplication, and corrected tests for resampled data have existed since 2003. Moreover, their results show that the noise depends on *which two models* are compared, so the proposed threshold per cohort does not exist. The practical advice, to repeat the cross-validation and bootstrap the paired difference, is already in their paper."

### How well does it hold up?

**"The threshold follows by multiplication": mostly true.**
[Interpretation, our arithmetic] A standard deviation of 0.012–0.022 between runs gives a 95% band of about ±0.024 to ±0.043 around the five-run mean. It would be up to about 12% wider if deviations from a mean that includes the run itself were not corrected for. This covers folds and seeds only, not new patients. It is rough, but a reviewer can do it in a minute.

**"No threshold per cohort exists": the most serious point.**
- Between-run standard deviations ranged from 0.009 to 0.022 across the comparisons (p. 14).
- For one comparison, the bootstrap standard deviation ran from about 0.005 to 0.024 across cancers (read from Figure 2b). It rose with the weight given to the second model (rank correlation 0.83, p. 11).
- [Interpretation] So the noise depends on how alike the two models are, and published tables do not show that. Bhardwaj et al. (2026) say the same of their noise floor: it "depends on the pair of models, not only on the dataset".

**"A corrected t-test is enough": partly true.**

| Situation | Is there an established answer? |
|---|---|
| Authors can re-run their models | **Yes.** Repeat the cross-validation, bootstrap the paired difference, or use a corrected resampled t-test |
| Patient-level predictions are public | **Mostly.** Paired comparison handles patient sampling. Fold variation still needs new training |
| Only a published table from one run exists | **Not that we know of.** Variation between runs and agreement between models are both missing. A corrected t-test on five folds needs per-fold *paired* differences, and its error rate with few deaths would need checking |

**"Only the modality differs": true for the first half of C2-R.** The second half differs in aim, but its promised form is doubtful.

### Is anything left scientifically meaningful?

Yes, but it is modest. It helps people read an existing literature that cannot be re-run. It does not help authors of new studies, who should simply repeat their cross-validation.

## 7. Final verdict with evidence

### REVISE C2-R

| Part of C2-R | Status | Evidence |
|---|---|---|
| "How likely is that gain to disappear or reverse?" | **Largely covered in substance.** Exact probability absent | p. 14, Figure 3, Table 2 |
| "Under new folds and seeds" | **Covered**, without separating the two | pp. 5, 14 |
| "How large must a gain be?" | **Not covered**, but a single answer per cohort looks unattainable | p. 7; Figure 2b |
| "Slide-based" | Not covered; not enough alone | Section 2.1 |
| Audit of many papers | **Not covered** | p. 2 |

**Why not REJECT?** The option requires the main contribution to be already covered. Stage 3C named the validated rule as the main contribution, and this paper contains none.

**Why not INSUFFICIENT EVIDENCE?** The full main text was read. The supplement is missing, but nothing in the main text suggests it holds the rule.

**Why not simply pass?** The Stage 3C pass mark was met on paper: no general rule, no large audit. That mark was too easy. It did not ask whether the rule could exist.

### The only difference we can still defend

> **When only a published table from one five-fold run is available, can the reliability of a claimed C-index gain be judged at all, given that the noise depends on how similar the two models are?**

- It replaces "one threshold per cohort" with a *range* based on plausible agreement between models.
- **"No, it cannot be judged" is a possible and useful answer.** It would support requiring repeated runs and shared predictions.
- **Its weak point:** using an assumed range of agreement is close to what Christodoulou et al. (2025) did for accuracy and Dice. The new part would be the C-index under cross-validation. A reviewer may call that an extension, not a contribution.

**Confidence:** high that the first half of C2-R is covered; moderate that the remaining difference is real; **low that it is strong enough for a main thesis question.** Our honest expectation is that Gate 2 could well end it.

## 8. Questions that require a human expert

**For a biostatistician (these decide the project)**
1. From fold means and standard deviations of one five-fold run, can anything valid be said about a *paired* difference in C-index? If not, is a range based on assumed correlation useful or arbitrary?
2. Is the corrected resampled t-test acceptable for a C-index with 14–54 deaths per test fold?
3. Which target matters: new folds on the same patients, or new patients? C2-R mixes them.
4. Is the remaining question a contribution, or a textbook exercise?

**If the answer to 1 is "nothing useful", or to 4 is "an exercise", reject C2-R.**

**For the team or a supervisor**
1. Can you get the supplement through a browser or the library? Read Table S6 and Notes 1–2 first.
2. Would you email the authors? Ask whether they plan a detection rule, a slide-based extension or a code release. Any of these could overtake us.
3. Would the department accept a methods result whose answer may be "this cannot be judged"?

Gate 2 has not been started.

## Sources

- Nguyen R, Vafaee F (2026). Evaluation effects can rival reported concordance gains in cross-cancer survival prediction. bioRxiv, version 1. https://doi.org/10.64898/2026.11.05.764739 *(main text in full; supplement not obtained)*
- Christodoulou E, et al. (2025). False promises in medical imaging AI? https://arxiv.org/abs/2505.04720 *(read in Stage 3C)*
- Bhardwaj S, Rawat D, Koul R (2026). Is the gain real? https://doi.org/10.5281/zenodo.24434230 *(read in Stage 3C)*
- Nadeau C, Bengio Y (2003). Inference for the generalization error. https://doi.org/10.1023/A:1024068626366 *(not read directly)*
- Stage 3C report: [NOVELTY_VERIFICATION_3C.md](NOVELTY_VERIFICATION_3C.md)

*AI disclosure: access, reading and drafting were done by an AI assistant. Check the quoted passages before citing them.*
