"""Apply the decision rule in ../PLAN.md. Written before any results existed.  python analyse.py results [--cancers BLCA KIRC HNSC]"""
import argparse, glob, itertools, json
import numpy as np
from scipy.stats import t as tdist
ap = argparse.ArgumentParser(); ap.add_argument('dir'); ap.add_argument('--cancers', nargs='+', default=['BLCA', 'KIRC']); A = ap.parse_args()
R = {(o['cancer'], o['model'], o['rep'], o['fold']): o for o in (json.load(open(f)) for f in glob.glob(A.dir + '/*.json'))}
MODELS = ('clin', 'mean', 'abmil', 'survpath', 'mome'); U, H, LV, LT = {}, {}, {}, {}
for c in A.cancers:
    for m in MODELS:
        runs = [R.get((c, m, r, k)) for r in range(5) for k in range(5)]; missing = sum(x is None for x in runs)
        if missing: raise SystemExit(f'{c} {m}: {missing} of 25 runs missing. The rule needs all of them.')
        if m != 'clin' and {o['epochs'] for o in runs} != {20}: raise SystemExit(f'{c} {m}: every run must have 20 epochs')
        b = [int(np.argmax(o['val'])) for o in runs]                 # first best epoch, as MoME's code does
        U[c, m] = np.array([o['val'][i] for o, i in zip(runs, b)]); H[c, m] = np.array([o['test'][i] for o, i in zip(runs, b)])
        LV[c, m] = np.array([o['val'][-1] for o in runs]); LT[c, m] = np.array([o['test'][-1] for o in runs])

def interval(x, level):
    """Mean over cancers of x[c] (25 paired differences), Nadeau-Bengio corrected (test/train = 20/60)."""
    n = len(x[0]); se = np.sqrt(sum(v.var(ddof=1) * (1 / n + 1 / 3) for v in x)) / len(x); m = float(np.mean([v.mean() for v in x])); h = tdist.ppf(.5 + level / 2, n - 1) * se
    return m, m - h, m + h

print('Mean C-index      usual  held-out  gap   | last epoch: validation, test')
for c in A.cancers:
    for m in MODELS: print(f'{c} {m:9s}      {U[c, m].mean():.3f}  {H[c, m].mean():.3f}   {(U[c, m] - H[c, m]).mean():+.3f} | {LV[c, m].mean():.3f}, {LT[c, m].mean():.3f}')
last = interval([np.mean([LV[c, m] - LT[c, m] for m in MODELS[1:]], 0) for c in A.cancers], .95)
print('\nCheck, last-epoch gap (should be near zero): %+.3f [%+.3f, %+.3f]' % last)

print('\nA. Do rankings change?'); ruleA = False
for i, j in itertools.combinations(('abmil', 'survpath', 'mome'), 2):
    swap = [(U[c, i] - U[c, j]).mean() * (H[c, i] - H[c, j]).mean() < 0 for c in A.cancers]
    v = interval([(U[c, i] - U[c, j]) - (H[c, i] - H[c, j]) for c in A.cancers], 1 - .05 / 3); hit = all(swap) and (v[1] > 0 or v[2] < 0); ruleA |= hit
    print(f'  {i} vs {j}: order swaps in {sum(swap)} of {len(swap)} cancers, change in lead %+.3f [%+.3f, %+.3f]' % v, '-> met' if hit else '')
print('\nB/C. Held-out, model minus age + stage'); low, gain = [], []
for m in ('survpath', 'mome', 'abmil', 'mean'):
    v = interval([H[c, m] - H[c, 'clin'] for c in A.cancers], .95); print(f'  {m}: %+.3f [%+.3f, %+.3f]' % v, '' if m in ('survpath', 'mome') else '(for reference, not in the rule)')
    if m in ('survpath', 'mome'): low.append(v[2] < .05); gain.append(v[1] > 0)
ruleB, ruleC = all(low), any(gain)
print(f'\nA {ruleA} | B {ruleB} | C {ruleC}  ->', 'GO' if ruleA or ruleB else 'RETHINK' if ruleC else 'UNCLEAR: add HNSC once' if len(A.cancers) < 3 else 'STILL UNCLEAR: RETHINK')
