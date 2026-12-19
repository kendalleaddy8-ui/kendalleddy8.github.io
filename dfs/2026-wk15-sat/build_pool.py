"""Wk15 Saturday slate (SEA@PHI 5:00, CHI@BUF 8:20). No ESPN values table for Saturday:
FP DK salaries + latest ESPN Base (wk14 SEA/PHI/CHI, wk13 BUF) rescaled to this week's implied totals (QB e=1, others .85),
manual priors for role changes, 35% blend with FantasyPros' free top-10 stat projections converted to DK points (fp_proj.csv).
  python3 build_pool.py -> espn_pool.csv"""
import pandas as pd, os
H = os.path.dirname(os.path.abspath(__file__)); R = lambda *p: os.path.join(H, "..", *p)
imp = lambda L: dict(zip(L.Team, L.Total / 2 - L.Spread / 2))
now = imp(pd.read_csv(os.path.join(H, "lines.csv")))
sal = pd.read_csv(os.path.join(H, "fp_salaries.csv"))
DSTN = {"Seattle Seahawks": "Seahawks", "Philadelphia Eagles": "Eagles", "Chicago Bears": "Bears", "Buffalo Bills": "Bills"}
sal["Name"] = sal.Name.replace(DSTN)
pri = {}
for wk in ("2026-wk13", "2026-wk14"):
    P = pd.read_csv(R(wk, "espn_pool.csv")); I = imp(pd.read_csv(R(wk, "lines.csv")))
    for r in P.itertuples():
        if r.Team in now and r.Team in I: pri[(r.Name, r.Team)] = (r.Base, I[r.Team])
dst = lambda opp: round(6.5 - 0.35 * (now[opp] - 20), 1)
MANUAL = {   # role changes since the prior (sources: ESPN injuries 12/17, wk14 box scores)
    "D'Andre Swift": 15.5,        # OUT wk14; healthy now (not on report) -> lead back again in a 26.5-implied shootout
    "Kyle Monangai": 9.0,         # 16.2 as the starter wk14; back to change-up with Swift back
    "Sam Roush": 8.0,             # Loveland OUT, Kmet/Carlson IR, Large Q -> TE1 by default in a 56.5 total
    "Hayden Large": 2.5,
    "Zach Ertz": 6.5,             # Goedert OUT -> TE1, Milton's check-down
    "Eli Stowers": 3.5,
    "Quentin Skinner": 4.0,       # Cooper OUT -> WR3 snaps
    "Joe Mixon": 7.0,             # SEA RB2 role behind Charbonnet (Q, expected to play); Price/Holani IR
    "Emanuel Wilson": 4.5,
    "Cooper Kupp": 7.5, "Zavion Thomas": 4.0, "Ty Johnson": 5.5, "Keon Coleman": 6.0,
    "Tank Bigsby": 3.5, "Will Shipley": 4.0, "Kalif Raymond": 8.0,
}
fp = pd.read_csv(os.path.join(H, "fp_proj.csv")); fpm = dict(zip(fp.Name, fp.FPdk))
rows = []
for r in sal.itertuples():
    if r.Pos == "DST": b = dst(r.Opponent)
    elif r.Name in MANUAL: b = MANUAL[r.Name]
    elif (r.Name, r.Team) in pri:
        b0, i0 = pri[(r.Name, r.Team)]; b = b0 * (now[r.Team] / i0) ** (1.0 if r.Pos == "QB" else 0.85)
    else: continue
    if r.Name in fpm and r.Pos != "DST": b = 0.65 * b + 0.35 * fpm[r.Name]
    rows.append(dict(Name=r.Name, Rating="", Team=r.Team, Opponent=r.Opponent, Pos=r.Pos, Base=round(b, 1), Salary=r.Salary))
out = pd.DataFrame(rows).sort_values("Base", ascending=False); out.to_csv(os.path.join(H, "espn_pool.csv"), index=False)
print(len(out), "players"); print(out.to_string(index=False))
