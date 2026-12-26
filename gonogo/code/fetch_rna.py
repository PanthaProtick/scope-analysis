"""Fetch TCGA gene expression, log2(TPM + 0.001), from UCSC Xena's Toil hub for the pilot patients.

Same source and unit as the tables shipped with SurvPath, but only the genes and patients we need.
Usage: python3 fetch_rna.py <SurvPath repo> <probemap.tsv> <pilot dir> <out dir>
probemap: https://toil.xenahubs.net/download/probeMap/gencode.v23.annotation.gene.probemap
"""
import csv, json, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
import numpy as np

HUB, DS = 'https://toil.xenahubs.net/data/', 'tcga_RSEM_gene_tpm'
repo, pmap, pilot, out = sys.argv[1:5]

def query(s, tries=4):
    for k in range(tries):
        try:
            r = urllib.request.Request(HUB, data=s.encode(), headers={'Content-Type': 'text/plain'})
            return json.loads(urllib.request.urlopen(r, timeout=90).read())
        except Exception:
            if k == tries - 1: raise
            time.sleep(3 * (k + 1))

def vec(x): return '[' + ' '.join(json.dumps(i) for i in x) + ']'

def samples():
    return query('(map :value (query {:select [:value] :from [:dataset] :join [:field [:= :dataset.id :dataset_id] '
                 ':code [:= :field.id :field_id]] :where [:and [:= :dataset.name "%s"] [:= :field.name "sampleID"]]}))' % DS)

# genes: every gene in SurvPath's 'combine' table plus every gene in the six MCAT/MoME groups
meta = f'{repo}/datasets_csv/'
genes = set(next(csv.reader(open(meta + 'raw_rna_data/combine/blca/rna_clean.csv')))[1:])
for r in csv.DictReader(open(meta + 'metadata/signatures.csv')): genes |= {v for v in r.values() if v}
probes = sorted((r['gene'], r['id']) for r in csv.DictReader(open(pmap), delimiter='\t') if r['gene'] in genes)
print('genes wanted', len(genes), 'found', len({g for g, _ in probes}), 'probes', len(probes), flush=True)

have = {}
for s in sorted(samples()):            # primary tumour samples only (code 01); first one if repeated
    if s[13:15] == '01': have.setdefault(s[:12], s)
who = [(c, i, have[i]) for c in ('BLCA', 'HNSC', 'KIRC')
       for i in (str(x)[:12] for x in np.load(f'{pilot}/npz/{c}.npz')['ids']) if i in have]
ss = [w[2] for w in who]
print('patients with expression', len(who), flush=True)

def chunk(k):
    v = query('(fetch [{:table "%s" :columns %s :samples %s}])' % (DS, vec([p for _, p in probes[k:k + 200]]), vec(ss)))
    return k, np.array([[np.nan if x is None else x for x in row] for row in v], np.float32)

X, t0 = np.full((len(ss), len(probes)), np.nan, np.float32), time.time()
with ThreadPoolExecutor(4) as ex:       # 4 at a time: gentle on a public server
    for n, (k, v) in enumerate(ex.map(chunk, range(0, len(probes), 200))):
        X[:, k:k + 200] = v.T
        if n % 8 == 0: print(k, round(time.time() - t0), 's', flush=True)
np.savez_compressed(f'{out}/rna_all.npz', X=X, gene=[g for g, _ in probes], probe=[p for _, p in probes],
                    case=[w[1] for w in who], cancer=[w[0] for w in who])
print('saved', X.shape, 'missing values', int(np.isnan(X).sum()), round(time.time() - t0), 's')
