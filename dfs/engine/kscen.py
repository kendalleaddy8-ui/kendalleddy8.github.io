"""Scenario breakdown on fresh worlds: which game script does each lineup (and each lineup SET) need to win?
Usage: python3 kscen.py <week> <npz> set1.csv [set2.csv ...]   (env KG_WORLDS, KG_SEED like kgrade.py)
Scenarios are defined inside each simulated slate from team DK-point totals (pool players of that team), so they
inherit the sim's correlations. For each scenario: its frequency, and P(top-3 / top-15 hit) per set and per lineup.
A good multi-lineup set wins in DIFFERENT scripts (coverage), not the same one three times."""
import os, sys, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from portfolio import Port, FS; from sim import simulate; from fieldprep import thresholds
W, npz = sys.argv[1:3]; files = sys.argv[3:]; P = Port(W, npz); Z = np.load(npz)
pool = P.pool.copy(); ix = {n: i for i, n in enumerate(pool.Name)}
rng = np.random.default_rng(int(os.environ.get("KG_SEED", 777))); NW = int(os.environ.get("KG_WORLDS", 4))
team = pool.Team.values; own = pool.Own.values if "Own" in pool else np.zeros(len(pool))

def tsum(S, t): return S[:, team == t].sum(1)
def pct(x): return x.argsort().argsort() / (len(x) - 1)

def scenarios(S):
    sc = {}
    T = {t: pct(tsum(S, t)) for t in set(team)}
    g = lambda t: T.get(t, np.full(len(S), .5))
    if os.environ.get("KS_GENERIC", "1") == "1" and os.path.exists(os.path.join(W, "lines.csv")):
        Ln = pd.read_csv(os.path.join(W, "lines.csv")); done = set()
        for _, r in Ln.iterrows():
            k = tuple(sorted((r.Team, r.Opponent)))
            if k in done: continue
            done.add(k); A, B = k
            sc[f"{A}-{B} shootout (both top 30%)"] = (g(A) > .7) & (g(B) > .7)
        for _, r in Ln.sort_values("Spread").iterrows():
            if r.Spread <= -3: sc[f"{r.Team} rout ({r.Team} top 25%, {r.Opponent} bottom 35%)"] = (g(r.Team) > .75) & (g(r.Opponent) < .35)
            if r.Spread >= 3: sc[f"{r.Team} upset-smash (top 20%)"] = g(r.Team) > .8
    late = sum(g(t) for t in ["NYJ", "ARI", "DAL", "LAR", "DEN", "LV"]) / 6
    sc["Late games explode (top 20%)"] = pct(late) > .8
    chalk = [n for n in ["Ja'Marr Chase", "Blake Corum", "Sean Tucker", "Chuba Hubbard", "Joe Burrow"] if n in ix]
    cs = pct(S[:, [ix[n] for n in chalk]].sum(1))
    sc["Chalk busts (Chase/Corum/Tucker/Hubbard/Burrow bottom 30%)"] = cs < .3
    sc["Chalk hits (top 30%)"] = cs > .7
    return sc

sets = {}
for f in files:
    D = pd.read_csv(f); sets[os.path.basename(f)] = [[ix[n] for n in d.Name] for _, d in D.groupby("Lineup")]
acc = {}  # (scenario, set, lineup|'ANY', place) -> list of rates
freq = {}
for j in range(NW):
    Pn = pool.copy(); Pn["Proj"] = Pn.Proj * np.exp(rng.normal(0, 0.12, len(Pn))); S = simulate(Pn, 40000, seed=9100 + j).astype(np.float32)
    TH = {f: thresholds(S, Z[f"F_{f}"].astype(int)) for f in FS}; SC = scenarios(S)
    SC["ALL"] = np.ones(len(S), bool)
    for name, m in SC.items():
        freq.setdefault(name, []).append(m.mean())
        for sn, Ls in sets.items():
            for f in FS:
                H = np.stack([np.stack([S[:, L].sum(1) >= TH[f][:, i] for i in range(2)], 1) for L in Ls], 0)  # L x sims x (top3, top15)
                for p in range(2):
                    acc.setdefault((name, sn, "ANY", p), []).append(H[:, m, p].any(0).mean() if m.any() else 0)
                    for k in range(len(Ls)): acc.setdefault((name, sn, f"L{k+1}", p), []).append(H[k, m, p].mean() if m.any() else 0)
names = list(freq)
print(f"fresh worlds {NW} x 40k sims, seed {rng.bit_generator.seed_seq.entropy if hasattr(rng.bit_generator,'seed_seq') else ''}")
for sn, Ls in sets.items():
    print(f"\n=== {sn}  (top-3 per 10k | top-15 per 1k, conditional on scenario) ===")
    hdr = "scenario".ljust(62) + "freq   " + "  ANY        " + "  ".join(f"L{k+1}        " for k in range(len(Ls)))
    print(hdr)
    for nm in names:
        row = nm.ljust(62) + f"{np.mean(freq[nm])*100:4.1f}%  "
        for key in ["ANY"] + [f"L{k+1}" for k in range(len(Ls))]:
            row += f"{np.mean(acc[(nm, sn, key, 0)])*1e4:5.1f}|{np.mean(acc[(nm, sn, key, 1)])*1e3:4.1f}  "
        print(row)
# coverage: how many scenarios where the set's ANY top-15 rate >= 1.5x its overall rate (i.e. scripts it is built to win)
print("\n=== Scenario coverage (scripts where the set's top-15 rate is >=1.5x its own baseline) ===")
for sn, Ls in sets.items():
    base = np.mean(acc[("ALL", sn, "ANY", 1)])
    cov = [nm for nm in names if nm != "ALL" and np.mean(acc[(nm, sn, "ANY", 1)]) >= 1.5 * base]
    worst = min((np.mean(acc[(nm, sn, "ANY", 1)]) * 1e3, nm) for nm in names if nm != "ALL")
    print(f"{sn:28s} baseline top-15 {base*1e3:4.2f}/1k · wins in {len(cov)}: {', '.join(c.split(' (')[0] for c in cov)} · weakest: {worst[1].split(' (')[0]} {worst[0]:.2f}/1k")
