"""QB-in-portfolio test: for each QB, force him into one slot of the chosen set, re-optimize that slot (others fixed),
and report the set's out-of-sample value (mean of sim sets B,C) vs the unforced pick.
Usage: python3 qbslot.py <week> <npz> <lineups.csv> "QB1,QB2,..." [--with "Name+Name"]"""
import os, sys, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from portfolio import Port
W, npz, lf, qbs = sys.argv[1:5]; extra = sys.argv[sys.argv.index("--with") + 1].split("+") if "--with" in sys.argv else []
P = Port(W, npz); D = pd.read_csv(lf); base = [[P.ix[n] for n in d.Name] for _, d in D.groupby("Lineup")]
g0 = P.grade(base); ref = (g0["B"] + g0["C"]) / 2; print(f"unforced set: A {g0['A']:.1f} B {g0['B']:.1f} C {g0['C']:.1f} · mean(B,C) {ref:.1f}")
out = []
for q in [x.strip() for x in qbs.split(",")]:
    lk = {P.ix[q]} | {P.ix[e] for e in extra if e in P.ix}
    best = None
    for j in range(len(base)):
        pc = [c for c in P.C if lk <= set(c)]
        if not pc: print(q, "no candidates"); break
        sc = sorted(pc, key=lambda c: -P.obj("A", [list(c) if r == j else base[r] for r in range(len(base))]))[:5]
        for c in sc:
            trial = [list(c) if r == j else list(base[r]) for r in range(len(base))]
            if not P.ok(trial): continue
            Ls, _ = P.search(trial, [lk if r == j else set(base[r]) for r in range(len(base))], iters=40)
            g = P.grade(Ls); v = (g["B"] + g["C"]) / 2
            if best is None or v > best[0]: best = (v, j, Ls[j], g)
    if best:
        v, j, L, g = best; out.append((q, v))
        print(f"\n{q:20s} slot L{j+1} · mean(B,C) {v:6.1f} ({v/ref:.0%} of unforced) · A {g['A']:.1f}")
        print("   " + " · ".join(f"{P.pos[i]} {P.names[i]}" for i in L) + f" · ${int(P.sal[L].sum())}")
print("\nRANK:", " > ".join(f"{q} {v:.0f}" for q, v in sorted(out, key=lambda x: -x[1])))
