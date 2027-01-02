"""python3 duo2.py <sets> <cands> : every pair of finalists, each set on its own and the average, paired error bars against the current pair (rows 0,1 after lookup)."""
import sys; a=sys.argv[1:]; sys.argv=['x']; import sat,numpy as np
C=sat.ld(a[1]); k=len(C); iu=np.triu_indices(k,1); R={}
for q in a[0].split(','):
    P=np.concatenate([np.load(sat.SD+f'D{q}_{i}.npz')['p'] for i in range(4)])   # worlds x games x lineups
    o=[]
    for w in P: x=np.minimum(w,5000); c=(w>0).astype(float); h=(w>=100).astype(float); g=len(w); f=lambda z:(z.sum(0)[:,None]+z.sum(0)[None]-z.T@z)[iu]/g; o.append(((x.mean(0)[:,None]+x.mean(0)[None])[iu],f(c),f(h)))
    R[q]=np.array(o).transpose(1,0,2)
    s=P.reshape(-1,k); R[q+'s']=((s>0).mean(0),(s>=100).mean(0),(s>=1000).mean(0),np.minimum(s,5000).mean(0))
Q=a[0].split(','); cur=np.where((iu[0]==0)&(iu[1]==1))[0][0]; A=np.concatenate([R[q] for q in Q],1); M=A.mean(1); z=M[0]/M[0].mean()+2*M[1]/M[1].mean()+1.5*M[2]/M[2].mean(); wr=np.min([sum(v*R[q].mean(1)[j]/R[q].mean(1)[j].mean() for j,v in enumerate((1,2,1.5))) for q in Q],0)
print(A.shape[1],'worlds; singles (cash, $100+, $1k+/10k, capped $) averaged over sets'); SS=np.mean([R[q+'s'] for q in Q],0)
for i in np.argsort(-(SS[0]/SS[0].mean()+SS[1]/SS[1].mean()+.7*SS[3]/SS[3].mean())): print(f"[{i}] {SS[0][i]*100:4.1f} {SS[1][i]*100:4.2f} {SS[2][i]*1e4:4.1f} {SS[3][i]:4.1f} | {sat.nm(C[i])} ${sat.SAL[C[i]].sum()}")
def ln(t,e):
    d=lambda j:(A[j][:,e]-A[j][:,cur]); s=lambda j:d(j).std()/len(d(j))**.5
    print(f"{t} [{iu[0][e]}]+[{iu[1][e]}] cash {M[1][e]*100:.1f} ({d(1).mean()*100:+.1f}±{s(1)*100:.1f}) $100+ {M[2][e]*100:.2f} ({d(2).mean()*100:+.2f}±{s(2)*100:.2f}) capped {M[0][e]:.1f} ({d(0).mean():+.1f}±{s(0):.1f}) by set cash/100+: "+' '.join(f"{q}:{R[q][1][:,e].mean()*100:.0f}/{R[q][2][:,e].mean()*100:.1f}" for q in Q))
print('--- best average'); [ln('',e) for e in np.argsort(-z)[:16]]; print('--- best in its WORST set'); [ln('',e) for e in np.argsort(-wr)[:10]]; ln('CURRENT',cur); print('rank',int((z>z[cur]).sum())+1,'of',len(z))
