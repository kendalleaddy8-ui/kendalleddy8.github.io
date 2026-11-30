import sys, time, numpy as np, pandas as pd; sys.path.insert(0, "../engine")
import os; pass
import sim; sim.QBRUN=set()
from sim import simulate; from showdown import solve, sal, score; from field import sample_field, win_prob
t0=time.time(); P=pd.read_csv("pool.csv"); P["Proj"]=P.Proj; ix={n:i for i,n in enumerate(P.Name)}
SC={"base":{"Bryce Young":11.5,"Buccaneers":7.5},
 "tb_blowout":{"Bucky Irving":25.0,"Baker Mayfield":17.0,"Buccaneers":10.0,"Bryce Young":8.0,"Chuba Hubbard":13.0,"Tetairoa McMillan":10.5,"Kenny Gainwell":11.0},
 "car_close":{"Chuba Hubbard":19.0,"Tetairoa McMillan":15.5,"Bryce Young":15.0,"Bucky Irving":18.5,"Buccaneers":5.0,"Jalen Coker":10.5},
 "shootout":{"Baker Mayfield":19.5,"Emeka Egbuka":14.0,"Bryce Young":16.5,"Tetairoa McMillan":16.0,"Cade Otton":9.0,"Buccaneers":3.5,"Panthers":3.5}}
W={"base":0.4,"tb_blowout":0.25,"car_close":0.2,"shootout":0.15}
fields=[sample_field(P,60000,seed=s) for s in (5,6,7)]; print("fields ok",f"{time.time()-t0:.0f}s",flush=True)
sims,C={},set()
for k,ch in SC.items():
    Q=P.copy(); Q["Proj"]=[ch.get(n,p) for n,p in zip(Q.Name,Q.Proj)]; S=simulate(Q,8000,seed=len(k)*13); sims[k]=S
    rng=np.random.default_rng(len(k))
    for j in rng.choice(len(S),150,replace=False):
        lu=solve(Q,0.6*S[j]+0.4*Q.Proj.values)
        if lu: C.add(lu)
    for i in range(len(Q)):
        if Q.Proj[i]<=0: continue
        lu=solve(Q,Q.Proj.values,lock_cpt=i)
        if lu: C.add(lu)
K=(ix["Bucky Irving"],tuple(sorted(ix[n] for n in ["Kenny Gainwell","Tetairoa McMillan","Cade Otton","Darren Waller","Bryce Young"])))
K2=K; K3=K
C=sorted(C|{K,K2,K3}); print(len(C),"candidates",f"{time.time()-t0:.0f}s",flush=True)
p1=np.zeros(len(C)); pt=np.zeros(len(C)); dup=np.zeros(len(C))
for U,cnt,F in fields:
    for k,S in sims.items():
        r=win_prob(S,U,cnt,C); p1+=W[k]*r[0]/3; pt+=W[k]*r[1]/3
        if k=="base": dup+=r[2]/3
rows=[dict(cpt=P.Name[c],flex=", ".join(P.Name[list(f)]),sal=sal(P,(c,f)),dup=round(dup[j],1),p1=p1[j]*1e4,ptop=pt[j]*100,est=int(P.SalEst[[c,*f]].sum())) for j,(c,f) in enumerate(C)]
D=pd.DataFrame(rows); D["j"]=range(len(C))
pd.set_option("display.width",260); pd.set_option("display.max_colwidth",110)
print("\nBEST LINEUP PER CAPTAIN (wins per 10k, 3 fields averaged, 4 scenarios):")
print(D.sort_values("p1",ascending=False).groupby("cpt").head(1).drop(columns="j").round(2).to_string(index=False))
print("\nTOP 8 overall:"); print(D.sort_values("p1",ascending=False).head(8).drop(columns="j").round(2).to_string(index=False))
print("\nKendall's 6 with CPT Judkins / CPT Concepcion:"); print(D[D.j.isin([C.index(K),C.index(K2),C.index(K3)])].drop(columns="j").round(2).to_string(index=False))
D.to_csv("captain_table.csv",index=False); print(f"done {time.time()-t0:.0f}s")
