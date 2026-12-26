import sys,itertools,numpy as np
k=sys.argv[1]; s=open('/tmp/claude-0/s/635137505604/scratchpad/sat/run8/fin.py').read(); s=s[:s.index("H={a:J.hit(l)")]; exec(s)
C0=["Jonathan Taylor","Ja'Marr Chase","Tee Higgins","Justin Jefferson"]; nm=J.names; sal=J.sal; pr=dict(zip(J.pool.Name,J.pool.Proj)); g=lambda n:ix.get(n)
Q={}
br=next((n for n in nm if 'Brooks' in n),None); print(k,'Brooks in pool:',br)
def add(t,l):
    if all(n in ix for n in l): Q[t]=tuple(sorted(ix[n] for n in l))
add('Rich/Ekeler',C0+['Anthony Richardson Sr.','Austin Ekeler','Jack Endries','Mike Gesicki','Vikings'])
if br: add('Cous/Brooks',C0+['Kirk Cousins',br,'Jack Endries','Mike Gesicki','Vikings'])
add('Cous/White',C0+['Kirk Cousins','Rachaad White','Jack Endries','Mike Gesicki','Vikings'])
for q in ('Anthony Richardson Sr.','Kirk Cousins'):
  for a in ('Samaje Perine','Austin Ekeler','Jacory Croskey-Merritt','Aaron Jones Sr.'):
    for te in itertools.combinations(['Mike Gesicki','Jack Endries','Ben Yurosek','Drew Sample','Chig Okonkwo','Tyler Warren'],2):
      for d in ('Commanders','Colts','Vikings','Bengals'):
        l=C0+[q,a,*te,d]
        if all(n in ix for n in l) and 48500<=sum(sal[ix[n]] for n in l)<=50000 and not(q[0]=='K' and d=='Commanders') and not(q[0]=='A' and d=='Bengals'): add('|'.join([q.split()[-1] if q[0]=='K' else 'Rich',a.split()[-1],*[t.split()[-1] for t in te],d]),l)
import pickle; out={}
for t,l in Q.items():
    h,p=J.hit(l); c=np.concatenate([p[j*n:j*n+4500]>=cash[j] for j in range(len(cash))]).mean()*100; out[t]=(h.mean()*1e3,(p>=J.T[0]).mean()*1e4,c,p.mean(),sum(sal[i] for i in l),np.mean([x.get(l,0) for x in J.dup]))
pickle.dump(out,open(R+f'g_{k}.pkl','wb'))
