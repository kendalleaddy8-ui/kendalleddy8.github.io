"""Raw score of Kendall's lineup and close fixes in each kind of game (no field needed)."""
from setup import *; from drivesim import drive_sim
K={'Kendall gut':'Jahmyr Gibbs|Jared Goff|Isaiah Likely|Jameson Williams|Theo Johnson|Patrick Ricard','Fixed (Williams)':'Jahmyr Gibbs|Jared Goff|Jameson Williams|Jake Bates|Lions|Xavier Gipson','Fixed (Likely)':'Jahmyr Gibbs|Jared Goff|Isaiah Likely|Jake Bates|Lions|Xavier Gipson','Two kickers':'Jahmyr Gibbs|Jared Goff|Jameson Williams|Jake Bates|Ben Sauls|Brock Wright','St. Brown':'Jahmyr Gibbs|Jared Goff|Amon-Ra St. Brown|Lions|Sione Vaki|Xavier Gipson'}
for a in(True,False):
    G,U,order,P=load(a); X,I=drive_sim(G,U,order,40000,77); ix={n:i for i,n in enumerate(order)}; m=I['pts']['DET']-I['pts']['NYG']; t=I['pts']['DET']+I['pts']['NYG']
    B={'all':m>-99,'DET 10+':m>=10,'DET 1-9':(m>0)&(m<10),'NYG win':m<0,'<42':t<42,'60+':t>=60}; print('ARSB in' if a else 'ARSB out',{k:round(v.mean(),2) for k,v in B.items()})
    T={}
    for n,l in K.items():
        if any(x not in ix for x in l.split('|')): continue
        l=[ix[x] for x in l.split('|')]; s=T[n]=1.5*X[:,l[0]]+X[:,l[1:]].sum(1); print(f'{n:17s} ${int(1.5*P.Salary[l[0]]+P.Salary[l[1:]].sum())}',' '.join(f'{k}: {np.median(s[v]):.0f}/{np.percentile(s[v],95):.0f}' for k,v in B.items()))
    for n in T: print('   beats Kendall gut',n,round(float((T[n]>T['Kendall gut']).mean()),2))
