# When can uniform best-epoch reporting change a ranking? Toy model, no pathology data.
# Two models, true C-index difference d; per-fold val noise shared between models (same patients) + epoch noise; selection = max over m effective looks.
import numpy as np
g=np.random.default_rng(1); N=20000; K=5
def run(d,sA,sB,m,shared=.05):
    f=g.normal(0,shared,(N,K,1)); A=d+f+g.normal(0,sA,(N,K,m)); B=f+g.normal(0,sB,(N,K,m))
    best=A.max(-1).mean(1)-B.max(-1).mean(1); last=A[...,-1].mean(1)-B[...,-1].mean(1)
    return best.mean()-d,(best<0).mean(),(last<0).mean()
print('A truly better by d. s = epoch-to-epoch SD of val C-index. Columns: bias in difference | P(wrong winner) best-epoch | last-epoch')
for d in(.005,.01,.02):
    for sA,sB in((.01,.01),(.01,.02),(.01,.03)):
        print(d,'sA',sA,'sB',sB,'%.4f | %.2f | %.2f'%run(d,sA,sB,8))
