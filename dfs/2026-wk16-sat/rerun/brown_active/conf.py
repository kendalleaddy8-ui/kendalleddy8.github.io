import sys,pickle,itertools,numpy as np
R='/tmp/claude-0/s/635137505604/scratchpad/sat/run7/'; k=sys.argv[1]; L0=pickle.load(open(R+'fin_H.pkl','rb'))[0]; L0={a:L0[a] for a in ['K3m','CousChase','L3','BP','BurBrown','M1','Ant2','Ant5','MJ','Kir11','RichAddison','K3','M2','GA'] if a in L0}
s=open(R+'fin.py').read(); s=s[:s.index('pr={(a,b)')].replace("{'H':(R+'H',R+'f1'),","{'A':(R+'A',R+'f1'),'B':(R+'B',R+'f1'),").replace("H={a:J.hit(l) for a,l in L.items()}","L=L0; H={a:J.hit(l) for a,l in L.items()}"); exec(s)
v=lambda t:(np.maximum.reduce([H[a][0] for a in t]).mean()*1e3,np.logical_or.reduce([T3[a] for a in t]).mean()*1e4,np.logical_or.reduce([C[a] for a in t]).mean()*100)
out={t:v(t) for n in (2,3) for t in itertools.combinations(L,n)}; pickle.dump((one,out),open(R+f'conf_{k}.pkl','wb'))
