import sys; a=sys.argv[1:]; sys.argv=['x']; import sat,numpy as np
f=lambda s:tuple(sorted(sat.IX[n] for n in s.split('|'))); B="Patrick Mahomes|Kenneth Walker III|Omarion Hampton|Parker Washington|Travis Kelce|"; DN="Josh Downs|"; ME="Jakobi Meyers|"; ST="Brenton Strange|"; MC="Ladd McConkey|"; R="Rashee Rice|"; A="Antonio Williams|"
L={'GUT':B+DN+ME+ST+"Chiefs",'FINAL 1':B+MC+R+DN+"Commanders",'FINAL 2':"Kenneth Walker III|Parker Washington|Travis Kelce|Trevor Lawrence|Bhayshul Tuten|Antonio Williams|Stefon Diggs|Brenton Strange|Chiefs",
'1: Jaguars DST':B+DN+ME+ST+"Jaguars",'1: Rice for Meyers':B+DN+R+ST+"Chiefs",'1: McConkey for Meyers':B+DN+MC+ST+"Chiefs",'1: Rice for Downs':B+R+ME+ST+"Jaguars",'1: A.Williams for Downs':B+A+ME+ST+"Chiefs",'1: A.Williams for Meyers':B+DN+A+ST+"Chiefs",
'2: Rice+A.Williams for Downs+Meyers':B+R+A+ST+"Chiefs",'2: Rice+McConkey for Downs+Meyers':B+R+MC+ST+"Chiefs",'2: McConkey+A.Williams for D+M':B+MC+A+ST+"Chiefs"}
K=list(L); C=np.array([f(L[k]) for k in K]); assert all(len(set(c))==9 for c in C); s=sat.SAL[C].sum(1)
if a[0]!='show':
    R_,d=sat.score(sat.SD+f'{a[0]}/w{a[1]}.npz',C,1,True); np.savez(sat.SD+f'GG{a[0]}_{a[1]}.npz',p=np.stack([r[4] for r in R_]).astype(np.float32))
else:
    for q in a[1].split(','):
        P=np.concatenate([np.load(sat.SD+f'GG{q}_{i}.npz')['p'] for i in range(4)]); print(q,P.shape)
        for i,k in enumerate(K):
            x=P[:,:,i]; g=P[:,:,0]; d=((x>0).mean(1)-(g>0).mean(1)); o=lambda j,t:((x>=t)|(P[:,:,j]>=t)).mean()*100
            print(f" {k:36s} ${s[i]}{'' if s[i]<=50000 else ' OVER'} cash {(x>0).mean()*100:.1f} ({d.mean()*100:+.1f}±{d.std()/len(d)**.5*100:.1f}) 100+ {(x>=100).mean()*100:.2f} | with FINAL2 {o(2,.01):.1f}/{o(2,100):.2f} | with FINAL1 {o(1,.01):.1f}/{o(1,100):.2f}")
