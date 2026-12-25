import pickle,sys,pandas as pd,numpy as np
d=pd.DataFrame(pickle.load(open(sys.argv[1]+'/pbp/plays.pkl','rb'))); d['c']=d.c.fillna(False).astype(bool); d['deep']=d.deep.fillna(False).astype(bool); pd.set_option('display.width',220)
T=['GB','CHI','BUF','DEN','LAR','SEA']; d['drop']=d.k.isin(['pass','sack','scr'])
print('OFFENSE (wk 11-16)'); o=[]
for t in T:
    x=d[(d.off==t)&(d.wk>5)]; n=x[(x.mg.abs()<=8)&(x.per<4)]; e=n[n.dn<=2]
    o.append(dict(t=t,g=x.wk.nunique(),plays=len(x)/x.wk.nunique(),drop=x['drop'].mean(),neutral12=e['drop'].mean(),lead9=x[x.mg>=9]['drop'].mean(),trail9=x[x.mg<=-9]['drop'].mean(),rz=x[x.dist<=20]['drop'].mean(),in5=x[x.dist<=5]['drop'].mean(),n5=(x.dist<=5).sum(),nohud=x.nh.mean(),deep=x[x.k=='pass'].deep.mean(),ypp=x.yds.mean(),ypr=x[x.k=='run'].yds.mean(),ypd=x[x['drop']].yds.mean()))
print(pd.DataFrame(o).round(2).to_string(index=False))
print('\nDEFENSE allowed'); o=[]
for t in T:
    x=d[(d.de==t)&(d.wk>5)]; p=x[x.k=='pass']
    o.append(dict(t=t,plays=len(x)/x.wk.nunique(),drop=x['drop'].mean(),ypr=x[x.k=='run'].yds.mean(),ypd=x[x['drop']].yds.mean(),cmp=p.c.mean(),deepcmp=p[p.deep].c.mean(),deep=p.deep.mean(),sack=(x.k=='sack').sum()/x['drop'].sum(),rztd=x[(x.dist<=20)].td.sum()/max(1,(x.dist<=20).sum()),expl=((x.yds>=20)).mean(),runTD=(x.td&(x.k=='run')).sum(),passTD=(x.td&(x.k=='pass')).sum()))
print(pd.DataFrame(o).round(2).to_string(index=False))
for t in T:
    x=d[(d.off==t)&(d.wk>5)]; G=x.wk.nunique(); tg=x[(x.k=='pass')&x.w.notna()]; ru=x[x.k.isin(['run','scr'])]; W=sorted(x.wk.unique()); r=[]
    for w in set(tg.w)|set(ru.w.dropna()):
        a=tg[tg.w==w]; b=ru[ru.w==w]
        r.append(dict(w=w,ru=len(b),ryd=b.yds.sum(),tgtC=int(a.c.sum()),tgt=len(a),yd=a[a.c].yds.sum(),deep=int(a.deep.sum()),rzR=(b.dist<=20).sum(),rzT=(a.dist<=20).sum(),r5=(b.dist<=5).sum(),t10=(a.dist<=10).sum(),td=int(a.td.sum()+b.td.sum()),lead=((b.mg>=9).sum()+(a.mg>=9).sum()),trail=((b.mg<=-9).sum()+(a.mg<=-9).sum()),third=int((a.dn==3).sum()),byWk='/'.join(f"{(b.wk==k).sum()}+{(a.wk==k).sum()}" for k in W)))
    r=pd.DataFrame(r); r=r[(r.ru+r.tgt)>=5].sort_values(['tgt','ru'],ascending=False); print(f'\n{t} weeks {W} (byWk = rush+tgt)'); print(r.to_string(index=False))
