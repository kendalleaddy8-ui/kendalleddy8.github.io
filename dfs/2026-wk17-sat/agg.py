import sys,numpy as np; a=sys.argv[1:]; sys.argv=['x']; import sat
def load(tag):
    Z=[np.load(sat.SD+f'{tag}_{w}.npz') for w in range(4)]; return {k:np.concatenate([z[k] for z in Z]) for k in('ev','t50','cash','win')}|{'dup':np.mean([z['dup'] for z in Z],0)}
def show(C,M,I,lab=None):
    for i in I: L=C[i]; print(f"{i:5d} EV ${M['ev'][:,i].mean():5.1f}±{M['ev'][:,i].std()/len(M['ev'])**.5:4.1f} top50 {M['t50'][:,i].mean()*1e3:5.2f}/1k cash {M['cash'][:,i].mean()*100:4.1f}% win {M['win'][:,i].mean()*1e5:5.1f} dup {M['dup'][i]:4.1f} proj {sat.P.Proj.values[L].sum():5.1f} ${sat.SAL[L].sum()} | {sat.nm(L)}")
if __name__=='__main__':
    C=np.load(sat.SD+a[0]); M=load(a[1]); ev,t,c=M['ev'].mean(0),M['t50'].mean(0),M['cash'].mean(0); print('field-average: EV',round(1200000/56470,1),'| Kendall rank by top50',(t>t[0]).sum()+1,'by cash',(c>c[0]).sum()+1,'by EV',(ev>ev[0]).sum()+1,'of',len(C)); show(C,M,[0])
    sc=np.argsort(np.argsort(t))/len(C)+.5*np.argsort(np.argsort(np.minimum(ev,np.percentile(ev,99.5))))/len(C)+.35*np.argsort(np.argsort(c))/len(C)
    print('--- top overall'); show(C,M,np.argsort(-sc)[:14]); g=set(C[0]); sh=np.array([len(g&set(x)) for x in C])
    for k in(8,7,6): I=np.where(sh==k)[0]; print('--- keep',k,'of Kendall\'s'); show(C,M,I[np.argsort(-sc[I])][:7])
    keep=set([0])|set(np.argsort(-sc)[:150])|set(np.argsort(-t)[:60])
    for k in(8,7,6): I=np.where(sh==k)[0]; keep|=set(I[np.argsort(-sc[I])][:40])
    k=sorted(keep); np.save(sat.SD+a[2],C[k]); print('kept',len(k))
