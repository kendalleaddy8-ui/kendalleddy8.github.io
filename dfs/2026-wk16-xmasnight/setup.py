import sys, numpy as np, pandas as pd
sys.path.insert(0,'/home/user/kendalleddy8.github.io/dfs/engine')
G={'SEA':dict(td=2.12,fg=1.80,to=1.25,sk=2.3,qbrush=12.5,k='Jason Myers',dst='Seahawks'),
   'LAR':dict(td=1.72,fg=1.62,to=1.45,sk=2.4,qbrush=5,k='Brandon McManus',dst='Rams')}
u=lambda t,p,rec,yds,td,car=0,ypc=4,prush=0,shape=1.2: dict(team=t,pos=p,rec=rec,ypr=yds/max(rec,.1),td=td,car=car,ypc=ypc,prush=prush,shape=shape)
U={'Jaxon Smith-Njigba':u('SEA','WR',7.0,104,.66),'AJ Barner':u('SEA','TE',2.6,27,.36,prush=.35),'Cooper Kupp':u('SEA','WR',2.8,30,.23),'Emanuel Wilson':u('SEA','RB',1.6,13,.44,12.3,4.35,.88),
 'Joe Mixon':u('SEA','RB',1.0,7,.24,9.0,3.95,.92),'Rashid Shaheed':u('SEA','WR',1.3,16,.09),'SEAoth':u('SEA','WR',1.8,20,.14),'Sam Darnold':u('SEA','QB',0,0,.11,prush=1),
 'Blake Corum':u('LAR','RB',1.7,11,.55,18.3,4.3,.90),'Kyren Williams':u('LAR','RB',2.6,16,.27,6.3,4.1,.6),'Colby Parkinson':u('LAR','TE',3.8,36.5,.20),'Tyler Higbee':u('LAR','TE',2.9,33.5,.18),
 'Konata Mumpfield':u('LAR','WR',3.5,49,.22),'Tutu Atwell':u('LAR','WR',1.2,16,.07),'LARoth':u('LAR','WR',2.6,30,.20),'Matthew Stafford':u('LAR','QB',0,0,.03,prush=1)}
# FLEX price; ver=1 confirmed by DraftKings' own pages or Kendall's screenshot, ver=0 = my guess, used ONLY to fill the simulated field
S={'Jaxon Smith-Njigba':(12000,1),'Blake Corum':(10200,1),'Sam Darnold':(9800,1),'Matthew Stafford':(9400,1),'Emanuel Wilson':(8600,1),'Kyren Williams':(7200,1),'Seahawks':(5400,1),'Jason Myers':(5000,1),
 'Colby Parkinson':(4000,1),'Rams':(3800,1),'Konata Mumpfield':(6400,0),'AJ Barner':(5200,0),'Tyler Higbee':(4800,0),'Brandon McManus':(4800,0),'Cooper Kupp':(5600,0),'Joe Mixon':(6600,0),'Rashid Shaheed':(2200,0),'Tutu Atwell':(1400,0)}
POS={**{k:v['pos'] for k,v in U.items()},'Seahawks':'DST','Rams':'DST','Jason Myers':'K','Brandon McManus':'K'}
TM={**{k:v['team'] for k,v in U.items()},'Seahawks':'SEA','Rams':'LAR','Jason Myers':'SEA','Brandon McManus':'LAR'}
# total% and captain% ownership estimates (expert surveys: JSN captain consensus, then Wilson / Corum / Myers; Parkinson the cheap-captain talk)
OWN={'Jaxon Smith-Njigba':(74,34),'Blake Corum':(50,12),'Sam Darnold':(38,6),'Matthew Stafford':(24,3),'Emanuel Wilson':(42,10),'Kyren Williams':(20,2.5),'Seahawks':(48,7),'Jason Myers':(42,3.5),'Colby Parkinson':(55,7),
 'Rams':(26,2.5),'Konata Mumpfield':(38,4),'AJ Barner':(34,2.5),'Tyler Higbee':(26,2),'Brandon McManus':(26,1.5),'Cooper Kupp':(19,1),'Joe Mixon':(18,2),'Rashid Shaheed':(9,.4),'Tutu Atwell':(9,.3)}
order=list(S); P=pd.DataFrame([dict(Name=n,Pos=POS[n],Team=TM[n],Opponent='LAR' if TM[n]=='SEA' else 'SEA',Salary=S[n][0],Ver=S[n][1],Own=OWN[n][0],CptOwn=OWN[n][1]) for n in order])
