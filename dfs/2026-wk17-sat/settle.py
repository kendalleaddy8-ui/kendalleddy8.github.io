import sys; sys.argv=['x']; import sat,numpy as np
f=lambda s:tuple(sorted(sat.IX[n] for n in s.split('|'))); W="Kenneth Walker III|Parker Washington|Travis Kelce|"
L2=f(W+"Trevor Lawrence|Bhayshul Tuten|Antonio Williams|Stefon Diggs|Brenton Strange|Chiefs"); M=W+"Patrick Mahomes|Omarion Hampton|Ladd McConkey|Rashee Rice|"
A={'FINAL Mahomes/Downs/Commanders':f(M+"Josh Downs|Commanders"),'Herbert':f(W+"Justin Herbert|Omarion Hampton|Ladd McConkey|Antonio Williams|Quentin Johnston|Commanders"),'Mahomes/Njoku/Jaguars':f(M+"David Njoku|Jaguars"),'Mahomes/Strange/Jaguars':f(M+"Brenton Strange|Jaguars"),'Mahomes/A.Williams/Commanders':f(M+"Antonio Williams|Commanders")}
files={**{q:'p4' for q in 'STUV'},**{q:'p5' for q in 'WXYZ'},'N3':'n2','N4':'n2'}; R={k:[] for k in A}; n=0
for q,c in files.items():
    C=[tuple(sorted(x)) for x in sat.ld(sat.SD+c+'.npy').tolist()]; P=np.concatenate([np.load(sat.SD+f'D{q}_{i}.npz')['p'] for i in range(4)]); b=P[:,:,C.index(L2)]; n+=b.size; o=[]
    for k,x in A.items():
        if x not in C: R[k].append(np.full((len(P),4),np.nan)); o.append(f"{k} n/a"); continue
        a=P[:,:,C.index(x)]; r=np.stack([((a>=t)|(b>=t)).mean(1) for t in(.01,100,1000)]+[(np.minimum(a,5000)+np.minimum(b,5000)).mean(1)],1); R[k].append(r); m=r.mean(0); o.append(f"{k} {m[0]*100:.0f}/{m[1]*100:.2f}/{m[2]*1e4:.0f}/${m[3]:.0f}")
    print(q,' | '.join(o))
B=np.concatenate(R['FINAL Mahomes/Downs/Commanders']); print(n,'games; cash, 100+, 1k+ per 10k, capped$; difference from FINAL with error')
for k in A:
    Z=np.concatenate(R[k]); d=Z-B; ok=~np.isnan(d[:,0]); print(f"{k:32s}",' '.join(f"{np.nanmean(Z[:,i])*s:.2f} ({d[ok,i].mean()*s:+.2f}±{d[ok,i].std()/ok.sum()**.5*s:.2f})" for i,s in enumerate((100,100,1e4,1))))
