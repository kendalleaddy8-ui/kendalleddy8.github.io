"""Results tracker + model calibration (the feedback loop).

  python3 results.py fetch <week dir> <nfl week #> [--scratch DIR]   # ESPN scoreboard -> box scores -> <week>/actuals.csv
  python3 results.py grade <week dir> [lineup csv ...]               # actual DK points of our/Kendall's lineups (default lineups_FINAL.csv)
  python3 results.py contest --week W --slate S --who Kendall|Ours --lineup "A,B,..." --points X --rank N --won 50 [--field N --fee 3 --note ..]
  python3 results.py calibrate                                       # every <week>/actuals.csv -> dfs/calibration.md

actuals.csv: Name,Pos,Team,Salary,Proj,Own,Actual,Ratio  (pool_run.csv joined with box-score DK points; DST rows as team name)
contests.csv (dfs/): Week,Slate,Contest,Who,Lineup,Points,Rank,Field,Won,Fee,Note   one row per entry (the money ledger)
Downloads go to --scratch (default $DFS_SCRATCH or /tmp); box scores are parsed as data only (boxscore.py)."""
import argparse, os, re, sys, glob, subprocess, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from boxscore import parse
DFS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEAMNAME = {"ATL": "Falcons", "BAL": "Ravens", "BUF": "Bills", "CAR": "Panthers", "CHI": "Bears", "CIN": "Bengals", "CLE": "Browns",
            "DAL": "Cowboys", "DEN": "Broncos", "DET": "Lions", "GB": "Packers", "HOU": "Texans", "IND": "Colts", "JAX": "Jaguars",
            "JAC": "Jaguars", "KC": "Chiefs", "LV": "Raiders", "LAC": "Chargers", "LAR": "Rams", "MIA": "Dolphins", "MIN": "Vikings",
            "NE": "Patriots", "NO": "Saints", "NYG": "Giants", "NYJ": "Jets", "PHI": "Eagles", "PIT": "Steelers", "SF": "49ers",
            "SEA": "Seahawks", "TB": "Buccaneers", "TEN": "Titans", "WSH": "Commanders", "WAS": "Commanders", "ARI": "Cardinals"}
norm = lambda s: re.sub(r"[^a-z]", "", re.sub(r"\s+(jr\.?|sr\.?|ii|iii|iv)$", "", str(s).lower().replace("’", "'")))

def curl(url, out):
    subprocess.run(["curl", "-sS", "-L", "--max-time", "40", "-A", "Mozilla/5.0", "-o", out, url], check=True)

def fetch(a):
    scr = os.path.join(a.scratch, f"box_{os.path.basename(os.path.abspath(a.week))}"); os.makedirs(scr, exist_ok=True)
    sb = os.path.join(scr, "scoreboard.html"); curl(f"https://www.espn.com/nfl/scoreboard/_/week/{a.nflweek}/year/2026/seasontype/2", sb)
    ids = sorted(set(re.findall(r"gameId/(\d{9})", open(sb, errors="ignore").read())))
    pts, dst, states = {}, {}, []
    for g in ids:
        f = os.path.join(scr, f"{g}.html"); curl(f"https://www.espn.com/nfl/boxscore/_/gameId/{g}", f)
        try: out, d, st, _ = parse(f)
        except Exception as e: print("skip", g, e); continue
        states.append(st); dst.update(d)
        for n, (tm, v) in out.items(): pts[(norm(n), tm)] = v; pts.setdefault((norm(n), None), v)
    P = pd.read_csv(os.path.join(a.week, "pool_run.csv"))
    alt = {"WAS": "WSH", "JAC": "JAX"}
    def actual(r):
        if r.Pos == "DST": return dst.get(alt.get(r.Team, r.Team), dst.get(r.Team, np.nan))
        return pts.get((norm(r.Name), alt.get(r.Team, r.Team)), pts.get((norm(r.Name), None), np.nan))
    P["Actual"] = [actual(r) for r in P.itertuples()]
    P["Played"] = P.Actual.notna() | (P.Pos == "DST")                                        # False = no box-score line (inactive / DNP)
    played = {t for (n, t) in pts if t} | set(dst)
    P.loc[P.Actual.isna() & P.Team.map(lambda t: alt.get(t, t) in played), "Actual"] = 0.0    # in a finished game but no stats = 0
    P["Ratio"] = P.Actual / P.Proj
    keep = [c for c in ["Name", "Pos", "Team", "Opponent", "Salary", "Base", "Proj", "Own", "Spread", "Total", "Actual", "Ratio", "Played"] if c in P]
    P[keep].to_csv(os.path.join(a.week, "actuals.csv"), index=False)
    print(f"{len(ids)} games ({states.count('post')} final) · {P.Actual.notna().sum()}/{len(P)} pool players scored -> {a.week}/actuals.csv")

def lineup_sets(f):
    D = pd.read_csv(f)
    if "Name" in D: return {k: list(g.Name) for k, g in D.groupby("Lineup" if "Lineup" in D else D.index // 9)}
    return {i: list(r)[:9] for i, r in enumerate(D.itertuples(index=False), 1)}

def grade(a):
    A = pd.read_csv(os.path.join(a.week, "actuals.csv")).set_index("Name")
    files = a.files or [os.path.join(a.week, "lineups_FINAL.csv")]
    for f in files:
        for k, names in lineup_sets(f).items():
            v = [A.Actual.get(n, np.nan) for n in names]
            miss = [n for n, x in zip(names, v) if pd.isna(x)]
            print(f"{os.path.basename(f)} L{k}: {np.nansum(v):.2f} pts  (proj {sum(A.Proj.get(n, 0) for n in names):.1f})" + (f"  MISSING {miss}" if miss else ""))
            for n, x in sorted(zip(names, v), key=lambda z: -(z[1] if pd.notna(z[1]) else -99)): print(f"     {n:24s} {x:6.2f}  proj {A.Proj.get(n, np.nan):5.1f}")

def contest(a):
    f = os.path.join(DFS, "contests.csv"); cols = ["Week", "Slate", "Contest", "Who", "Lineup", "Points", "Rank", "Field", "Won", "Fee", "Note"]
    D = pd.read_csv(f) if os.path.exists(f) else pd.DataFrame(columns=cols)
    row = dict(Week=a.week, Slate=a.slate, Contest=a.contest, Who=a.who, Lineup=a.lineup, Points=a.points, Rank=a.rank, Field=a.field, Won=a.won, Fee=a.fee, Note=a.note)
    pd.concat([D, pd.DataFrame([row])], ignore_index=True)[cols].to_csv(f, index=False)
    D = pd.read_csv(f); net = pd.to_numeric(D.Won, errors="coerce").fillna(0).sum() - pd.to_numeric(D.Fee, errors="coerce").fillna(0).sum()
    print(f"logged · {len(D)} entries · won ${pd.to_numeric(D.Won, errors='coerce').fillna(0).sum():.2f} · net ${net:.2f} (fees logged where known)")

def calibrate(a):
    fs = sorted(glob.glob(os.path.join(DFS, "2026-wk*", "actuals.csv")))
    if not fs: raise SystemExit("no actuals.csv yet: run `results.py fetch` after a slate")
    A = pd.concat([pd.read_csv(f).assign(Slate=os.path.basename(os.path.dirname(f))) for f in fs])
    A = A[A.Actual.notna() & (A.Proj > 0)]
    if "Played" in A: A = A[A.Played.astype(str) != "False"]                               # inactives aren't projection error
    L = [f"# Model calibration ({len(fs)} slates, {len(A)} player-games)\n", "| Pos | n | mean proj | mean actual | actual/proj | realized CV | model CV | hit 2x proj |", "|---|---|---|---|---|---|---|---|"]
    from sim import CV
    for p, g in A.groupby("Pos"):
        r = g.Actual / g.Proj
        L.append(f"| {p} | {len(g)} | {g.Proj.mean():.1f} | {g.Actual.mean():.1f} | {g.Actual.sum() / g.Proj.sum():.2f} | {r.std():.2f} | {CV.get(p, float('nan')):.2f} | {(r >= 2).mean():.0%} |")
    L += ["", "## By salary tier (bias)", "| Tier | n | actual/proj |", "|---|---|---|"]
    for lo, hi in [(0, 4000), (4000, 6000), (6000, 8000), (8000, 99999)]:
        g = A[(A.Salary >= lo) & (A.Salary < hi)]
        if len(g): L.append(f"| ${lo:,}–{min(hi, 99999):,} | {len(g)} | {g.Actual.sum() / g.Proj.sum():.2f} |")
    if "Spread" in A:
        L += ["", "## Favorites vs underdogs (RB)", "| Spread | n | actual/proj |", "|---|---|---|"]
        rb = A[A.Pos == "RB"]
        for lab, m in [("fav ≤ -3.5", rb.Spread <= -3.5), ("close", rb.Spread.abs() < 3.5), ("dog ≥ +3.5", rb.Spread >= 3.5)]:
            if m.sum(): L.append(f"| {lab} | {m.sum()} | {rb[m].Actual.sum() / rb[m].Proj.sum():.2f} |")
    if "Own" in A:
        L += ["", "## Ownership: low-owned (<5%) vs chalk (≥20%)", "| Group | n | actual/proj |", "|---|---|---|"]
        for lab, m in [("<5%", A.Own < 5), ("5–20%", (A.Own >= 5) & (A.Own < 20)), ("≥20%", A.Own >= 20)]:
            if m.sum(): L.append(f"| {lab} | {m.sum()} | {A[m].Actual.sum() / A[m].Proj.sum():.2f} |")
    L += ["", "How to use: realized CV well above model CV -> raise CV in sim.py; actual/proj far from 1.00 for a group -> add a",
          "multiplier for that group. Act only on groups with n ≥ 40 (noise otherwise)."]
    open(os.path.join(DFS, "calibration.md"), "w").write("\n".join(L) + "\n"); print("\n".join(L))

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest="cmd", required=True)
    f = sp.add_parser("fetch"); f.add_argument("week"); f.add_argument("nflweek", type=int); f.add_argument("--scratch", default=os.environ.get("DFS_SCRATCH", "/tmp"))
    g = sp.add_parser("grade"); g.add_argument("week"); g.add_argument("files", nargs="*")
    c = sp.add_parser("contest")
    for k in ["week", "slate", "contest", "who", "lineup", "note"]: c.add_argument(f"--{k}", default="")
    for k in ["points", "rank", "field", "won", "fee"]: c.add_argument(f"--{k}", default="")
    sp.add_parser("calibrate")
    a = ap.parse_args(); {"fetch": fetch, "grade": grade, "contest": contest, "calibrate": calibrate}[a.cmd](a)
