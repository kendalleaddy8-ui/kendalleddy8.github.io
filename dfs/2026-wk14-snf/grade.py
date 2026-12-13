"""Fresh-world grade of a shortlist of lineups (union of each seed's top 12 + Kendall's) on unperturbed pool.
python3 grade.py <seed>"""
import sys, glob, os, numpy as np, pandas as pd; sys.path.insert(0, "../engine")
import sim; sim.QBRUN = set()
from sim import simulate; from field import sample_field, win_prob
seed = int(sys.argv[1]); P0 = pd.read_csv(os.environ.get("POOL", "pool.csv")); P = P0.copy(); ix = {n: i for i, n in enumerate(P.Name)}
src = open("robust.py").read(); exec("SC = {" + src.split("SC = {")[1].split("fields =")[0])
import json
W = json.loads(os.environ["WJ"]) if os.environ.get("WJ") else W
keys = set()
for f in glob.glob("rb_*.csv"): keys |= set(pd.read_csv(f).nlargest(12, "p1").key)
import os
keys |= set(k for k in os.environ.get("XK","").split(";") if k)
keys.add("Matthew Golden | Christian Watson, Josh Allen, Josh Jacobs, Keon Coleman, Ty Johnson")
C = []
for k in keys:
    c, fl = k.split(" | "); f = tuple(sorted(ix[n] for n in fl.split(", ")))
    if 1.5 * P.Salary[ix[c]] + P.Salary[list(f)].sum() <= 50000: C.append((ix[c], f))
p1 = np.zeros(len(C)); pt = np.zeros(len(C)); sc = {k: np.zeros(len(C)) for k in SC}
fields = [sample_field(P, 60000, seed=seed * 31 + s) for s in range(3)]
for k, ch in SC.items():
    Q = P.copy(); Q["Proj"] = [ch.get(n, p) for n, p in zip(Q.Name, Q.Proj)]; S = simulate(Q, 15000, seed=seed * 977 + len(k))
    for U, cnt, F in fields:
        r = win_prob(S, U, cnt, C); p1 += W[k] * r[0] / 3; pt += W[k] * r[1] / 3; sc[k] += r[0] / 3
rows = [dict(key=P.Name[c] + " | " + ", ".join(sorted(P.Name[list(f)])), p1=p1[j] * 1e4, pt=pt[j] * 100,
             **{k: v[j] * 1e4 for k, v in sc.items()}) for j, (c, f) in enumerate(C)]
pd.DataFrame(rows).sort_values("p1", ascending=False).to_csv(os.environ.get("OUT","fg")+f"_{seed}.csv", index=False); print("done", seed, len(C))
