import sys,pickle,itertools,numpy as np
R='/tmp/claude-0/s/635137505604/scratchpad/sat/run8/'; k=sys.argv[1]; L0=pickle.load(open(R+'fin_A.pkl','rb'))[0]; L0={a:L0[a] for a in ['K3m','K3','CousChase','BP','L3','New3','Kir7','Kir8','Joe5','Joe2','Ant5','Ant9','Ant11','M1Will','M2'] if a in L0}
s=open(R+'fin.py').read(); s=s[:s.index('pr={(a,b)')].replace("H={a:J.hit(l) for a,l in L.items()}","L=L0; H={a:J.hit(l) for a,l in L.items()}"); exec(s)
v=lambda t:(np.maximum.reduce([H[a][0] for a in t]).mean()*1e3,np.logical_or.reduce([T3[a] for a in t]).mean()*1e4,np.logical_or.reduce([C[a] for a in t]).mean()*100)
pickle.dump((L,one,{t:v(t) for n in (2,3) for t in itertools.combinations(L,n)},J.names),open(R+f'conf_{k}.pkl','wb'))
