import sys; D=sys.argv[1]; sys.argv=['x']; import sat,numpy as np
from collections import Counter
M=[];T=[]
for w in range(4):
    Z=np.load(sat.SD+f'{D}/w{w}.npz'); F=Z['F'].astype(int); d=Counter(map(tuple,np.sort(F,1).tolist())); c=np.array(list(d.values())); print('unique',len(c),'max dup',c.max(),'copies of a random entry',round((c**2).sum()/c.sum(),1),'salary',sat.SAL[F].sum(1).mean().round()); M.append(Z['S'].mean(1)); T+=[t.split(' / ') for t in Z['tags']]
    top=F[np.sort(Z['S'][0][0][F].sum(1)).argmax()]
    q=np.percentile(np.concatenate([np.sort(s[F].sum(1))[[-12000,-50,-1]][None] for s in Z['S'][:,::60].reshape(-1,len(sat.N))]),50,axis=0); print('   cash line / top50 / winner median',q.round(1))
m=np.concatenate(M).mean(0); print(Counter(t[0] for t in T),Counter(t[1] for t in T)); print([(sat.N[i],round(float(m[i]),1),float(sat.P.Proj[i])) for i in range(22)])
