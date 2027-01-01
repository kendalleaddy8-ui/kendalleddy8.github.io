import sys; sys.argv=['x']; import sat,numpy as np,itertools
G="Patrick Mahomes|Bhayshul Tuten|Kenneth Walker III|Rashee Rice|Parker Washington|Antonio Williams|Travis Kelce|Cyrus Allen|Jaguars".split('|'); g=[sat.IX[n] for n in G]; assert sat.SAL[g].sum()==49200
L={tuple(sorted(g)):1}; ok=lambda t:len(set(t))==9 and sat.SAL[list(t)].sum()<=50000
def legal(t):
    c={p:sum(sat.POS[i]==p for i in t) for p in('QB','RB','WR','TE','DST')}; return ok(t) and c['QB']==1 and c['DST']==1 and 2<=c['RB']<=3 and 3<=c['WR']<=4 and 1<=c['TE']<=2
use=[i for i in range(len(sat.N)) if sat.P.Proj[i]>=2.8]
for k in (1,2):
    for o in itertools.combinations(range(9),k):
        b=[x for j,x in enumerate(g) if j not in o]; room=50000-sat.SAL[b].sum()
        for a in itertools.combinations(use,k):
            t=tuple(sorted(b+list(a)))
            if legal(t) and sat.SAL[list(t)].sum()>=47000: L[t]=1
for o in itertools.combinations(range(9),3):
    b=[x for j,x in enumerate(g) if j not in o]; pb=sat.P.Proj.values[b].sum()
    for a in itertools.combinations([i for i in use if sat.P.Proj[i]>=3.8],3):
        if pb+sat.P.Proj.values[list(a)].sum()<109: continue
        t=tuple(sorted(b+list(a)))
        if legal(t): L[t]=1
K=np.array(list(L)); C=sat.cands(22000); A=np.unique(np.vstack([K,C]),axis=0); A=np.vstack([[sorted(g)],A[~(A==sorted(g)).all(1)]]); np.save(sat.SD+'c1.npy',A); print(len(K),len(A))
