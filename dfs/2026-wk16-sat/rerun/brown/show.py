import pickle,numpy as np; R='/tmp/claude-0/s/635137505604/scratchpad/sat/run4/'; D={k:pickle.load(open(R+f'fin_{k}.pkl','rb')) for k in 'JYX'}; L,_,_,N,pos,sal,_,_=D['J']
nm=lambda l:', '.join(N[i].replace(' Sr.','').split()[-1] for i in sorted(l,key=lambda i:('QB RB WR TE DST'.split().index(pos[i]),-sal[i]))); sh=lambda p:len(set(L[p[0]])&set(L[p[1]])); qb=lambda a:[N[i] for i in L[a] if pos[i]=='QB'][0]; f=['KA','KB','KBfix','M1','M2','MJ','CousChase','RichAddison','M1Will','BurBrown']
on=lambda v:f"{(v[0]+v[3])/2:.0f}/{(v[1]+v[2])/2:.0f}"
for k,t in (('J','BROWN NORMAL'),('Y','BROWN LIMITED'),('X','BROWN OUT')):
    _,o,p,_,_,_,q4,p4=D[k]; print('=====',t); rk=sorted(L,key=lambda a:-o[a][0])
    for a in rk[:6]+[a for a in f if a not in rk[:6]]: print(f"{a:11s} {o[a][0]:4.0f} {on(q4[a]):8s} t3 {o[a][1]:4.1f} cash {o[a][2]:.0f} dup {o[a][3]:4.1f} {nm(L[a])}")
    G=lambda a,b:(a,b) if (a,b) in p else (b,a)
    for x in [G('CousChase',b) for b in ('M1','M1Will','KB','KBfix','RichAddison','MJ','BurBrown','KA')]+[G('M1','M2'),G('KA','KB')]: print(x,f"{p[x][0]:.0f} {on(p4[x])} t3 {p[x][1]:.1f} any cash {p[x][2]:.0f}%")
    print('best:',[(x,round(p[x][0]),round(p[x][1],1),round(p[x][2])) for x in sorted([x for x in p if sh(x)<=5 and qb(x[0])!=qb(x[1])],key=lambda x:-p[x][0])[:6]])
