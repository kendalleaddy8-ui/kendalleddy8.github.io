import sys,glob,itertools,pickle,numpy as np
R='/tmp/claude-0/s/635137505604/scratchpad/sat/run7/'; k=sys.argv[1]; D={x:pickle.load(open(R+f'fin_{x}.pkl','rb')) for x in 'HY'}; WT=dict(H=.78,Y=.22)
L=D['H'][0]; o={a:sum(WT[x]*np.array(D[x][1][a]) for x in WT) for a in L}; fx=['K3m','CousChase','L3','M1','RichAddison','BurBrown','M2','K3','GA']; seen=set(); A=[]
for a in fx+sorted(L,key=lambda a:-o[a][0])[:22]+sorted(L,key=lambda a:-o[a][2])[:8]:
    if L[a] not in seen: seen.add(L[a]); A.append(a)
s=open(R+'fin.py').read(); s=s[:s.index('pr={(a,b)')]; L0={a:L[a] for a in A}; s=s.replace("H={a:J.hit(l) for a,l in L.items()}","L=L0; H={a:J.hit(l) for a,l in L.items()}"); exec(s)
h={a:H[a][0].astype(np.float32) for a in A}; pr={}; tr={}
for i,a in enumerate(A):
  for j in range(i+1,len(A)):
    b=A[j]; hh=np.maximum(h[a],h[b]); tt=T3[a]|T3[b]; cc=C[a]|C[b]; pr[(a,b)]=(hh.mean()*1e3,tt.mean()*1e4,cc.mean()*100)
    if len(set(L[a])&set(L[b]))>6: continue
    for c in A[j+1:]:
        if len(set(L[c])&set(L[a]))>6 or len(set(L[c])&set(L[b]))>6: continue
        tr[(a,b,c)]=(np.maximum(hh,h[c]).mean()*1e3,(tt|T3[c]).mean()*1e4,(cc|C[c]).mean()*100)
pickle.dump((L,one,pr,tr,J.names,J.pos,J.sal),open(R+f'tri2_{k}.pkl','wb'))
