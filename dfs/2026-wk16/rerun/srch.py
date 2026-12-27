import sys; sys.path.insert(0,'/tmp/claude-0/s/635137505604/scratchpad/sun'); from common import *
import robust
if sys.argv[2]=='MA': robust.WT=np.array([60.,15.,4.])   # smoother target while searching = less luck-chasing
q,d,lim=sys.argv[1],sys.argv[2],float(sys.argv[3]); J=judge(d,split=0 if d=='MA' else None); ix=J.ix; b0=J.legal; J.legal=lambda L,r=0: ix[q] in L and b0(L,r); t0=time.time()
C=list(dict.fromkeys(tuple(sorted(int(i) for i in c)) for c in J.C if J.legal(tuple(int(i) for i in c)))); 
if len(C)<12:                                    # few natural builds: transplant this QB into others
    J2=[tuple(int(i) for i in c) for c in J.C]; qi=ix[q]
    for c in J2:
        for r in ([i for i in c if J.pos[i]=='QB'][0],):
            L=tuple(sorted([i for i in c if i!=r]+[qi]))
            if J.legal(L): C.append(L)
C+=[tuple(sorted(ix[n] for n in l)) for l in pickle.load(open(R+'seeds.pkl','rb')) if q in l and all(n in ix for n in l)]
C=[c for c in C if J.legal(c)]
C=list(dict.fromkeys(C)); C.sort(key=lambda L:-J.one(L)); done={}
# spread the starts: best first, then diverse
st=[]; 
for L in C:
    if all(len(set(L)&set(m))<=6 for m in st): st.append(L)
for L in st:
    if time.time()-t0>lim: break
    c,v=climb(J,L,0,t0,lim+15); done[tuple(sorted(c))]=v
pickle.dump(sorted(((k,v) for k,v in J.cache.items() if ix[q] in k and b0(k)),key=lambda z:-z[1])[:400],open(R+f'top_{d}_{q.replace(" ","")}.pkl','wb'))
print(f"{q:18s} starts {len(C):3d} climbs {len(done):2d} scored {len(J.cache):5d} best {max(done.values() or [0]):.1f}",flush=True)
