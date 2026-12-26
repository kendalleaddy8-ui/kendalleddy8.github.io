import pickle,numpy as np; R='/tmp/claude-0/s/635137505604/scratchpad/sat/run2/'; K='HBCEG'; D={k:pickle.load(open(R+f'fin_{k}.pkl','rb')) for k in K}; L,_,_,N,pos,sal=D['H']
nm=lambda l:', '.join(N[i].replace(' Sr.','').split()[-1] for i in sorted(l,key=lambda i:('QB RB WR TE DST'.split().index(pos[i]),-sal[i])))
o={a:[D[k][1][a] for k in K] for a in L}; av={a:np.mean(o[a],0) for a in L}; rk=sorted(L,key=lambda a:-av[a][0])
for a in rk[:18]+[a for a in rk[18:] if a in('KA','KB','KBfix','M1','M2','MJ','BP')]: print(f"{a:6s}{av[a][0]:4.0f} [{' '.join('%3d'%x[0] for x in o[a])}] t3 {av[a][1]:4.1f} cash {av[a][2]:.0f}% dup {av[a][3]:4.1f} ${sal[list(L[a])].sum()} {nm(L[a])}")
P={p:[D[k][2][p] for k in K] for p in D['H'][2]}; pv={p:np.mean(v,0) for p,v in P.items()}; r2=sorted(P,key=lambda p:-pv[p][0])
for p in r2[:14]+[p for p in P if set(p)<={'M1','M2','MJ','KA','KB','KBfix'}]: print(p,f"{pv[p][0]:.0f} [{' '.join('%d'%x[0] for x in P[p])}] worst {min(x[0] for x in P[p]):.0f} t3 {pv[p][1]:.1f} any cash {pv[p][2]:.0f}% share {len(set(L[p[0]])&set(L[p[1]]))}")
print('=======')
tp=lambda p:len(set(L[p[0]])&set(L[p[1]]))
qb=lambda a:[N[i] for i in L[a] if pos[i]=='QB'][0]
for x in ('Kir1','M1','Ant7'):
    print('--',x); 
    for p in [p for p in r2 if x in p and qb(p[0])!=qb(p[1]) and tp(p)<=5][:9]: print(p,f"{pv[p][0]:.0f} [{' '.join('%d'%y[0] for y in P[p])}] worst {min(y[0] for y in P[p]):.0f} t3 {pv[p][1]:.1f} any cash {pv[p][2]:.0f}% share {tp(p)}")
print('-- R/B/D pairs'); 
for p in [p for p in r2 if {qb(p[0]),qb(p[1])}=={'Joe Burrow','Anthony Richardson Sr.'}][:6]+[p for p in P if set(p) in({'M1','Kir1'},{'KB','Kir1'},{'KBfix','Kir1'},{'KA','Kir1'},{'MJ','Kir1'})]: print(p,f"{pv[p][0]:.0f} [{' '.join('%d'%y[0] for y in P[p])}] t3 {pv[p][1]:.1f} any cash {pv[p][2]:.0f}% share {tp(p)}")
for a in rk:
    if a[:3] in('Ant','Joe') : print(a,f"{av[a][0]:.0f} [{' '.join('%d'%x[0] for x in o[a])}] t3 {av[a][1]:.1f} cash {av[a][2]:.0f} dup {av[a][3]:.1f}",nm(L[a]))
