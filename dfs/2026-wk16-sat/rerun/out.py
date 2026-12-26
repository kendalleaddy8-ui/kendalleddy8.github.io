import sys,glob,itertools,numpy as np,pandas as pd; sys.path.insert(0,'/home/user/kendalleddy8.github.io/dfs/engine'); from robust import Judge
R='/tmp/claude-0/s/635137505604/scratchpad/sat/run2/'; J=Judge(R+'o1',R+'Q'); ix=J.ix; N=J.names; n=J.nw[0]; cash=[]
for f in sorted(glob.glob(R+'Q/w*.npz')):
    Z=np.load(f); F=Z['F'][np.random.default_rng(0).choice(len(Z['F']),4000,replace=False)].astype(int); cash+=[np.concatenate([np.percentile(S[a:a+1500][:,F].sum(2),80,axis=1) for a in range(0,4500,1500)]) for S in Z['S']]
X="Anthony Richardson Sr.|Ja'Marr Chase|Jonathan Taylor|Tee Higgins|"; j="Jacory Croskey-Merritt|"; p="Samaje Perine|"; W="Tyler Warren|"
S={'M1 Perine Treadwell':X+p+j+W+"Laquon Treadwell|Commanders",'M1 Perine Williams':X+p+j+W+"Antonio Williams|Commanders",'M1 Perine Gould Beng':X+p+j+W+"Anthony Gould|Bengals",'MJ':X+"Aaron Jones Sr.|Stefon Diggs|Antonio Williams|"+W+"Colts",'KBfix':X+j+"Justin Jefferson|Laquon Treadwell|Ben Yurosek|Commanders",'BP':"Joe Burrow|Samaje Perine|Jacory Croskey-Merritt|Ja'Marr Chase|Tee Higgins|Stefon Diggs|Antonio Williams|Tyler Warren|Commanders",'M2':"Kirk Cousins|Jonathan Taylor|Aaron Jones Sr.|Justin Jefferson|Tee Higgins|Stefon Diggs|T.J. Hockenson|Tyler Warren|Colts"}
L={a:tuple(sorted(ix[x] for x in s.strip('|').split('|'))) for a,s in S.items()}
for q in ('Ant','Joe'):
    for i,(l,v) in enumerate(pd.read_pickle(R+f'top_O_{q}.pkl')[:8]): L[f'{q}{i+1}']=l
H={a:J.hit(l) for a,l in L.items()}; C={a:np.concatenate([H[a][1][k*n:k*n+4500]>=cash[k] for k in range(len(cash))]) for a in L}; T={a:H[a][1]>=J.T[0] for a in L}
nm=lambda l:', '.join(N[i].replace(' Sr.','').split()[-1] for i in sorted(l,key=lambda i:('QB RB WR TE DST'.split().index(J.pos[i]),-J.sal[i])))
for a in L: assert J.legal(L[a],0),a; print(f"{a:20s} {H[a][0].mean()*1e3:4.0f} t3 {T[a].mean()*1e4:4.1f} cash {C[a].mean()*100:.0f} dup {np.mean([c.get(L[a],0) for c in J.dup]):.1f} | +M2 {np.maximum(H[a][0],H['M2'][0]).mean()*1e3:4.0f} t3 {(T[a]|T['M2']).mean()*1e4:4.1f} any {(C[a]|C['M2']).mean()*100:.0f} ${J.sal[list(L[a])].sum()} {nm(L[a])}")
