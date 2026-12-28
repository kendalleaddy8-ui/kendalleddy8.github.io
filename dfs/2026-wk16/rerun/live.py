import re,json,sys,pickle,urllib.parse
R='/tmp/claude-0/s/635137505604/scratchpad/sun/'; P={}; DST={}; st={}
for t in (144,146,148,149,150,151,152,153):
    h=open(f'{R}web4/b{t}/p.html',encoding='utf8',errors='ignore').read()
    m=re.search(r"window\['__espnfitt__'\]\s*=\s*(\{.*?\});?\s*</script>",h,re.S)
    if not m: st[t]='no json'; continue
    g=json.loads(m.group(1))['page']['content']['gamepackage']; s=g.get('gmStrp',{}); st[t]=(s.get('statusDesc') or s.get('status',{}).get('det'),[(x.get('abbrev'),x.get('score')) for x in s.get('tms',[])])
    for tm in g.get('bxscr',[]):
        for c in tm.get('stats',[]):
            k=c.get('keys') or c.get('lbls'); ty=c.get('type')
            for a in c.get('athlts',[]):
                n=a['athlt'].get('dspNm'); P.setdefault(n,{})[ty]=dict(zip(k,a['stats']))
f=lambda x:float(str(x).split('/')[0].split('-')[0] or 0) if str(x) not in('--','') and not str(x).startswith('-') else (float(x) if str(x).startswith('-') and str(x)!='--' else 0)
def pts(n):
    d=P.get(n)
    if d is None: return None
    a,r,c,u=[d.get(x,{}) for x in('passing','rushing','receiving','fumbles')]
    py,ry,cy=f(a.get('passingYards',0)),f(r.get('rushingYards',0)),f(c.get('receivingYards',0))
    return round(.04*py+4*f(a.get('passingTouchdowns',0))-f(a.get('interceptions',0))+3*(py>=300)+.1*ry+6*f(r.get('rushingTouchdowns',0))+3*(ry>=100)+.1*cy+f(c.get('receptions',0))+6*f(c.get('receivingTouchdowns',0))+3*(cy>=100)-f(u.get('fumblesLost',0)),1)
print(json.dumps(st)); print('sample',P.get('Sean Tucker'),P.get('Justin Herbert'))
hi={'HIGH Herbert':"Justin Herbert,Tony Pollard,Rhamondre Stevenson,Ladd McConkey,Quentin Johnston,Caleb Douglas,Brock Bowers,Ashton Jeanty",'HIGH Geno':"Geno Smith,Chuba Hubbard,Rhamondre Stevenson,Garrett Wilson,Adonai Mitchell,Mack Hollins,Trey McBride,Ashton Jeanty",'HIGH Willis':"Malik Willis,Chuba Hubbard,Ollie Gordon II,Ladd McConkey,Harrison Wallace III,Caleb Douglas,Trey McBride,Tony Pollard",'GUT Rattler':"Spencer Rattler,Rhamondre Stevenson,Sean Tucker,Chris Olave,Keenan Allen,Xavier Restrepo,Brock Bowers,Tony Pollard",'GUT Ward':"Cam Ward,Chuba Hubbard,Ashton Jeanty,Xavier Restrepo,Denzel Boston,Harrison Wallace III,Harold Fannin Jr.,Tony Pollard",'GUT Herbert':"Justin Herbert,Chuba Hubbard,Ollie Gordon II,Ladd McConkey,Quentin Johnston,Caleb Douglas,Brock Bowers,Ashton Jeanty"}
for k,v in hi.items():
    x=[(n,pts(n)) for n in v.split(',')]; print(k,'(no DST)',round(sum(p or 0 for _,p in x),1),x)
print(sorted([(pts(n) or 0,n) for n in P],reverse=True)[:14])
