# Cox on age + stage only, same folds as run.py (random and site), test fold only
import sys,json,numpy as np,torch
base=sys.argv[1]; torch.set_num_threads(1); out=[]
def cidx(r,t,e): o=(t[:,None]<t[None,:])&(e[:,None]==1); g=(r[:,None]>r[None,:])+.5*(r[:,None]==r[None,:]); return float((g*o).sum()/o.sum())
for c in('BLCA','HNSC','KIRC'):
    d=np.load(f'{base}/npz/{c}.npz'); T,E=d['t'],d['e'].astype(float); n=len(T); tss=np.array([i.split('-')[1] for i in d['ids']]); s=d['stage']; Z=np.c_[d['age'],np.nan_to_num(s,nan=np.nanmedian(s)),np.isnan(s)]
    for cond in('random','site'):
        for rep in range(3):
            r=np.random.default_rng(rep)
            f=np.empty(n,int)
            if cond=='site':
                load=np.zeros((5,2)); q=r.permutation(np.unique(tss)); q=sorted(q,key=lambda a:-(tss==a).sum())
                for a in q: m=tss==a; k=int(np.argmin(load@[1,1]+r.random(5)*.1)); f[m]=k; load[k]+=[m.sum()/n,E[m].sum()/E.sum()]
            else:
                for v in(0,1): i=r.permutation(np.where(E==v)[0]); f[i]=np.arange(len(i))%5
            for k in range(5):
                te=f==k; tr=~te&(f!=(k+1)%5); mu,sd=Z[tr].mean(0),Z[tr].std(0)+1e-6; x=torch.tensor((Z-mu)/sd); o=np.where(tr)[0]; o=o[np.argsort(-T[o])]; b=torch.zeros(3,dtype=torch.double,requires_grad=True); opt=torch.optim.LBFGS([b],max_iter=50)
                def cl():
                    opt.zero_grad(); h=x[o]@b; l=-((h-torch.logcumsumexp(h,0))*torch.tensor(E[o])).sum()/E[o].sum()+.01*(b**2).sum(); l.backward(); return l
                opt.step(cl); out.append(dict(c=c,cond=cond,rep=rep,fold=k,test=cidx((x@b).detach().numpy()[te],T[te],E[te])))
json.dump(out,open(f'{base}/clin.json','w'))
for c in('BLCA','HNSC','KIRC'): print(c,{k:round(np.mean([o['test'] for o in out if o['c']==c and o['cond']==k]),3) for k in('random','site')})
