# Does the gap depend on deaths in the validation fold? Usage: fold_events.py <folder with npz/ built by pilot/code/prep.py> <pilot folder>
import sys,json,numpy as np,os
base,pil=sys.argv[1],sys.argv[2]; M=('mean','max','abmil','trans')
rows=[]
for c in('BLCA','HNSC','KIRC'):
    if not os.path.exists(f'{base}/npz/{c}.npz'): continue
    d=np.load(f'{base}/npz/{c}.npz'); E0=d['e'].astype(np.float32); T0=d['t']; tss=np.array([i.split('-')[1] for i in d['ids']]); n=len(E0)
    for cond in('random','site'):
        R=json.load(open(f'{pil}/res_{c}_{cond}.json'))
        for rep in range(3):
            r=np.random.default_rng(rep); f=np.empty(n,int); E=E0
            if cond=='site':
                load=np.zeros((5,2)); s=r.permutation(np.unique(tss)); s=sorted(s,key=lambda a:-(tss==a).sum())
                for a in s: m=tss==a; k=int(np.argmin(load@[1,1]+r.random(5)*.1)); f[m]=k; load[k]+=[m.sum()/n,E[m].sum()/E.sum()]
            else:
                for v in(0,1): i=r.permutation(np.where(E==v)[0]); f[i]=np.arange(len(i))%5
            for k in range(5):
                g=[]
                for x in R:
                    if x['rep']==rep and x['fold']==k: V,Q=np.array(x['val']),np.array(x['test']); b=V.argmax(); g.append((V[b]-Q[b],V[b]-V[-1],V[-1]-Q[-1]))
                rows.append((c,cond,rep,k,int(E[f==(k+1)%5].sum()),int(E[f==k].sum()),int((f==k).sum()),*np.mean(g,0)))
for c in dict.fromkeys(r[0] for r in rows):
    for cond in('random','site'):
        r=[x for x in rows if x[0]==c and x[1]==cond]; ev=np.array([x[4] for x in r]); g=np.array([x[7] for x in r]); s=np.array([x[8] for x in r])
        print(c,cond,'val events min/median/max',ev.min(),int(np.median(ev)),ev.max(),'| gap %.3f, val_best-val_last %.3f'%(g.mean(),s.mean()),'| folds with <30 val events: n=%d gap %.3f rise %.3f'%((ev<30).sum(),g[ev<30].mean() if (ev<30).any() else np.nan,s[ev<30].mean() if (ev<30).any() else np.nan),'| >=30: gap %.3f rise %.3f'%(g[ev>=30].mean(),s[ev>=30].mean()),'| corr(events, rise) %.2f'%(np.corrcoef(ev,s)[0,1]))
