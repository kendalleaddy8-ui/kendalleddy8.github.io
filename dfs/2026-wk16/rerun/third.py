import sys; sys.path.insert(0,'/tmp/claude-0/s/635137505604/scratchpad/sun'); from common import *
import robust; robust.WT=np.array([60.,15.,4.]); q=sys.argv[1]; J=judge('MA',split=0); ix=J.ix; b0=J.legal
D=pickle.load(open(R+'fin_MB.pkl','rb')); nm=D[3]; fx=[set(ix[nm[i]] for i in D[0][k]) for k in ('MalikWillis#12','FernandoMendoza#17')]; both=fx[0]&fx[1]
J.legal=lambda L,r=0: ix[q] in L and not both&set(L) and all(len(set(L)&f)<=4 for f in fx) and b0(L,r); t0=time.time(); C=[]
rng=np.random.default_rng(1); pool=[tuple(int(i) for i in c) for c in J.C]+[tuple(sorted(ix[n] for n in l)) for l in pickle.load(open(R+'seeds.pkl','rb')) if all(n in ix for n in l)]
for f in glob.glob(R+'top_MA_*.pkl'): pool+=[tuple(int(i) for i in l) for l,_ in pickle.load(open(f,'rb'))[:80]]
n=len(J.names); posn={p:[i for i in range(n) if J.pos[i]==p and i not in both] for p in 'QB RB WR TE DST'.split()}; m=J.pool.Proj.values
for c in pool:                                   # repair each seed: put this QB in, swap out the shared four
    L=[i for i in c if J.pos[i]!='QB' and i not in both]; need=[J.pos[i] for i in c if i in both]
    for _ in range(6):
        M=L+[ix[q]]
        for p in need:
            o=[i for i in posn[p] if i not in M]; w=np.array([max(m[i],.1)**3 for i in o]); M.append(int(rng.choice(o,p=w/w.sum())))
        if len(M)==9 and J.legal(tuple(M)): C.append(tuple(sorted(M)))
C=list(dict.fromkeys(C)); C.sort(key=lambda L:-m[list(L)].sum()); C=C[:500]; C.sort(key=lambda L:-J.one(L)); st=[]
for L in C:
    if all(len(set(L)&set(z))<=6 for z in st): st.append(L)
b=0;k=0
for L in st:
    if time.time()-t0>58: break
    c,v=climb(J,L,0,t0,70); b=max(b,v);k+=1
z=sorted(((l,v) for l,v in J.cache.items() if J.legal(l)),key=lambda z:-z[1])[:400]; pickle.dump(z,open(R+f'third_{q.replace(" ","")}.pkl','wb')); print(q,len(C),'climbs',k,'best',round(b,1),flush=True)
