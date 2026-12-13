"""Wk14 SNF BUF@GB showdown. Scenario weights from Vegas (BUF -2.5, 50.5). Salary/ownership perturbation per seed.
python3 robust.py <seed>  -> rb_<seed>.csv (p1 = wins/10k dup-split, pt = top-0.1% %)"""
import sys, numpy as np, pandas as pd; sys.path.insert(0, "../engine")
import sim; sim.QBRUN = set()
from sim import simulate; from showdown import solve; from field import sample_field, win_prob
seed = int(sys.argv[1]); rng = np.random.default_rng(seed)
P0 = pd.read_csv("pool.csv"); P = P0.copy(); est = P.SalEst == 1
P.loc[est, "Salary"] = (P.Salary[est] + rng.choice([-400, -200, 0, 200, 400], est.sum())).clip(lower=1000).round(-2)
for c in ["Own", "CptOwn"]: P[c] = P[c] * np.exp(rng.normal(0, 0.3, len(P)))
SC = {"base": {},
 "buf_control": {"James Cook III": 25.0, "Josh Allen": 19.0, "Ty Johnson": 7.0, "Bills": 10.0, "Tyler Bass": 10.5,
                 "Jordan Love": 14.0, "Christian Watson": 11.0, "Matthew Golden": 12.0, "Josh Jacobs": 9.0, "Packers": 4.0, "Trey Smack": 6.0},
 "gb_upset": {"Jordan Love": 24.0, "Christian Watson": 21.0, "Matthew Golden": 21.0, "Tucker Kraft": 11.0, "Trey Smack": 10.0,
              "Packers": 9.5, "Josh Jacobs": 15.0, "Josh Allen": 16.0, "James Cook III": 12.0, "Bills": 4.0, "DJ Moore": 9.5},
 "shootout": {"Josh Allen": 27.0, "Jordan Love": 25.0, "Christian Watson": 20.0, "Matthew Golden": 20.0, "DJ Moore": 15.0,
              "Khalil Shakir": 13.0, "Dalton Kincaid": 12.0, "Tucker Kraft": 11.0, "James Cook III": 20.0, "Josh Jacobs": 16.0,
              "Bills": 3.0, "Packers": 3.0}}
W = {"base": 0.35, "buf_control": 0.25, "gb_upset": 0.20, "shootout": 0.20}
fields = [sample_field(P, 60000, seed=seed * 10 + s) for s in range(3)]
sims, C = {}, set()
for k, ch in SC.items():
    Q = P.copy(); Q["Proj"] = [ch.get(n, p) for n, p in zip(Q.Name, Q.Proj)]; S = simulate(Q, 10000, seed=seed * 100 + len(k)); sims[k] = S
    for j in np.random.default_rng(seed + len(k)).choice(len(S), 150, replace=False):
        lu = solve(Q, 0.6 * S[j] + 0.4 * Q.Proj.values)
        if lu: C.add(lu)
    for i in range(len(Q)):
        lu = solve(Q, Q.Proj.values, lock_cpt=i)
        if lu: C.add(lu)
ix = {n: i for i, n in enumerate(P.Name)}
K = (ix["Matthew Golden"], tuple(sorted(ix[n] for n in ["Josh Allen", "Keon Coleman", "Josh Jacobs", "Ty Johnson", "Christian Watson"])))
C = sorted(C | {K}); p1 = np.zeros(len(C)); dup = np.zeros(len(C)); pt = np.zeros(len(C))
for U, cnt, F in fields:
    for k, S in sims.items():
        r = win_prob(S, U, cnt, C); p1 += W[k] * r[0] / 3; pt += W[k] * r[1] / 3
        if k == "base": dup += r[2] / 3
rows = [dict(key=P.Name[c] + " | " + ", ".join(sorted(P.Name[list(f)])), p1=p1[j] * 1e4, pt=pt[j] * 100, dup=dup[j],
             sal=int(1.5 * P0.Salary[c] + P0.Salary[list(f)].sum())) for j, (c, f) in enumerate(C)]
pd.DataFrame(rows).to_csv(f"rb_{seed}.csv", index=False); print("done", seed)
