"""Wk16 MNF NYG @ DET (DET -6.5, 50.5). setup.load(arsb): arsb=True St. Brown plays, False he sits."""
import sys, numpy as np, pandas as pd
sys.path.insert(0,'/home/user/kendalleddy8.github.io/dfs/engine')
u=lambda t,p,rec,yds,td,car=0,ypc=4,prush=0,shape=1.2: dict(team=t,pos=p,rec=rec,ypr=yds/max(rec,.1),td=td,car=car,ypc=ypc,prush=prush,shape=shape)
NYG={'Malik Nabers':u('NYG','WR',5.4,70,.42),'Isaiah Likely':u('NYG','TE',4.6,57,.45),'Malachi Fields':u('NYG','WR',2.4,37,.20),'Cam Skattebo':u('NYG','RB',1.6,14,.48,12.6,4.05,.88),
 'Tyrone Tracy Jr.':u('NYG','RB',1.1,9,.33,8.0,3.7,.88),'Jalin Hyatt':u('NYG','WR',.6,8,.04),'Xavier Gipson':u('NYG','WR',.6,8,.07,prush=.4),'Chris Manhertz':u('NYG','TE',.4,4,.03),'Theo Johnson':u('NYG','TE',.3,3,.03),
 'Patrick Ricard':u('NYG','RB',.25,1.6,.03),'Devin Singletary':u('NYG','RB',.3,2,.05,prush=.7),'Thomas Fidone II':u('NYG','TE',.15,1.5,.02),'NYGsneak':u('NYG','RB',0,0,.17,prush=1),'J.J. McCarthy':u('NYG','QB',0,0,.14,prush=1)}
DIN={'Jahmyr Gibbs':u('DET','RB',4.5,41,1.24,21.5,5.0,.83),'Amon-Ra St. Brown':u('DET','WR',5.7,69,.60),'Jameson Williams':u('DET','WR',4.2,66,.47),'Sam LaPorta':u('DET','TE',3.8,40,.34),'Isaac TeSlaa':u('DET','WR',1.2,18,.18),
 'Sione Vaki':u('DET','RB',1.0,6,.07,4.2,4.2,.6),'Jacob Saylors':u('DET','RB',.15,1,.03,prush=.9),'Isiah Pacheco':u('DET','RB',.25,2,.06,prush=.9),'Brock Wright':u('DET','TE',.7,7,.07),'Tyler Conklin':u('DET','TE',.55,6,.04),'Tay Martin':u('DET','WR',.2,2,.01),'Dominic Lovett':u('DET','WR',.1,1,.01),'Cedrick Wilson Jr.':u('DET','WR',.1,1,.01),'Jared Goff':u('DET','QB',0,0,.09,prush=1)}
DOUT={**DIN,'Jahmyr Gibbs':u('DET','RB',5.4,49,1.28,22.5,4.95,.79),'Jameson Williams':u('DET','WR',5.4,84,.60),'Sam LaPorta':u('DET','TE',4.9,53,.45),'Isaac TeSlaa':u('DET','WR',2.4,34,.32),'Tay Martin':u('DET','WR',1.5,17,.10),'Brock Wright':u('DET','TE',.9,9,.09),'Dominic Lovett':u('DET','WR',.3,3,.02),'Cedrick Wilson Jr.':u('DET','WR',.4,5,.03)}; DOUT.pop('Amon-Ra St. Brown')
# Official inactives: TeSlaa, Pacheco, Fidone, Zvada out; St. Brown in. TeSlaa's routes spread around. Line DET -7, 50.5.
for D_ in(DIN,DOUT):
    for n_ in('Isaac TeSlaa','Isiah Pacheco','Dominic Lovett'): D_.pop(n_,None)
DIN['Jameson Williams']=u('DET','WR',4.45,71,.50); DIN['Sam LaPorta']=u('DET','TE',3.95,42,.36); DIN['Cedrick Wilson Jr.']=u('DET','WR',.65,8,.06,prush=.2); DIN['Tay Martin']=u('DET','WR',.4,5,.04); DIN['Lucky Jackson']=u('DET','WR',.2,2.5,.02); NYG.pop('Thomas Fidone II')
# real DraftKings prices (draft group 158553)
_sal=pd.read_csv('/home/user/kendalleddy8.github.io/dfs/2026-wk16-mnf/salaries.csv').drop_duplicates('Name').set_index('Name').Flex.to_dict()
USE=['Jahmyr Gibbs','Jared Goff','Malik Nabers','Jameson Williams','J.J. McCarthy','Isaiah Likely','Sam LaPorta','Tyrone Tracy Jr.','Malachi Fields','Theo Johnson','Patrick Ricard','Amon-Ra St. Brown','Cam Skattebo','Jake Bates','Ben Sauls','Lions','Giants','Sione Vaki','Jacob Saylors','Brock Wright','Tyler Conklin','Tay Martin','Jalin Hyatt','Xavier Gipson','Chris Manhertz','Devin Singletary','Cedrick Wilson Jr.','Lucky Jackson']
S={n:(int(_sal[n]),1) for n in USE}
OWN={'Jahmyr Gibbs':(72,26),'Jared Goff':(48,6),'Malik Nabers':(40,9),'Jameson Williams':(38,9),'Isaiah Likely':(46,14),'Amon-Ra St. Brown':(34,9),'J.J. McCarthy':(34,4),'Sam LaPorta':(28,3),'Cam Skattebo':(22,3),'Jake Bates':(28,2),'Malachi Fields':(28,3),'Tyrone Tracy Jr.':(24,2),
 'Isaac TeSlaa':(18,1),'Lions':(21,2),'Ben Sauls':(19,1),'Giants':(9,.5),'Theo Johnson':(8,.3),'Sione Vaki':(10,.4),'Xavier Gipson':(12,.2),'Jalin Hyatt':(7,.2),'Brock Wright':(13,.2),'Tay Martin':(8,.2),'Tyler Conklin':(10,.2),'Chris Manhertz':(4,.1),'Patrick Ricard':(6,.1),'Isiah Pacheco':(5,.2),'Jacob Saylors':(4,.1),'Devin Singletary':(4,.1),'Dominic Lovett':(3,.1),'Cedrick Wilson Jr.':(9,.2),'Lucky Jackson':(5,.1)}
OUTOWN={'Jahmyr Gibbs':(76,28),'Jameson Williams':(52,15),'Sam LaPorta':(42,5),'Isaac TeSlaa':(34,2.5),'Tay Martin':(20,.4),'Jared Goff':(47,6)}
def load(arsb=True):
    U={**(DIN if arsb else DOUT),**NYG}; G={'DET':dict(td=3.47 if arsb else 3.27,fg=1.65,to=.95,sk=3.3,qbrush=6,k='Jake Bates',dst='Lions'),'NYG':dict(td=2.2,fg=1.75,to=1.5,sk=1.95,qbrush=18,k='Ben Sauls',dst='Giants')}
    o={**OWN,**({} if arsb else OUTOWN)}; order=[n for n in S if arsb or n!='Amon-Ra St. Brown']; TM={**{k:v['team'] for k,v in U.items()},'Lions':'DET','Giants':'NYG','Jake Bates':'DET','Ben Sauls':'NYG'}; PO={**{k:v['pos'] for k,v in U.items()},'Lions':'DST','Giants':'DST','Jake Bates':'K','Ben Sauls':'K'}
    P=pd.DataFrame([dict(Name=n,Pos=PO[n],Team=TM[n],Opponent='NYG' if TM[n]=='DET' else 'DET',Salary=S[n][0],Ver=S[n][1],Own=o[n][0],CptOwn=o[n][1]) for n in order]); return G,U,order,P
if __name__=='__main__':
    from drivesim import drive_sim
    for a in(True,False):
        G,U,order,P=load(a); X,I=drive_sim(G,U,order,40000,3); m=I['pts']['DET']-I['pts']['NYG']; print('ARSB',a,'DET',I['pts']['DET'].mean().round(1),'NYG',I['pts']['NYG'].mean().round(1),'DETwin',(m>0).mean().round(2),'passY',I['DET']['py'].mean().round(0),I['NYG']['py'].mean().round(0),'own sum',P.Own.sum(),P.CptOwn.sum())
        for i,n in enumerate(order): print(f'{n:20s} {X[:,i].mean():5.1f} med {np.median(X[:,i]):5.1f} p90 {np.percentile(X[:,i],90):5.1f} p99 {np.percentile(X[:,i],99):5.1f}  top {(X.argmax(1)==i).mean()*100:4.1f}%')
