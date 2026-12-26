"""
DFS GPP engine v2 — correlated Monte Carlo + sim-optimal candidates + portfolio selection.
Usage:  python3 engine/sim.py <pool.csv> [--n 3] [--target 230] [--sims 20000] [--cands 150]
pool.csv columns: Name,Pos,Team,Opponent,Salary,Proj[,Own,Kick,Status]
  Proj = adjusted MEDIAN projection (after playbook multipliers). Own = projected ownership % (optional).
Requires pulp==2.8.0, numpy, pandas.
"""
import argparse, numpy as np, pandas as pd
from pulp import LpProblem, LpMaximize, LpVariable, lpSum, PULP_CBC_CMD

# ---------- 1. outcome model ----------
CV = {"QB": 0.47, "RB": 0.61, "WR": 0.79, "TE": 0.73, "DST": 1.12, "K": 0.55}   # sd/mean, DK scoring. Wk14 calibration (results.py,
# 622 player-games): realized QB .44 RB .63 WR .82 DST 1.22 vs old .40/.55/.65/.85 -> moved halfway. Wk14 post-slate
# (802 games, inactives excluded): realized QB .50 RB .63 WR .83 TE .76 DST 1.21 -> moved ~2/3 of the remaining gap. Old values: DFS_CV_OLD=1
CAP = {"QB": 55, "RB": 55, "WR": 55, "TE": 42, "DST": 35, "K": 26}   # Wk14 MNF: DST CV 1.12 produced 195-pt DST sims
if __import__("os").environ.get("DFS_CV_OLD"): CV = {"QB": 0.40, "RB": 0.55, "WR": 0.65, "TE": 0.70, "DST": 0.85, "K": 0.55}
# share of each player's variance coming from: game environment, team pass/rush script, own noise
W = {"QB": (0.30, 0.55), "WR": (0.20, 0.45), "TE": (0.20, 0.40), "RB": (0.20, 0.35), "DST": (0.25, 0.0), "K": (0.15, 0.30)}

import os as _os
QBRUN = set(filter(None, _os.environ.get("DFS_QBRUN", "BUF,PHI,CHI").split(",")))   # teams whose QB steals goal-line TDs (Allen, Milton, Caleb) — edit per slate
SCRIPT = True   # v4 layers (Thanksgiving 2026): game script, backfield/target shares, QB goal-line vulture

def simulate(pool, sims=20000, seed=7, script=None):
    """script layers (default SCRIPT):
      game script: per-game margin M (driven by the two offenses' success + noise). Leading team's RBs and DST up
        (clock-killing carries, desperation-pass sacks/INTs); trailing team's QB/WR/TE get garbage-time volume.
      backfield share: zero-sum split between a team's RBs (lead RB vs the rest) -> same-team RBs NEGATIVELY correlated.
      target share: zero-sum component among a team's WR/TE (they compete for the same targets).
      QB vulture: rushing QBs (tag rushQB in pool.Tag, or a QB with Base>=20 who runs: Allen/Milton/Caleb via QBRUN) steal
        goal-line TDs from the lead RB."""
    script = SCRIPT if script is None else script
    rng = np.random.default_rng(seed)
    teams = sorted(set(pool.Team)); games = sorted({tuple(sorted(p)) for p in zip(pool.Team, pool.Opponent)})
    G = {g: rng.standard_normal(sims) for g in games}                 # shootout vs. slog
    TP = {t: rng.standard_normal(sims) for t in teams}                # team passing success
    TR = {t: 0.35 * TP[t] + np.sqrt(1 - .35**2) * rng.standard_normal(sims) for t in teams}  # rushing (some shared TD equity)
    lead = {}
    if script:
        for a, b in games:
            d = (TP[a] + TR[a]) - (TP[b] + TR[b]); d = d / d.std()
            M = 0.7 * d + np.sqrt(1 - .49) * rng.standard_normal(sims)
            lead[a], lead[b] = M, -M
        BF = {t: rng.standard_normal(sims) for t in teams}            # backfield share
        VU = {t: rng.standard_normal(sims) for t in teams}            # QB goal-line vulture
        P = pool.reset_index(drop=True)
        rbs = {t: P[(P.Team == t) & (P.Pos == "RB")].sort_values("Proj", ascending=False).index.tolist() for t in teams}
        rushqb = {t: any(((P.Team == t) & (P.Pos == "QB") & P.get("Tag", pd.Series("", index=P.index)).astype(str).str.contains("rushQB")))
                  or t in QBRUN for t in teams}
        rec = {t: P[(P.Team == t) & P.Pos.isin(["WR", "TE"])].index.tolist() for t in teams}
        TS = {t: rng.standard_normal((sims, len(rec[t]))) for t in teams}
        TS = {t: (v - v.mean(1, keepdims=True)) for t, v in TS.items()}   # zero-sum across the team's receivers
    out = np.empty((sims, len(pool)))
    for j, r in enumerate(pool.itertuples()):
        g = G[tuple(sorted((r.Team, r.Opponent)))]; wg, wt = W[r.Pos]
        if r.Pos == "DST":   # DST: hurt by shootouts and by the opponent's offense playing well
            z = -wg * g - 0.45 * (TP[r.Opponent] + TR[r.Opponent]) / np.sqrt(2 + 2 * .35)
            wt = 0.45
            if script: z = z + 0.25 * lead[r.Team]
        else:
            team = TR[r.Team] if r.Pos == "RB" else TP[r.Team]
            z = wg * g + wt * team
            if script:
                if r.Pos == "RB":
                    z = z + 0.25 * lead[r.Team]
                    if rbs[r.Team] and j == rbs[r.Team][0]:
                        z = z + 0.60 * BF[r.Team] - (0.30 * VU[r.Team] if rushqb[r.Team] else 0)
                    else: z = z - 0.85 * BF[r.Team]
                else:
                    z = z - 0.12 * lead[r.Team]
                    if r.Pos == "QB" and rushqb[r.Team]: z = z + 0.20 * VU[r.Team]
                    if r.Pos in ("WR", "TE") and j in rec[r.Team]: z = z + 0.30 * TS[r.Team][:, rec[r.Team].index(j)]
        z = z + np.sqrt(max(1 - wg**2 - wt**2, 0.05)) * rng.standard_normal(sims)
        z = z / z.std()
        s = np.sqrt(np.log(1 + CV[r.Pos] ** 2))                       # lognormal with MEAN = Proj
        base = r.Proj + (2.0 if r.Pos == "DST" else 0.0)                # DST: shift so the mean stays = Proj after the -2
        out[:, j] = base * np.exp(s * z - s * s / 2)
        if r.Pos == "DST": out[:, j] -= 2.0                            # DSTs can go negative
        out[:, j] = np.minimum(out[:, j], CAP.get(r.Pos, 60))          # lognormal tail is unbounded; real DK ceilings aren't
    return out

# ---------- 2. lineup optimizer with an arbitrary objective ----------
def solve(pool, obj, avoid=(), maxov=9, min_stack=1, own_cap=None, lock=(), exclude=(),
          require_any=(), qbs=None, bringback=True, blowout=-9):
    """require_any: list of name-sets, lineup must contain >=1 from each set.
    qbs: restrict QB to these names. bringback: if pool has Spread, QB on a team with spread > blowout
    must have >=1 opposing non-DST player."""
    I = range(len(pool)); P = pool.reset_index(drop=True)
    m = LpProblem("d", LpMaximize); x = [LpVariable(f"x{i}", cat="Binary") for i in I]
    m += lpSum(obj[i] * x[i] for i in I)
    m += lpSum(P.Salary[i] * x[i] for i in I) <= 50000; m += lpSum(x) == 9
    cnt = lambda q: lpSum(x[i] for i in I if P.Pos[i] == q)
    m += cnt("QB") == 1; m += cnt("DST") == 1
    m += cnt("RB") >= 2; m += cnt("RB") <= 3; m += cnt("WR") >= 3; m += cnt("WR") <= 4
    m += cnt("TE") >= 1; m += cnt("TE") <= 2
    for q in [i for i in I if P.Pos[i] == "QB"]:                       # QB + own pass catchers
        pcs = [i for i in I if P.Team[i] == P.Team[q] and P.Pos[i] in ("WR", "TE")]
        m += lpSum(x[i] for i in pcs) >= min(min_stack, len(pcs)) * x[q]
    for grp in require_any: m += lpSum(x[i] for i in I if P.Name[i] in grp) >= 1
    if qbs: m += lpSum(x[i] for i in I if P.Pos[i] == "QB" and P.Name[i] in qbs) == 1
    if bringback and "Spread" in P:
        for q in [i for i in I if P.Pos[i] == "QB" and P.Spread[i] > blowout]:
            m += lpSum(x[i] for i in I if P.Team[i] == P.Opponent[q] and P.Pos[i] != "DST") >= x[q]
    for d in [i for i in I if P.Pos[i] == "DST"]:                    # no offense vs own DST
        for i in I:
            if P.Team[i] == P.Opponent[d] and P.Pos[i] == "QB": m += x[i] + x[d] <= 1
    for t in set(P.Team): m += lpSum(x[i] for i in I if P.Team[i] == t) <= int(_os.environ.get('DFS_TEAMCAP', '3'))
    for prev in avoid: m += lpSum(x[i] for i in I if P.Name[i] in prev) <= maxov
    if own_cap is not None and "Own" in P: m += lpSum(P.Own[i] * x[i] for i in I) <= own_cap
    for i in I:
        if P.Name[i] in lock: m += x[i] == 1
        if P.Name[i] in exclude: m += x[i] == 0
    if m.solve(PULP_CBC_CMD(msg=0)) != 1: return None
    return tuple(i for i in I if x[i].value() > 0.5)

# ---------- 3. candidates = lineups that are optimal in some simulated world ----------
def candidates(pool, S, n=150, seed=11, w=0.5, **kw):
    rng = np.random.default_rng(seed); seen = set()
    for k in rng.choice(len(S), size=n, replace=False):
        obj = w * S[k] + (1 - w) * pool.Proj.values                      # shrink toward median: fewer junk builds
        lu = solve(pool, obj, min_stack=2, **kw)
        if lu: seen.add(lu)
    return sorted(seen)

# ---------- 4. portfolio pick: maximize P(at least one lineup >= target) ----------
def pick(pool, S, cands, n=3, target=230.0, max_shared=4, max_exp=None, distinct_qb=True):
    max_exp = max_exp or max(n - 1, 1)                                 # nobody in every lineup (n>=3)
    scores = np.stack([S[:, list(c)].sum(1) for c in cands], 1)        # sims x candidates
    hit = scores >= target
    chosen, covered = [], np.zeros(len(S), bool)
    for _ in range(n):
        best, bv = None, -1
        for j, c in enumerate(cands):
            if j in chosen or any(len(set(c) & set(cands[k])) > max_shared for k in chosen): continue
            used = [i for k in chosen for i in cands[k]]
            qb = [i for i in c if pool.Pos.iloc[i] == "QB"][0]
            if distinct_qb and qb in used: continue
            if n >= 3 and any(used.count(i) >= max_exp for i in c): continue
            v = (covered | hit[:, j]).mean()
            if v > bv: best, bv = j, v
        chosen.append(best); covered |= hit[:, best]
    return chosen, scores, covered.mean()

if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("pool"); a.add_argument("--n", type=int, default=3)
    a.add_argument("--target", type=float, default=215)   # ~top-0.5% score; Milly win ~240+
    a.add_argument("--sims", type=int, default=20000)
    a.add_argument("--cands", type=int, default=150); a.add_argument("--shared", type=int, default=4)
    a = a.parse_args()
    pool = pd.read_csv(a.pool)
    if "Status" in pool: pool = pool[~pool.Status.fillna("").str.upper().isin(["OUT", "D", "DOUBTFUL"])]
    pool = pool.reset_index(drop=True)
    S = simulate(pool, a.sims)
    C = candidates(pool, S, a.cands)
    chosen, scores, pu = pick(pool, S, C, a.n, a.target, a.shared)
    print(f"{len(C)} unique candidates · target {a.target} · P(>=1 lineup hits) = {pu:.1%}\n")
    for r, j in enumerate(chosen, 1):
        lu = pool.iloc[list(C[j])]; sc = scores[:, j]
        print(f"Lineup {r}: ${lu.Salary.sum():,}  median {np.median(sc):.1f}  p90 {np.percentile(sc,90):.1f}  "
              f"p99 {np.percentile(sc,99):.1f}  P(>={a.target:.0f}) {np.mean(sc>=a.target):.2%}")
        for p in lu.sort_values("Salary", ascending=False).itertuples():
            print(f"   {p.Pos:3s} {p.Name:22s} {p.Team:3s} ${p.Salary:,}  {p.Proj:.1f}")
