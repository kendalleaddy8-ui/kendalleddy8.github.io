import sys; a=sys.argv[1:]; sys.argv=['x']; import agg,sat,numpy as np
C=np.load(sat.SD+a[0]); Ms=[agg.load(t) for t in a[1:]]; M={k:np.concatenate([m[k] for m in Ms]) for k in('ev','t50','cash','win')}; M['dup']=np.mean([m['dup'] for m in Ms],0)
t,c=M['t50'].mean(0),M['cash'].mean(0); g=set(C[0]); sh=np.array([len(g&set(x)) for x in C]); print('worlds',len(M['t50'])); agg.show(C,M,[0]); sc=t/t.mean()+.6*c/c.mean()
for k in((8,),(7,),(6,),(0,1,2,3,4,5)): I=np.where(np.isin(sh,k))[0]; print('--- keep',k); agg.show(C,M,I[np.argsort(-sc[I])][:8])
