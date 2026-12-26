"""Go/no-go test: train one model per split, score every epoch on validation AND test patients.

  python train.py --survpath SurvPath --mome MoME --feat features --rna rna_all.npz --out results \
                  --cancers BLCA KIRC --models clin mean abmil survpath mome
Each finished run is one JSON file in --out; runs that already exist are skipped, so after a disconnect
just run the same command again. Split the work with --models, --cancers or --reps.
Add --timing to run one epoch per model, print the projected cost and save nothing.
Settings follow the two papers; the rules are fixed in ../PLAN.md. Needs: torch numpy pandas einops nystrom-attention admin-torch
"""
import argparse, contextlib, csv, json, os, sys, time
import numpy as np, torch, torch.nn as nn

ap = argparse.ArgumentParser()
for a in ('survpath', 'mome', 'feat', 'rna', 'out'): ap.add_argument('--' + a, required=True)
ap.add_argument('--cancers', nargs='+', default=['BLCA', 'KIRC'])
ap.add_argument('--models', nargs='+', default=['clin', 'mean', 'abmil', 'survpath', 'mome'])
ap.add_argument('--reps', nargs='+', type=int, default=[0, 1, 2, 3, 4])
ap.add_argument('--folds', nargs='+', type=int, default=[0, 1, 2, 3, 4])
ap.add_argument('--epochs', type=int, default=20)
ap.add_argument('--patches', type=int, default=4096)
ap.add_argument('--device', default='cuda' if torch.cuda.is_available() else 'cpu')
ap.add_argument('--timing', action='store_true')
A = ap.parse_args(); dev = torch.device(A.device)
if dev.type == 'cpu': torch.Tensor.cuda = lambda s, *a, **k: s      # MoME calls .cuda() directly

# SurvPath paper: "SurvPath, baselines and ablations" use RAdam, 5e-4, 1e-3, batch 1. Its scripts add alpha 0.5, cosine with 1 warm-up epoch.
# MoME paper and code: Adam, 2e-4, 1e-5, alpha 0, gradients accumulated over 32 patients. Both oversample rare classes.
SP = dict(opt='radam', lr=5e-4, wd=1e-3, alpha=.5, accum=1, cosine=True)
CFG = dict(mean=SP, abmil=SP, survpath=SP, mome=dict(opt='adam', lr=2e-4, wd=1e-5, alpha=0., accum=32, cosine=False))

# ---------- data ----------
R = np.load(A.rna); RX = R['X']; col = {}
for j, g in enumerate(R['gene']):                                    # several probes per gene: keep the most expressed
    if g not in col or RX[:, j].mean() > RX[:, col[g]].mean(): col[g] = j
RROW = {c: i for i, c in enumerate(R['case'])}

def groups(name):
    G = {}
    for r in csv.DictReader(open(f'{A.survpath}/datasets_csv/metadata/{name}.csv')):
        for k, v in r.items():
            if v and v in col: G.setdefault(k, set()).add(v)
    return [[col[g] for g in sorted(v)] for v in G.values()]
GROUPS = dict(survpath=groups('combine_signatures'), mome=groups('signatures'))

def load(c, need_x):
    z = np.load(f'{A.feat}/{c}.npz'); ids = np.array([str(i)[:12] for i in z['ids']]); keep = [i for i in range(len(ids)) if ids[i] in RROW]
    d = dict(ids=ids[keep], T=z['t'][keep].astype(float), E=z['e'][keep].astype(int), age=z['age'][keep].astype(float), stage=z['stage'][keep].astype(float))
    d['site'] = np.array([i.split('-')[1] for i in d['ids']]); d['rna'] = RX[[RROW[i] for i in d['ids']]]
    if need_x:                                                       # 'off' = patients concatenated; else one fixed-size block each
        X = z['X']; off = z['off'] if 'off' in z else None
        d['X'] = [torch.from_numpy((X[off[i]:off[i + 1]] if off is not None else X[i])[:A.patches].astype(np.float16)).to(dev) for i in keep]
    return d

def folds_by_site(d, seed):
    """Whole hospitals stay in one fold; largest first, into the fold with the lightest load of patients and deaths."""
    r = np.random.default_rng(seed); s = d['site']; f = np.empty(len(s), int); load = np.zeros((5, 2))
    for a in sorted(r.permutation(np.unique(s)), key=lambda a: -(s == a).sum()):
        m = s == a; k = int(np.argmin(load.sum(1) + r.random(5) * .1)); f[m] = k; load[k] += [m.mean(), d['E'][m].sum() / d['E'].sum()]
    return f

def cindex(r, t, e):
    r = np.asarray(r); o = (t[:, None] < t[None]) & (e[:, None] == 1)
    return float((((r[:, None] > r[None]) + .5 * (r[:, None] == r[None])) * o).sum() / o.sum())

# ---------- models ----------
class MeanPool(nn.Module):
    def __init__(s, D, h=256):
        super().__init__(); s.f = nn.Sequential(nn.Linear(D, h), nn.ReLU(), nn.Dropout(.25)); s.o = nn.Linear(h, 4)
    def forward(s, x): return s.o(s.f(x).mean(0))

def repo_import(repo, module):
    """Both repositories call their package 'models', so forget the previous one before importing."""
    for k in [k for k in sys.modules if k.split('.')[0] in ('models', 'utils')]: del sys.modules[k]
    sys.path.insert(0, os.path.abspath(repo))
    try: return __import__(module, fromlist=['x'])
    finally: sys.path.pop(0)

def build(name, D):
    """Returns the model and a function (patches, gene groups) -> 4 logits."""
    if name == 'mean': m = MeanPool(D); f = lambda x, o: m(x)
    elif name == 'abmil':
        import pandas as pd
        m = repo_import(A.survpath, 'models.model_ABMIL').ABMIL(df_comp=pd.DataFrame(np.zeros((1, 1)))); m.attention_net[0] = nn.Linear(D, 256)
        f = lambda x, o: m(data_WSI=x)
    elif name == 'survpath':
        m = repo_import(A.survpath, 'models.model_SurvPath').SurvPath(omic_sizes=[len(g) for g in GROUPS[name]], wsi_embedding_dim=D, num_classes=4)
        f = lambda x, o: m(x_path=x[None], return_attn=False, **{f'x_omic{i + 1}': t for i, t in enumerate(o)})
    else:
        with contextlib.redirect_stdout(None):
            m = repo_import(A.mome, 'models.model_mome').MoMETransformer(n_bottlenecks=2, omic_sizes=[len(g) for g in GROUPS[name]])
        m.wsi_net[0] = nn.Linear(D, 512)
        cap = {}; m.classifier.register_forward_hook(lambda _m, _i, out: cap.__setitem__('z', out))   # logits before the sigmoid
        def f(x, o): m(x_path=x, **{f'x_omic{i + 1}': t for i, t in enumerate(o)}); return cap['z']
    return m.to(dev), lambda x, o: f(x, o).reshape(1, 4)

def nll(z, y, e, alpha):
    """Discrete-time survival loss used by both repositories; y = time bin, e = 1 if the patient died."""
    h = torch.sigmoid(z)[0]; S = torch.cat([h.new_ones(1), torch.cumprod(1 - h, 0)]); lg = lambda v: torch.log(v.clamp(min=1e-7))
    dead = -(lg(S[y]) + lg(h[y])) if e else z.new_zeros(()); alive = z.new_zeros(()) if e else -lg(S[y + 1])
    return (1 - alpha) * (dead + alive) + alpha * dead

def run(name, d, tr, va, te, seed):
    torch.manual_seed(seed); np.random.seed(seed); cfg = CFG[name]; T, E = d['T'], d['E']
    q = np.quantile(T[tr][E[tr] == 1], [.25, .5, .75]); y = np.digitize(T, q)            # bins from training patients only
    omic = None
    if name in GROUPS:
        g = d['rna']
        if name == 'survpath': lo, hi = g[tr].min(), g[tr].max(); g = (g - lo) / (hi - lo) * 2 - 1      # one range for all genes
        else: sd = g[tr].std(0); g = (g - g[tr].mean(0)) / np.where(sd > 0, sd, 1)                      # each gene separately
        g = torch.tensor(g, dtype=torch.float32, device=dev); idx = [torch.tensor(i, device=dev) for i in GROUPS[name]]; omic = lambda i: [g[i, k] for k in idx]
    net, fw = build(name, d['X'][0].shape[1])
    opt = torch.optim.RAdam(net.parameters(), cfg['lr'], weight_decay=cfg['wd'], decoupled_weight_decay=True) if cfg['opt'] == 'radam' else torch.optim.Adam(net.parameters(), cfg['lr'], weight_decay=cfg['wd'])
    n = len(tr); tot = n * A.epochs
    sch = torch.optim.lr_scheduler.LambdaLR(opt, lambda s: s / n if s < n else .5 * (1 + np.cos(np.pi * (s - n) / max(1, tot - n)))) if cfg['cosine'] and A.epochs > 1 else None
    cls = y[tr] * 2 + E[tr]; w = torch.tensor(1. / np.bincount(cls, minlength=8)[cls]); both = np.r_[va, te]; val, tes, risks = [], [], []
    for ep in range(A.epochs):
        net.train()
        for b, j in enumerate(tr[torch.multinomial(w, n, replacement=True).numpy()]):
            loss = nll(fw(d['X'][j].float(), omic(j) if omic else None), int(y[j]), int(E[j]), cfg['alpha']) / cfg['accum']; loss.backward()
            if (b + 1) % cfg['accum'] == 0: opt.step(); opt.zero_grad(set_to_none=True); sch and sch.step()
        net.eval()
        with torch.no_grad(): r = np.array([-torch.cumprod(1 - torch.sigmoid(fw(d['X'][j].float(), omic(j) if omic else None)), 1).sum().item() for j in both])
        if not np.isfinite(r).all(): raise RuntimeError(f'{name}: non-finite risk at epoch {ep}')
        val.append(cindex(r[:len(va)], T[va], E[va])); tes.append(cindex(r[len(va):], T[te], E[te])); risks.append(r.round(5).tolist())
    return dict(val=val, test=tes, risk=risks)

def cox(d, tr, va, te):
    """Age + stage. Missing stage gets the training median plus a flag."""
    T, E, s = d['T'], d['E'], d['stage']; s0 = np.nanmedian(s[tr]); a = np.where(np.isnan(d['age']), np.nanmedian(d['age'][tr]), d['age'])
    Z = np.c_[a, np.where(np.isnan(s), s0, s), np.isnan(s)]; x = torch.tensor((Z - Z[tr].mean(0)) / (Z[tr].std(0) + 1e-6)); o = tr[np.argsort(-T[tr])]
    b = torch.zeros(3, dtype=torch.double, requires_grad=True); opt = torch.optim.LBFGS([b], max_iter=100)
    def step():
        opt.zero_grad(); h = x[o] @ b; l = -((h - torch.logcumsumexp(h, 0)) * torch.tensor(E[o])).sum() / E[o].sum() + .01 * (b ** 2).sum(); l.backward(); return l
    opt.step(step); r = (x @ b).detach().numpy(); return dict(val=[cindex(r[va], T[va], E[va])], test=[cindex(r[te], T[te], E[te])], risk=[r[np.r_[va, te]].round(5).tolist()])

# ---------- run ----------
if __name__ == '__main__':
    os.makedirs(A.out, exist_ok=True); planned = 25 * 2
    if A.timing: A.reps, A.folds, A.epochs = [0], [0], 1
    for c in A.cancers:
        d = load(c, any(m != 'clin' for m in A.models)); print(c, 'patients', len(d['ids']), 'deaths', d['E'].sum(), 'device', dev, flush=True)
        for rep in A.reps:
            f = folds_by_site(d, rep)
            for k in A.folds:
                te, va = np.where(f == k)[0], np.where(f == (k + 1) % 5)[0]; tr = np.where((f != k) & (f != (k + 1) % 5))[0]
                assert not set(d['site'][te]) & set(d['site'][np.r_[tr, va]]) and not set(d['site'][va]) & set(d['site'][tr])
                for m in A.models:
                    p = f'{A.out}/{c}_{m}_r{rep}_f{k}.json'
                    if os.path.exists(p) and not A.timing: continue
                    t0 = time.time()
                    if dev.type == 'cuda': torch.cuda.reset_peak_memory_stats()
                    o = cox(d, tr, va, te) if m == 'clin' else run(m, d, tr, va, te, rep * 10 + k); s = time.time() - t0
                    mem = f', peak GPU memory {torch.cuda.max_memory_allocated() / 1e9:.1f} GB' if dev.type == 'cuda' else ''
                    if A.timing: print(f'{c} {m}: {s:.0f} s for one epoch, about {s * 20 / 60:.0f} min per 20-epoch run and {s * 20 * planned / 3600:.1f} h for all {planned}{mem}', flush=True); continue
                    o.update(cancer=c, model=m, rep=rep, fold=k, epochs=A.epochs, patches=A.patches, n=[len(tr), len(va), len(te)], ids=d['ids'][np.r_[va, te]].tolist(), seconds=round(s, 1))
                    with open(p + '.tmp', 'w') as h: json.dump(o, h)
                    os.replace(p + '.tmp', p); b = int(np.argmax(o['val']))
                    print(f'{c} {m} rep {rep} fold {k}: best epoch {b + 1}, usual {o["val"][b]:.3f}, held-out {o["test"][b]:.3f}, {s:.0f} s{mem}', flush=True)
