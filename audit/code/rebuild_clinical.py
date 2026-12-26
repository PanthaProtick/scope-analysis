# Rebuild a pilot cohort and re-fit the clinical Cox model without torch. Usage: rebuild_clinical.py <folder> BLCA
# <folder> needs dl/BLCA.json, dl/BLCA.parquet (TRACE, conch_v1/5x) and a copy of clin.json
import sys,json,collections,numpy as np,pyarrow.parquet as pq
from scipy.optimize import minimize
base,c=sys.argv[1],sys.argv[2]
f=pq.ParquetFile(f'{base}/dl/{c}.parquet'); t=f.read(columns=['slide_id','case_submitter_id']); s=t.column(0).to_pylist(); p=t.column(1).to_pylist()
dx=collections.defaultdict(set); al=set(p)
for a,b in zip(s,p):
    if '-DX' in a: dx[b].add(a)
cl=collections.defaultdict(dict)
for r in json.load(open(f'{base}/dl/{c}.json')): cl[r['patientId']][r['clinicalAttributeId']]=r['value']
S={'I':1,'II':2,'III':3,'IV':4}; ids=[];T=[];E=[];A=[];G=[]
for q in sorted(dx):
    a=cl.get(q,{})
    try: m=float(a['OS_MONTHS']); e=int(a['OS_STATUS'][0])
    except (KeyError,ValueError): continue
    if m<=0: continue
    ids.append(q);T.append(m);E.append(e);A.append(float(a.get('AGE','nan') or 'nan'));G.append(S.get(a.get('AJCC_PATHOLOGIC_TUMOR_STAGE','').upper().replace('STAGE','').strip().rstrip('ABC'),np.nan))
T,E,A,G=map(np.array,(T,E,A,G)); E=E.astype(float); n=len(T); tss=np.array([i.split('-')[1] for i in ids])
print(c,'patients',n,'events',int(E.sum()),'(%.0f%%)'%(100*E.mean()),'TSS',len(set(tss)),'stage missing',int(np.isnan(G).sum()),'age missing',int(np.isnan(A).sum()),'| patients with >1 DX slide',sum(len(dx[i])>1 for i in ids),'| patients in TRACE',len(al))
def cidx(r,t,e): o=(t[:,None]<t[None])&(e[:,None]==1); return (((r[:,None]>r[None])+.5*(r[:,None]==r[None]))*o).sum()/o.sum()
def folds(cond,rep):
    r=np.random.default_rng(rep); f=np.empty(n,int)
    if cond=='site':
        load=np.zeros((5,2)); q=r.permutation(np.unique(tss)); q=sorted(q,key=lambda a:-(tss==a).sum())
        for a in q: m=tss==a; k=int(np.argmin(load@[1,1]+r.random(5)*.1)); f[m]=k; load[k]+=[m.sum()/n,E[m].sum()/E.sum()]
    else:
        for v in(0,1): i=r.permutation(np.where(E==v)[0]); f[i]=np.arange(len(i))%5
    return f
def cox(X,t,e,pen=.01):
    o=np.argsort(-t); X,e=X[o],e[o]
    def nl(b):
        h=X@b; m=h.max(); cs=np.cumsum(np.exp(h-m)); W=np.cumsum(np.exp(h-m)[:,None]*X,0)/cs[:,None]
        return -((h-np.log(cs)-m)*e).sum()/e.sum()+pen*b@b, -((X-W)*e[:,None]).sum(0)/e.sum()+2*pen*b
    return minimize(nl,np.zeros(X.shape[1]),jac=True,method='L-BFGS-B').x
saved={(x['cond'],x['rep'],x['fold']):x['test'] for x in json.load(open(f'{base}/clin.json')) if x['c']==c}
for cond in('random','site'):
    R={k:[] for k in('pilot','fold-median','age','stage','train80')}; D=[]; sz=[]; big=[]
    for rep in range(3):
        f=folds(cond,rep); sz.append(np.bincount(f,minlength=5)); big.append([int(E[f==k].sum()) for k in range(5)])
        for k in range(5):
            te=f==k; tr=~te&(f!=(k+1)%5)
            def go(cols,tr,med):
                Z=np.c_[A,np.where(np.isnan(G),med,G),np.isnan(G)][:,cols]; mu,sd=Z[tr].mean(0),Z[tr].std(0)+1e-6; X=(Z-mu)/sd; return cidx((X@cox(X[tr],T[tr],E[tr]))[te],T[te],E[te])
            a=go([0,1,2],tr,np.nanmedian(G)); R['pilot'].append(a); D.append(abs(a-saved[cond,rep,k])); R['fold-median'].append(go([0,1,2],tr,np.nanmedian(G[tr]))); R['age'].append(go([0],tr,0)); R['stage'].append(go([1,2],tr,np.nanmedian(G[tr]))); R['train80'].append(go([0,1,2],~te,np.nanmedian(G[~te])))
    print(' ',cond,{k:round(float(np.mean(v)),3) for k,v in R.items()},'max |rebuilt - saved| %.4f'%max(D),'fold sizes rep0',sz[0].tolist(),'events rep0',big[0],'fold size range',int(np.min(sz)),int(np.max(sz)))
