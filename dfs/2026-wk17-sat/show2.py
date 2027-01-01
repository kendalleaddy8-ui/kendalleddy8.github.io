import sys; a=sys.argv[1:]; sys.argv=['x']; import agg,sat,numpy as np
C=np.load(sat.SD+a[0]); M=agg.load(a[1]); t,c=M['t50'].mean(0),M['cash'].mean(0); g=set(C[0]); sh=np.array([len(g&set(x)) for x in C]); se=M['t50'].std(0)/len(M['t50'])**.5
print('worlds',len(M['t50']),'typical se top50/1k',(se.mean()*1e3).round(2),'Kendall rank top50',(t>t[0]).sum()+1,'cash',(c>c[0]).sum()+1,'of',len(C)); agg.show(C,M,[0]); sc=t/t.mean()+.6*c/c.mean()
for k in((8,),(7,),(6,),(0,1,2,3,4,5)): I=np.where(np.isin(sh,k))[0]; print('--- keep',k); agg.show(C,M,I[np.argsort(-sc[I])][:9])
