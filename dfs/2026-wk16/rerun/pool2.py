import sys,os; sys.path.insert(0,'/tmp/claude-0/s/635137505604/scratchpad/sun'); from common import *
a,b=[pickle.load(open(R+f,'rb')) for f in ('g_MB.pkl','g_MC.pkl')]; L=a[0]; nm=a[3]; O={}
for k in L:
    x,y=a[1][k],b[1][k]; w=np.r_[x['w'],y['w']]; O[k]=dict(sm=(x['sm']*len(x['w'])+y['sm']*len(y['w']))/len(w),sc=w.mean(),se=w.std()/len(w)**.5,med=np.median(w),cash=(x['cash']+y['cash'])/2,mean=(x['mean']+y['mean'])/2,B=x['sm'],C=y['sm'],p99=(x['p99']+y['p99'])/2)
pickle.dump((L,O,nm),open(R+'pooled.pkl','wb')); p=pd.read_pickle(W+'/cands_run.pkl')[0].set_index('Name')
for k in sorted(L,key=lambda k:-O[k]['sm'])[:int(sys.argv[1])]:
    o=O[k]; l=[nm[i] for i in L[k]]; l.sort(key=lambda n:('QB RB WR TE DST'.split().index(p.Pos[n]),-p.Salary[n])); print(f"{k:19s} pooled {o['sm']:4.0f} (B {o['B']:3.0f} C {o['C']:3.0f}) score {o['sc']:3.0f}+-{o['se']:<2.0f} med {o['med']:3.0f} cash {o['cash']:.0f}% mean {o['mean']:.0f} p99 {o['p99']:.0f} ${sum(p.Salary[n] for n in l)} {', '.join(l)}")
