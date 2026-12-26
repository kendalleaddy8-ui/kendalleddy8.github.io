import sys,itertools,pickle,numpy as np
k=sys.argv[1]; s=open('/tmp/claude-0/s/635137505604/scratchpad/sat/run8/fin3.py').read(); s=s[:s.index("H={a:J.hit(l)")]; exec(s)
Q={a:L[a] for a in ('K3m','CousChase','BP','K3','L3','New3','M1Will')}; t=lambda x:tuple(sorted(ix[n] for n in x.split('|')))
Q['GutFix']=t("Anthony Richardson Sr.|Samaje Perine|Tee Higgins|Justin Jefferson|Jack Endries|Mike Gesicki|Commanders|"+X.strip('|')); Q['Gut']=t("Anthony Richardson Sr.|Austin Ekeler|Tee Higgins|Justin Jefferson|Jack Endries|Mike Gesicki|Vikings|"+X.strip('|'))
H={a:J.hit(l) for a,l in Q.items()}; C={a:np.concatenate([H[a][1][j*n:j*n+4500]>=cash[j] for j in range(len(cash))]) for a in Q}; T3={a:H[a][1]>=J.T[0] for a in Q}
v=lambda t:(np.maximum.reduce([H[a][0] for a in t]).mean()*1e3,np.logical_or.reduce([T3[a] for a in t]).mean()*1e4,np.logical_or.reduce([C[a] for a in t]).mean()*100)
pickle.dump({t:v(t) for m in (1,2,3) for t in itertools.combinations(Q,m)},open(R+f'last_{k}.pkl','wb'))
