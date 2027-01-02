"""python3 near.py make <save> : both final lineups + every legal 1- and 2-player swap | python3 near.py rank <sets> <cands> <save> : best partner for each, then best joint pairs"""
import sys; a=sys.argv[1:]; sys.argv=['x']; import sat,numpy as np,itertools
f=lambda s:tuple(sorted(sat.IX[n] for n in s.split('|'))); W="Kenneth Walker III|Parker Washington|Travis Kelce|"
L1=f(W+"Patrick Mahomes|Omarion Hampton|Ladd McConkey|Rashee Rice|Josh Downs|Commanders"); L2=f(W+"Trevor Lawrence|Bhayshul Tuten|Antonio Williams|Stefon Diggs|Brenton Strange|Chiefs")
if a[0]=='make':
    use=[i for i in range(len(sat.N)) if sat.P.Proj[i]>=4]; cnt=lambda t,p:sum(sat.POS[i]==p for i in t); O={L1,L2}; V=sat.P.Proj.values
    for g in (L1,L2):
        for k in (1,2):
            for d in itertools.combinations(range(9),k):
                b=[x for j,x in enumerate(g) if j not in d]; room=50000-sat.SAL[b].sum(); pb=V[b].sum()
                for q in itertools.combinations(use,k):
                    if set(q)&set(b) or not room-2500<=sat.SAL[list(q)].sum()<=room or pb+V[list(q)].sum()<V[list(g)].sum()-7.5: continue
                    t=tuple(sorted(b+list(q)))
                    if cnt(t,'QB')==1 and cnt(t,'DST')==1 and 2<=cnt(t,'RB')<=3 and 3<=cnt(t,'WR')<=4 and 1<=cnt(t,'TE')<=2: O.add(t)
    old=[tuple(sorted(x)) for f_ in('p4.npy','p5.npy') for x in sat.ld(sat.SD+f_).tolist()]; X=[L1,L2]+sorted((O|set(old))-{L1,L2}); sat.sv(sat.SD+a[1],np.array(X)); print(len(X),'lineups; no Walker:',sum(sat.IX["Kenneth Walker III"] not in x for x in X))
else:
    C=sat.ld(a[2]); k=len(C); Ca=np.zeros((k,k));H=Ca.copy();T=Ca.copy();J=Ca.copy();n=0
    for q in a[1].split(','):
        for i in range(4):
            p=np.load(sat.SD+f'D{q}_{i}.npz')['p'].reshape(-1,k); n+=len(p); s=np.minimum(p,5000).sum(0); J+=s[:,None]+s[None]
            for M,t in ((Ca,.01),(H,100),(T,1000)): c=(p>=t).astype(np.float32); M+=c.sum(0)[:,None]+c.sum(0)[None]-c.T@c
    for M in(Ca,H,T,J): M/=n
    b=(0,1); z=2*Ca/Ca[b]+1.5*H/H[b]+.5*T/T[b]+J/J[b]; np.fill_diagonal(z,0)
    ln=lambda i,j:print(f"{z[i,j]:.3f} cash {Ca[i,j]*100:.1f} 100+ {H[i,j]*100:.2f} 1k+ {T[i,j]*1e4:.0f} capped {J[i,j]:.1f} [{i}] {sat.nm(C[i])} + [{j}] {sat.nm(C[j])}")
    print(n,'games FINAL:'); ln(0,1); print('best partners for lineup 2'); o1=np.argsort(-z[:,1]); [ln(i,1) for i in o1[:8]]; print('best partners for lineup 1'); o2=np.argsort(-z[0]); [ln(0,j) for j in o2[:8]]
    iu=np.triu_indices(k,1); o=np.argsort(-z[iu]); print('best joint; final ranks',int((z[iu]>z[b]).sum())+1,'of',len(o)); use={}; kp=[]
    for e in o:
        i,j=iu[0][e],iu[1][e]
        if use.get(i,0)<3 and use.get(j,0)<3:
            use[i]=use.get(i,0)+1; use[j]=use.get(j,0)+1; kp.append((i,j)); 
            if len(kp)<=8: ln(i,j)
        if len(kp)==20: break
    nw=[i for i in range(k) if sat.IX["Kenneth Walker III"] not in C[i]]
    if nw: print('best pair where one lineup fades Walker'); [ln(0,i) for i in sorted(nw,key=lambda i:-z[0,i])[:2]]; [ln(i,1) for i in sorted(nw,key=lambda i:-z[i,1])[:2]]
    K=[0,1]+sorted((set(o1[:12])|set(o2[:12])|{x for p in kp for x in p}|set(sorted(nw,key=lambda i:-max(z[0,i],z[i,1]))[:4]))-{0,1}); sat.sv(sat.SD+a[3],C[K]); print('kept',len(K))
