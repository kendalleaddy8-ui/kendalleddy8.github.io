import re,json
src=open('/tmp/claude-0/s/635137505604/scratchpad/sun/live.py').read(); exec(src[:src.index("print(json.dumps(st))")])
print(json.dumps(st))
def dst(ab):
    for t in st:
        sc=dict(st[t][1])
        if ab in sc:
            h=open(f'{R}web4/b{t}/p.html',encoding='utf8',errors='ignore').read(); g=json.loads(re.search(r"window\['__espnfitt__'\]\s*=\s*(\{.*?\});?\s*</script>",h,re.S).group(1))['page']['content']['gamepackage']
            pa=[int(v) for k,v in sc.items() if k!=ab][0]; o=dict(sk=0,int=0,fr=0,td=0)
            for i,tm in enumerate(g['bxscr']):
                me=(tm.get('tm') or {}).get('abbrev')==ab
                for c in tm['stats']:
                    k=c.get('keys'); 
                    for a in c.get('athlts',[]):
                        d=dict(zip(k,a['stats']))
                        if me and c['type']=='defensive': o['sk']+=float(d.get('sacks',0)); o['td']+=float(d.get('defensiveTouchdowns',0))
                        if me and c['type']=='interceptions': o['int']+=float(d.get('interceptions',0))
                        if not me and c['type']=='fumbles': o['fr']+=float(d.get('fumblesLost',0))
                        if me and c['type'] in('kickReturns','puntReturns'): o['td']+=sum(float(v) for q,v in d.items() if 'Touchdown' in q)
            b=10 if pa==0 else 7 if pa<=6 else 4 if pa<=13 else 1 if pa<=20 else 0 if pa<=27 else -1 if pa<=34 else -4
            return round(o['sk']+2*(o['int']+o['fr'])+6*o['td']+b,1),pa,o
D={'Falcons':'ATL','Panthers':'CAR','Dolphins':'MIA','Chargers':'LAC','Browns':'CLE','Cardinals':'ARI'}
for n,a in D.items(): print(n,dst(a))
L={'A-Herbert':"Justin Herbert,Tony Pollard,Rhamondre Stevenson,Ladd McConkey,Quentin Johnston,Caleb Douglas,Brock Bowers,Ashton Jeanty,Falcons",'A-Geno':"Geno Smith,Chuba Hubbard,Rhamondre Stevenson,Garrett Wilson,Adonai Mitchell,Mack Hollins,Trey McBride,Ashton Jeanty,Panthers",'A-Willis':"Malik Willis,Chuba Hubbard,Ollie Gordon II,Ladd McConkey,Harrison Wallace III,Caleb Douglas,Trey McBride,Tony Pollard,Falcons",'C-Rattler':"Spencer Rattler,Rhamondre Stevenson,Sean Tucker,Chris Olave,Keenan Allen,Xavier Restrepo,Brock Bowers,Tony Pollard,Dolphins",'C-Ward':"Cam Ward,Chuba Hubbard,Ashton Jeanty,Xavier Restrepo,Denzel Boston,Harrison Wallace III,Harold Fannin Jr.,Tony Pollard,Chargers",'C-Herbert':"Justin Herbert,Chuba Hubbard,Ollie Gordon II,Ladd McConkey,Quentin Johnston,Caleb Douglas,Brock Bowers,Ashton Jeanty,Falcons",'B-Mendoza':"Fernando Mendoza,Chuba Hubbard,Tony Pollard,Keenan Allen,Caleb Douglas,Xavier Restrepo,Brock Bowers,Ashton Jeanty,Cardinals",'B-Rattler':"Spencer Rattler,Kenneth Walker III,Rhamondre Stevenson,Chris Olave,Harrison Wallace III,Reggie Virgil,Trey McBride,Brian Robinson Jr.,Falcons",'BeckFix':"Carson Beck,Chuba Hubbard,Tony Pollard,Kenneth Walker III,Zachariah Branch,Harrison Wallace III,Reggie Virgil,Brock Bowers,Browns",'YOU1':"Spencer Rattler,Chuba Hubbard,Ashton Jeanty,Emeka Egbuka,Jordyn Tyson,Harrison Wallace III,Harold Fannin Jr.,Tony Pollard,Chargers",'YOU2':"Spencer Rattler,Chuba Hubbard,Sean Tucker,Chris Olave,Xavier Restrepo,John Metchie III,Brock Bowers,Tony Pollard,Dolphins",'YOU3':"Carson Beck,Chuba Hubbard,Sean Tucker,Tetairoa McMillan,Zachariah Branch,Derius Davis,Brock Bowers,Kenneth Walker III,Browns"}
for k,v in L.items():
    x=[(n,dst(D[n])[0] if n in D else pts(n)) for n in v.split(',')]; print(k,round(sum(p or 0 for _,p in x),1),x)
import csv
P0={r['Name']:r for r in csv.DictReader(open('/home/user/kendalleddy8.github.io/dfs/2026-wk16/pool_run.csv'))}
print(sorted([(pts(n) or 0,n,P0.get(n,{}).get('Salary'),P0.get(n,{}).get('Proj')) for n in P],reverse=True)[:28])
