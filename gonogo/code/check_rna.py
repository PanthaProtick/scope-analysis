"""Compare fetched expression with SurvPath's shipped tables, and report cohort sizes.
Usage: python3 check_rna.py <SurvPath repo> <rna_all.npz> <pilot dir>"""
import csv, sys
from collections import Counter
import numpy as np
repo, f, pilot = sys.argv[1:4]
d = np.load(f); X, gene, case, cancer = d['X'], d['gene'], d['case'], d['cancer']
col = {}
for j, g in enumerate(gene): col.setdefault(g, []).append(j)
print('genes with more than one probe:', sum(len(v) > 1 for v in col.values()))
for c in ('BLCA', 'HNSC'):
    rows = list(csv.reader(open(f'{repo}/datasets_csv/raw_rna_data/combine/{c.lower()}/rna_clean.csv')))
    h = rows[0][1:]; ref = {r[0]: r[1:] for r in rows[1:]}
    idx = [i for i in range(len(case)) if cancer[i] == c and case[i] in ref]
    R = np.array([[float(v or 'nan') for v in ref[case[i]]] for i in idx]); A = X[idx]
    miss = [g for g in h if g not in col]; ok = amb = 0; bad = []; rank = Counter()
    for k, g in enumerate(h):
        if g not in col: continue
        m = [np.nanmax(np.abs(A[:, j] - R[:, k])) < .01 for j in col[g]]
        ok += any(m)
        if not any(m): bad.append((g, round(float(np.nanmean(np.abs(A[:, col[g][0]] - R[:, k]))), 2)))
        elif len(m) > 1: rank[m.index(True)] += 1
    print(c, 'patients compared', len(idx), '| genes', len(h), 'matching', ok, 'not matching', len(bad), 'no probe', len(miss), miss[:12])
    print('   examples not matching', bad[:8], '| probe used when several', dict(rank))
sig = {}
for r in csv.DictReader(open(f'{repo}/datasets_csv/metadata/signatures.csv')):
    for k, v in r.items():
        if v: sig.setdefault(k, set()).add(v)
print('six-group gene coverage', {k: f'{len(v & set(col))}/{len(v)}' for k, v in sig.items()})
P = {}
for r in csv.DictReader(open(f'{repo}/datasets_csv/metadata/combine_signatures.csv')):
    for k, v in r.items():
        if v: P.setdefault(k, set()).add(v)
cov = [len(v & set(col)) / len(v) for v in P.values()]; print('pathways', len(P), 'lowest gene coverage %.2f' % min(cov), 'fully covered', sum(x == 1 for x in cov))
for c in ('BLCA', 'HNSC', 'KIRC'):
    z = np.load(f'{pilot}/npz/{c}.npz'); ids = np.array([str(i)[:12] for i in z['ids']]); m = np.isin(ids, case)
    e, st, ag = z['e'][m], z['stage'][m].astype(float), z['age'][m].astype(float); full = ~np.isnan(st) & ~np.isnan(ag); site = np.array([i.split('-')[1] for i in ids[m]])
    print(c, 'patients', len(ids), 'with expression', m.sum(), 'deaths', int(e.sum()), '| also age+stage', full.sum(), 'deaths', int(e[full].sum()), '| hospitals', len(set(site)))
