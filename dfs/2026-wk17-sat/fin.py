import sys; w=sys.argv[2]; d=sys.argv[1]; sys.argv=['x']; import sat,numpy as np
MA="Patrick Mahomes|Kenneth Walker III|"; BW="Parker Washington|"; TL="Trevor Lawrence|Kenneth Walker III|"
L={'gut':MA+"Bhayshul Tuten|"+BW+"Rashee Rice|Antonio Williams|Cyrus Allen|Travis Kelce|Jaguars",
'gut, Strange for Allen':MA+"Bhayshul Tuten|"+BW+"Rashee Rice|Antonio Williams|Brenton Strange|Travis Kelce|Jaguars",
'gut, Kolar for Allen':MA+"Bhayshul Tuten|"+BW+"Rashee Rice|Antonio Williams|Charlie Kolar|Travis Kelce|Jaguars",
'Strange + Hampton for Tuten':MA+"Omarion Hampton|"+BW+"Rashee Rice|Antonio Williams|Brenton Strange|Travis Kelce|Jaguars",
'Strange, Hampton, McConkey for AW':MA+"Omarion Hampton|"+BW+"Rashee Rice|Ladd McConkey|Brenton Strange|Travis Kelce|Jaguars",
'Strange, Hampton, Meyers for Rice':MA+"Omarion Hampton|"+BW+"Jakobi Meyers|Antonio Williams|Brenton Strange|Travis Kelce|Jaguars",
'McConkey+Njoku':MA+"Bhayshul Tuten|"+BW+"Rashee Rice|Ladd McConkey|David Njoku|Travis Kelce|Jaguars",
'TL Hampton Meyers Diggs':TL+"Omarion Hampton|"+BW+"Jakobi Meyers|Stefon Diggs|Travis Kelce|Brenton Strange|Chiefs",
'TL Hampton Meyers AW':TL+"Omarion Hampton|"+BW+"Jakobi Meyers|Antonio Williams|Travis Kelce|Brenton Strange|Chiefs",
'TL JCM Meyers AW':TL+"Jacory Croskey-Merritt|"+BW+"Jakobi Meyers|Antonio Williams|Travis Kelce|Brenton Strange|Chiefs",
'TL Hampton McConkey AW Jags':TL+"Omarion Hampton|"+BW+"Ladd McConkey|Antonio Williams|Travis Kelce|Brenton Strange|Jaguars",
'Herbert 3RB':"Justin Herbert|Kenneth Walker III|Bhayshul Tuten|Omarion Hampton|Parker Washington|Ladd McConkey|Quentin Johnston|David Njoku|Jaguars"}
K=list(L); C=np.array([sorted(sat.IX[x] for x in L[k].split('|')) for k in K]); assert C.shape[1]==9
if w!='s':
    R,dup=sat.score(sat.SD+f'{d}/w{w}.npz',C,1,True); np.savez(sat.SD+f'F{d}_{w}.npz',p=np.stack([r[4] for r in R]),t=np.array([r[1] for r in R]),dup=dup)
else:
    ds=d.split(','); Z=[np.load(sat.SD+f'F{q}_{i}.npz') for q in ds for i in range(4)]; p=np.concatenate([z['p'] for z in Z]); t=np.concatenate([z['t'] for z in Z]); dup=np.mean([z['dup'] for z in Z],0); print(p.shape)
    for i,k in enumerate(K): dd=t[:,i]-t[:,0]; print(f"{k:36s} ${sat.SAL[C[i]].sum()} top50 {t[:,i].mean()*1e3:5.2f}/1k (v gut {dd.mean()*1e3:+5.2f} ±{dd.std()/len(dd)**.5*1e3:.2f}) cash {(p[:,:,i]>0).mean()*100:4.1f}% $100+ {(p[:,:,i]>=100).mean()*100:4.2f}% dup {dup[i]:4.1f} proj {sat.P.Proj.values[C[i]].sum():.1f}")
    print('pairs: any cash / any $100+'); 
    for a in (1,0):
        for b in range(len(K)):
            if b!=a: print(f"  {K[a]} + {K[b]}: {((p[:,:,a]>0)|(p[:,:,b]>0)).mean()*100:4.1f}%  {((p[:,:,a]>=100)|(p[:,:,b]>=100)).mean()*100:4.2f}%")
