"""Week 13 4pm slate (WAS@TEN, MIA@DEN, PHI@ARI, BUF@NE, CAR@MIN flexed to 4:25)."""
import sys, numpy as np, pandas as pd
sys.path.insert(0, "engine"); import sim
P = pd.read_csv("2026-wk13/pool_run.csv")
P = P[P.Team.isin(["WAS","TEN","MIA","DEN","PHI","ARI","BUF","NE"])].copy()
V = pd.read_csv(sys.argv[1]); M = V[V.Team.isin(["MIN","CAR"])].copy()
M["Spread"] = np.where(M.Team == "MIN", -3.5, 3.5); M["Total"] = 44.5; M["Kick"] = "4:25"
M["Proj"] = M.Base * np.where(M.Team == "MIN", 1.04, 0.98); M.loc[M.Pos == "DST", "Proj"] = M.Base + 1.5
M.loc[M.Name == "Jordan Addison", "Proj"] *= 0.9          # questionable (thumb), Felton role
M["Own"] = 2.0
P = pd.concat([P, M[P.columns.intersection(M.columns)]], ignore_index=True)
P = P[~P.Status.fillna("").str.upper().isin(["OUT","D","DOUBTFUL"])].reset_index(drop=True)
P.to_csv("2026-wk13/late/pool.csv", index=False)
sim.QBRUN = {"BUF","PHI","WAS","DEN"}
res = {}
for seed in (7, 8, 9):
    S = sim.simulate(P, 30000, seed=seed)
    C = sim.candidates(P, S, 400, seed=seed + 10, w=0.6)
    sc = np.stack([S[:, list(c)].sum(1) for c in C], 1)
    tgt = np.percentile(sc.max(1), 50)                       # elite slate-winning bar
    for j, c in enumerate(C):
        r = res.setdefault(c, [])
        r.append((np.mean(sc[:, j] >= tgt), np.percentile(sc[:, j], 99.5)))
    print("seed", seed, "cands", len(C), "target", round(tgt, 1), flush=True)
# fresh worlds grade for every candidate seen
F = sim.simulate(P, 60000, seed=2026); allC = list(res)
fs = np.stack([F[:, list(c)].sum(1) for c in allC], 1); tg = np.percentile(fs.max(1), 50)
win = (fs >= tg).mean(0); p995 = np.percentile(fs, 99.5, 0)
o = np.argsort(-win)[:8]
for r, j in enumerate(o, 1):
    L = P.iloc[list(allC[j])]
    print(f"\n#{r} P(win-bar {tg:.0f}) {win[j]*1e4:.1f}/10k  p99.5 {p995[j]:.1f}  ${L.Salary.sum()}  proj {L.Proj.sum():.1f}")
    for p in L.sort_values(["Pos","Salary"]).itertuples(): print(f"   {p.Pos:3s} {p.Name:22s} {p.Team} ${p.Salary} {p.Proj:.1f}")
# Kendall's lineup
K = ["Joe Milton III","Jonah Coleman","RJ Harvey","Jordan Addison","Justin Jefferson","DeVonta Smith","T.J. Hockenson","Courtland Sutton","Vikings"]
ki = [P.index[P.Name == n][0] for n in K]; ks = F[:, ki].sum(1)
print(f"\nKENDALL: P(win-bar) {(ks>=tg).mean()*1e4:.1f}/10k p99.5 {np.percentile(ks,99.5):.1f} ${P.Salary[ki].sum()} proj {P.Proj[ki].sum():.1f}")
pd.to_pickle((P, allC, win, p995), "2026-wk13/late/res.pkl")
