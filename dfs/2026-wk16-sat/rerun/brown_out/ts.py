import pickle,numpy as np; R='/tmp/claude-0/s/635137505604/scratchpad/sat/run8/'; D={k:pickle.load(open(R+f'tri2_{k}.pkl','rb')) for k in 'AB'}; L,one,pr,tr,N,pos,sal=D['A']; WT=dict(A=.5,B=.5)
nm=lambda l:', '.join(N[i].replace(' Sr.','').split()[-1] for i in sorted(l,key=lambda i:('QB RB WR TE DST'.split().index(pos[i]),-sal[i])))
g=lambda j,t:sum(WT[k]*np.array(D[k][j][t]) for k in WT); u=lambda j,t,i:'/'.join(f'{D[k][j][t][i]:.0f}' for k in 'AB')
print('SINGLES'); 
for a in sorted(L,key=lambda a:-g(1,a)[0]): v=g(1,a); print(f"{a:11s} {v[0]:4.0f} t3 {v[1]:4.1f} cash {v[2]:.0f} ({u(1,a,2)}) dup {u(1,a,3)} | {nm(L[a])}")
sh=lambda a,b:len(set(L[a])&set(L[b]))
P=sorted(pr,key=lambda p:-g(2,p)[0]); T={t:g(3,t) for t in tr}; r=sorted(T,key=lambda t:-T[t][0])
def pp(ts,j): 
    for t in ts: v=g(j,t); print(t,f"{v[0]:.0f} t3 {v[1]:.1f} any {v[2]:.1f} | score {u(j,t,0)} any {u(j,t,2)}")
print('PAIRS'); pp([p for p in P if sh(*p)<=5][:8],2); pp([p for p in pr if set(p)<={'K3m','CousChase','L3','M1Will','RichAddison','New3','M2','K3','GA'} and sh(*p)<7],2)
print('TRIO current'); pp([t for t in tr if {'K3m','CousChase'}<=set(t) and set(t)&{'L3','New3','M1Will','M2','RichAddison'}],3); print('best score'); pp(r[:8],3); print('best cash'); pp(sorted(T,key=lambda t:-T[t][2])[:8],3); mx=T[r[0]][0]; print('balanced'); b=max(v[2] for v in T.values()); m1=max(v[1] for v in T.values()); pp(sorted(T,key=lambda t:-(T[t][0]/mx+T[t][2]/b+T[t][1]/m1))[:12],3)
