import sys; a=sys.argv[1:]; sys.argv=['x']; import sat,numpy as np,itertools
f=lambda s:tuple(sorted(sat.IX[n] for n in s.split('|'))); W="Kenneth Walker III|Parker Washington|Travis Kelce|"; M=W+"Patrick Mahomes|Omarion Hampton|"
TOP=[f(M+"Ladd McConkey|Rashee Rice|Josh Downs|Commanders"),f(W+"Trevor Lawrence|Bhayshul Tuten|Antonio Williams|Stefon Diggs|Brenton Strange|Chiefs"),f(M+"Ladd McConkey|Antonio Williams|Brenton Strange|Chiefs"),f(M+"Josh Downs|Jakobi Meyers|Brenton Strange|Chiefs")]
if a[0]=='make':
    O=[tuple(sorted(x)) for x in sat.ld(sat.SD+'n1.npy').tolist()]; cnt=lambda t,p:sum(sat.POS[i]==p for i in t); V=sat.P.Proj.values; use=[i for i in range(len(V)) if V[i]>=4.5]; N=set()
    for g in TOP[2:]:
        for d in itertools.combinations(range(9),2):
            b=[x for j,x in enumerate(g) if j not in d]
            for q in itertools.combinations(use,2):
                t=tuple(sorted(b+list(q)))
                if len(set(t))==9 and 47800<=sat.SAL[list(t)].sum()<=50000 and V[list(t)].sum()>=117 and cnt(t,'QB')==1 and cnt(t,'DST')==1 and 2<=cnt(t,'RB')<=3 and 3<=cnt(t,'WR')<=4 and 1<=cnt(t,'TE')<=2: N.add(t)
    C=TOP+sorted((set(O)|N)-set(TOP)); sat.sv(sat.SD+'t1.npy',np.array(C)); print(len(C))
else:
    C=sat.ld(sat.SD+a[2]); k=len(C); A=np.zeros((3,k)); n=0; PR={}
    for q in a[1].split(','):
        for i in range(4):
            p=np.load(sat.SD+f'D{q}_{i}.npz')['p'].reshape(-1,k); n+=len(p)
            for j,t in enumerate((.01,100,1000)): h=p>=t; A[j]+=(h|(h[:,[0]]|h[:,[1]])).sum(0)
            h=[p>=t for t in(.01,100,1000)]
            for nm,I in (('L1',[0]),('L2',[1]),('L3',[2]),('gut',[3]),('L1+L2',[0,1]),('L1+L2+L3',[0,1,2]),('L1+L2+gut',[0,1,3])): PR[nm]=PR.get(nm,0)+np.array([x[:,I].any(1).sum() for x in h])
    print(a[1],n,'games'); [print(f"  {x:10s} cash {v[0]/n*100:.1f} 100+ {v[1]/n*100:.2f} 1k+ {v[2]/n*100:.2f}") for x,v in PR.items()]
    A/=n; z=2*A[0]/A[0][2]+1.5*A[1]/A[1][2]+.5*A[2]/A[2][2]; o=np.argsort(-z); print(' third-lineup rank: L3',int((z>z[2]).sum())+1,'gut',int((z>z[3]).sum())+1,'of',k)
    for i in o[:12]: print(f"  [{i}] trio cash {A[0][i]*100:.1f} 100+ {A[1][i]*100:.2f} 1k+ {A[2][i]*100:.2f} | {sat.nm(C[i])} ${sat.SAL[C[i]].sum()}")
    if len(a)>3: sat.sv(sat.SD+a[3],C[[0,1,2,3]+[i for i in o[:14] if i>3]])
