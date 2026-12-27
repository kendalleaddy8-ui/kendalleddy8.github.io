import sys; sys.path.insert(0,'/tmp/claude-0/s/635137505604/scratchpad/sun'); from common import *
d,src,NT=sys.argv[1],sys.argv[2],int(sys.argv[3]); J=judge(d); L,O,nm=pickle.load(open(R+src,'rb')); A=sorted(L,key=lambda k:-O[k]['sm'])[:NT]+[k for k in L if k.startswith('OLD')]; A=list(dict.fromkeys(A)); V={}
for k in A:
    _,x=J.hit(L[k]); V[k]=(60*(x>=J.T[0])+15*(x>=J.T[1])+4*(x>=J.T[2])).astype(np.float32)
qb={k:[i for i in L[k] if J.pos[i]=='QB'][0] for k in A}; res={}
for x,y,z in itertools.combinations(A,3):
    X,Y,Z=map(set,(L[x],L[y],L[z])); old=all(k.startswith('OLD') for k in (x,y,z))
    if len({qb[x],qb[y],qb[z]})<3 or (not old and (max(len(X&Y),len(X&Z),len(Y&Z))>4 or X&Y&Z)): continue
    res[tuple(sorted((x,y,z)))]=float(np.maximum(np.maximum(V[x],V[y]),V[z]).mean()*1e3)
pickle.dump((res,J.nw[0]),open(R+f'trio_{d}.pkl','wb')); print(d,len(A),len(res),flush=True)
