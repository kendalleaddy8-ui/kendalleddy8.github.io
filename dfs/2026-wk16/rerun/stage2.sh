. $1/env.sh; cd /home/user/kendalleddy8.github.io/dfs/engine
DFS_TEAMCAP=4 python3 run_week.py ../2026-wk16 --n 3 --target 200 --cands 260 --shared 4 --min-base 3.5 --qbs "Fernando Mendoza,Cam Ward,Spencer Rattler,Brock Purdy,Justin Herbert,Patrick Mahomes,Bryce Young,Baker Mayfield,Shedeur Sanders,Malik Willis,Geno Smith,Will Howard" --tag run > $1/run2.log 2>&1
python3 - <<'P'
import pandas as pd
W='../2026-wk16/'; S='/tmp/claude-0/s/635137505604/scratchpad/sun/wkchalk/'
p,C=pd.read_pickle(W+'cands_run.pkl'); p=p.copy(); o=dict(zip(*[pd.read_csv(W+'overrides.csv')[c] for c in('Name','Own')]))
m=[1.07 if o.get(n,0)>=20 else 1.03 if o.get(n,0)>=14 else .97 if q!='DST' else 1.0 for n,q in zip(p.Name,p.Pos)]; p['Proj']=(p.Proj*m).round(2); pd.to_pickle((p,C),S+'cands_run.pkl')
print(p[p.Name.isin(['Jaylen Warren','Malik Willis','Shedeur Sanders','Will Howard'])][['Name','Proj']])
P
cp ../2026-wk16/{overrides.csv,props.csv,scripts.json} $1/wkchalk/
for d in A B C CHA CHB CHC MA MB MC; do mkdir -p $1/n$d; rm -f $1/n$d/*; done
$1/build.sh nA 101 7 9000; $1/buildch.sh nCHA 131 4 9000; ln -sf $1/nA/w* $1/nCHA/w* $1/nMA/; echo SEARCHREADY; $1/build.sh nB 111 7 9000; $1/buildch.sh nCHB 141 4 9000; ln -sf $1/nB/w* $1/nCHB/w* $1/nMB/; echo STAGE1DONE
