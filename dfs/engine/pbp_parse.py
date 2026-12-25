import re,json,sys,glob,collections as C,pickle
X=sys.argv[1]; R=[]
for f in sorted(glob.glob(X+'/pbp/p_*.html')):
    wk=int(f.split('p_')[-1].split('_')[0]); o=json.loads(re.search(r"__espnfitt__'\]=(\{.*?\});</script>",open(f,errors='ignore').read(),re.S).group(1)); g=o['page']['content']['gamepackage']['pbp']['allPlaysData']
    pa=ph=0; q=0
    dr=[(b,i) for b in g for i in b.get('items',[])]
    teams={}
    for b,i in dr: teams[i['teamName']]=1
    for b,i in dr:
        aw,hm=i['awayTeam']['name'],i['homeTeam']['name']; m=re.search(r'nfl/500/(?:scoreboard/)?(\w+)\.png',i['logo']); off=m[1].upper(); de=hm if off==aw else aw; mg=(ph-pa) if off==hm else (pa-ph)
        for p in i['plays']:
            t=p.get('playText',''); s=p.get('subtext','') or ''; d=re.match(r'(\d)\w\w & (\d+|Goal) at (?:(\w+) )?(\d+)',s)
            if not d: continue
            if 'No Play' in t or 'NO PLAY' in t or 'punts' in t or 'field goal' in t or 'kicks' in t or 'spiked' in t or 'kneel' in t: continue
            yl=int(d[4]); side=d[3] or ''; dist=(100-yl) if side==off or (side and side[:2]==off[:2]) else yl
            t0=re.split(r'\. (?:PENALTY|Penalty)',t)[0]; tu=re.sub(r'\([^)]*\)\s*','',t0); tu=re.sub(r'^.*?reported in as eligible\.\s*','',tu)
            r=dict(wk=wk,off=off,de=de,dn=int(d[1]),dist=dist,mg=mg,per=int(i.get('periodNum') or 0),q=p.get('timeLabel','')[-3:],sg='Shotgun' in t,nh='No Huddle' in t,td='TOUCHDOWN' in t and 'INTERCEPTED' not in t and 'FUMBLES' not in t,txt=t)
            y=re.search(r'for (-?\d+) yard',tu); r['yds']=int(y[1]) if y else 0
            if re.search(r' pass(es)? | pass$| pass\b',tu):
                r['k']='pass'; r['p']=(re.match(r"\s*([A-Z][\w.]*\.\s?[A-Z][\w'’\-]+)",tu) or [0,''])[1]; r['c']='incomplete' not in tu and 'INTERCEPTED' not in tu; r['deep']=' deep ' in tu
                w=re.search(r"(?:to|intended for|for) ([A-Z][\w]*\.\s?(?:St\. )?[A-Z][\w'’\-]+)",tu); r['w']=w[1].replace(' ','') if w else None; r['loc']=(re.search(r'(left|right|middle)',tu) or [0,''])[1]
            elif 'sacked' in tu: r['k']='sack'
            else:
                w=re.match(r"\s*([A-Z][\w]*\.\s?[A-Z][\w'’\-]+)",tu); r['k']='scr' if 'scrambles' in tu else 'run'; r['w']=w[1].replace(' ','') if w else None; r['dir']=(re.search(r'(left end|left tackle|left guard|up the middle|right guard|right tackle|right end)',tu) or [0,''])[1]
            R.append(r)
        pa,ph=i['awayTeam']['score'],i['homeTeam']['score']
pickle.dump(R,open(X+'/pbp/plays.pkl','wb')); print(len(R)); print(C.Counter(r['off'] for r in R)); print(sum(1 for r in R if r['k']=='pass' and not r['c'] and not r['w']),'incompletions w/o target of',sum(1 for r in R if r['k']=='pass' and not r['c']))
