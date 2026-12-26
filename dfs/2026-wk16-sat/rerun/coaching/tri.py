import sys,glob,itertools,pickle,numpy as np
R='/tmp/claude-0/s/635137505604/scratchpad/sat/run5/'; k=sys.argv[1]; s=open(R+'fin.py').read(); s=s[:s.index('pr={(a,b)')]; exec(s)
A=[a for a in L]; h={a:H[a][0].astype(np.float32) for a in A}; f=['GA','K3','K3m','CousChase','M1','M1Will']
pr={(a,b):(np.maximum(h[a],h[b]).mean()*1e3,(T3[a]|T3[b]).mean()*1e4,(C[a]|C[b]).mean()*100) for a,b in itertools.combinations(A,2)}
tr={}
for a,b in itertools.combinations(A,2):
    if not(set((a,b))&set(('K3','K3m','CousChase'))): continue
    hh=np.maximum(h[a],h[b]); tt=T3[a]|T3[b]; cc=C[a]|C[b]
    for c in A:
        if c in (a,b) or len(set(L[c])&set(L[a]))>6 or len(set(L[c])&set(L[b]))>6: continue
        key=tuple(sorted((a,b,c)))
        if key not in tr: tr[key]=(np.maximum(hh,h[c]).mean()*1e3,(tt|T3[c]).mean()*1e4,(cc|C[c]).mean()*100)
i=lambda n:J.S[ix[n]]; q=lambda n,p:np.quantile(i(n),p)
ev={'Jefferson 30+':i('Justin Jefferson')>=30,'Chase under 15':i("Ja'Marr Chase")<15,'Higgins 25+':i('Tee Higgins')>=25,'Taylor 28+':i('Jonathan Taylor')>=28,'Taylor under 10':i('Jonathan Taylor')<10,'Richardson 28+':i('Anthony Richardson Sr.')>=28,'Cousins 25+':i('Kirk Cousins')>=25,'Burrow 33+':i('Joe Burrow')>=33,'Vikings DST 14+':i('Vikings')>=14}
cm=np.zeros(J.S.shape[1],bool)
for j in range(len(cash)): cm[j*n:j*n+4500]=True
con={e:(m.mean(),{a:(T3[a][m].mean()*1e4,C[a][m[cm]].mean()*100) for a in A}) for e,m in ev.items()}
pickle.dump((L,one,pr,tr,con,J.names,J.pos,J.sal),open(R+f'tri_{k}.pkl','wb'))
