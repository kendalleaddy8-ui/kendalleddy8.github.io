import sys; sys.path.insert(0,'/tmp/claude-0/s/635137505604/scratchpad/sun'); from common import *
d=sys.argv[1]; J=judge(d); L,O,nm=pickle.load(open(R+'z_pooled.pkl','rb')); ix=J.ix; out={}
def sc(l): x=J.hit(l)[1]; return float((60*(x>=J.T[0])+15*(x>=J.T[1])+4*(x>=J.T[2])).mean()*1e3)
for k in ('JustinHerbert#10','GenoSmith#13','MalikWillis#3'):
    l=list(L[k]); out[(k,'as is')]=sc(tuple(l)); dst=[i for i in l if J.pos[i]=='DST'][0]
    for i in range(len(nm)):
        if J.pos[i]=='DST' and i!=dst:
            m=tuple(i if x==dst else x for x in l)
            if J.legal(m): out[(k,'DST '+nm[i])]=sc(m)
    st=ix['Rhamondre Stevenson']
    if st in l:
        for n in ('Omarion Hampton','Derrick Henry','Ollie Gordon II','Sean Tucker','Travis Etienne Jr.','Tony Pollard','Brian Robinson Jr.','Keenan Allen','KC Concepcion','Elic Ayomanor'):
            m=tuple(ix[n] if x==st else x for x in l)
            if ix[n] not in l and J.legal(m): out[(k,'Stev-> '+n)]=sc(m)
pickle.dump(out,open(R+f'sw_{d}.pkl','wb'))
