"""Upgrade a user's lineup set with at most K swaps (greedy, portfolio objective on sim set A, graded on B/C),
and test forcing a QB into each lineup. Usage: python3 kfix.py <week> <npz> <set.csv> K [--force-qb NAME]"""
import os, sys, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from portfolio import Port
W, npz, f, K = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]); fq = sys.argv[sys.argv.index("--force-qb") + 1] if "--force-qb" in sys.argv else None
P = Port(W, npz); D = pd.read_csv(f); Ls = [[P.ix[n] for n in d.Name] for _, d in D.groupby("Lineup")]
if os.environ.get("KF_RULES") != "1": P.ok = lambda Ls: True  # KF_RULES=1 keeps house rules · user's own set: skip our house style rules (stack/bring-back); DK salary/slots still enforced by search
show = lambda L: " · ".join(P.names[i] for i in L) + f" (${int(P.sal[L].sum()):,})"
g = P.grade(Ls); print(f"AS-IS  A {g['A']:.1f} B {g['B']:.1f} C {g['C']:.1f} · mean(B,C) {(g['B']+g['C'])/2:.1f}")
def run(start, locks, tag):
    L2, v = P.search([list(x) for x in start], locks, iters=K); g = P.grade(L2)
    print(f"\n{tag}: A {g['A']:.1f} B {g['B']:.1f} C {g['C']:.1f} · mean(B,C) {(g['B']+g['C'])/2:.1f}")
    for k, (a, b) in enumerate(zip(start, L2), 1):
        out = [P.names[i] for i in a if i not in b]; inn = [P.names[i] for i in b if i not in a]
        print(f"  L{k}: {show(b)}")
        print(f"     " + (f"OUT {', '.join(out)} -> IN {', '.join(inn)}" if out else "no change") + f" · ${int(P.sal[b].sum()):,}")
    return L2
if not fq: run(Ls, [set() for _ in Ls], f"BEST {K} SWAPS")
if fq:
    q = P.ix[fq]
    for j in [int(x) for x in os.environ.get("KF_SLOTS", "0,1,2").split(",")]:
        st = [list(x) for x in Ls]; old = [i for i in st[j] if P.pos[i] == "QB"][0]; st[j][st[j].index(old)] = q
        if P.sal[st[j]].sum() > 50000:  # salary fix: best single swap (obj A) that gets under the cap
            from validate import slots_ok
            best = None
            for pi, old2 in enumerate(st[j]):
                if old2 == q: continue
                grp = ["DST"] if P.pos[old2] == "DST" else ["RB", "WR", "TE"]
                room = 50000 - (P.sal[st[j]].sum() - P.sal[old2])
                for c in np.where((P.sal <= room) & np.isin(P.pos, grp))[0]:
                    if c in st[j]: continue
                    tr = list(st[j]); tr[pi] = c
                    if not slots_ok(list(P.pos[tr])): continue
                    v = P.obj("A", [tr if r == j else st[r] for r in range(len(st))])
                    if best is None or v > best[0]: best = (v, tr)
            st[j] = best[1]
        run(st, [{q} if r == j else set() for r in range(len(Ls))], f"{fq} in L{j+1} (+{K} swaps)")
