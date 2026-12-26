import pickle,numpy as np; R='/tmp/claude-0/s/635137505604/scratchpad/sat/run3/'; K='HI'; D={k:pickle.load(open(R+f'fin_{k}.pkl','rb')) for k in K}; L,_,_,N,pos,sal,_,_=D['H']
nm=lambda l:', '.join(N[i].replace(' Sr.','').split()[-1] for i in sorted(l,key=lambda i:('QB RB WR TE DST'.split().index(pos[i]),-sal[i])))
f=['KA','KB','KBfix','M1','M2','MJ','BP','CousChase','BurBrown','RichAddison','M1Will']; av={a:np.mean([D[k][1][a] for k in K],0) for a in L}; q={a:D['H'][6][a]+D['I'][6][a] for a in L}; rk=sorted(L,key=lambda a:-av[a][0]); oldnew=lambda v:(np.mean([v[0],v[3],v[4],v[7]]),np.mean([v[1],v[2],v[5],v[6]]))
def row(a): print(f"{a:11s}{av[a][0]:4.0f} old/game {'%.0f/%.0f'%oldnew(q[a])} own1/own2 {np.mean(q[a][0::2]):.0f}/{np.mean(q[a][1::2]):.0f} t3 {av[a][1]:4.1f} cash {av[a][2]:.0f}% dup {av[a][3]:4.1f} ${sal[list(L[a])].sum()} {nm(L[a])}")
for a in rk[:16]+[a for a in f if a not in rk[:16]]: row(a)
pv={p:np.mean([D[k][2][p] for k in K],0) for p in D['H'][2]}; p4={p:D['H'][7][p]+D['I'][7][p] for p in pv}; r2=sorted(pv,key=lambda p:-pv[p][0]); sh=lambda p:len(set(L[p[0]])&set(L[p[1]])); qb=lambda a:[N[i] for i in L[a] if pos[i]=='QB'][0]
def pr(p): print(p,f"{pv[p][0]:.0f} old/game {'%.0f/%.0f'%oldnew(p4[p])} t3 {pv[p][1]:.1f} any cash {pv[p][2]:.0f}% share {sh(p)}")
print('--best'); [pr(p) for p in [p for p in r2 if sh(p)<=5 and qb(p[0])!=qb(p[1])][:12]]
print('--fixed'); [pr(p) for p in [p for p in r2 if set(p)<=set(f)][:22]]
for x in (('M1','M2'),('KA','KB')): pr(x if x in pv else x[::-1])
print('--with M1'); [pr(p) for p in [p for p in r2 if 'M1' in p and sh(p)<=5][:6]]; print('--with M2'); [pr(p) for p in [p for p in r2 if 'M2' in p and sh(p)<=5][:6]]
