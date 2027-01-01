"""Take the best of a screen, add every 1- and 2-player swap around the top dozen, save for re-screening."""
import sys; a=sys.argv[1:]; sys.argv=['x']; import agg,sat,numpy as np,itertools
C=sat.ld(sat.SD+a[0]); M=agg.load(a[1]); t,c,e=M['t50'].mean(0),M['cash'].mean(0),np.minimum(M['ev'].mean(0),250); sc=t/t.mean()+1.2*c/c.mean()+.15*e/e.mean(); o=np.argsort(-sc); top=[]
for i in o:
    if all(len(set(C[i])&set(x))<=7 for x in top): top.append(C[i])
    if len(top)==12: break
use=[i for i in range(len(sat.N)) if sat.P.Proj[i]>=4.5]; L={tuple(C[i]) for i in o[:500]}|{tuple(C[0])}; cnt=lambda t,p:sum(sat.POS[i]==p for i in t)
g=C[0]; S_=[tuple(sorted([x for x in g if sat.N[x]!='Cyrus Allen']+[sat.IX['Brenton Strange']]))]; L|=set(S_)
for g in list(top)+[np.array(S_[0])]:
    for k in(1,2):
        for d in itertools.combinations(range(9),k):
            b=[x for j,x in enumerate(g) if j not in d]; room=50000-sat.SAL[b].sum(); pb=sat.P.Proj.values[b].sum()
            for q in itertools.combinations(use,k):
                if set(q)&set(b) or not room-2000<=sat.SAL[list(q)].sum()<=room or pb+sat.P.Proj.values[list(q)].sum()<115: continue
                t_=tuple(sorted(b+list(q)))
                if cnt(t_,'QB')==1 and cnt(t_,'DST')==1 and 2<=cnt(t_,'RB')<=3 and 3<=cnt(t_,'WR')<=4 and 1<=cnt(t_,'TE')<=2: L.add(t_)
k=tuple(C[0]); X=np.array([k]+[x for x in L if x!=k]); sat.sv(sat.SD+a[2],X); print(len(X)); agg.show(C,M,[0]+list(o[:12]))
