import sys; sys.path.insert(0,'/tmp/claude-0/s/635137505604/scratchpad/sun'); from common import *
d=sys.argv[1]; J=judge(d); L,O,nm=pickle.load(open(R+'z_pooled.pkl','rb')); pr=J.pool.Proj.values; tm=J.team
K=['JustinHerbert#10','GenoSmith#13','MalikWillis#3','OLDW','ShedeurSanders#9','ShedeurSanders#7','p_McCaffrey9','tB_FernandoMendoza#7','OLDM','OLDR']; X={k:J.hit(L[k])[1] for k in K}
no=set(range(len(nm)))
def dn(f,teams=None,names=None):
    return {i:f*pr[i] for i in no if J.pos[i]!='DST' and ((teams and tm[i] in teams) or (names and nm[i] in names))}
ST={'none':{}, 'LAC-MIA dud -15%':dn(.15,('LAC','MIA')),'NE-NYJ dud -15%':dn(.15,('NE','NYJ')),'CLE-BAL dud -15%':dn(.15,('CLE','BAL')),'TEN-LV dud -15%':dn(.15,('TEN','LV')),'Pollard -20%':dn(.2,None,{'Tony Pollard'}),'Stevenson -25%':dn(.25,None,{'Rhamondre Stevenson'}),'cheap QBs -10%':dn(.1,None,{'Malik Willis','Shedeur Sanders','Geno Smith','Justin Herbert'}),'Douglas+QJ -20%':dn(.2,None,{'Caleb Douglas','Quentin Johnston'})}
v=lambda x:(60*(x>=J.T[0])+15*(x>=J.T[1])+4*(x>=J.T[2])).astype(np.float32)
TR={'H+G+Willis3':K[:3],'H+G+Willis(old)':[K[0],K[1],K[3]],'H+G+Shedeur9':[K[0],K[1],K[4]],'H+G+Shedeur7':[K[0],K[1],K[5]],'H+G+Willis/CMC':[K[0],K[1],K[6]],'last night':['OLDW','OLDM','OLDR']}
out={}
for s,m in ST.items():
    V={k:v(X[k]-sum(m.get(i,0) for i in L[k])) for k in K}
    for t,ks in TR.items(): out[(t,s)]=float(np.maximum.reduce([V[k] for k in ks]).mean()*1e3)
    for k in K: out[(k,s)]=float(V[k].mean()*1e3)
pickle.dump(out,open(R+f'stress_{d}.pkl','wb'))
