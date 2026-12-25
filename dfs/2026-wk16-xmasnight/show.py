import sys,pickle,glob; from setup import *
O='/tmp/claude-0/s/635137505604/scratchpad/sd/'; pats=sys.argv[1].split(','); K=int(sys.argv[2]) if len(sys.argv)>2 else 15
A=[];
for p in pats:
    for f in sorted(glob.glob(O+f'g_{p}.pkl')): L,a,d,_=pickle.load(open(f,'rb')); A.append((a,d))
a=np.mean([x[0] for x in A],0); d=np.mean([x[1] for x in A],0); sh=lambda l:'CPT '+order[l[0]].split()[-1]+' | '+', '.join(order[i].split()[-1] for i in l[1:]); sal=lambda l:int(1.5*P.Salary[l[0]]+sum(P.Salary[i] for i in l[1:]))
rk=np.argsort(-a[:,0]); pr=lambda j,t:print(f"{t:>4} EV${a[j,0]:6.1f} win/10k {a[j,1]*1e4:5.2f} top.1% {a[j,2]*100:5.2f}% cash {a[j,3]*100:4.1f}% dup {d[j]:5.1f} ${sal(L[j])} {sh(L[j])}")
print(len(A),'files'); [pr(j,k+1) for k,j in enumerate(rk[:K])]
ix={n:i for i,n in enumerate(order)}; me=(ix['Jaxon Smith-Njigba'],*sorted(ix[n] for n in('Seahawks','Rams','Blake Corum','Colby Parkinson','Emanuel Wilson'))); j=L.index(me); pr(j,'K#%d'%(list(rk).index(j)+1))
print('best by captain'); [pr(next(j for j in rk if L[j][0]==c),list(rk).index(next(j for j in rk if L[j][0]==c))+1) for c in sorted({l[0] for l in L})]
