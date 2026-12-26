import pickle,numpy as np; R='/tmp/claude-0/s/635137505604/scratchpad/sat/run5/'; D={k:pickle.load(open(R+f'fin_{k}.pkl','rb')) for k in 'HYX'}; L,_,_,N,pos,sal,_,_=D['H']
WT=dict(H=.6,Y=.22,X=.18); nm=lambda l:', '.join(N[i].replace(' Sr.','').split()[-1] for i in sorted(l,key=lambda i:('QB RB WR TE DST'.split().index(pos[i]),-sal[i]))); sh=lambda p:len(set(L[p[0]])&set(L[p[1]])); qb=lambda a:[N[i] for i in L[a] if pos[i]=='QB'][0]
o=lambda a,j:' / '.join(f"{D[k][1][a][j]:.0f}" if j!=1 else f"{D[k][1][a][j]:.1f}" for k in 'HYX'); S={a:sum(WT[k]*D[k][1][a][0] for k in WT) for a in L}; rk=sorted(L,key=lambda a:-S[a]); f=['GA','K3','K3m','CousChase','M1','M1Will','M2','KB','KA']
for a in rk[:14]+[a for a in f if a not in rk[:14]]: print(f"{a:10s} w{S[a]:4.0f} score {o(a,0)} | t3 {o(a,1)} | cash {o(a,2)} | dup {o(a,3)} | {nm(L[a])}")
P={p:sum(WT[k]*np.array(D[k][2][p]) for k in WT) for p in D['H'][2]}; r2=sorted(P,key=lambda p:-P[p][0])
def pr(p): print(p,f"{P[p][0]:.0f} t3 {P[p][1]:.1f} any {P[p][2]:.0f}% | score {' / '.join('%.0f'%D[k][2][p][0] for k in 'HYX')} | any {' / '.join('%.0f'%D[k][2][p][2] for k in 'HYX')} share {sh(p)}")
print('--best'); [pr(p) for p in [p for p in r2 if sh(p)<=5][:14]]; print('--best any-cash with score>=70% of best'); [pr(p) for p in sorted([p for p in r2 if P[p][0]>=.7*P[r2[0]][0]],key=lambda p:-P[p][2])[:8]]
print('--fixed'); [pr(p) for p in [p for p in r2 if set(p)<={'GA','K3','K3m','CousChase','M1','M1Will'}]]; print('--K3m/K3'); [pr(p) for p in [p for p in r2 if 'K3m' in p or 'K3' in p][:8]]
