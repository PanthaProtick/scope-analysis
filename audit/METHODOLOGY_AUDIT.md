# Methodology audit

*Audited 26 December 2026. Covers `pilot/` and the plan in `README.md`. No existing file was changed.*

## Verdict

**The code does what the pilot notes say, and the headline numbers are genuine.** Every printed table reproduces from the saved results. We found one real leak, and it does not change the clinical scores.

**The design supports one claim only:** in small models on small cohorts, the best validation score is higher than the test score of the same model. It cannot support claims about published models, rankings, hospitals or clinical value.

## 1. What we re-ran

| Check | Result |
|---|---|
| `an.py` on the saved results | All README and pilot figures match |
| Cohorts rebuilt from TRACE and `pilot/dl/` | Same patients: 383, 445 and 488, with 173, 204 and 165 deaths |
| Clinical Cox model re-fitted with separate code | All 90 fits match `clin.json` to four decimals |
| Re-training with an unmodified copy of `run.py`: HNSC, all three conditions, 180 runs | Same results. 84–90% of the epoch scores are identical, and the largest difference is 0.007. The gaps agree to within 0.0002 |
| The same check with `code/run_audit.py` (identical logic for these conditions): BLCA (random) and KIRC (random and site), first repeat, 60 runs | Same results. 91–92% of the epoch scores are identical, and the largest difference is 0.003 |

## 2. Confirmed errors

These are facts about the code or text, not risks.

| # | Where | Error | Effect |
|---|---|---|---|
| E1 | `pilot/code/clin.py`, line 6 | Missing stage is filled with the median of **all** patients, test fold included. This is preprocessing leakage | **None measurable.** Using the training median gives the same C-index to three decimals in every cancer and split. HNSC is the only cohort with many missing stages (47 of 445) |
| E2 | README, "Hospitals kept apart" and "whole hospitals" | The code separates **tissue source site codes**, not hospitals. Some codes are not hospitals: A3 is the International Genomics Consortium (49 of 512 KIRC patients in the clinical file) and CF is ILSBio, a tissue supplier (22 of 411 BLCA patients) | Wording overclaims. Patients from one hospital may still sit in different folds |
| E3 | README, "What the pilot found" | Winner agreement is given for random splits only (4 of 9). With site splits the same count is **1 of 9**, and it is not reported | Selective reporting, probably unintended |
| E4 | `run.py`, line 47–49 | Only the C-index per epoch is saved, not patient-level risk | Blocks paired tests, bias correction and any other metric |
| E5 | `pilot/README.md` | No download script, no TRACE revision, no package versions, and the `prep.py` command is missing | A new user cannot rebuild the pilot from the text alone |
| E6 | `run.py`, lines 26, 36 and 41 | The repeat number sets both the split and the model seed | Split variation and training variation cannot be separated |

## 3. Item-by-item review

| Topic | What was done | Assessment |
|---|---|---|
| **Data provenance** | Features from TRACE, outcomes from cBioPortal PanCancer Atlas | Public and still available. Version not recorded (E5). TRACE's extraction quality was taken on trust |
| **Patient separation** | One row per patient; slides pooled before splitting | **Correct.** No patient sits in two folds of a run |
| **Site grouping** | Greedy assignment by TSS code | Works, but folds are very uneven: in KIRC the validation folds hold 12 to 70 deaths, in HNSC 16 to 98, in BLCA 28 to 41 |
| **Missing values** | Patients without usable survival dropped; stage imputed with an indicator | E1. Exclusions are not counted or explained |
| **Preprocessing** | Diagnostic slides only; 64 random patches per patient, fixed for all epochs | No outcome leakage. Heavy subsampling: the HNSC median is 234 patches |
| **Checkpoint selection** | Highest validation C-index in 20 epochs, first one if tied | Correct for the question. Only one rule is studied |
| **Test isolation** | Test fold never used for training or selection | **Correct within a run.** Across the rotation, each fold is validation once and test once, so the folds of a repeat are dependent |
| **Survival model** | Discrete hazards, 4 bins from training events, alpha = 0 | Bins use training data only: correct. Overall survival, while SurvPath and MMP use disease-specific survival |
| **Metric** | Harrell's C | Correctly coded. No censoring adjustment, no time horizon, no calibration |
| **Intervals and tests** | **None reported** | The main statistical weakness |
| **Baselines** | Age + stage Cox model | Useful, but omits sex and grade, and is compared with the *average* of four image models |
| **Hyperparameters** | One fixed setting | No tuning bias, but the image models are probably under-trained |

## 4. Risks (possible, not proven)

- **Endpoint noise.** Overall survival counts deaths from other causes. In the cBioPortal files, 43 of 181 BLCA deaths, 66 of 219 in HNSC and 51 of 170 in KIRC are coded as tumour-free. Disease-specific survival is cleaner but has 31–42% fewer events, so noisier scores and probably *more* optimism.
- **Age may win because of the endpoint.** Age predicts death from any cause. That favours the clinical baseline under overall survival.
- **Site can still leak.** Howard et al. 2021 could identify the submitting site from TCGA slides almost perfectly (KIRC AUROC 0.998).
- **Mixed staging editions.** BLCA, for example, contains cases staged under the 6th and 7th AJCC editions.
- **Selection after seeing results.** The three cancers, 20 epochs and other settings were not registered in advance.

## 5. Findings and their alternative explanations

### F1. "The best epoch raises the score by 0.022–0.033"

The gap mixes three things. We separated them:

| Condition | Gap | = Peak above the last epoch | + Validation fold easier than test | + Last epoch better on test |
|---|---|---|---|---|
| Random | 0.022 | 0.014 | 0.003 | 0.004 |
| Site | 0.028 | 0.023 | −0.004 | 0.009 |
| Shuffled | 0.033 | 0.032 | −0.001 | 0.002 |

*(Parts may not add up exactly because of rounding.)*

- **Interval for the gap** (resampling the three repeats within each cancer): random 0.016–0.029, site 0.022–0.034, shuffled 0.023–0.044. With three repeats these are indicative and probably too narrow.
- **Verdict:** the inflation is real. Part of it is that the chosen epoch is slightly worse on new patients, not only that the score is flattering.
- **Alternative: it depends on training settings.** A slow learning rate gives smooth curves. Half of the chosen epochs (random splits) fall in the last five. Models that overfit or oscillate could show more inflation, or could truly benefit from selection. **Test:** repeat over learning rate, training length and model size.
- **Alternative: it depends on the number of events.** In a fold of 89 patients with 38 events, pure noise gives a C-index standard error of about 0.055. **Test:** vary fold size with everything else fixed.

### F2. "The gap is larger when hospitals are kept apart"

- **It is one cancer, not a pattern.** The gap went from 0.013 to 0.033 in KIRC. It did not change in BLCA (0.024 both ways) or HNSC (0.028 both ways). The pooled figure hides this.
- **Alternative: uneven folds.** KIRC site folds hold as few as 12 deaths, and small folds give noisier maxima.
- **Test run in this audit:** we trained on random folds with exactly the same numbers of patients and deaths per fold as the site folds, but with sites mixed.

  | Three repeats each | Random | Size-matched | Site |
  |---|---|---|---|
  | KIRC: gap | 0.013 | 0.020 | 0.033 |
  | KIRC: peak above the last epoch | 0.013 | 0.015 | 0.032 |
  | HNSC: gap | 0.028 | 0.021 | 0.028 |
  | HNSC: peak above the last epoch | 0.014 | 0.011 | 0.020 |

- **Result: uneven folds do not explain it.** In KIRC they account for about a third of the increase at most. The peak above the last epoch was higher with site folds in all three KIRC repeats (0.026–0.037 against 0.015–0.016). **Our alternative explanation is mostly rejected for KIRC**, and separating sites may really make validation curves less stable.
- **Still a lead, not a finding:** three repeats, two cancers, and in HNSC the overall gap did not rise. BLCA was not tested.

### F3. "It happens even with shuffled outcomes"

- This is what theory predicts (Varma & Simon 2006). It is a sanity check.
- **Concern: the null is not at 0.5.** Test C-index under shuffling averages 0.514, and 0.541 for HNSC. Only nine shuffles were used, and all models and folds within a repeat share one shuffle. Over the nine, the mean at the last epoch is 0.515 with a standard error of 0.011 (t = 1.4), so chance is a sufficient explanation.
- **Test run in this audit:** three further HNSC shuffles gave 0.538, 0.468 and 0.514 (mean 0.507). Over all 12 shuffles the mean is 0.513, standard error 0.009. **This is consistent with chance; we found no sign of leakage.** The inflation appeared again (0.012, 0.031, 0.058).

### F4. "Picking the best epoch did not help"

- Last minus best on test: 0.004 (interval 0.000–0.009) with random splits, 0.009 (0.004–0.015) with site splits.
- **Alternative: nothing to gain.** Average test scores were still rising slowly at the end of training with random splits, so the last epoch was close to the best by design.
- **Do not generalise this.** **Test:** train until the models clearly overfit.
- **A lead worth following:** one epoch chosen by the *average* validation curve over the five folds cut the gap to 0.007 (random) and 0.000 (site), with test scores as good as the last epoch. This was found after the fact and needs confirming.

### F5. "The gap is as large as the differences between models"

- True, but it does not follow that rankings are wrong. **If all models gain equally, the order stays the same.**
- In a toy simulation, equal epoch noise made best-epoch reporting *more* reliable at finding the better model than the last epoch (10% wrong against 22%, for a true difference of 0.005). With twice the noise in the worse model, it chose wrongly 94% of the time. **Unequal noise is what matters.**
- **In the pilot,** the gap by model ran from 0.017 (mean pooling) to 0.027 (transformer) with random splits. The order changed with site splits (0.014 for max pooling, 0.035 for ABMIL and the transformer). Suggestive, not consistent.
- **Winner agreement** was 4 of 9 with random splits. Guessing would give 4 or more 17% of the time. Without any selection (last epoch on both sides) agreement was still only 5 of 9. **The models are too close to rank, whatever the rule.**

### F6. "Age and stage beat the average image model in all three cancers"

- **Alternative: the comparison is uneven.** It sets one clinical model against the mean of four image models, each at an epoch the pilot itself found to be worse than the last one.
- Against the strongest image model at its last epoch, the clinical lead with random splits shrinks from 0.048 to 0.031 (BLCA), **0.013 to 0.000 (HNSC)** and 0.051 to 0.031 (KIRC). Picking the strongest model after the fact favours the image side, so the truth lies between.
- **"All three cancers" does not hold for HNSC.** It is a tie.
- **Alternative: weak image models.** 5x features, 64 patches, no tuning. **Alternative: the endpoint**, as in section 4.
- **The right question is different:** does the slide add anything *to* age and stage? **Test:** fit clinical + slide risk on the same folds.

## 6. Required changes before any main study

1. Fix E1–E6. In particular, **save every patient's risk at every epoch**.
2. Use one patient-level analysis: paired bootstrap over patients, with split and seed as separate random effects.
3. Balance site folds on events, or use the published site-separated splits. Report events per fold.
4. Report overall *and* disease-specific survival, and name the primary endpoint in advance.
5. Report Uno's C, a time-dependent measure and calibration beside Harrell's C.
6. Baseline: age, sex, stage and grade where available, plus the clinical + slide model.
7. Run many more shuffles, at least 100 with a fast model.
8. State an equivalence margin, so that "rankings do not change" can be a real result.

## 7. How the figures here were made

Decomposition, model gaps, winner counts and clinical comparisons come from the saved `pilot/res_*.json` and `pilot/clin.json`. The scripts are in [code/](code/): `reanalysis.py` (needs only numpy), `rebuild_clinical.py`, `fold_events.py`, `ranking_simulation.py` and `run_audit.py`, a copy of `pilot/code/run.py` with one added condition and a start-repeat option. The simulations use made-up data and show direction, not size.
