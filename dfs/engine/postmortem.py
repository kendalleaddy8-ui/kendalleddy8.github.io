"""Post-slate learning report from <week>/actuals.csv + pool_run.csv.
python3 postmortem.py <week dir> [--late]   -> optimal lineups, game environments vs Vegas, biggest hits/misses, chalk vs leverage."""
import sys, pandas as pd, numpy as np, pulp
wk = sys.argv[1]; late = "--late" in sys.argv
A = pd.read_csv(f"{wk}/actuals.csv"); P = pd.read_csv(f"{wk}/pool_run.csv")[["Name", "Team", "Kick", "Implied"]]
A = A.merge(P, on=["Name", "Team"], how="left").dropna(subset=["Actual"])
if late: A = A[A.Kick.astype(str).str.startswith("4")]
A = A.reset_index(drop=True)

def optimal(D, k=3, cap=50000):
    out, cuts = [], []
    for _ in range(k):
        m = pulp.LpProblem("o", pulp.LpMaximize); x = {i: pulp.LpVariable(f"x{i}", cat="Binary") for i in D.index}
        m += pulp.lpSum(D.Actual[i] * x[i] for i in D.index)
        m += pulp.lpSum(D.Salary[i] * x[i] for i in D.index) <= cap
        cnt = lambda p: pulp.lpSum(x[i] for i in D.index if D.Pos[i] == p)
        m += cnt("QB") == 1; m += cnt("DST") == 1; m += cnt("TE") >= 1; m += cnt("RB") >= 2; m += cnt("WR") >= 3
        m += pulp.lpSum(x.values()) == 9; m += cnt("TE") + cnt("RB") + cnt("WR") == 7
        for c in cuts: m += pulp.lpSum(x[i] for i in c) <= 8
        m.solve(pulp.PULP_CBC_CMD(msg=0)); s = [i for i in D.index if x[i].value() > 0.5]; cuts.append(s); out.append(D.loc[s])
    return out

pd.set_option("display.width", 200)
print(f"== {'4 PM-only' if late else 'Main'} slate: {len(A)} players scored ==\n")
for j, L in enumerate(optimal(A)):
    L = L.sort_values("Pos")
    print(f"Optimal #{j+1}: {L.Actual.sum():.1f} pts  ${L.Salary.sum():,}  sum own {L.Own.sum():.0f}%")
    print("   " + ", ".join(f"{r.Name} ({r.Pos} {r.Team} ${r.Salary/1000:.1f}k {r.Own:.0f}% → {r.Actual:.1f})" for r in L.itertuples()))
G = A[A.Pos != "DST"].groupby(["Team", "Opponent"]).agg(Implied=("Implied", "first"), DK=("Actual", "sum")).reset_index()
G["game"] = G.apply(lambda r: "-".join(sorted([r.Team, r.Opponent])), axis=1)
GG = G.groupby("game").agg(Vegas=("Implied", "sum"), DK=("DK", "sum")).sort_values("DK", ascending=False)
print("\nGame environments (pool DK points by game vs Vegas total):"); print(GG.round(1).to_string())
A["Diff"] = A.Actual - A.Proj
print("\nBiggest beats vs projection:"); print(A.nlargest(12, "Diff")[["Name", "Pos", "Team", "Salary", "Own", "Proj", "Actual"]].round(1).to_string(index=False))
print("\nBiggest misses (proj ≥ 12):"); print(A[A.Proj >= 12].nsmallest(12, "Diff")[["Name", "Pos", "Team", "Salary", "Own", "Proj", "Actual"]].round(1).to_string(index=False))
A["Value"] = A.Actual / (A.Salary / 1000)
print("\n5x+ value plays (≥4x salary/1k counted):"); print(A[A.Value >= 4].sort_values("Value", ascending=False)[["Name", "Pos", "Team", "Salary", "Own", "Actual", "Value"]].round(1).head(15).to_string(index=False))
for lo, hi, lab in [(20, 101, "chalk ≥20%"), (8, 20, "mid 8–20%"), (0, 8, "low <8%")]:
    B = A[(A.Own >= lo) & (A.Own < hi) & (A.Pos != "DST")]
    print(f"{lab}: n={len(B)}  actual/proj={B.Actual.sum()/B.Proj.sum():.2f}  hit 25+ = {(B.Actual >= 25).mean()*100:.0f}%")
