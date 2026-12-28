"""grade.py, but also saves each simulated finish so pairs of entries can be judged together."""
"""grade.py <tag> <seed> [sims] [fields]: EV / win / top-0.1% / cash for every legal lineup built from confirmed prices, vs a simulated field with jittered ownership and duplicate-splitting."""
import sys, itertools, pickle; from setup import *; from drivesim import drive_sim
tag,seed=sys.argv[1],int(sys.argv[2]); N=int(sys.argv[3]) if len(sys.argv)>3 else 3000; NF=int(sys.argv[4]) if len(sys.argv)>4 else 3
import os; OUT=os.environ.get('MNF_OUT','/tmp/claude-0/s/635137505604/scratchpad/mnf/out/'); ENT=58823; r=np.random.default_rng(seed+999)
st,sc_=tag.split('_'); G,U,order,P=load(st=='in')
own=P.Own.values.astype(float).copy(); co=P.CptOwn.values.astype(float).copy(); ix={n:i for i,n in enumerate(order)}; sal=P.Salary.values.astype(float).copy()
SC={'base':{},'likelyup':dict(mult={'Isaiah Likely':1.2}),'likelylow':{},'det':dict(tilt=.35),'nyg':dict(tilt=-.35),'fast':dict(pace=1.12),'slow':dict(pace=.90),'gibbsdn':dict(mult={'Jahmyr Gibbs':.85}),'gibbschalk':{},'likelydn':dict(mult={'Isaiah Likely':.8,'Malik Nabers':1.12}),'jmodn':dict(mult={'Jameson Williams':.8}),'lognorm':{}}
kw=SC[sc_]
if sc_=='likelylow': own[ix['Isaiah Likely']]=36; own[ix['Jameson Williams']]=50
if sc_=='gibbschalk': co[ix['Jahmyr Gibbs']]=42; own[ix['Jahmyr Gibbs']]=84
pos,team,opp=[P[c].values for c in('Pos','Team','Opponent')]; sea=(team=='DET')
def field(k,rng,o,c,W=None,Cw=None):
    out=[];tot=0
    while tot<k:
        b=150000; cp=rng.choice(len(o),b,p=Cw/Cw.sum()); w=W
        lean=np.where(sea[None],1,-1)*rng.normal(0,.55 if sc_=='stack' else .15,b)[:,None]; g=-np.log(rng.random((b,len(o))))/(w*np.exp(lean)); g[np.arange(b),cp]=np.inf; fl=np.sort(np.argpartition(g,5,1)[:,:5],1); s=1.5*sal[cp]+sal[fl].sum(1)
        allp=np.column_stack([cp,fl]); ns=sea[allp].sum(1); has=lambda n:(allp==ix[n]).any(1)
        ok=(s<=50000)&(ns>0)&(ns<6)&~(has('Lions')&has('J.J. McCarthy')&(rng.random(b)<.93))&~(has('Giants')&has('Jared Goff')&(rng.random(b)<.93))
        ok&=~(has('Giants')&has('Lions')&(rng.random(b)<.5))                                                    # few people pair two defenses
        ok&=rng.random(b)<np.exp((s-50000)/1900)                                                               # most entries spend nearly everything
        out.append(allp[ok]); tot+=ok.sum()
    return np.vstack(out)[:k]
def rake(rng,o,c):
    o=np.minimum(o*600/o.sum(),93); W=np.clip((o-c)/100,.004,.9); W=W/(1-W); Cw=c.copy()                    # tune weights until the field really has this ownership
    for _ in range(10):
        F=field(15000,rng,o,c,W,Cw); a=np.bincount(F.ravel(),minlength=len(o))/150; ac=np.bincount(F[:,0],minlength=len(o))/150; ct=c*100/c.sum()
        W=W*(np.clip(o-ct,.5,None)/np.clip(a-ac,.3,None))**.8; Cw=Cw*(ct/np.clip(ac,.05,None))**.8; W/=W.mean()
    return W,Cw
prize=np.zeros(ENT+1); PAY=[(1,1,250000),(2,2,100000),(3,3,50000),(4,4,30000),(5,5,20000),(6,6,15000),(7,8,10000),(9,10,5000),(11,12,3000),(13,15,2000),(16,20,1500),(21,30,1000),(31,40,750),(41,60,500),(61,80,400),(81,110,300),(111,150,200),(151,200,150),(201,300,100),(301,450,80),(451,750,60),(751,1500,50),(1501,3600,40),(3601,12400,30)]
for lo,hi,v in PAY: prize[lo-1:hi]=v
cump=np.concatenate([[0],np.cumsum(prize)])
names=pickle.load(open(OUT+'cands.pkl','rb')); L=[(ix[l[0]],*sorted(ix[n] for n in l[1:])) for l in names if all(n in ix for n in l) and len({P.Team[ix[n]] for n in l})==2]
LA=np.array(L); acc=np.zeros((len(L),4)); nn=0; dupA=np.zeros(len(L)); cond={}; PS=[]
for f in range(NF):
    lo_=own/(100-own)*np.exp(r.normal(0,.3,len(own))); jo=100*lo_/(1+lo_); jc=co*np.exp(r.normal(0,.3,len(co))); jo=np.maximum(jo,jc*1.15)
    W,Cw=rake(r,jo,jc); F=field(ENT,r,jo,jc,W,Cw); big=field(400000,r,jo,jc,W,Cw); key=lambda A:(A*(40**np.arange(6))).sum(1); ub,cb=np.unique(key(big),return_counts=True); q=np.searchsorted(ub,key(LA)).clip(0,len(ub)-1); dup=np.where(ub[q]==key(LA),cb[q],0)*ENT/400000; dupA+=dup/NF
    U_,ct=np.unique(F,axis=0,return_counts=True)
    if sc_=='lognorm':
        from sim import simulate; B,_=drive_sim(G,U,order,20000,5); Q=P.assign(Proj=B.mean(0)); S1=simulate(Q[['Name','Pos','Team','Opponent','Salary','Proj']],N,seed=seed*10+f); I=None
    else: S1,I=drive_sim(G,U,order,N,seed*10+f,**kw)
    S1=S1.astype(np.float32)
    for a in range(0,N,300):
        s=S1[a:a+300]; fs=1.5*s[:,U_[:,0]]+s[:,U_[:,1:]].sum(2); ls=1.5*s[:,LA[:,0]]+s[:,LA[:,1:]].sum(2)
        for k in range(len(s)):
            o=np.argsort(fs[k]); v=fs[k][o]; cs=np.concatenate([[0],np.cumsum(ct[o])]); above=ENT-cs[np.searchsorted(v,ls[k]+1e-3,'right')]
            hi=np.minimum(above+1+dup,ENT); lo=above.astype(int); h=np.maximum(np.round(hi).astype(int),lo+1).clip(max=ENT); ev=(cump[h]-cump[lo])/np.maximum(hi-lo,1)
            PS.append(np.packbits(np.concatenate([above<50,above<12400,above<600])));  acc[:,0]+=ev; acc[:,1]+=(above<1)/(1+dup); acc[:,2]+=above<50; acc[:,3]+=above<12400
        nn+=len(s)
pickle.dump(([[order[i] for i in l] for l in L],np.array(PS)),open(OUT+f'p_{tag}_{seed}.pkl','wb')); acc/=nn; pickle.dump(([[order[i] for i in l] for l in L],acc,dupA),open(OUT+f'g_{tag}_{seed}.pkl','wb'))
if __name__=='__main__' and sc_=='base':
    o=np.bincount(F.ravel(),minlength=len(order))/ENT*100; oc=np.bincount(F[:,0],minlength=len(order))/ENT*100; print('field own:',' '.join(f"{n.split()[-1]} {x:.0f}/{y:.0f}" for n,x,y in zip(order,o,oc)))
print(tag,seed,len(L),'lineups',nn,'sims')
