import sys,glob,pickle,itertools,numpy as np,pandas as pd; sys.path.insert(0,'/home/user/kendalleddy8.github.io/dfs/engine'); from robust import Judge
O='/tmp/claude-0/s/635137505604/scratchpad/sat/'; R=O+'run8/'; k=sys.argv[1]; W0='/home/user/kendalleddy8.github.io/dfs/2026-wk16-sat'
d,W={'A':(R+'A',R+'o1'),'B':(R+'B',R+'o1'),'A2':(R+'A2',R+'o1'),'B2':(R+'B2',R+'o1')}[k]; J=Judge(W,d); ix=J.ix; n=J.nw[0]; cash=[]
for f in sorted(glob.glob(d+'/w*.npz')):
    Z=np.load(f); F=Z['F'][np.random.default_rng(0).choice(len(Z['F']),4000,replace=False)].astype(int); cash+=[np.concatenate([np.percentile(S[a:a+1500][:,F].sum(2),80,axis=1) for a in range(0,4500,1500)]) for S in Z['S']]
X="Ja'Marr Chase|Jonathan Taylor|"; AR="Anthony Richardson Sr.|"
S={'New3':"Anthony Richardson Sr.|Jonathan Taylor|Jacory Croskey-Merritt|Ja'Marr Chase|Tee Higgins|Stefon Diggs|T.J. Hockenson|Tyler Warren|Commanders",'L3':"Joe Burrow|Jonathan Taylor|Samaje Perine|Justin Jefferson|Tee Higgins|Anthony Gould|Tyler Warren|Jacory Croskey-Merritt|Commanders",'GA':AR+"Austin Ekeler|Tee Higgins|Justin Jefferson|Jack Endries|Mike Gesicki|Vikings|"+X,'K3m':AR+"Samaje Perine|Justin Jefferson|Antonio Williams|T.J. Hockenson|Tyler Warren|Commanders|"+X,'K3':AR+"Samaje Perine|Justin Jefferson|Anthony Gould|T.J. Hockenson|Tyler Warren|Vikings|"+X,'CousChase':"Kirk Cousins|Aaron Jones Sr.|Tee Higgins|Jordan Addison|T.J. Hockenson|Tyler Warren|Colts|"+X,'BurBrown':"Joe Burrow|Chase Brown|Jacory Croskey-Merritt|Ja'Marr Chase|Tee Higgins|Antonio Williams|T.J. Hockenson|Chig Okonkwo|Commanders",'RichAddison':AR+"Aaron Jones Sr.|Tee Higgins|Jordan Addison|Antonio Williams|T.J. Hockenson|Colts|"+X,'M1Will':AR+"Samaje Perine|Tee Higgins|Antonio Williams|Tyler Warren|Jacory Croskey-Merritt|Commanders|"+X,'KA':"Joe Burrow|Aaron Jones Sr.|Jordan Addison|Justin Jefferson|Mike Gesicki|Ben Yurosek|Vikings|"+X,'KB':AR+"Austin Ekeler|Tee Higgins|Justin Jefferson|Tyler Warren|Ben Yurosek|Commanders|"+X,'KBfix':AR+"Jacory Croskey-Merritt|Tee Higgins|Justin Jefferson|Laquon Treadwell|Ben Yurosek|Commanders|"+X,'M1':AR+"Chase Brown|Tee Higgins|Laquon Treadwell|Tyler Warren|Jacory Croskey-Merritt|Commanders|"+X,'M2':"Kirk Cousins|Jonathan Taylor|Aaron Jones Sr.|Justin Jefferson|Tee Higgins|Stefon Diggs|T.J. Hockenson|Tyler Warren|Colts",'MJ':AR+"Aaron Jones Sr.|Tee Higgins|Stefon Diggs|Antonio Williams|Tyler Warren|Colts|"+X,'BP':"Joe Burrow|Samaje Perine|Jacory Croskey-Merritt|Ja'Marr Chase|Tee Higgins|Stefon Diggs|Antonio Williams|Tyler Warren|Commanders"}
L={a:tuple(sorted(ix[x] for x in s.strip('|').split('|'))) for a,s in S.items()}
for f in sorted(glob.glob(R+'top_S_*.pkl')):
    T=pd.read_pickle(f); keep=[]
    for l,v in T:
        if sum(len(set(l)&set(m))>=8 for m in keep)<1: keep.append(l)
        if len(keep)>=11: break
    for i,l in enumerate(keep): L.setdefault(f[-7:-4]+str(i+1),l)
H={a:J.hit(l) for a,l in L.items()}; C={a:np.concatenate([H[a][1][j*n:j*n+4500]>=cash[j] for j in range(len(cash))]) for a in L}; T3={a:H[a][1]>=J.T[0] for a in L}
one={a:(H[a][0].mean()*1e3,T3[a].mean()*1e4,C[a].mean()*100,np.mean([c.get(L[a],0) for c in J.dup])) for a in L}
pr={(a,b):(np.maximum(H[a][0],H[b][0]).mean()*1e3,(T3[a]|T3[b]).mean()*1e4,(C[a]|C[b]).mean()*100) for a,b in itertools.combinations(L,2)}
m=len(H['M1'][0])//4; q4={a:[H[a][0][q*m:(q+1)*m].mean()*1e3 for q in range(4)] for a in L}; p4={p:[np.maximum(H[p[0]][0],H[p[1]][0])[q*m:(q+1)*m].mean()*1e3 for q in range(4)] for p in pr}
pickle.dump((L,one,pr,J.names,J.pos,J.sal,q4,p4),open(R+f'fin_{k}.pkl','wb'))
