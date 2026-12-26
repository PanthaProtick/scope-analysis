"""Stream CONCH features for one cancer from TRACE and keep up to 4,096 patches per patient. One shard on disk at a time.
  python prep_features.py KIRC <pilot dir with dl/KIRC.json> <out dir> [magnification, default 20x]
Needs: numpy pyarrow huggingface_hub. Writes <out dir>/<cancer>.npz with X (all patients' patches), off, ids, t, e, age, stage."""
import collections, json, os, sys, tempfile
import numpy as np, pyarrow.parquet as pq
from huggingface_hub import HfApi, hf_hub_download
c, pilot, out = sys.argv[1:4]; mag = sys.argv[4] if len(sys.argv) > 4 else '20x'; CAP = 4096; rng = np.random.default_rng(0); REPO = 'IUCompPath/TRACE'
cl = collections.defaultdict(dict)
for r in json.load(open(f'{pilot}/dl/{c}.json')): cl[r['patientId']][r['clinicalAttributeId']] = r['value']
files = sorted(f for f in HfApi().list_repo_files(REPO, repo_type='dataset') if f.startswith(f'data/TCGA-{c}/conch_v1/{mag}/')); assert files, 'no feature files found'
P, seen = {}, collections.Counter()                                  # patient -> (random keys, patches): keeps the CAP smallest keys, a uniform sample
for f in files:
    with tempfile.TemporaryDirectory(dir=out) as tmp:
        p = hf_hub_download(REPO, f, repo_type='dataset', local_dir=tmp)
        for b in pq.ParquetFile(p).iter_batches(batch_size=1, columns=['slide_id', 'case_submitter_id', 'embeddings']):
            for s, i, e in zip(b.column(0).to_pylist(), b.column(1).to_pylist(), b.column(2)):
                if '-DX' not in s: continue                          # diagnostic slides only
                v = e.values.flatten().to_numpy(zero_copy_only=False).reshape(-1, 512).astype(np.float16); k = rng.random(len(v)); seen[i] += len(v)
                if i in P: k, v = np.r_[P[i][0], k], np.concatenate([P[i][1], v])
                j = np.argsort(k)[:CAP]; P[i] = (k[j], v[j].copy())
    print(f, 'patients so far', len(P), flush=True)
ST = {'I': 1, 'II': 2, 'III': 3, 'IV': 4}; X, off, ids, t, ev, age, stg = [], [0], [], [], [], [], []
for i in sorted(P):
    a = cl.get(i, {})
    try: m, e = float(a['OS_MONTHS']), int(a['OS_STATUS'][0])
    except (KeyError, ValueError): continue
    if m <= 0: continue
    X.append(P[i][1]); off.append(off[-1] + len(P[i][1])); ids.append(i); t.append(m); ev.append(e); age.append(float(a.get('AGE', 'nan') or 'nan'))
    stg.append(ST.get(a.get('AJCC_PATHOLOGIC_TUMOR_STAGE', '').upper().replace('STAGE', '').strip().rstrip('ABC'), np.nan))
np.savez(f'{out}/{c}.npz', X=np.concatenate(X), off=off, ids=ids, t=t, e=ev, age=age, stage=stg)
print(c, 'patients', len(ids), 'deaths', sum(ev), 'patches kept', off[-1], 'median available', np.median([seen[i] for i in ids]))
