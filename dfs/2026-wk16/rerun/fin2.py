# fin2.py <judge dir> <out> <names pkl or TOPS glob> : world-level error bars, base vs chalk worlds
import sys; sys.path.insert(0,'/tmp/claude-0/s/635137505604/scratchpad/sun'); from common import *
d,out,src=sys.argv[1:4]; J=judge(d); n=J.nw[0]; nb=sum(len(np.load(f)['T']) for f in glob.glob(R+d+'/w*.npz') if int(os.path.basename(f)[1:-4]) in (1,2,3,4,11,12,13,14,51,52,53,54)); L={}
if src.endswith('.sel'): L=pickle.load(open(R+src,'rb'))
else:
    K=int(os.environ.get('K','20'))
    for f in sorted(glob.glob(R+src)):
        keep=[]
        for l,v in pickle.load(open(f,'rb')):
            if all(len(set(l)&set(m))<=7 for m in keep): keep.append(l)
            if len(keep)>=K: break
        b=os.path.basename(f)[4:-4].replace('MA_','')
        for i,l in enumerate(keep):
            if tuple(int(x) for x in l) not in L.values(): L[f"{b}#{i+1}"]=tuple(int(x) for x in l)
cash=[]; m=1500
for f in sorted(glob.glob(R+d+'/w*.npz'),):
    Z=np.load(f); F=Z['F'][np.random.default_rng(0).choice(len(Z['F']),2500,replace=False)].astype(int); SS=Z['S']; cash+=[np.percentile(s[:m][:,F].sum(2),80,axis=1) for s in SS]
one={}; H={}; NW=len(cash)
order=[int(os.path.basename(f)[1:-4]) in (1,2,3,4,11,12,13,14,51,52,53,54) for f in sorted(glob.glob(R+d+'/w*.npz')) for _ in range(len(np.load(f)['T']))]; order=np.array(order)
for a,l in L.items():
    h,x=J.hit(l); w=h.reshape(NW,n).mean(1)*1e3; c=np.mean([(x[k*n:k*n+m]>=cash[k]).mean() for k in range(NW)]); sm=(60*(x>=J.T[0])+15*(x>=J.T[1])+4*(x>=J.T[2])).mean()*1e3
    one[a]=dict(score=w.mean(),se=w.std()/NW**.5,base=w[order].mean(),chalk=w[~order].mean() if (~order).any() else 0,med=np.median(w),sm=sm,t3=(x>=J.T[0]).mean()*1e4,t15=(x>=J.T[1]).mean()*1e3,cash=c*100,mean=x.mean(),p99=np.percentile(x,99),w=w,dup=np.mean([q.get(l,0) for q in J.dup])); H[a]=h.astype(np.float32)
key=os.environ.get('KEY','sm'); A=sorted(L,key=lambda a:-one[a][key])
print('build | score +-se | median world | base | chalk | smooth | t3/10k | t15/1k | cash | mean | p99 | dup | sal | players')
for a in A[:int(os.environ.get('SHOW','40'))]:
    o=one[a]; l=sorted(L[a],key=lambda i:('QB RB WR TE DST'.split().index(J.pos[i]),-J.sal[i])); print(f"{a:19s} {o['score']:5.0f}+-{o['se']:<3.0f} {o['med']:4.0f} {o['base']:4.0f} {o['chalk']:4.0f} {o['sm']:5.0f} {o['t3']:5.2f} {o['t15']:4.2f} {o['cash']:4.1f}% {o['mean']:.1f} {o['p99']:.0f} {o['dup']:.1f} {J.sal[list(l)].sum()} {', '.join(J.names[l])}")
qb={a:[i for i in L[a] if J.pos[i]=='QB'][0] for a in L}; T=A[:int(os.environ.get('NT','60'))]; tri=[]
for a,b,c in itertools.combinations(range(len(T)),3):
    x,y,z=T[a],T[b],T[c]
    if len({qb[x],qb[y],qb[z]})<3: continue
    X,Y,Z_=set(L[x]),set(L[y]),set(L[z])
    if max(len(X&Y),len(X&Z_),len(Y&Z_))>4 or X&Y&Z_: continue
    tri.append((one[x][key]+one[y][key]+one[z][key],x,y,z))
tri.sort(reverse=True); res=[]
for s,x,y,z in tri[:600]: res.append((float(np.maximum(np.maximum(H[x],H[y]),H[z]).mean()*1e3),s,(x,y,z)))
res.sort(reverse=True); print('\nTRIOS',len(tri)); [print(f"{v:.0f} smooth-sum {s:.0f} {t}") for v,s,t in res[:12]]
pickle.dump((L,{a:{k:v for k,v in o.items()} for a,o in one.items()},res,J.names),open(R+out,'wb'))
