"""python3 fin2.py <set> <worker>  |  python3 fin2.py <set[,set]> s     finalists by NAME on unseen games"""
import sys; w=sys.argv[2]; d=sys.argv[1]; sys.argv=['x']; import sat,numpy as np
m="Patrick Mahomes|Kenneth Walker III|Travis Kelce|"; PW="Parker Washington|"; T="Bhayshul Tuten|"; H="Omarion Hampton|"; J="Jacory Croskey-Merritt|"; R="Rashee Rice|"; A="Antonio Williams|"; MC="Ladd McConkey|"; ST="Brenton Strange|"; NJ="David Njoku|"; l="Trevor Lawrence|Kenneth Walker III|Travis Kelce|"; h="Justin Herbert|Kenneth Walker III|Travis Kelce|"
L={'GUT':m+T+PW+R+A+"Cyrus Allen|Jaguars",'1 swap: Strange':m+T+PW+R+A+ST+"Jaguars",'1 swap: Njoku':m+T+PW+R+A+NJ+"Jaguars",'1 swap: Hampton for Tuten':m+H+PW+R+A+"Cyrus Allen|Jaguars",
'2: Strange+Hampton':m+H+PW+R+A+ST+"Jaguars",'2: Njoku+Hampton':m+H+PW+R+A+NJ+"Jaguars",'2: Strange+Hampton, Chiefs DST':m+H+PW+R+A+ST+"Chiefs",'2: Strange+JCM':m+J+PW+R+A+ST+"Jaguars",
'3: Strange+Hampton+McConkey/AW':m+H+PW+R+MC+ST+"Jaguars",'3: Njoku+Hampton+McConkey/AW':m+H+PW+R+MC+NJ+"Jaguars",'3: Strange+Hampton+Meyers/PW':m+H+"Jakobi Meyers|"+R+A+ST+"Jaguars",'3: Strange+Hampton+Downs/AW':m+H+PW+R+"Josh Downs|"+ST+"Jaguars",
'TL Hampton Meyers AW Chiefs':l+H+PW+"Jakobi Meyers|"+A+ST+"Chiefs",'TL Hampton McConkey AW Chiefs':l+H+PW+MC+A+ST+"Chiefs",'TL JCM Meyers AW Chiefs':l+J+PW+"Jakobi Meyers|"+A+ST+"Chiefs",
'Herb Hampton McConkey AW Njoku':h+H+PW+MC+A+NJ+"Jaguars",'Herb Hampton McConkey AW QJ Was':h+H+PW+MC+A+"Quentin Johnston|Commanders",'Herb Tuten McConkey AW QJ':h+T+PW+MC+A+"Quentin Johnston|Commanders"}
K=list(L); C=np.array([sorted(sat.IX[x] for x in L[k].split('|')) for k in K]); assert C.shape[1]==9 and all(len(set(c))==9 for c in C) and (sat.SAL[C].sum(1)<=50000).all(),[(k,sat.SAL[c].sum()) for k,c in zip(K,C)]
if w!='s':
    R_,dup=sat.score(sat.SD+f'{d}/w{w}.npz',C,1,True); np.savez(sat.SD+f'F{d}_{w}.npz',p=np.stack([r[4] for r in R_]),t=np.array([r[1] for r in R_]),dup=dup)
else:
    Z=[np.load(sat.SD+f'F{q}_{i}.npz') for q in d.split(',') for i in range(4)]; p=np.concatenate([z['p'] for z in Z]); t=np.concatenate([z['t'] for z in Z]); dup=np.mean([z['dup'] for z in Z],0); b=1; print(d,p.shape[:2])
    for i,k in enumerate(K):
        x=t[:,i]-t[:,b]; y=(p[:,:,i]>0).mean(1)-(p[:,:,b]>0).mean(1); print(f"{k:34s} ${sat.SAL[C[i]].sum()} proj {sat.P.Proj.values[C[i]].sum():5.1f} top50 {t[:,i].mean()*1e3:5.2f} (v Strange swap {x.mean()*1e3:+5.2f} ±{x.std()/len(x)**.5*1e3:.2f}) cash {(p[:,:,i]>0).mean()*100:4.1f}% ({y.mean()*100:+4.1f} ±{y.std()/len(y)**.5*100:.1f}) $100+ {(p[:,:,i]>=100).mean()*100:4.2f}% $1k+ {(p[:,:,i]>=1000).mean()*1e4:4.1f}/10k copies {dup[i]:4.1f}")
    for a in (4,8):
        print('pair with',K[a],'-> any cash / $100+ / $1k+ per 10k:',' | '.join(f"{K[q]}: {((p[:,:,a]>0)|(p[:,:,q]>0)).mean()*100:.1f} {((p[:,:,a]>=100)|(p[:,:,q]>=100)).mean()*100:.2f} {((p[:,:,a]>=1000)|(p[:,:,q]>=1000)).mean()*1e4:.0f}" for q in range(12,18)))
