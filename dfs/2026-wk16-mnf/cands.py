"""Score every legal lineup against a per-sim bar, keep the best ~1100 for full grading."""
import itertools,pickle,sys; from setup import *; from drivesim import drive_sim
import os; O=os.environ.get('MNF_OUT') or '/tmp/claude-0/s/635137505604/scratchpad/mnf/out/'; K=('Jahmyr Gibbs','Jared Goff','Isaiah Likely','Jameson Williams'); keep={}
for a in(True,):
    G,U,order,P=load(a); sal=P.Salary.values; det=(P.Team=='DET').values; ix={n:i for i,n in enumerate(order)}; pos=P.Pos.values; n=len(order); fl=np.array(list(itertools.combinations(range(n),5)),dtype=np.int16)
    X=np.concatenate([drive_sim(G,U,order,1500,s,**k)[0] for s,k in((1,{}),(2,dict(tilt=.35)),(3,dict(tilt=-.35)),(4,dict(pace=1.12)))]).astype(np.float32); mu=X.mean(0)
    A=[]
    for c in range(n):
        if P.CptOwn[c]<.5 : continue
        f=fl[(fl!=c).all(1)]; s=1.5*sal[c]+sal[f].sum(1); f=f[(s<=50000)&(s>=45500)]; q=np.column_stack([np.full(len(f),c),f]); ns=det[q].sum(1); h=lambda m:(q==ix[m]).any(1); q=q[(ns>0)&(ns<6)&~(h('Lions')&h('J.J. McCarthy'))&~(h('Giants')&h('Jared Goff'))&~(h('Lions')&h('Giants'))]; m=.5*mu[q[:,0]]+mu[q].sum(1); A.append(q[m>np.sort(m)[-min(len(m),9000)]] if len(m) else q)
    A=np.vstack(A); t=np.concatenate([1.5*X[:,A[i:i+4000,0]]+X[:,A[i:i+4000,1:]].sum(2) for i in range(0,len(A),4000)],1); print(a,len(A),'lineups',t.shape)
    bar=np.partition(t,-60,1)[:,-60]; hit=(t>=bar[:,None]); v=hit.mean(0); o=np.argsort(-v)[:380]
    for j in o: keep[tuple(order[i] for i in A[j])]=1
    for c in range(n):                                       # best few for every captain
        w=np.where(A[:,0]==c)[0]
        for j in w[np.argsort(-v[w])[:6]]: keep[tuple(order[i] for i in A[j])]=1
sp=lambda l:sum(S[x][0] for x in l)
ch=[n for n in S if S[n][0]<=2200]
for p in itertools.combinations(ch,2):
    if sp(p)<=2200: keep[(*K,*p)]=1
EX=[('Jahmyr Gibbs','Jared Goff','Malik Nabers','Jameson Williams','Xavier Gipson','Lucky Jackson'),('Malik Nabers','Jahmyr Gibbs','J.J. McCarthy','Jake Bates','Ben Sauls','Giants'),('Jahmyr Gibbs','Jared Goff','Jameson Williams','Jake Bates','Lions','Xavier Gipson')]
can={(l[0],*sorted(l[1:])):1 for l in keep}; can.update({(x[0],*sorted(x[1:])):1 for x in EX}); pickle.dump(list(can),open(O+'cands.pkl','wb')); print(len(can))
