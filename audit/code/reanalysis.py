# Re-analysis of the saved pilot results. Reads res_*.json and clin.json; writes nothing. Usage: reanalysis.py <pilot folder>
import json,sys,itertools,numpy as np
from math import comb
base=sys.argv[1]; C=('BLCA','HNSC','KIRC'); M=('mean','max','abmil','trans'); CO=('random','site','shuffled')
A={}
for c in C:
    for k in CO:
        V=np.zeros((3,5,4,20)); Q=V.copy()
        for r in json.load(open(f'{base}/res_{c}_{k}.json')): i=(r['rep'],r['fold'],M.index(r['model'])); V[i]=r['val']; Q[i]=r['test']
        A[c,k]=(V,Q)
clin=np.zeros((2,3,3,5))
for r in json.load(open(f'{base}/clin.json')): clin[('random','site').index(r['cond']),C.index(r['c']),r['rep'],r['fold']]=r['test']
def pick(X,b): return np.take_along_axis(X,b[...,None],-1)[...,0]
def boot(x,n=20000,seed=0):   # x: (cancer, rep) means; resample repeats within cancer
    g=np.random.default_rng(seed); i=g.integers(0,3,(n,3,3)); m=x[np.arange(3)[None,:,None],i].mean((1,2)); return np.percentile(m,[2.5,97.5]).round(3)
print('1. DECOMPOSITION  gap = (val_best-val_last) + (val_last-test_last) + (test_last-test_best)')
for k in CO:
    P=[]
    for c in C:
        V,Q=A[c,k]; b=V.argmax(-1); P.append(np.stack([pick(V,b)-pick(Q,b),pick(V,b)-V[...,-1],V[...,-1]-Q[...,-1],Q[...,-1]-pick(Q,b)]))
    P=np.stack(P); m=P.mean((3,4)).transpose(1,0,2)  # part,cancer,rep
    print(k,'gap %.3f = %.3f + %.3f + %.3f'%tuple(P.mean((0,2,3,4))),'gap CI(rep boot)',boot(m[0]),'last-best test CI',boot(m[3]),'val_last-test_last by cancer',P[:,2].mean((1,2,3)).round(3),'| by cancer-rep min/max',m[2].min().round(3),m[2].max().round(3))
print('\n2. SHUFFLED test C-index per cancer x repeat (last epoch; best epoch) - should be 0.5')
for c in C:
    V,Q=A[c,'shuffled']; print(c,Q[...,-1].mean((1,2)).round(3),pick(Q,V.argmax(-1)).mean((1,2)).round(3),'val last',V[...,-1].mean((1,2)).round(3),'first epoch test',Q[...,0].mean((1,2)).round(3))
x=np.array([A[c,'shuffled'][1][...,-1].mean((1,2)) for c in C]).ravel(); print('9 permutations: mean %.3f sd %.3f se %.3f t vs .5 = %.2f'%(x.mean(),x.std(ddof=1),x.std(ddof=1)/3,(x.mean()-.5)/(x.std(ddof=1)/3)))
print('\n3. GAP PER MODEL (differential optimism)')
for k in CO:
    G=np.array([pick(A[c,k][0],A[c,k][0].argmax(-1))-pick(A[c,k][1],A[c,k][0].argmax(-1)) for c in C]) # c,rep,fold,model
    print(k,dict(zip(M,G.mean((0,1,2)).round(3))),'range by cancer',(G.mean((1,2)).max(1)-G.mean((1,2)).min(1)).round(3))
    for a,b in itertools.combinations(range(4),2):
        d=(G[...,a]-G[...,b]).mean(2)
        if k!='shuffled': print('   ',M[a],'-',M[b],'%.3f'%d.mean(),boot(d))
print('\n4. WINNER AGREEMENT')
for k in CO:
    w=0;w2=0;tau=[]
    for c in C:
        V,Q=A[c,k];b=V.argmax(-1); v=pick(V,b).mean(1);q=pick(Q,b).mean(1);l=Q[...,-1].mean(1);vl=V[...,-1].mean(1)
        w+=(v.argmax(1)==q.argmax(1)).sum(); w2+=(vl.argmax(1)==l.argmax(1)).sum()
    print(k,'best-epoch val vs test: %d/9 | last-epoch val vs last-epoch test (no selection at all): %d/9'%(w,w2))
print('P(>=4 of 9 | random pick, p=.25)=%.3f'%sum(comb(9,i)*.25**i*.75**(9-i) for i in range(4,10)))
print('\n5. CLINICAL minus image, test C-index, paired by fold')
for ki,k in enumerate(('random','site')):
    for ci,c in enumerate(C):
        V,Q=A[c,k];b=V.argmax(-1); q=pick(Q,b); l=Q[...,-1]; cl=clin[ki,ci]
        d=cl-q.mean(-1); dl=cl[...,None]-l; best=l.mean((0,1)).argmax()
        print(k,c,'clin %.3f'%cl.mean(),'avg-image(best ep) diff %.3f per-rep %s folds>0 %d/15'%(d.mean(),d.mean(1).round(3),(d>0).sum()),'| strongest at last epoch:',M[best],'%.3f diff %.3f per-rep %s'%(l.mean((0,1))[best],dl.mean((0,1))[best],dl.mean(1)[:,best].round(3)))
print('\n6. SELECTION RULES, test C-index: own-fold best epoch / common epoch / last / mean last 5')
for k in('random','site'):
    r=[]
    for c in C:
        V,Q=A[c,k]; ce=V.mean(1).argmax(-1); com=np.stack([[Q[i,:,m,ce[i,m]].mean() for m in range(4)] for i in range(3)]).mean(); comv=np.stack([[V[i,:,m,ce[i,m]].mean() for m in range(4)] for i in range(3)]).mean()
        r.append((pick(Q,V.argmax(-1)).mean(),com,Q[...,-1].mean(),Q[...,-5:].mean(),pick(V,V.argmax(-1)).mean(),comv))
    print(k,np.mean(r,0).round(3),'-> val-reported: fold-best, common-epoch',np.mean(r,0)[4:].round(3),'common-epoch gap %.3f'%(np.mean(r,0)[5]-np.mean(r,0)[1]))
print('\n7. fold-level SD of test C-index',{(c,k):A[c,k][1][...,-1].std((1,)).mean().round(3) for c in C for k in('random',)})
