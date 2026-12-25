import itertools, sys, numpy as np, pandas as pd
sys.path.insert(0,'/home/user/kendalleddy8.github.io/dfs/engine')
from sim import simulate
D='/home/user/kendalleddy8.github.io/dfs/2026-wk16-tnf/'
W={'base':0.40,'hou':0.30,'phi':0.30}
STRESS={'none':{}, 'bigsby_bust':{'Tank Bigsby':0.75}, 'smith_down':{'DeVonta Smith':0.85}, 'stroud_up':{'C.J. Stroud':1.15,'Nico Collins':1.08},
        'demercado_small':{'Emari Demercado':0.7}, 'rain_heavy':{'C.J. Stroud':0.92,'Tanner McKee':0.92,'Nico Collins':0.94,'DeVonta Smith':0.94,'Woody Marks':1.06,'Tank Bigsby':1.06,'Texans':1.12}}
base=pd.read_csv(D+'pool_base.csv'); ver=base[base.SalEst==0].Name.tolist()
sal=base.set_index('Name').Salary.to_dict(); idx={n:i for i,n in enumerate(base.Name)}
cands=[]
for c in ver:
    for f in itertools.combinations([n for n in ver if n!=c],5):
        s=1.5*sal[c]+sum(sal[x] for x in f)
        if 46500<=s<=50000 and not ('Texans' in (c,)+f and False): cands.append((c,f))
print(len(cands),'legal verified lineups')
CI=[(idx[c],[idx[x] for x in f]) for c,f in cands]
out={}
for st,mult in STRESS.items():
    tot=np.zeros((len(cands),3)); mean=np.zeros(len(cands))
    for sc,w in W.items():
        P=pd.read_csv(D+f'pool_{sc}.csv')
        for n,m in mult.items(): P.loc[P.Name==n,'Proj']*=m
        for seed in ((5,77,901) if st=='none' else (5,)):
            S=simulate(P,20000,seed=seed); k=3 if st=='none' else 1
            for j,(ci,fi) in enumerate(CI):
                s=1.5*S[:,ci]+S[:,fi].sum(1)
                tot[j]+=w*np.array([(s>=110).mean(),(s>=120).mean(),(s>=130).mean()])*100/k; mean[j]+=w*s.mean()/k
    out[st]=(tot,mean)
tot,mean=out['none']; score=tot.mean(1)
order=np.argsort(-score)[:8]
print("rank  P110  P120  P130  mean | stress P120: "+" ".join(s[:10] for s in STRESS if s!='none'))
for r,j in enumerate(order,1):
    c,f=cands[j]; sv=" ".join(f"{out[s][0][j,1]:5.2f}" for s in STRESS if s!='none')
    print(f"{r:2d}  {tot[j,0]:5.2f} {tot[j,1]:5.2f} {tot[j,2]:5.2f} {mean[j]:5.1f} | {sv} | CPT {c} | {', '.join(f)} ${int(1.5*sal[c]+sum(sal[x] for x in f)):,}")
# rank of A under each stress
A=[j for j,(c,f) in enumerate(cands) if c=='Nico Collins' and set(f)=={'C.J. Stroud','DeVonta Smith','Tank Bigsby','Tank Dell','Emari Demercado'}][0]
for s in STRESS:
    sc=out[s][0].mean(1); print(f"A rank under {s}: {int((sc>sc[A]).sum())+1} of {len(sc)}")
