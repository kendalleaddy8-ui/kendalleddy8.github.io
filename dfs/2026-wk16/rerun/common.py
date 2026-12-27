import sys,os,time,glob,pickle,itertools,numpy as np,pandas as pd
sys.path.insert(0,'/home/user/kendalleddy8.github.io/dfs/engine'); from robust import Judge,climb
from collections import Counter
R='/tmp/claude-0/s/635137505604/scratchpad/sun/'; W='/home/user/kendalleddy8.github.io/dfs/2026-wk16'
def judge(d,bans=(),split=None):
    J=Judge(W,R+d,split); opp=J.pool.Opponent.values; b0=J.legal; J.team=J.team; ban={J.ix[x] for x in bans if x in J.ix}
    pc=np.isin(J.pos,['WR','TE'])
    def legal(L,r=0):
        if ban&set(L) or not b0(L,0): return False
        L=list(L); q=[i for i in L if J.pos[i]=='QB'][0]; d_=[i for i in L if J.pos[i]=='DST'][0]
        if opp[d_]==J.team[q]: return False
        return any(J.team[i]==J.team[q] and pc[i] for i in L) and any(J.team[i]==opp[q] and J.pos[i]!='DST' for i in L)
    J.legal=legal; return J
