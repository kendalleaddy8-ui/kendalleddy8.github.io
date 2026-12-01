import sys, numpy as np, pandas as pd; sys.path.insert(0,"../engine")
import sim; sim.QBRUN=set()
from sim import simulate; from showdown import solve, sal; from field import sample_field, win_prob
seed=int(sys.argv[1]); rng=np.random.default_rng(seed)
P0=pd.read_csv("pool.csv")
P=P0.copy(); est=P.SalEst==1
P.loc[est,"Salary"]=(P.Salary[est]+rng.choice([-600,-400,-200,0,200,400,600],est.sum())).clip(lower=1000).round(-2)
for c in ["Own","CptOwn"]: P[c]=P[c]*np.exp(rng.normal(0,0.3,len(P)))
ix={n:i for i,n in enumerate(P.Name)}
SC={"base":{"Bryce Young":11.5,"Buccaneers":7.5},
 "tb_blowout":{"Bucky Irving":25.0,"Baker Mayfield":17.0,"Buccaneers":10.0,"Bryce Young":8.0,"Chuba Hubbard":13.0,"Tetairoa McMillan":10.5,"Kenny Gainwell":11.0},
 "car_close":{"Chuba Hubbard":19.0,"Tetairoa McMillan":15.5,"Bryce Young":15.0,"Bucky Irving":18.5,"Buccaneers":5.0,"Jalen Coker":10.5},
 "shootout":{"Baker Mayfield":19.5,"Emeka Egbuka":14.0,"Bryce Young":16.5,"Tetairoa McMillan":16.0,"Cade Otton":9.0,"Buccaneers":3.5,"Panthers":3.5}}
W={"base":0.4,"tb_blowout":0.25,"car_close":0.2,"shootout":0.15}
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
C=sorted(C); p1=np.zeros(len(C)); dup=np.zeros(len(C)); pt=np.zeros(len(C))
for U,cnt,F in fields:
    for k,S in sims.items():
        r=win_prob(S,U,cnt,C); p1+=W[k]*r[0]/3; pt+=W[k]*r[1]/3
        if k=="base": dup+=r[2]/3
rows=[dict(key=P.Name[c]+" | "+", ".join(sorted(P.Name[list(f)])),p1=p1[j]*1e4,pt=pt[j]*100,dup=dup[j]) for j,(c,f) in enumerate(C)]
pd.DataFrame(rows).to_csv(f"rc_{seed}.csv",index=False); print("done",seed)
