import sys; sys.path.insert(0,'/tmp/claude-0/s/635137505604/scratchpad/sun'); from common import *
d=sys.argv[1]; J=Judge(W,R+d); ix=J.ix; L,O,nm=pickle.load(open(R+'z_pooled.pkl','rb'))
v=lambda x:(60*(x>=J.T[0])+15*(x>=J.T[1])+4*(x>=J.T[2])).astype(np.float32)
base=["Spencer Rattler","Sean Tucker","Chris Olave","Xavier Restrepo","Dolphins"]
A={'asis':base+["Chuba Hubbard","John Metchie III","Brock Bowers","Tony Pollard"],'Stev+Allen':base+["Rhamondre Stevenson","Keenan Allen","Brock Bowers","Tony Pollard"],'Jeanty+Wallace':base+["Ashton Jeanty","Harrison Wallace III","Brock Bowers","Tony Pollard"],'Jeanty+Hollins':base+["Chuba Hubbard","Ashton Jeanty","Mack Hollins","Brock Bowers"],'Stev+Ayomanor':base+["Rhamondre Stevenson","Elic Ayomanor","Brock Bowers","Tony Pollard"],'Branch':base+["Chuba Hubbard","Zachariah Branch","Brock Bowers","Tony Pollard"]}
B={'asis':["Cam Ward","Chuba Hubbard","Ashton Jeanty","Tre Tucker","Reggie Virgil","Harrison Wallace III","Harold Fannin Jr.","Tony Pollard","Chargers"],'fix':["Cam Ward","Chuba Hubbard","Ashton Jeanty","Denzel Boston","Xavier Restrepo","Harrison Wallace III","Harold Fannin Jr.","Tony Pollard","Chargers"]}
C={k:[nm[i] for i in L[k]] for k in('JustinHerbert#10','JustinHerbert#1','FernandoMendoza#8')}
h={}
for g,M in(('A',A),('B',B),('C',C)):
    for k,l in M.items():
        x=J.hit(tuple(ix[n] for n in l))[1]; h[g,k]=v(x-1.7 if "John Metchie III" in l else x)
o={('one',)+k:float(a.mean()*1e3) for k,a in h.items()}
for a in A:
    for b in B:
        for c in C: o[a,b,c]=float(np.maximum(np.maximum(h['A',a],h['B',b]),h['C',c]).mean()*1e3)
pickle.dump((o,A,B,C),open(R+f'gt_{d}.pkl','wb'))
