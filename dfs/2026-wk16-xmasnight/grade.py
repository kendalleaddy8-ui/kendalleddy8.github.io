"""grade.py <tag> <seed> [sims] [fields]: EV / win / top-0.1% / cash for every legal lineup built from confirmed prices, vs a simulated field with jittered ownership and duplicate-splitting."""
import sys, itertools, pickle; from setup import *; from drivesim import drive_sim
tag,seed=sys.argv[1],int(sys.argv[2]); N=int(sys.argv[3]) if len(sys.argv)>3 else 6000; NF=int(sys.argv[4]) if len(sys.argv)>4 else 4
OUT='/tmp/claude-0/s/635137505604/scratchpad/sd/'; ENT=47000; r=np.random.default_rng(seed+999)
kw={}; own=P.Own.values.astype(float).copy(); co=P.CptOwn.values.astype(float).copy(); ix={n:i for i,n in enumerate(order)}; sal=P.Salary.values.astype(float).copy()
SC={'base':{},'mixon':dict(mult={'Emanuel Wilson':.72,'Joe Mixon':1.45}),'wilson':dict(mult={'Emanuel Wilson':1.25,'Joe Mixon':.6}),'parkdown':dict(mult={'Colby Parkinson':.78,'Tyler Higbee':1.2}),'sea':dict(tilt=.35),'lar':dict(tilt=-.35),
    'fast':dict(pace=1.12),'slow':dict(pace=.90),'jsncap':dict(mult={'Jaxon Smith-Njigba':.88}),'jsnchalk':{},'cheap':{},'lognorm':{},'stack':{},'fadeno':{},'wlead':dict(mult={'Emanuel Wilson':1.15,'Joe Mixon':.75})}
kw=SC[tag]
if tag=='jsnchalk': co[ix['Jaxon Smith-Njigba']]=50; own[ix['Jaxon Smith-Njigba']]=84
if tag=='fadeno':                                                      # Rams side turns out popular
    for n,o_,c_ in(('Matthew Stafford',36,5),('Rams',34,3),('Kyren Williams',27,3),('Colby Parkinson',66,11)): own[ix[n]]=o_; co[ix[n]]=c_
if tag=='cheap':
    for n in('Konata Mumpfield','AJ Barner','Tyler Higbee','Cooper Kupp','Joe Mixon'): sal[ix[n]]-=1000
pos,team,opp=[P[c].values for c in('Pos','Team','Opponent')]; sea=(team=='SEA')
def field(k,rng,o,c,W=None,Cw=None):
    out=[];tot=0
    while tot<k:
        b=150000; cp=rng.choice(len(o),b,p=Cw/Cw.sum()); w=W
        lean=np.where(sea[None],1,-1)*rng.normal(0,.55 if tag=='stack' else .15,b)[:,None]; g=-np.log(rng.random((b,len(o))))/(w*np.exp(lean)); g[np.arange(b),cp]=np.inf; fl=np.sort(np.argpartition(g,5,1)[:,:5],1); s=1.5*sal[cp]+sal[fl].sum(1)
        allp=np.column_stack([cp,fl]); ns=sea[allp].sum(1); has=lambda n:(allp==ix[n]).any(1)
        ok=(s<=50000)&(ns>0)&(ns<6)&~(has('Seahawks')&has('Matthew Stafford')&(rng.random(b)<.93))&~(has('Rams')&has('Sam Darnold')&(rng.random(b)<.93))
        ok&=~(has('Rams')&has('Seahawks')&(rng.random(b)<.5))                                                    # few people pair two defenses
        ok&=rng.random(b)<np.exp((s-50000)/1900)                                                               # most entries spend nearly everything
        out.append(allp[ok]); tot+=ok.sum()
    return np.vstack(out)[:k]
def rake(rng,o,c):
    o=np.minimum(o*600/o.sum(),93); W=np.clip((o-c)/100,.004,.9); W=W/(1-W); Cw=c.copy()                    # tune weights until the field really has this ownership
    for _ in range(10):
        F=field(15000,rng,o,c,W,Cw); a=np.bincount(F.ravel(),minlength=len(o))/150; ac=np.bincount(F[:,0],minlength=len(o))/150; ct=c*100/c.sum()
        W=W*(np.clip(o-ct,.5,None)/np.clip(a-ac,.3,None))**.8; Cw=Cw*(ct/np.clip(ac,.05,None))**.8; W/=W.mean()
    return W,Cw
prize=np.zeros(ENT+1); top=[200000,50000,20000,10000,8000,6000,5000,4000,3000,2500]; prize[:10]=top; prize[10:20]=1500; prize[20:50]=800; prize[50:100]=400; prize[100:250]=200; prize[250:600]=100; prize[600:1500]=60; prize[1500:4000]=40; prize[4000:10300]=25
cump=np.concatenate([[0],np.cumsum(prize)])
ver=[i for i in range(len(order)) if P.Ver[i]==1]; L=[]
for c in ver:
    for f in itertools.combinations([i for i in ver if i!=c],5):
        s=1.5*P.Salary[c]+sum(P.Salary[i] for i in f); a=[c,*f]
        if 44000<=s<=50000 and 0<sea[a].sum()<6 and not(ix['Seahawks'] in a and ix['Matthew Stafford'] in a) and not(ix['Rams'] in a and ix['Sam Darnold'] in a): L.append((c,*sorted(f)))
LA=np.array(L); acc=np.zeros((len(L),4)); nn=0; dupA=np.zeros(len(L)); cond={}
for f in range(NF):
    lo_=own/(100-own)*np.exp(r.normal(0,.3,len(own))); jo=100*lo_/(1+lo_); jc=co*np.exp(r.normal(0,.3,len(co))); jo=np.maximum(jo,jc*1.15)
    W,Cw=rake(r,jo,jc); F=field(ENT,r,jo,jc,W,Cw); big=field(400000,r,jo,jc,W,Cw); key=lambda A:(A*(20**np.arange(6))).sum(1); ub,cb=np.unique(key(big),return_counts=True); q=np.searchsorted(ub,key(LA)).clip(0,len(ub)-1); dup=np.where(ub[q]==key(LA),cb[q],0)*ENT/400000; dupA+=dup/NF
    U_,ct=np.unique(F,axis=0,return_counts=True)
    if tag=='lognorm':
        from sim import simulate; B,_=drive_sim(G,U,order,20000,5); Q=P.assign(Proj=B.mean(0)); S1=simulate(Q[['Name','Pos','Team','Opponent','Salary','Proj']],N,seed=seed*10+f); I=None
    else: S1,I=drive_sim(G,U,order,N,seed*10+f,**kw)
    S1=S1.astype(np.float32)
    for a in range(0,N,300):
        s=S1[a:a+300]; fs=1.5*s[:,U_[:,0]]+s[:,U_[:,1:]].sum(2); ls=1.5*s[:,LA[:,0]]+s[:,LA[:,1:]].sum(2)
        for k in range(len(s)):
            o=np.argsort(fs[k]); v=fs[k][o]; cs=np.concatenate([[0],np.cumsum(ct[o])]); above=ENT-cs[np.searchsorted(v,ls[k]+1e-3,'right')]
            hi=np.minimum(above+1+dup,ENT); lo=above.astype(int); h=np.maximum(np.round(hi).astype(int),lo+1).clip(max=ENT); ev=(cump[h]-cump[lo])/np.maximum(hi-lo,1)
            acc[:,0]+=ev; acc[:,1]+=(above<1)/(1+dup); acc[:,2]+=above<47; acc[:,3]+=above<10300
        nn+=len(s)
acc/=nn; pickle.dump((L,acc,dupA,F[:20000]),open(OUT+f'g_{tag}_{seed}.pkl','wb'))
if __name__=='__main__' and tag=='base':
    o=np.bincount(F.ravel(),minlength=len(order))/ENT*100; oc=np.bincount(F[:,0],minlength=len(order))/ENT*100; print('field own:',' '.join(f"{n.split()[-1]} {x:.0f}/{y:.0f}" for n,x,y in zip(order,o,oc)))
print(tag,seed,len(L),'lineups',nn,'sims')
