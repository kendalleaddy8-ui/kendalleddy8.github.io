import pickle,itertools,numpy as np; R='/tmp/claude-0/s/635137505604/scratchpad/sat/run8/'; K=['A','B','A2','B2']; D={k:pickle.load(open(R+f'conf_{k}.pkl','rb')) for k in K}; L=D['A'][0]
print('single: score / t3 / cash / dup in old1 game1 | new worlds old2 game2')
for a in L: print(f'{a:10s}',*[ '/'.join(f'{x:.0f}' if i!=1 else f'{x:.1f}' for i,x in enumerate(D[k][1][a])) for k in K])
m={t:np.mean([D[k][2][t] for k in K],0) for t in D['A'][2]}; n2={t:np.mean([D[k][2][t] for k in K[2:]],0) for t in m}
F=[{'K3m','CousChase'},{'K3m','BP'},{'CousChase','BP'},{'K3m','CousChase','BP'},{'K3m','CousChase','L3'},{'K3m','CousChase','New3'},{'K3','CousChase','BP'},{'K3m','Kir7','BP'},{'CousChase','BP','Ant9'},{'CousChase','BP','M1Will'}]
for n in (2,3):
    r=[t for t in m if len(t)==n]; mx=[max(m[t][i] for t in r) for i in range(3)]
    for t in sorted(r,key=lambda t:-sum(m[t][i]/mx[i] for i in range(3)))[:12]+[t for t in r if set(t) in F]: print(t,'POOL',np.round(m[t],1),'NEW',np.round(n2[t],1),'| score by set',[int(D[k][2][t][0]) for k in K],'cash',[int(D[k][2][t][2]) for k in K])
    print('--')
