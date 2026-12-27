import sys; sys.path.insert(0,'/tmp/claude-0/s/635137505604/scratchpad/sun'); from common import *
d=sys.argv[1]; first=d in('nMB','nFB'); J=Judge(W,R+d); nm=J.names; ix=J.ix; P=J.pool; pr=P.Proj.values; pos=J.pos; sal=J.sal; team=J.team; opp=P.Opponent.values; t0=time.time()
G={'G1':["Spencer Rattler","Chuba Hubbard","Sean Tucker","John Metchie III","Chris Olave","Xavier Restrepo","Brock Bowers","Tony Pollard","Dolphins"],'G2':["Cam Ward","Chuba Hubbard","Ashton Jeanty","Tre Tucker","Reggie Virgil","Harrison Wallace III","Harold Fannin Jr.","Tony Pollard","Chargers"]}
met=ix["John Metchie III"]; mc=[]
cash=[]; n=J.nw[0]; m=1500
for f in sorted(glob.glob(R+d+'/w*.npz')):
    Z=np.load(f); F=Z['F'][np.random.default_rng(0).choice(len(Z['F']),2000,replace=False)].astype(int); cash+=[np.percentile(s[:m][:,F].sum(2),80,axis=1) for s in Z['S']]
def sc(l,full=False):
    x=J.hit(tuple(l))[1]
    if met in l: x=x-1.7                      # Coker is active: Metchie loses routes
    v=float((60*(x>=J.T[0])+15*(x>=J.T[1])+4*(x>=J.T[2])).mean()*1e3)
    return (v,float(np.mean([(x[k*n:k*n+m]>=cash[k]).mean() for k in range(len(cash))])*100),float(x.mean())) if full else v
def ok(l):
    if len(set(l))<9 or sal[list(l)].sum()>50000: return False
    q=[i for i in l if pos[i]=='QB'][0]; D=[i for i in l if pos[i]=='DST'][0]; c=Counter(pos[list(l)]); t=Counter(team[list(l)])
    return c['QB']==1 and c['DST']==1 and 2<=c['RB']<=3 and 3<=c['WR']<=4 and 1<=c['TE']<=2 and max(t.values())<=3 and opp[D]!=team[q]
out={}
if first:
    for g,N in G.items():
        l=[ix[a] for a in N]; out[(g,())]=sc(l,True); keep=[ix[a] for a in (("Spencer Rattler","Chris Olave") if g=='G1' else ("Cam Ward",))]
        fx=[i for i in l if i not in keep]; C=[]
        for r in (1,2):
            for o in itertools.combinations(fx,r):
                opts=[[j for j in range(len(nm)) if pr[j]>=(5 if pos[j]=='DST' else 8) and j not in l and (pos[j]==pos[i] or (pos[i]!='DST' and pos[j] in('RB','WR','TE')))] for i in o]
                for c in itertools.product(*opts):
                    k=tuple(sorted([i for i in l if i not in o]+list(c)))
                    if ok(k): C.append((pr[list(k)].sum(),k))
        C=sorted(set(C),reverse=True); C=[k for _,k in C[:700]]; S_=[]
        for k in C:
            if time.time()-t0>(38 if g=='G1' else 78): break
            S_.append((sc(k),k))
        for v,k in S_: out[(g,tuple(sorted(nm[i] for i in k)))]=v
        print(d,g,len(C),len(S_),flush=True)
    pickle.dump(out,open(R+f'gut_{d}.pkl','wb'))
else:
    sel=pickle.load(open(R+'gut.sel','rb'))
    for g,k in sel: out[(g,k)]=sc([ix[a] for a in (k or G[g])],True)
    pickle.dump(out,open(R+f'gut_{d}.pkl','wb'))
