"""Wk14 MNF PIT@JAX showdown. Scenario weights from Vegas (JAX -6.5, 38.5). Salary/ownership perturbation per seed.
python3 robust.py <seed>  -> rb_<seed>.csv (p1 = wins/10k dup-split, pt = top-0.1% %)"""
import sys, numpy as np, pandas as pd; sys.path.insert(0, "../engine")
import sim; sim.QBRUN = set()
from sim import simulate; from showdown import solve; from field import sample_field, win_prob
seed = int(sys.argv[1]); rng = np.random.default_rng(seed)
P0 = pd.read_csv("pool.csv"); P = P0.copy(); est = P.SalEst == 1
P.loc[est, "Salary"] = (P.Salary[est] + rng.choice([-400, -200, 0, 200, 400], est.sum())).clip(lower=1000).round(-2)
for c in ["Own", "CptOwn"]: P[c] = P[c] * np.exp(rng.normal(0, 0.3, len(P)))
SC = {"base": {},
 "jax_control": {"Bhayshul Tuten": 18.0, "Trevor Lawrence": 19.0, "Jaguars": 13.0, "Cam Little": 10.0, "Jakobi Meyers": 13.0,
                 "Brenton Strange": 10.0, "Mason Rudolph": 6.0, "Jaylen Warren": 8.0, "DK Metcalf": 7.0, "Steelers": 3.0, "J.K. Dobbins": 6.0},
 "pit_upset": {"Mason Rudolph": 15.0, "Jaylen Warren": 18.0, "DK Metcalf": 15.0, "Pat Freiermuth": 9.0, "Chris Boswell": 10.0,
               "Steelers": 10.0, "Trevor Lawrence": 12.0, "Bhayshul Tuten": 8.0, "Jaguars": 4.0, "Rico Dowdle": 8.0},
 "low_slog": {"Jaguars": 9.0, "Steelers": 8.0, "Cam Little": 10.0, "Chris Boswell": 9.0, "Trevor Lawrence": 12.0, "Mason Rudolph": 7.0,
              "Bhayshul Tuten": 13.0, "Jaylen Warren": 10.0, "Jakobi Meyers": 8.0, "DK Metcalf": 6.0, "Josh Cameron": 5.5}}
W = {"base": 0.35, "jax_control": 0.35, "pit_upset": 0.15, "low_slog": 0.15}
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
C = sorted(C)
C = sorted(C); p1 = np.zeros(len(C)); dup = np.zeros(len(C)); pt = np.zeros(len(C))
for U, cnt, F in fields:
    for k, S in sims.items():
        r = win_prob(S, U, cnt, C); p1 += W[k] * r[0] / 3; pt += W[k] * r[1] / 3
        if k == "base": dup += r[2] / 3
rows = [dict(key=P.Name[c] + " | " + ", ".join(sorted(P.Name[list(f)])), p1=p1[j] * 1e4, pt=pt[j] * 100, dup=dup[j],
             sal=int(1.5 * P0.Salary[c] + P0.Salary[list(f)].sum())) for j, (c, f) in enumerate(C)]
pd.DataFrame(rows).to_csv(f"rb_{seed}.csv", index=False); print("done", seed)
