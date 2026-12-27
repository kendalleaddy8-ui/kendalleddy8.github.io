import sys; sys.path.insert(0,'/tmp/claude-0/s/635137505604/scratchpad/sun'); from common import *
d=sys.argv[1]; J=judge(d); L,O,nm=pickle.load(open(R+'pooled.pkl','rb')); T=J.T; WT=[60,15,4]
A=sorted(L,key=lambda k:-O[k]['sm'])[:44]; V={}; stress={}
def val(x): return sum(w*(x>=t) for w,t in zip(WT,T)).astype(np.float32)
for k in A:
    l=L[k]; _,x=J.hit(l); V[k]=val(x); s={}
    for lab,ns,dv in [('QB-2',[nm[l[i]] for i in range(9) if J.pos[l[i]]=='QB'],2),('Walker-2.5',['Kenneth Walker III'],2.5),('Douglas-2',['Caleb Douglas'],2),('Gordon-2',['Ollie Gordon II'],2),('Pollard-3',['Tony Pollard'],3),('Bowers-3',['Brock Bowers'],3)]:
        c=sum(nm[i] in ns for i in l); s[lab]=val(x-dv*c).mean()*1e3 if c else None
    stress[k]=(V[k].mean()*1e3,s)
qb={k:[i for i in L[k] if J.pos[i]=='QB'][0] for k in A}; res={}
for x,y,z in itertools.combinations(A,3):
    X,Y,Z=map(set,(L[x],L[y],L[z]))
    if len({qb[x],qb[y],qb[z]})<3 or max(len(X&Y),len(X&Z),len(Y&Z))>4 or X&Y&Z: continue
    res[(x,y,z)]=float(np.maximum(np.maximum(V[x],V[y]),V[z]).mean()*1e3)
pickle.dump((res,stress,J.nw[0]),open(R+f'trio_{d}.pkl','wb'))
