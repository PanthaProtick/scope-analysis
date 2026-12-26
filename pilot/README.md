# Pilot: does picking the best epoch inflate survival scores? (2026-12-26)

Small feasibility test, not a publishable result.

- Data: TCGA BLCA, HNSC, KIRC. CONCH 5x patch features from TRACE (Hugging Face, IUCompPath/TRACE); overall survival, age and stage from cBioPortal (PanCancer Atlas).
- Models: mean pooling, max pooling, gated ABMIL, one-layer transformer. 64 patches per patient (48 for the transformer), 20 epochs, 3 repeats of 5 folds (60% train, 20% validation, 20% test).
- Conditions: `random` splits, `site` (whole hospitals kept in one fold), `shuffled` (outcomes shuffled, so there is nothing to learn).

| Average C-index | Best epoch, same fold | Same model, unseen fold | Gap |
|---|---|---|---|
| random | 0.656 | 0.634 | 0.022 |
| site | 0.646 | 0.617 | 0.028 |
| shuffled | 0.546 | 0.514 | 0.033 |

Age + stage Cox model (random splits): BLCA 0.661, HNSC 0.592, KIRC 0.761. Average image model: 0.613, 0.579, 0.710.

Limits: small models, low-resolution features, few repeats. It does not show whether model rankings change.

## Files
- `code/prep.py` builds `npz/` (needs the TRACE parquet files in `dl/`, which were not kept)
- `code/run.py` trains the models and writes `res_<cancer>_<condition>.json` (validation and test C-index per epoch)
- `code/clin.py` age + stage baseline, writes `clin.json`
- `code/an.py` prints the summary tables
- `dl/` clinical data; `npz/` prepared features and labels

## Rerun (needs torch and numpy; run from this folder; overwrites the saved results)
    python code/run.py "$PWD" BLCA random 3 20
    python code/clin.py "$PWD"
    python code/an.py "$PWD"
