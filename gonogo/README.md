# Go/no-go test

The test itself is in [PLAN.md](PLAN.md). This page records the data check behind it (2026-12-26).

## Can the gene expression be prepared? Yes
- **Source:** UCSC Xena, Toil hub, dataset `tcga_RSEM_gene_tpm`. The fetch takes about 40 seconds and needs no large download.
- **Matches SurvPath's shipped tables:** BLCA agrees on all 4,999 genes for 360 patients. HNSC agrees for 390 of 391 patients. The exception, TCGA-UF-A71A, has both a primary and a metastasis sample; we use the primary.
- **Gene coverage:** all 331 SurvPath pathways are complete. The six gene groups used by MoME are 96–100% complete.
- **Both real models train on it:** SurvPath and MoME each ran 12 training steps on KIRC patients with CONCH features (CPU, 192 patches). This shows the inputs fit, not that the models perform well.

| Cancer | Pilot patients | With expression | Deaths | Also age + stage | Hospitals |
|---|---|---|---|---|---|
| BLCA | 383 | 378 | 170 | 376 | 33 |
| HNSC | 445 | 435 | 201 | 388 | 26 |
| KIRC | 488 | 483 | 161 | 483 | 18 |

## What the released code does
- **MoME** reports the highest validation C-index over all epochs (`utils/core_utils.py`, lines 227–246).
- **SurvPath** reports the last epoch, not the best. Its script does loop over 16 learning-rate and weight-decay settings, and its splits have no test set. Whether the paper's settings were chosen on the reported folds still needs checking in the paper.
- **Both** set the survival-time bins using all patients, including the validation fold.
- **To confirm:** from reading the code, MoME's router, which picks the fusion type, appears never to receive a training signal. Not tested.

## Files
- `code/fetch_rna.py` builds `rna_all.npz` (1,296 patients × 6,912 gene probes; not in git)
- `code/check_rna.py` compares it with SurvPath's tables and prints the cohort sizes

Both need a clone of github.com/mahmoodlab/SurvPath. `fetch_rna.py` also needs the Xena gene map, linked in its header.
