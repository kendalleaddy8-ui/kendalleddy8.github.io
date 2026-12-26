import sys,glob,itertools,pickle,numpy as np; sys.path.insert(0,'/home/user/kendalleddy8.github.io/dfs/engine'); from robust import Judge
O='/tmp/claude-0/s/635137505604/scratchpad/sat/'; R=O+'run4/'; k=sys.argv[1]; J=Judge(R+{'J':'f1','X':'o1','Y':'l1'}[k],R+k); ix=J.ix; N=J.names; n=J.nw[0]; pr=J.pool.Proj.values; cash=[]
import pandas as pd; pj=pd.read_pickle(R+'l1/cands_run.pkl')[0].Proj.values
for f in sorted(glob.glob(R+k+'/w*.npz')):
    Z=np.load(f); F=Z['F'][np.random.default_rng(0).choice(len(Z['F']),4000,replace=False)].astype(int); cash+=[np.concatenate([np.percentile(S[a:a+1500][:,F].sum(2),80,axis=1) for a in range(0,4500,1500)]) for S in Z['S']]
X="Anthony Richardson Sr.|Ja'Marr Chase|Jonathan Taylor|"; T=lambda s:tuple(sorted(ix[x] for x in s.split('|')))
K=T(X+"Samaje Perine|Anthony Gould|Justin Jefferson|T.J. Hockenson|Tyler Warren|Vikings"); C2=T("Kirk Cousins|Jonathan Taylor|Aaron Jones Sr.|Ja'Marr Chase|Tee Higgins|Jordan Addison|T.J. Hockenson|Tyler Warren|Colts")
L={'K3':K,'C2':C2,'M1':T(X+"Chase Brown|Jacory Croskey-Merritt|Tee Higgins|Laquon Treadwell|Tyler Warren|Commanders"),'M1W':T(X+"Samaje Perine|Jacory Croskey-Merritt|Tee Higgins|Antonio Williams|Tyler Warren|Commanders")}
core=[ix[x] for x in ("Anthony Richardson Sr.","Ja'Marr Chase","Jonathan Taylor","Justin Jefferson")]; out=[i for i in K if i not in core]; pool=[i for i in range(len(N)) if i not in K and J.pos[i]!='QB' and pj[i]>=2.8 and N[i]!='Chase Brown']; S=set()
for r in (1,2):
    for o in itertools.combinations(out,r):
        b=[i for i in K if i not in o]; room=50000-J.sal[b].sum()
        for c in itertools.combinations(pool,r):
            if room-1500<=J.sal[list(c)].sum()<=room:
                l=tuple(sorted(b+list(c)))
                if J.legal(l,0): S.add(l)
S=sorted(S,key=lambda l:-pj[list(l)].sum())[:110]
for l in S: L['+'.join(N[i].split()[-1 if 'Sr' not in N[i] else -2] for i in l if i not in K)+' for '+'+'.join(N[i].split()[-1] for i in K if i not in l)]=l
res={}; H2,x2=J.hit(C2); cs=lambda x:np.concatenate([x[a*n:a*n+4500]>=cash[a] for a in range(len(cash))]); c2=cs(x2); t2=x2>=J.T[0]
for a,l in L.items(): h,x=J.hit(l); c=cs(x); t=x>=J.T[0]; res[a]=(h.mean()*1e3,t.mean()*1e4,c.mean()*100,np.mean([d.get(l,0) for d in J.dup]),np.maximum(h,H2).mean()*1e3,(t|t2).mean()*1e4,(c|c2).mean()*100,J.sal[list(l)].sum())
pickle.dump(res,open(R+f'k3_{k}.pkl','wb'))
