import json,glob,sys,numpy as np,collections
R=[r for f in sorted(glob.glob(sys.argv[1]+'/res_*.json')) for r in json.load(open(f))]
Ms=('mean','max','abmil','trans'); m=lambda x:float(np.mean(x))
def g(**k): return [r for r in R if all(r[a]==b for a,b in k.items())]
def st(rs):
    V=np.array([r['val'] for r in rs]);Q=np.array([r['test'] for r in rs]); b=V.argmax(1); i=np.arange(len(rs))
    return V[i,b],Q[i,b],Q[:,-1],V.max(1),Q.max(1)
print('cond cancer | best epoch, same fold | same model, test fold | last epoch, test fold | gap')
rng=np.random.default_rng(0)
for cond in('random','shuffled','site'):
    for c in('BLCA','HNSC','KIRC'):
        rs=g(cond=cond,c=c)
        if not rs: continue
        a,b,l,_,_=st(rs); d=(a-b).reshape(-1,5,4).mean((1,2)); print(cond,c,len(rs),round(m(a),3),round(m(b),3),round(m(l),3),'gap',round(m(a-b),3),'per-repeat gaps',d.round(3))
    rs=g(cond=cond); a,b,l,_,_=st(rs); print(' ALL',cond,round(m(a),3),round(m(b),3),round(m(l),3),'gap',round(m(a-b),3))
print('\ngap by number of epochs tried (random)')
for E in(1,3,5,10,20):
    rs=g(cond='random'); V=np.array([r['val'][:E] for r in rs]);Q=np.array([r['test'][:E] for r in rs]);b=V.argmax(1);i=np.arange(len(rs)); print(E,round(m(V[i,b]-Q[i,b]),3))
print('\nmodel means (random): best-epoch same fold vs test')
for c in('BLCA','HNSC','KIRC'):
    for x in Ms:
        a,b,l,_,_=st(g(cond='random',c=c,model=x)); print(c,x,round(m(a),3),round(m(b),3),round(m(l),3))
print('\nper-repeat winner: best-epoch vs test')
for c in('BLCA','HNSC','KIRC'):
    for rep in range(3):
        s={x:st(g(cond='random',c=c,model=x,rep=rep)) for x in Ms}; print(c,rep,max(Ms,key=lambda x:m(s[x][0])),max(Ms,key=lambda x:m(s[x][1])),'spread val',round(max(m(s[x][0]) for x in Ms)-min(m(s[x][0]) for x in Ms),3))
