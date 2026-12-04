import sys, numpy as np, pandas as pd; sys.path.insert(0,"../engine")
import sim; sim.QBRUN=set()
from sim import simulate; from showdown import solve, sal; from field import sample_field, win_prob
seed=int(sys.argv[1]); rng=np.random.default_rng(seed)
P0=pd.read_csv("pool.csv")
P=P0.copy(); est=P.SalEst==1
P.loc[est,"Salary"]=(P.Salary[est]+rng.choice([-600,-400,-200,0,200,400,600],est.sum())).clip(lower=1000).round(-2)
for c in ["Own","CptOwn"]: P[c]=P[c]*np.exp(rng.normal(0,0.3,len(P)))
ix={n:i for i,n in enumerate(P.Name)}
SC={"base":{},
 "kc_control":{"Kenneth Walker III":23.0,"Patrick Mahomes II":17.5,"Rashee Rice":12.5,"Chiefs":7.0,"Kyren Williams":12.5,"Blake Corum":11.0,"Matthew Stafford":10.0},
 "lar_control":{"Kyren Williams":19.5,"Blake Corum":18.0,"Rams":8.5,"Brandon McManus":10.0,"Patrick Mahomes II":11.5,"Kenneth Walker III":14.0,"Travis Kelce":9.0},
 "shootout":{"Patrick Mahomes II":19.5,"Matthew Stafford":17.0,"Rashee Rice":14.0,"Konata Mumpfield":12.5,"Travis Kelce":13.5,"Chiefs":2.5,"Rams":2.5}}
W={"base":0.35,"kc_control":0.25,"lar_control":0.25,"shootout":0.15}
fields=[sample_field(P,60000,seed=seed*10+s) for s in range(3)]
sims,C={},set()
for k,ch in SC.items():
    Q=P.copy(); Q["Proj"]=[ch.get(n,p) for n,p in zip(Q.Name,Q.Proj)]; S=simulate(Q,10000,seed=seed*100+len(k)); sims[k]=S
    for j in np.random.default_rng(seed+len(k)).choice(len(S),150,replace=False):
        lu=solve(Q,0.6*S[j]+0.4*Q.Proj.values)
        if lu: C.add(lu)
    for i in range(len(Q)):
        lu=solve(Q,Q.Proj.values,lock_cpt=i)
        if lu: C.add(lu)
K=(P.Name.tolist().index('Kenneth Walker III'),tuple(sorted(P.Name.tolist().index(n) for n in ['Chiefs','Emmett Johnson','Travis Kelce','Brandon McManus','Justin Tucker'])))
C=sorted(C|{K}); p1=np.zeros(len(C)); dup=np.zeros(len(C)); pt=np.zeros(len(C))
for U,cnt,F in fields:
    for k,S in sims.items():
        r=win_prob(S,U,cnt,C); p1+=W[k]*r[0]/3; pt+=W[k]*r[1]/3
        if k=="base": dup+=r[2]/3
rows=[dict(key=P.Name[c]+" | "+", ".join(sorted(P.Name[list(f)])),p1=p1[j]*1e4,pt=pt[j]*100,dup=dup[j],sal=int(1.5*P.Salary[c]+P.Salary[list(f)].sum())) for j,(c,f) in enumerate(C)]
pd.DataFrame(rows).to_csv(f"rb_{seed}.csv",index=False); print("done",seed)
