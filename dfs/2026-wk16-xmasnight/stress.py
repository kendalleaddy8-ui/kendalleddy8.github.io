import pickle,glob,re,numpy as np; from setup import *
O='/tmp/claude-0/s/635137505604/scratchpad/sd/'; R={}
for f in glob.glob(O+'g_*.pkl'):
    t=re.search(r'g_([a-z]+)_',f)[1]; L,a,d,_=pickle.load(open(f,'rb')); R.setdefault(t,[]).append(a)
R={t:np.mean(v,0) for t,v in R.items()}; T=sorted(R); 
RK={t:np.argsort(np.argsort(-R[t][:,2]*50000-R[t][:,0]*0.0-R[t][:,1]*2e5)) for t in T}   # rank on top-0.1% + win together (EV alone is ruled by a few rare wins)
sc={t:R[t][:,2]*1000+R[t][:,1]*1e4 for t in T}; tot=sum(sc[t]/sc[t].max() for t in T)
sh=lambda l:'CPT '+order[l[0]].split()[-1]+' | '+', '.join(order[i].split()[-1] for i in l[1:]); print('score = top-0.1% per 1000 + wins per 10k;  ',' '.join(t[:7].rjust(7) for t in T))
ix={n:i for i,n in enumerate(order)}; me=L.index((ix['Jaxon Smith-Njigba'],*sorted(ix[n] for n in('Seahawks','Rams','Blake Corum','Colby Parkinson','Emanuel Wilson'))))
rk=list(np.argsort(-tot)); 
for j in rk[:16]+[me]: print(f"{rk.index(j)+1:3d} {tot[j]:5.2f} "+' '.join(f'{sc[t][j]:7.1f}' for t in T)+f"  cash {np.mean([R[t][j,3] for t in T])*100:.0f}%  "+sh(L[j]))
