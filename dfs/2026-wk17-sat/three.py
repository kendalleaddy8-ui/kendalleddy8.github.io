"""python3 three.py <sets> <cands> <save> : best THREE lineups together out of every combination of the strongest ~170"""
import sys; a=sys.argv[1:]; sys.argv=['x']; import sat,numpy as np
C=sat.ld(sat.SD+a[1]); k=len(C); P=np.concatenate([np.load(sat.SD+f'D{q}_{i}.npz')['p'].reshape(-1,k) for q in a[0].split(',') for i in range(4)]); n=len(P)
H=[(P>=t).astype(np.float32) for t in(.01,100,1000)]; m=[h.mean(0) for h in H]; sc=m[0]/m[0].mean()+1.3*m[1]/m[1].mean()+.5*m[2]/m[2].mean()
K=list(dict.fromkeys([0,1,2,3]+list(np.argsort(-sc)[:130])+list(np.argsort(-m[1])[:40])+list(np.argsort(-m[0])[:25]))); H=[h[:,K] for h in H]; r=len(K); B=[]
T=[np.zeros((r,r,r),np.float32) for _ in H]
for h,t in zip(H,T):
    for i in range(r):
        x=1-h*1.; y=x*(1-h[:,[i]]); t[i]=1-(y.T@x)/n
b=(0,1,2); z=2*T[0]/T[0][b]+1.5*T[1]/T[1][b]+.5*T[2]/T[2][b]; I=np.array([(i,j,l) for i in range(r) for j in range(i+1,r) for l in range(j+1,r)]); zz=z[I[:,0],I[:,1],I[:,2]]; o=np.argsort(-zz); g=lambda t:f"cash {T[0][t]*100:.1f} 100+ {T[1][t]*100:.2f} 1k+ {T[2][t]*100:.2f}"
print(a[0],n,'games',len(I),'trios from',r); print('OLD trio',g(b),'rank',int((zz>z[b]).sum())+1)
iK={k_:i for i,k_ in enumerate(K)}
use={}; out=[]
for e in o:
    t=tuple(I[e])
    if any(use.get(q,0)>=3 for q in t): continue
    for q in t: use[q]=use.get(q,0)+1
    out.append(t)
    if len(out)<=7: print(f'#{len(out)}',g(t)); [print('     ',sat.nm(C[K[q]]).replace('Kenneth Walker III, ','KW, '),sat.SAL[C[K[q]]].sum()) for q in t]
    if len(out)==12: break
f=lambda s:tuple(sorted(sat.IX[n] for n in s.split('|'))); W="Kenneth Walker III|Parker Washington|Travis Kelce|"; M=W+"Patrick Mahomes|Omarion Hampton|"
NEW3=f(M+"Jakobi Meyers|Rashee Rice|Brenton Strange|Jaguars"); L=[tuple(x) for x in C.tolist()]
if NEW3 in L and L.index(NEW3) in iK: print('NEW trio',g((0,1,iK[L.index(NEW3)])),'rank',int((zz>z[0,1,iK[L.index(NEW3)]]).sum())+1)
if len(a)>2:
    J=dict.fromkeys(L[:4]+[NEW3]+[L[K[q]] for t in out for q in t]); E_=[W+"Trevor Lawrence|Omarion Hampton|Jakobi Meyers|Antonio Williams|Brenton Strange|Chiefs",W+"Trevor Lawrence|Bhayshul Tuten|Antonio Williams|Quentin Johnston|Brenton Strange|Chiefs",W+"Trevor Lawrence|Jacory Croskey-Merritt|Jakobi Meyers|Antonio Williams|Brenton Strange|Chiefs",W+"Trevor Lawrence|Omarion Hampton|Ladd McConkey|Antonio Williams|Brenton Strange|Chiefs",M+"Ladd McConkey|Rashee Rice|Antonio Williams|Commanders",W+"Trevor Lawrence|Bhayshul Tuten|Antonio Williams|Josh Downs|Brenton Strange|Chiefs"]
    for x in E_: J[f(x)]=1
    sat.sv(sat.SD+a[2],np.array(list(J))); print('kept',len(J))
