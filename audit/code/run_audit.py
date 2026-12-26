# Audit copy of pilot/code/run.py: adds condition "matched" and a start repeat (7th argument); writes aud_*.json, never res_*.json
import sys,time,json,numpy as np,torch,torch.nn as nn
base,c,cond,reps=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]); EP=int(sys.argv[5]); folds=int(sys.argv[6]) if len(sys.argv)>6 else 5
torch.set_num_threads(1); torch.set_flush_denormal(True)
d=np.load(f'{base}/npz/{c}.npz'); X=torch.tensor(d['X'].astype(np.float32)); X=nn.functional.normalize(X[:,:64],dim=-1)*np.sqrt(512)
T0,E0=d['t'].astype(np.float32),d['e'].astype(np.float32); tss=np.array([i.split('-')[1] for i in d['ids']]); n=len(T0)
def cidx(r,t,e):
    r=np.asarray(r); o=(t[:,None]<t[None,:])&(e[:,None]==1); g=(r[:,None]>r[None,:])+.5*(r[:,None]==r[None,:]); return float((g*o).sum()/o.sum())
class M(nn.Module):
    def __init__(s,k,h=128):
        super().__init__(); s.k=k; s.f=nn.Sequential(nn.Linear(512,h),nn.ReLU(),nn.Dropout(.25)); s.o=nn.Linear(h,4)
        if k=='abmil': s.a=nn.Sequential(nn.Linear(h,64),nn.Tanh()); s.b=nn.Sequential(nn.Linear(h,64),nn.Sigmoid()); s.w=nn.Linear(64,1)
        if k=='trans': s.t=nn.TransformerEncoderLayer(h,4,h,batch_first=True,dropout=.25)
    def forward(s,x):
        h=s.f(x)
        if s.k=='abmil': h=(torch.softmax(s.w(s.a(h)*s.b(h)),1)*h).sum(1)
        elif s.k=='max': h=h.max(1)[0]
        elif s.k=='trans': h=s.t(h[:,:48]).mean(1)
        else: h=h.mean(1)
        return s.o(h)
def nll(z,y,e):   # discrete-time survival loss, 4 bins, as in MCAT-family code (alpha=0)
    h=torch.sigmoid(z); S=torch.cat([torch.ones(len(z),1),torch.cumprod(1-h,1)],1).clamp_min(1e-7); i=torch.arange(len(z))
    return -(e*(S[i,y].log()+h[i,y].clamp_min(1e-7).log())+(1-e)*S[i,y+1].log()).mean()
def risk(z): return -torch.cumprod(1-torch.sigmoid(z),1).sum(1)
def split(seed):
    r=np.random.default_rng(seed)
    if cond in('site','matched'):   # whole hospitals stay in one fold; greedy balance on event count
        f=np.empty(n,int); load=np.zeros((5,2)); s=r.permutation(np.unique(tss)); s=sorted(s,key=lambda a:-(tss==a).sum())
        for a in s: m=tss==a; k=int(np.argmin(load@[1,1]+r.random(5)*.1)); f[m]=k; load[k]+=[m.sum()/n,E[m].sum()/E.sum()]
        if cond=='matched':
            g=f.copy()
            for v in (0,1): i=np.where(E==v)[0]; g[i]=r.permutation(f[i])
            return g
        return f
    f=np.empty(n,int)
    for v in (0,1): i=r.permutation(np.where(E==v)[0]); f[i]=np.arange(len(i))%5
    return f
out=[]; t1=time.time()
R0=int(sys.argv[7]) if len(sys.argv)>7 else 0
for rep in range(R0,R0+reps):
    r=np.random.default_rng(1000+rep); p=r.permutation(n) if cond=='shuffled' else np.arange(n); T,E=T0[p],E0[p]; f=split(rep)
    for k in range(folds):
        te,va=f==k,f==(k+1)%5; tr=np.where(~te&~va)[0]
        q=np.quantile(T[tr][E[tr]==1],[.25,.5,.75]); y=torch.tensor(np.digitize(T,q)); e=torch.tensor(E)
        for m in ('mean','max','abmil','trans'):
            torch.manual_seed(rep*10+k); net=M(m); op=torch.optim.AdamW(net.parameters(),2e-4,weight_decay=1e-4); V,Q=[],[]
            for ep in range(EP):
                net.train(); o=tr[torch.randperm(len(tr)).numpy()]
                for i in range(0,len(o),16):
                    b=o[i:i+16]; l=nll(net(X[b]),y[b],e[b]); op.zero_grad(); l.backward(); op.step()
                net.eval()
                with torch.no_grad(): R=risk(net(X[te|va])).numpy()
                j=np.where(te|va)[0]; iv,it=va[j],te[j]; V.append(cidx(R[iv],T[va],E[va])); Q.append(cidx(R[it],T[te],E[te]))
            out.append(dict(c=c,cond=cond,rep=rep,fold=k,model=m,val=V,test=Q))
json.dump(out,open(f'{base}/aud_{c}_{cond}_{R0}.json','w')); print(c,cond,len(out),'runs',round(time.time()-t1),'s')
