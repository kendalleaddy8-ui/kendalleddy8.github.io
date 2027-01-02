import sys; sys.argv=['x']; import sat,numpy as np
c4=[tuple(sorted(x)) for x in sat.ld(sat.SD+'p4.npy').tolist()]; c5=[tuple(sorted(x)) for x in sat.ld(sat.SD+'p5.npy').tolist()]
com=[x for x in c4 if x in c5]; B=c4[27]; PV=c4[38]; cur=(c4[0],c4[1]); D={}
for q in 'STUVXY':
    L=c4 if q in 'STUV' else c5; P=np.concatenate([np.load(sat.SD+f'D{q}_{i}.npz')['p'] for i in range(4)]); D[q]={x:P[:,:,L.index(x)] for x in com}
def st(f): return [np.concatenate([f(D[q])[k] for q in D]) for k in range(4)]
def pair(a,b): return lambda d:(((d[a]>0)|(d[b]>0)).mean(1),((d[a]>=100)|(d[b]>=100)).mean(1),((d[a]>=1000)|(d[b]>=1000)).mean(1),(np.minimum(d[a],5000)+np.minimum(d[b],5000)).mean(1))
def one(a): return lambda d:((d[a]>0).mean(1),(d[a]>=100).mean(1),(d[a]>=1000).mean(1),np.minimum(d[a],5000).mean(1))
C0=st(pair(*cur)); w=len(C0[0]); print(w,'worlds',sum(v[B].size for v in D.values()),'games')
fmt=lambda Z,R=None:' | '.join(f"{Z[k].mean()*s:.2f}"+(f" ({(Z[k]-R[k]).mean()*s:+.2f}±{(Z[k]-R[k]).std()/w**.5*s:.2f})" if R is not None else '') for k,s in((0,100),(1,100),(2,1e4),(3,1)))
print('cash% | $100+% | $1k+/10k | capped$'); print('CURRENT',fmt(C0))
for lab,b in(('Lawrence/Diggs',B),('Lawrence/Downs for Diggs',PV)):
    print('== partner',lab,'alone',fmt(st(one(b))))
    for a in sorted((x for x in com if x!=b and 'Patrick Mahomes' in [sat.N[i] for i in x]),key=lambda a:-sum(v*st(pair(a,b))[k].mean()/C0[k].mean() for k,v in((0,2),(1,1.5),(3,1))))[:9]:
        Z=st(pair(a,b)); sets=' '.join(f"{q}{pair(a,b)(D[q])[0].mean()*100:.0f}/{pair(a,b)(D[q])[1].mean()*100:.1f}" for q in D); print(fmt(Z,C0),'|',sets,'|',sat.nm(a),sat.SAL[list(a)].sum())
print('== singles'); 
for a in sorted(com,key=lambda a:-sum(v*st(one(a))[k].mean()/C0[k].mean() for k,v in((0,2),(1,1.5),(3,1)))): print(fmt(st(one(a))),'|',sat.nm(a),sat.SAL[list(a)].sum())
