import sys,glob,pickle,itertools,numpy as np,pandas as pd; sys.path.insert(0,'/home/user/kendalleddy8.github.io/dfs/engine'); from robust import Judge
O='/tmp/claude-0/s/635137505604/scratchpad/sat/'; R=O+'run2/'; k=sys.argv[1]; W0='/home/user/kendalleddy8.github.io/dfs/2026-wk16-sat'
d,W={'I':(R+'I',R+'f1'),'H':(R+'H',R+'f1'),'B':(O+'B',W0),'C':(O+'C',W0),'E':(O+'E',W0),'G':(O+'G',W0)}[k]; J=Judge(W,d); ix=J.ix; n=J.nw[0]; cash=[]
for f in sorted(glob.glob(d+'/w*.npz')):
    Z=np.load(f); F=Z['F'][np.random.default_rng(0).choice(len(Z['F']),4000,replace=False)].astype(int); cash+=[np.concatenate([np.percentile(S[a:a+1500][:,F].sum(2),80,axis=1) for a in range(0,4500,1500)]) for S in Z['S']]
X="Ja'Marr Chase|Jonathan Taylor|"; AR="Anthony Richardson Sr.|"
S={'KA':"Joe Burrow|Aaron Jones Sr.|Jordan Addison|Justin Jefferson|Mike Gesicki|Ben Yurosek|Vikings|"+X,'KB':AR+"Austin Ekeler|Tee Higgins|Justin Jefferson|Tyler Warren|Ben Yurosek|Commanders|"+X,'KBfix':AR+"Jacory Croskey-Merritt|Tee Higgins|Justin Jefferson|Laquon Treadwell|Ben Yurosek|Commanders|"+X,'M1':AR+"Chase Brown|Tee Higgins|Laquon Treadwell|Tyler Warren|Jacory Croskey-Merritt|Commanders|"+X,'M2':"Kirk Cousins|Jonathan Taylor|Aaron Jones Sr.|Justin Jefferson|Tee Higgins|Stefon Diggs|T.J. Hockenson|Tyler Warren|Colts",'MJ':AR+"Aaron Jones Sr.|Tee Higgins|Stefon Diggs|Antonio Williams|Tyler Warren|Colts|"+X,'BP':"Joe Burrow|Samaje Perine|Jacory Croskey-Merritt|Ja'Marr Chase|Tee Higgins|Stefon Diggs|Antonio Williams|Tyler Warren|Commanders"}
L={a:tuple(sorted(ix[x] for x in s.strip('|').split('|'))) for a,s in S.items()}
for f in sorted(glob.glob(R+'top_S_*.pkl')):
    T=pd.read_pickle(f); keep=[]
    for l,v in T:
        if sum(len(set(l)&set(m))>=8 for m in keep)<2: keep.append(l)
        if len(keep)>=(20 if 'Ant' in f or 'Joe' in f else 12): break
    for i,l in enumerate(keep): L.setdefault(f[-7:-4]+str(i+1),l)
H={a:J.hit(l) for a,l in L.items()}; C={a:np.concatenate([H[a][1][j*n:j*n+4500]>=cash[j] for j in range(len(cash))]) for a in L}; T3={a:H[a][1]>=J.T[0] for a in L}
one={a:(H[a][0].mean()*1e3,T3[a].mean()*1e4,C[a].mean()*100,np.mean([c.get(L[a],0) for c in J.dup])) for a in L}
pr={(a,b):(np.maximum(H[a][0],H[b][0]).mean()*1e3,(T3[a]|T3[b]).mean()*1e4,(C[a]|C[b]).mean()*100) for a,b in itertools.combinations(L,2)}
pickle.dump((L,one,pr,J.names,J.pos,J.sal),open(R+f'fin_{k}.pkl','wb'))
if k=='I':
    m=len(H['M1'][0])//4; print('per file (old,game,game,old):')
    for a in ('M1','M2','Kir1','Ant7','Joe11','KBfix','MJ','KA','KB'): print(a,[round(H[a][0][q*m:(q+1)*m].mean()*1e3) for q in range(4)],[round(float(z),1) for z in one[a]])
    for p in (('M1','M2'),('M1','Kir1'),('Joe11','Kir1'),('KBfix','Kir1'),('Ant7','Joe11'),('KA','KB'),('KB','Kir1'),('Kir1','Kir7')): p=p if p in pr else p[::-1]; print(p,[round(float(z),1) for z in pr[p]])
