"""How each finalist scores inside each kind of game, raw points, no field needed."""
from setup import *; from drivesim import drive_sim
S1,I=drive_sim(G,U,order,60000,777); ix={n:i for i,n in enumerate(order)}; m=I['pts']['SEA']-I['pts']['LAR']; t=I['pts']['SEA']+I['pts']['LAR']
F={'Kendall':'Jaxon Smith-Njigba|Seahawks|Rams|Blake Corum|Colby Parkinson|Emanuel Wilson','A Rams':'Colby Parkinson|Jaxon Smith-Njigba|Blake Corum|Matthew Stafford|Kyren Williams|Rams','A2 RamsC':'Rams|Jaxon Smith-Njigba|Blake Corum|Matthew Stafford|Kyren Williams|Colby Parkinson',
 'B Sea JSN':'Jaxon Smith-Njigba|Sam Darnold|Kyren Williams|Seahawks|Jason Myers|Colby Parkinson','B2 Wilson':'Emanuel Wilson|Jaxon Smith-Njigba|Sam Darnold|Seahawks|Jason Myers|Colby Parkinson','C Corum':'Blake Corum|Matthew Stafford|Emanuel Wilson|Kyren Williams|Colby Parkinson|Rams'}
B={'Sea by 10+':m>=10,'Sea by 1-9':(m>0)&(m<10),'Rams win':m<0,'total<32':t<32,'total 50+':t>=50,'all':m>-99}
print('share',{k:round(v.mean(),2) for k,v in B.items()})
for n,l in F.items():
    l=[ix[x] for x in l.split('|')]; s=1.5*S1[:,l[0]]+S1[:,l[1:]].sum(1); sal=int(1.5*P.Salary[l[0]]+sum(P.Salary[i] for i in l[1:]))
    print(f'{n:10s} ${sal}',' '.join(f'{k}: {np.median(s[v]):.0f}/{np.percentile(s[v],95):.0f}' for k,v in B.items()))
