import pickle,numpy as np; R='/tmp/claude-0/s/635137505604/scratchpad/sat/run5/'; D={k:pickle.load(open(R+f'tri_{k}.pkl','rb')) for k in 'HYX'}; L,one,pr,tr,con,N,pos,sal=D['H']; WT=dict(H=.6,Y=.22,X=.18)
nm=lambda l:', '.join(N[i].replace(' Sr.','').split()[-1] for i in sorted(l,key=lambda i:('QB RB WR TE DST'.split().index(pos[i]),-sal[i])))
T={t:sum(WT[k]*np.array(D[k][3][t]) for k in WT) for t in tr}; base=('K3m','CousChase')
def show(ts,n):
    for t in ts[:n]: print(t,f"{T[t][0]:.0f} t3 {T[t][1]:.1f} any {T[t][2]:.0f}% | score {' / '.join('%.0f'%D[k][3][t][0] for k in 'HYX')} | t3 {' / '.join('%.0f'%D[k][3][t][1] for k in 'HYX')} | any {' / '.join('%.0f'%D[k][3][t][2] for k in 'HYX')}")
r=sorted(T,key=lambda t:-T[t][0]); w=[t for t in r if set(base)<=set(t)]
print('thirds for K3m+CousChase'); show(w,12); print(' by cash'); show(sorted(w,key=lambda t:-T[t][2]),10); print(' M2,GA,KB,KBfix,M1 as third'); show([t for t in w if set(t)&{'M2','GA','KB','KBfix','M1','M1Will','K3','BurBrown','BP'}],12); print('best any trio'); show(r,6)
seen=set()
for t in w[:12]+sorted(w,key=lambda t:-T[t][2])[:8]:
    for a in t:
        if a not in base and a not in seen: seen.add(a); print(a,f"dup {'/'.join('%.0f'%D[k][1][a][3] for k in 'HYX')} cash {'/'.join('%.0f'%D[k][1][a][2] for k in 'HYX')} t3 {'/'.join('%.1f'%D[k][1][a][1] for k in 'HYX')} ${sal[list(L[a])].sum()}",nm(L[a]))
print('scenario cash% (H)'); 
for e,(p,d) in con.items(): print(e,f"{p*100:.0f}%",{a:(round(d[a][0],1),round(d[a][1])) for a in ('K3m','CousChase','M2','GA','KBfix','RichAddison','BurBrown','Joe5')})
