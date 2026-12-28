"""Combine all graded game versions. score = top-0.1% per 1000 + solo-adjusted wins per 10k, each version scaled equally; in/out averaged separately."""
import pickle,glob,re,sys,numpy as np; from setup import S
import os; O=os.environ.get('MNF_OUT','/tmp/claude-0/s/635137505604/scratchpad/mnf/out/'); D={}
for f in glob.glob(O+'g_*.pkl'):
    t,s=re.search(r'g_(\w+)_(\d+)\.pkl',f).groups(); L,a,d=pickle.load(open(f,'rb'))
    for l,x,q in zip(L,a,d): D.setdefault((l[0],*sorted(l[1:])),{}).setdefault(t,[]).append((*x,q))
T=sorted({t for v in D.values() for t in v}); m={t:max(np.mean([y[2]*1000+y[1]*1e4 for y in v[t]]) for v in D.values() if t in v) for t in T}
R=[]
for l,v in D.items():
    M={t:np.mean(v[t],0) for t in v}; z={t:(M[t][2]*1000+M[t][1]*1e4) for t in M}
    g=lambda p:np.mean([z[t]/m[t] for t in T if t.startswith(p) and t in z]) if any(t.startswith(p) for t in z) else np.nan
    h=lambda p,c:np.mean([M[t][c] for t in M if t.startswith(p)]) if any(t.startswith(p) for t in M) else np.nan
    R.append((l,g('in'),g('out'),h('in',3),h('out',3),h('in',0),h('out',0),np.mean([M[t][1] for t in M])*1e4,np.mean([M[t][2] for t in M])*1e3,np.mean([M[t][4] for t in M]),min(z[t]/m[t] for t in z)))
sp=lambda l:int(1.5*S[l[0]][0]+sum(S[x][0] for x in l[1:])); sh=lambda l:f"${sp(l)} CPT {l[0].split()[-1]} | "+', '.join(x.replace(' Jr.','').replace(' III','').split()[-1] if x!='Theo Johnson' else 'T.Johnson' for x in sorted(l[1:],key=lambda x:-S[x][0]))
def show(r,k): 
    l,i,o,ci,co,ei,eo,w,t,d,mn=r; print(f"{k:4} in {i*100:3.0f} out {o*100:3.0f} | cash {ci*100:.0f}/{co*100:.0f}% EV ${ei:.0f}/{eo:.0f} win {w:.2f}/10k top.1% {t:.1f}/1k dup {d:.1f} worst {mn*100:.0f} | {sh(l)}")
if __name__=='__main__':
    n=int(sys.argv[1]) if len(sys.argv)>1 else 14; print(len(T),T)
    both=[r for r in R if not np.isnan(r[2]) and not np.isnan(r[1])]
    print('BOTH'); [show(r,k) for k,r in enumerate(sorted(both,key=lambda r:-(r[1]+r[2])),1) if k<=n]
    print('IN'); [show(r,k) for k,r in enumerate(sorted([r for r in R if not np.isnan(r[1])],key=lambda r:-r[1]),1) if k<=n]
    print('OUT'); [show(r,k) for k,r in enumerate(sorted([r for r in R if not np.isnan(r[2])],key=lambda r:-r[2]),1) if k<=n]
    print('KENDALL CORE'); core={'Jared Goff','Isaiah Likely','Jameson Williams'}; q=sorted([r for r in both if r[0][0]=='Jahmyr Gibbs' and core<=set(r[0])],key=lambda r:-(r[1]+r[2])); [show(r,k) for k,r in enumerate(q,1) if k<=10 or {'Theo Johnson','Patrick Ricard'}<=set(r[0])]
