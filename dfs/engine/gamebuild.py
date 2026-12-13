"""Build N lineups using ONLY players from chosen teams (e.g. the two highest-total games), optimized with the
portfolio objective (dup-aware, sim set A) and graded out-of-sample on B/C.
Usage: python3 gamebuild.py <week> <npz> TEAMS(comma) N out.csv [--lock "Name+Name"] [--seed-lineup "n1,n2,...;n1,..."]"""
import os, sys, itertools, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from portfolio import Port
W, npz, teams, n, out = sys.argv[1], sys.argv[2], set(sys.argv[3].split(",")), int(sys.argv[4]), sys.argv[5]
lock = sys.argv[sys.argv.index("--lock") + 1].split("+") if "--lock" in sys.argv else []
P = Port(W, npz); keep = P.pool.Team.isin(teams).to_numpy(); P.sal = np.where(keep, P.sal, 1e9)
cands = [list(c) for c in P.C if all(keep[i] for i in c)]
print(f"{keep.sum()} players in {sorted(teams)} · {len(cands)} existing in-game candidates")
seeds = [[P.ix[x] for x in s.split(",")] for s in sys.argv[sys.argv.index("--seed-lineup") + 1].split(";")] if "--seed-lineup" in sys.argv else []
pool = seeds + cands
lk = {P.ix[x] for x in lock}
best = None
for start in itertools.combinations(range(min(len(pool), 12)), n):
    Ls = [list(pool[i]) for i in start]
    if not P.ok(Ls): continue
    Ls, v = P.search(Ls, [lk & set(L) or set() for L in Ls], iters=50)
    if best is None or v > best[1]: best = (Ls, v)
Ls, v = best; g = P.grade(Ls)
print(f"A {g['A']:.1f} · B {g['B']:.1f} · C {g['C']:.1f} · mean(B,C) {(g['B']+g['C'])/2:.1f}")
rows = []
for k, L in enumerate(Ls, 1):
    s = P.single("B", L); print(f"\nL{k} ${int(P.sal[L].sum()):,} · proj {P.pool.Proj.iloc[L].sum():.1f} · top-3 {s[P.places[0]]*1e4:.2f}/10k")
    for i in sorted(L, key=lambda i: ["QB", "RB", "WR", "TE", "DST"].index(P.pos[i])):
        r = P.pool.iloc[i]; print(f"   {r.Pos:4s} {r.Name:22s} {r.Team:4s} ${r.Salary:,} proj {r.Proj:5.1f} own {r.Own:4.1f}%"); rows.append((k, r.Name))
pd.DataFrame(rows, columns=["Lineup", "Name"]).to_csv(out, index=False)
