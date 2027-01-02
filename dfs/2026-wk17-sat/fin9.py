import sys; a=sys.argv[1:]; sys.argv=['x']; import sat,numpy as np,itertools
C=sat.ld(sat.SD+'t4.npy'); k=len(C); D={q:np.concatenate([np.load(sat.SD+f'D{q}_{i}.npz')['p'] for i in range(4)]) for q in a[0].split(',')}
IDX=lambda s:[tuple(x) for x in C.tolist()].index(tuple(sorted(sat.IX[n] for n in s.split('|')))); W="Kenneth Walker III|Parker Washington|Travis Kelce|"
G3=IDX(W+"Patrick Mahomes|Omarion Hampton|Jakobi Meyers|Rashee Rice|Brenton Strange|Jaguars")
bad=[i for i in range(k) if 'nodiggs' in a and sat.IX['Stefon Diggs'] in C[i]]
def val(T):
    r=[]
    for q,P in D.items(): h=[(P[:,:,list(T)]>=v).any(2).mean(1) for v in(.01,100,1000)]; r.append(np.stack(h,1))
    return np.concatenate(r),[x.mean(0) for x in r]
for i in range(k): v,_=val([i]); print(f"[{i}] {v[:,0].mean()*100:.1f} {v[:,1].mean()*100:.2f} {v[:,2].mean()*100:.2f} | {sat.nm(C[i])} {sat.SAL[C[i]].sum()}")
for n,base in ((2,(0,1)),(3,(0,1,G3))):
    B=val(base)[0]; R=[]
    for T in itertools.combinations([i for i in range(k) if i not in bad],n):
        v,s=val(T); R.append((2*v[:,0].mean()/B[:,0].mean()+1.5*v[:,1].mean()/B[:,1].mean()+.5*v[:,2].mean()/max(B[:,2].mean(),1e-9),T,v,s))
    R.sort(key=lambda r:-r[0]); rk=[r[1] for r in R]
    print(f'--- best {n}s of',len(R),'| base',base,'rank',rk.index(base)+1 if base in rk else None)
    def ln(T,v,s): d=v-B; print(f" {T} cash {v[:,0].mean()*100:.1f} ({d[:,0].mean()*100:+.1f}±{d[:,0].std()/len(d)**.5*100:.1f}) 100+ {v[:,1].mean()*100:.2f} ({d[:,1].mean()*100:+.2f}±{d[:,1].std()/len(d)**.5*100:.2f}) 1k+ {v[:,2].mean()*100:.2f} ({d[:,2].mean()*100:+.2f}) by set "+' '.join(f"{q}:{x[0]*100:.0f}/{x[1]*100:.1f}/{x[2]*100:.2f}" for q,x in zip(D,s)))
    ln(base,*val(base)); 
    if n==3: ln((0,1,2),*val((0,1,2))); ln((0,1,3),*val((0,1,3)))
    for r in R[:10]: ln(r[1],r[2],r[3])
