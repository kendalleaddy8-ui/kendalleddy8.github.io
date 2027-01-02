"""Pick the two lineups JOINTLY. Every candidate is paid against the full field in every simulated game; a pair is judged on what the two win together.
  python3 duo.py pay <set> <worker> <cands.npy>        -> per-game payouts
  python3 duo.py best <set,set..> <cands.npy> <save>   -> best pairs (rank on two sets, confirm elsewhere)
Payouts are capped at $5,000 when ranking so one lucky first place cannot pick the winner."""
import sys; a=sys.argv[1:]; sys.argv=['x']; import sat,numpy as np
if a[0]=='pay':
    C=sat.ld(a[3]); R,dup=sat.score(sat.SD+f'{a[1]}/w{a[2]}.npz',C,1,True); np.savez(sat.SD+f'D{a[1]}_{a[2]}.npz',p=np.stack([r[4] for r in R]).astype(np.float32),t=np.array([r[1] for r in R]),dup=dup)
if a[0]=='best':
    C=sat.ld(a[2]); k=len(C); J=np.zeros((k,k)); Ca=np.zeros((k,k)); Hu=np.zeros((k,k)); n=0
    for q in a[1].split(','):
        for i in range(4):
            p=np.load(sat.SD+f'D{q}_{i}.npz')['p']; p=p.reshape(-1,k); x=np.minimum(p,5000)**.5; c=(p>0).astype(np.float32); h=(p>=100).astype(np.float32)
            s=np.minimum(p,5000).sum(0); J+=s[:,None]+s[None]; Ca+=c.sum(0)[:,None]+c.sum(0)[None]-c.T@c; Hu+=h.sum(0)[:,None]+h.sum(0)[None]-h.T@h; n+=len(p)
    J/=n;Ca/=n;Hu/=n; iu=np.triu_indices(k,1); z=(J[iu]/J[iu].mean()+2*Ca[iu]/Ca[iu].mean()+1.5*Hu[iu]/Hu[iu].mean()); o=np.argsort(-z); print(k,'cands',n,'games'); out=[]; use={}
    def ln(tag,i,j): print(f"{tag} cash {Ca[i,j]*100:4.1f}% $100+ {Hu[i,j]*100:4.2f}% capped ${J[i,j]:5.1f}\n     [{i}] {sat.nm(C[i])} ${sat.SAL[C[i]].sum()}\n     [{j}] {sat.nm(C[j])} ${sat.SAL[C[j]].sum()}")
    for e in o:
        i,j=iu[0][e],iu[1][e]
        if use.get(i,0)>=3 or use.get(j,0)>=3: continue
        use[i]=use.get(i,0)+1; use[j]=use.get(j,0)+1; out.append((i,j))
        if len(out)<=14: ln(f'#{len(out)}',i,j)
        if len(out)==40: break
    ln('CURRENT',0,1); print('current pair rank',int((z>z[np.where((iu[0]==0)&(iu[1]==1))[0][0]]).sum())+1,'of',len(z)); keep=sorted({0,1}|{x for p in out for x in p}); sat.sv(sat.SD+a[3],C[keep]); print('kept',len(keep))
