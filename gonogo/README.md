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

## Running the test on Colab
Pick a GPU runtime and mount Drive. Copy `rna_all.npz` (21 MB, ask a team member) to a Drive folder, called `$D` below.

```bash
git clone https://github.com/PanthaProtick/scope-analysis && cd scope-analysis   # use the branch that has gonogo/code/train.py
git clone --depth 1 https://github.com/mahmoodlab/SurvPath
git clone --depth 1 https://github.com/BearCleverProud/MoME
pip install einops nystrom-attention admin-torch pyarrow huggingface_hub

# 1. Slide features, once per cancer: 8 GB of downloads in total, about 2 GB kept per cancer
mkdir -p $D/features $D/results
python gonogo/code/prep_features.py KIRC pilot $D/features
python gonogo/code/prep_features.py BLCA pilot $D/features

# 2. Timing: one epoch of each model. Do this before anything else
python gonogo/code/train.py --survpath SurvPath --mome MoME --feat $D/features --rna $D/rna_all.npz --out $D/results --timing

# 3. The real runs: the same command without --timing. After a disconnect, run it again; finished runs are skipped
#    To share the work, give each person different --models, --cancers or --reps

# 4. The decision, once every run is finished
python gonogo/code/analyse.py $D/results
```

**Settings:** ABMIL, mean pooling and SurvPath use the SurvPath paper's (RAdam, learning rate 5e-4, weight decay 1e-3). MoME uses its own paper's (Adam, 2e-4, 1e-5). Each model scales the gene data the way its own code does.

**Watch for:** one hospital holds 69 of KIRC's 161 deaths. KIRC folds therefore range from 11 to 69 deaths, and the small ones give noisy scores.

## Files
- `code/fetch_rna.py` builds `rna_all.npz` (1,296 patients × 6,912 gene probes; not in git)
- `code/check_rna.py` compares it with SurvPath's tables and prints the cohort sizes
- `code/prep_features.py` streams the slide features and keeps up to 4,096 patches per patient
- `code/train.py` trains every model and saves the validation and test score of every epoch
- `code/analyse.py` applies the decision rule; written before any results existed

The two expression scripts need a clone of github.com/mahmoodlab/SurvPath. `fetch_rna.py` also needs the Xena gene map, linked in its header.
