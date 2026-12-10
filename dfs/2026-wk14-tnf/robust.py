"""Wk14 TNF MIN@NE showdown. Scenario weights from Vegas (MIN -4.5, 39.5). Salary/ownership perturbation per seed.
python3 robust.py <seed>  -> rb_<seed>.csv (p1 = wins/10k dup-split, pt = top-0.1% %)"""
import sys, numpy as np, pandas as pd; sys.path.insert(0, "../engine")
import sim; sim.QBRUN = set()
from sim import simulate; from showdown import solve; from field import sample_field, win_prob
seed = int(sys.argv[1]); rng = np.random.default_rng(seed)
P0 = pd.read_csv("pool.csv"); P = P0.copy(); est = P.SalEst == 1
P.loc[est, "Salary"] = (P.Salary[est] + rng.choice([-400, -200, 0, 200, 400], est.sum())).clip(lower=1000).round(-2)
for c in ["Own", "CptOwn"]: P[c] = P[c] * np.exp(rng.normal(0, 0.3, len(P)))
SC = {"base": {},
 "min_control": {"Aaron Jones Sr.": 15.0, "Jordan Mason": 13.5, "Vikings": 12.0, "Will Reichard": 10.0, "Tommy DeVito": 10.0,
                 "Rhamondre Stevenson": 11.5, "Mack Hollins": 7.5, "Justin Jefferson": 18.0},
 "ne_upset": {"Rhamondre Stevenson": 21.0, "Tommy DeVito": 16.5, "Patriots": 9.5, "Andy Borregales": 8.5, "Eli Raridon": 8.5,
              "Kirk Cousins": 13.0, "Vikings": 5.0, "Aaron Jones Sr.": 8.0, "Jordan Mason": 7.5},
 "shootout": {"Kirk Cousins": 21.0, "Justin Jefferson": 24.0, "T.J. Hockenson": 14.0, "Tommy DeVito": 17.5, "Mack Hollins": 12.5,
              "DeMario Douglas": 11.5, "Jordan Addison": 11.5, "Vikings": 4.5, "Patriots": 3.0}}
W = {"base": 0.35, "min_control": 0.30, "ne_upset": 0.20, "shootout": 0.15}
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
K = (ix["Justin Jefferson"], tuple(sorted(ix[n] for n in ["Kirk Cousins", "Tai Felton", "Aaron Jones Sr.", "Jordan Mason", "Eli Raridon"])))
C = sorted(C | {K}); p1 = np.zeros(len(C)); dup = np.zeros(len(C)); pt = np.zeros(len(C))
for U, cnt, F in fields:
    for k, S in sims.items():
        r = win_prob(S, U, cnt, C); p1 += W[k] * r[0] / 3; pt += W[k] * r[1] / 3
        if k == "base": dup += r[2] / 3
rows = [dict(key=P.Name[c] + " | " + ", ".join(sorted(P.Name[list(f)])), p1=p1[j] * 1e4, pt=pt[j] * 100, dup=dup[j],
             sal=int(1.5 * P0.Salary[c] + P0.Salary[list(f)].sum())) for j, (c, f) in enumerate(C)]
pd.DataFrame(rows).to_csv(f"rb_{seed}.csv", index=False); print("done", seed)
