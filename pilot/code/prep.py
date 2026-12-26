import sys,json,numpy as np,pyarrow.parquet as pq,collections
c=sys.argv[1]; base=sys.argv[2]; K=192; rng=np.random.default_rng(0)
cl=collections.defaultdict(dict)
for r in json.load(open(f'{base}/dl/{c}.json')): cl[r['patientId']][r['clinicalAttributeId']]=r['value']
f=pq.ParquetFile(f'{base}/dl/{c}.parquet'); P=collections.defaultdict(list); slides=collections.defaultdict(set)
for b in f.iter_batches(batch_size=4,columns=['slide_id','case_submitter_id','embeddings']):
    for s,p,e in zip(b.column(0).to_pylist(),b.column(1).to_pylist(),b.column(2)):
        if '-DX' not in s: continue      # diagnostic slides only
        v=e.values.flatten().to_numpy(zero_copy_only=False).reshape(-1,512).astype(np.float16)
        P[p].append(v); slides[p].add(s)
X,ids,t,ev,age,stg=[],[],[],[],[],[]
S={'I':1,'II':2,'III':3,'IV':4}
for p in sorted(P):
    a=cl.get(p,{})
    try: m=float(a['OS_MONTHS']); e=int(a['OS_STATUS'][0])
    except (KeyError,ValueError): continue
    if m<=0: continue
    v=np.concatenate(P[p]); i=rng.choice(len(v),K,replace=len(v)<K); X.append(v[i]); ids.append(p); t.append(m); ev.append(e)
    age.append(float(a.get('AGE','nan') or 'nan')); s=a.get('AJCC_PATHOLOGIC_TUMOR_STAGE','').upper().replace('STAGE','').strip().rstrip('ABC'); stg.append(S.get(s,np.nan))
np.savez(f'{base}/npz/{c}.npz',X=np.stack(X),ids=ids,t=t,e=ev,age=age,stage=stg)
tss=[i.split('-')[1] for i in ids]
print(c,'patients',len(ids),'events',sum(ev),'sites',len(set(tss)),'stage missing',int(np.isnan(stg).sum()),'age missing',int(np.isnan(age).sum()),'median patches',np.median([sum(map(len,P[p])) for p in ids]))
