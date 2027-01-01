"""python3 fin2.py <set> <worker>  |  python3 fin2.py <set[,set]> s     finalists by NAME on unseen games"""
import sys; w=sys.argv[2]; d=sys.argv[1]; sys.argv=['x']; import sat,numpy as np
m="Patrick Mahomes|Kenneth Walker III|Travis Kelce|"; PW="Parker Washington|"; T="Bhayshul Tuten|"; H="Omarion Hampton|"; J="Jacory Croskey-Merritt|"; R="Rashee Rice|"; A="Antonio Williams|"; MC="Ladd McConkey|"; ST="Brenton Strange|"; NJ="David Njoku|"; l="Trevor Lawrence|Kenneth Walker III|Travis Kelce|"; h="Justin Herbert|Kenneth Walker III|Travis Kelce|"
X="Patrick Mahomes|Kenneth Walker III|"+PW; ME="Jakobi Meyers|"; DN="Josh Downs|"; D="J.K. Dobbins|"; KE="Travis Kelce|"
L={'GUT2':X+T+DN+ME+ST+D+"Jaguars",'lineup 1':m+T+PW+R+A+ST+"Jaguars",'lineup 2 Herbert':h+H+PW+MC+A+"Quentin Johnston|Commanders",
'Rice for Dobbins':X+T+DN+ME+ST+R+"Jaguars",'AW for Dobbins':X+T+DN+ME+ST+A+"Jaguars",'Kelce+AW for Dobbins+Meyers':X+T+DN+A+ST+KE+"Jaguars",'Kelce+Hampton for Dobbins+Tuten':X+H+DN+ME+ST+KE+"Jaguars",'Kelce+JCM for Dobbins+Tuten':X+J+DN+ME+ST+KE+"Jaguars",
'Lawrence, Rice for Dobbins':"Trevor Lawrence|Kenneth Walker III|"+PW+T+DN+ME+ST+A+"Jaguars",'Kelce+Diggs for Dobbins+Meyers':X+T+DN+"Stefon Diggs|"+ST+KE+"Jaguars",'Kelce+Njoku for Strange+Dobbins':X+T+DN+ME+NJ+KE+"Jaguars"}
L.pop('Lawrence, Rice for Dobbins')
K=list(L); C=np.array([sorted(sat.IX[x] for x in L[k].split('|')) for k in K]); assert C.shape[1]==9 and all(len(set(c))==9 for c in C) and (sat.SAL[C].sum(1)<=50000).all(),[(k,sat.SAL[c].sum()) for k,c in zip(K,C)]
if w!='s':
    R_,dup=sat.score(sat.SD+f'{d}/w{w}.npz',C,1,True); np.savez(sat.SD+f'G2{d}_{w}.npz',p=np.stack([r[4] for r in R_]),t=np.array([r[1] for r in R_]),dup=dup)
else:
    Z=[np.load(sat.SD+f'G2{q}_{i}.npz') for q in d.split(',') for i in range(4)]; p=np.concatenate([z['p'] for z in Z]); t=np.concatenate([z['t'] for z in Z]); dup=np.mean([z['dup'] for z in Z],0); b=0; print(d,p.shape[:2])
    for i,k in enumerate(K):
        x=t[:,i]-t[:,b]; y=(p[:,:,i]>0).mean(1)-(p[:,:,b]>0).mean(1); print(f"{k:34s} ${sat.SAL[C[i]].sum()} proj {sat.P.Proj.values[C[i]].sum():5.1f} top50 {t[:,i].mean()*1e3:5.2f} (v gut2 {x.mean()*1e3:+5.2f} ±{x.std()/len(x)**.5*1e3:.2f}) cash {(p[:,:,i]>0).mean()*100:4.1f}% ({y.mean()*100:+4.1f} ±{y.std()/len(y)**.5*100:.1f}) $100+ {(p[:,:,i]>=100).mean()*100:4.2f}% $1k+ {(p[:,:,i]>=1000).mean()*1e4:4.1f}/10k copies {dup[i]:4.1f}")
    for a in (1,2):
        print('pair with',K[a],'-> any cash / $100+ / $1k+ per 10k:',' | '.join(f"{K[q]}: {((p[:,:,a]>0)|(p[:,:,q]>0)).mean()*100:.1f} {((p[:,:,a]>=100)|(p[:,:,q]>=100)).mean()*100:.2f} {((p[:,:,a]>=1000)|(p[:,:,q]>=1000)).mean()*1e4:.0f}" for q in [q for q in range(len(K)) if q!=a]))
