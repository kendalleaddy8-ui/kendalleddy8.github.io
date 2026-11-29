import sys, time, numpy as np, pandas as pd; sys.path.insert(0, "../engine")
import os; os.environ.setdefault("DFS_QBRUN","CLE")
import sim; sim.QBRUN={"CLE"}
from sim import simulate; from showdown import solve, sal, score; from field import sample_field, win_prob
t0=time.time(); P=pd.read_csv("pool.csv"); P["Proj"]=P.Proj*(38.5/41.0)**0.5; ix={n:i for i,n in enumerate(P.Name)}
SC={"base":{}, "boston_out":{"Denzel Boston":0.0,"KC Concepcion":14.5,"Harold Fannin Jr.":12.8,"Deshaun Watson":18.5},
    "bowers_out":{"Brock Bowers":0.0,"Ashton Jeanty":16.5,"Tre Tucker":10.0,"Fernando Mendoza":13.5},
    "cle_blowout":{"Quinshon Judkins":19.5,"Deshaun Watson":21.0,"Browns":10.0,"Fernando Mendoza":12.0,"Ashton Jeanty":11.5,"Brock Bowers":12.5}}
W={"base":0.4,"boston_out":0.2,"bowers_out":0.2,"cle_blowout":0.2}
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
K=(ix["Quinshon Judkins"],tuple(sorted(ix[n] for n in ["Deshaun Watson","Ashton Jeanty","Harold Fannin Jr.","KC Concepcion","Tylan Wallace"])))
K2=(ix["KC Concepcion"],tuple(sorted(ix[n] for n in ["Deshaun Watson","Ashton Jeanty","Harold Fannin Jr.","Quinshon Judkins","Tylan Wallace"])))
K3=(ix["KC Concepcion"],tuple(sorted(ix[n] for n in ["Deshaun Watson","Ashton Jeanty","Harold Fannin Jr.","Fernando Mendoza","Carter Runyon"])))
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
