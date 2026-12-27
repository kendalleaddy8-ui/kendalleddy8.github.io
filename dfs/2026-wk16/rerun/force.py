import sys; sys.path.insert(0,'/tmp/claude-0/s/635137505604/scratchpad/sun'); from common import *
import robust; robust.WT=np.array([60.,15.,4.]); who=sys.argv[1]; J=judge('MA',split=0); ix=J.ix; b0=J.legal; w=ix[who]; J.legal=lambda L,r=0: w in L and b0(L,r); t0=time.time(); C=[]
seeds=[tuple(int(i) for i in c) for c in J.C]+[tuple(int(i) for i in l) for f in glob.glob(R+'top_MA_*.pkl') for l,_ in pickle.load(open(f,'rb'))[:60]]; m=J.pool.Proj.values
P={p:[i for i in range(len(m)) if J.pos[i]==p] for p in ('RB','WR')}
for c in seeds:
    if w in c: C.append(tuple(sorted(c))) if J.legal(c) else None; continue
    for r in [i for i in c if J.pos[i]=='RB']:
        B=[i for i in c if i!=r]+[w]; 
        if J.legal(tuple(B)): C.append(tuple(sorted(B))); continue
        for q in [i for i in B if J.pos[i] in P and i!=w]:
            for a in sorted(P[J.pos[q]],key=lambda i:-m[i])[:45]:
                M=tuple(sorted([i for i in B if i!=q]+[a]))
                if a not in B and J.legal(M): C.append(M); break
C=list(dict.fromkeys(C)); C.sort(key=lambda L:-m[list(L)].sum()); C=sorted(C[:600],key=lambda L:-J.one(L)); st=[]
for L in C:
    if all(len(set(L)&set(z))<=6 for z in st): st.append(L)
k=0
for L in st:
    if time.time()-t0>70: break
    climb(J,L,0,t0,80); k+=1
z=sorted(((l,v) for l,v in J.cache.items() if J.legal(l)),key=lambda z:-z[1]); keep=[]
for l,v in z:
    if all(len(set(l)&set(q))<=7 for q in keep): keep.append(l)
    if len(keep)==14: break
pickle.dump(keep,open(R+f'force_{who.split()[-1]}.pkl','wb')); print(who,len(C),k,round(z[0][1],1))
