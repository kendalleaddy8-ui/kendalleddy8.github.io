import sys,glob,itertools,numpy as np; sys.path.insert(0,'/home/user/kendalleddy8.github.io/dfs/engine'); from robust import Judge
O='/tmp/claude-0/s/635137505604/scratchpad/sat/'; W='/home/user/kendalleddy8.github.io/dfs/2026-wk16-sat'; J=Judge(W,O+'E'); ix=J.ix; n=J.nw[0]; cash=[]
for f in sorted(glob.glob(O+'E/w*.npz')):
    Z=np.load(f); F=Z['F'][np.random.default_rng(0).choice(len(Z['F']),4000,replace=False)].astype(int); cash+=[np.concatenate([np.percentile(S[a:a+1500][:,F].sum(2),80,axis=1) for a in range(0,4500,1500)]) for S in Z['S']]
R="Anthony Richardson Sr.|Jonathan Taylor|Ja'Marr Chase|"; H=R+"Tee Higgins|"; JJ=R+"Justin Jefferson|"; c="Jacory Croskey-Merritt|"; D="Stefon Diggs|"; AW="Antonio Williams|"; TW="Tyler Warren|"; HK="T.J. Hockenson|"
S={'HigJonesColts':H+"Aaron Jones Sr.|"+D+AW+TW+"Colts",'HigJCMWas':H+c+D+AW+TW+"Commanders",'HigBrownOkon':H+"Chase Brown|"+c+"Anthony Gould|Chig Okonkwo|Commanders",'HigBrownTread':H+"Chase Brown|"+c+"Laquon Treadwell|"+TW+"Commanders",'HigBrownGould':H+"Chase Brown|"+c+"Anthony Gould|"+TW+"Commanders",'HigBrownDiggs':H+"Chase Brown|"+D+"Anthony Gould|Chig Okonkwo|Commanders",
'JJJones':JJ+"Aaron Jones Sr.|"+D+"Anthony Gould|"+HK+"Colts",'JJJCM':JJ+c+D+"Laquon Treadwell|"+HK+"Commanders",'five_Colts':JJ+"Tee Higgins|"+c+"Anthony Gould|Mike Gesicki|Colts",'five_Was':JJ+"Tee Higgins|"+c+"Laquon Treadwell|Drew Sample|Commanders",
'BurBrown':"Joe Burrow|Jonathan Taylor|Chase Brown|Ja'Marr Chase|Tee Higgins|"+AW+"Anthony Gould|Chig Okonkwo|Commanders",'BurPerine':"Joe Burrow|Samaje Perine|"+c+"Ja'Marr Chase|Tee Higgins|"+D+AW+TW+"Commanders",'CousHig':"Kirk Cousins|Jonathan Taylor|Aaron Jones Sr.|Justin Jefferson|Tee Higgins|"+D+HK+TW+"Colts",'gut':JJ+"Tee Higgins|Jordan Mason|Drew Sample|Ben Yurosek|Vikings"}
C={}
for k,s in S.items():
    L=tuple(sorted(ix[x] for x in s.split('|'))); assert len(L)==9; h,x=J.hit(L); cs=np.array([x[a*n:a*n+4500]>=cash[a] for a in range(len(cash))]); w=h.reshape(-1,n).mean(1)*1e3; C[k]=(h,cs.ravel(),x>=J.T[0],J.sal[list(L)].sum())
    print(f"{k:14s} ${C[k][3]} {h.mean()*1e3:4.0f}±{w.std()/len(w)**.5:3.0f} old {w[:12].mean():4.0f} game {w[12:].mean():4.0f} top3/10k {(x>=J.T[0]).mean()*1e4:5.1f} top15/1k {(x>=J.T[1]).mean()*1e3:.2f} cash {cs.mean()*100:.0f}% mean {x.mean():.1f} dup {np.mean([d.get(L,0) for d in J.dup]):.1f}")
P=sorted(((np.maximum(C[a][0],C[b][0]).mean()*1e3,a,b) for a,b in itertools.combinations(C,2)),reverse=True)
qb=lambda k:'B' if k[:3]=='Bur' else 'C' if k[:4]=='Cous' else 'R'
for v,a,b in P[:8]+[p for p in P if qb(p[1])!=qb(p[2])][:8]: print(f"{v:4.0f} {a} + {b} any cash {(C[a][1]|C[b][1]).mean()*100:.0f}% top3/10k {(C[a][2]|C[b][2]).mean()*1e4:.1f}")
