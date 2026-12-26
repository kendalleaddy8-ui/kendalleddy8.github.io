import sys,time,numpy as np,pandas as pd; sys.path.insert(0,'/home/user/kendalleddy8.github.io/dfs/engine'); from robust import Judge,climb
R='/tmp/claude-0/s/635137505604/scratchpad/sat/run2/'; q,d,wk,ban=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4].split(',') if len(sys.argv)>4 else []; J=Judge(R+wk,R+d); ix=J.ix; b={ix[x] for x in ban if x}; base=J.legal
J.legal=lambda L,r: ix[q] in L and not(b&set(L)) and base(L,r)
X="Ja'Marr Chase|Jonathan Taylor|"; S=["Joe Burrow|Aaron Jones Sr.|Jordan Addison|Justin Jefferson|Mike Gesicki|Ben Yurosek|Vikings|"+X,"Anthony Richardson Sr.|Austin Ekeler|Tee Higgins|Justin Jefferson|Tyler Warren|Ben Yurosek|Commanders|"+X,"Anthony Richardson Sr.|Chase Brown|Tee Higgins|Laquon Treadwell|Tyler Warren|Jacory Croskey-Merritt|Commanders|"+X,"Kirk Cousins|Jonathan Taylor|Aaron Jones Sr.|Justin Jefferson|Tee Higgins|Stefon Diggs|T.J. Hockenson|Tyler Warren|Colts","Anthony Richardson Sr.|Aaron Jones Sr.|Tee Higgins|Stefon Diggs|Antonio Williams|Tyler Warren|Colts|"+X,"Anthony Richardson Sr.|Samaje Perine|Tee Higgins|Laquon Treadwell|Tyler Warren|Jacory Croskey-Merritt|Commanders|"+X]
S=[tuple(sorted(ix[x] for x in s.strip('|').split('|'))) for s in S]; t0=time.time(); C=list(dict.fromkeys([s for s in S if J.legal(s,0)]+[tuple(sorted(int(i) for i in c)) for c in J.C if J.legal(tuple(int(i) for i in c),0)])); C.sort(key=lambda L:-J.one(L)); done={}
for L in C[:60]:
    if time.time()-t0>70: break
    c,v=climb(J,L,0,t0,70); done[c]=v
pd.to_pickle(sorted(((k,v) for k,v in J.cache.items() if ix[q] in k and not(b&set(k))),key=lambda z:-z[1])[:250],R+f'top_{d}_{q[:3]}.pkl'); print(q,len(C),len(done),len(J.cache),max(done.values() or [0]))
