import sys; sys.path.insert(0,'/tmp/claude-0/s/635137505604/scratchpad/sun'); from common import *
d=sys.argv[1]; J=Judge(W,R+d); ix=J.ix; L,O,nm=pickle.load(open(R+'z_pooled.pkl','rb'))
v=lambda x:(60*(x>=J.T[0])+15*(x>=J.T[1])+4*(x>=J.T[2])).astype(np.float32)
base=["Spencer Rattler","Sean Tucker","Chris Olave","Xavier Restrepo","Dolphins"]
A={'asis':base+["Chuba Hubbard","John Metchie III","Brock Bowers","Tony Pollard"],'Stev+Allen':base+["Rhamondre Stevenson","Keenan Allen","Brock Bowers","Tony Pollard"],'Jeanty+Wallace':base+["Ashton Jeanty","Harrison Wallace III","Brock Bowers","Tony Pollard"],'Jeanty+Hollins':base+["Chuba Hubbard","Ashton Jeanty","Mack Hollins","Brock Bowers"],'Stev+Ayomanor':base+["Rhamondre Stevenson","Elic Ayomanor","Brock Bowers","Tony Pollard"],'Branch':base+["Chuba Hubbard","Zachariah Branch","Brock Bowers","Tony Pollard"]}
B={'asis':["Cam Ward","Chuba Hubbard","Ashton Jeanty","Tre Tucker","Reggie Virgil","Harrison Wallace III","Harold Fannin Jr.","Tony Pollard","Chargers"],'fix':["Cam Ward","Chuba Hubbard","Ashton Jeanty","Denzel Boston","Xavier Restrepo","Harrison Wallace III","Harold Fannin Jr.","Tony Pollard","Chargers"]}
C={k:[nm[i] for i in L[k]] for k in('JustinHerbert#10','JustinHerbert#1','FernandoMendoza#8')}
M={'Rat':A['Stev+Allen'],'Ward':B['fix'],'Herb1':C['JustinHerbert#1'],'Herb10':C['JustinHerbert#10'],'BeckGut':["Carson Beck","Chuba Hubbard","Sean Tucker","Zachariah Branch","Tetairoa McMillan","Brock Bowers","Kenneth Walker III","Browns"],'BeckFix':["Carson Beck","Chuba Hubbard","Tony Pollard","Kenneth Walker III","Zachariah Branch","Harrison Wallace III","Reggie Virgil","Brock Bowers","Browns"]}
h={k:v(J.hit(tuple(ix[n] for n in l))[1]+(3 if len(l)==8 else 0)) for k,l in M.items()}
o={t:float(np.maximum.reduce([h[k] for k in t]).mean()*1e3) for r in (1,3) for t in itertools.combinations(M,r)}
pickle.dump((o,M),open(R+f'gu_{d}.pkl','wb'))
