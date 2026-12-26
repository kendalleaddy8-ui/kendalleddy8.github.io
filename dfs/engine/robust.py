"""Robust judge for short slates (Wk16 Christmas): many projection-noise worlds, each worker with its own ownership-noise field.
  python3 robust.py build <week> <out_dir> <worker> [--worlds 5] [--sims 25000] [--field 110000]   # run 4 workers in parallel
  python3 robust.py search <week> <out_dir> <seed> --split 0/1 [--rules 1] [--n 2] [--shared 4] files...      # local search on half the worlds, report on the other half
  python3 robust.py grade <week> <out_dir> files...                                                # all worlds: per-lineup and per-set table"""
import argparse, glob, json, itertools, os, sys, time, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sim import simulate; from gamesim import simulate_games; from field_classic import sample_field; from pipeline import estimate_own; from fieldprep import thresholds; from validate import validate, slots_ok
from collections import Counter
WT = np.array([120.0, 10.0, 1.0])

def scripts(a, r, pool):                              # one coach-script per game per world (scripts.json); multipliers renormalised to mean 1
    f = os.path.join(a.week, "scripts.json"); m = pd.Series(1.0, index=pool.Name.values)
    if not a.scripts or not os.path.exists(f): return m.values
    for g, L in json.load(open(f)).items():
        if a.scripts == 2 and g != "SEA backfield": continue
        p = np.array([x[1] for x in L]); k = r.choice(len(L), p=p / p.sum()); N = {n for x in L for n in x[2]}
        for n in N & set(m.index): m[n] *= L[k][2].get(n, 1.0) / sum(x[1] * x[2].get(n, 1.0) for x in L) * p.sum()
    return m.values

def build(a):
    pool = pd.read_pickle(os.path.join(a.week, "cands_run.pkl"))[0].reset_index(drop=True); ov = pd.read_csv(os.path.join(a.week, "overrides.csv"))
    ex = {n: float(o) for n, o in zip(ov.Name, ov.Own) if pd.notna(o)}; w = int(a.arg[0]); r = np.random.default_rng(9000 + w)
    F = sample_field(estimate_own(pool, {n: o * float(np.exp(r.normal(0, .30))) for n, o in ex.items()}), a.field, seed=900 + w); os.makedirs(a.out, exist_ok=True); S, T = [], []
    for j in range(a.worlds):
        Pn = pool.copy(); base = Pn.Proj * scripts(a, r, pool); Pn["Proj"] = base; P0 = Pn.copy(); Pn["Proj"] = Pn.Proj * np.exp(r.normal(0, a.sigma, len(Pn))); s = (simulate_games(P0, pd.read_csv(os.path.join(a.week, "props.csv")), a.sims, seed=50000 + 100 * w + j, noise=a.sigma) if a.model == "game" else simulate(Pn, a.sims, seed=50000 + 100 * w + j)).astype(np.float32)
        S.append(s); T.append(thresholds(s, F)); print(w, j, np.median(T[-1], 0).round(1), flush=True)
    np.savez(os.path.join(a.out, f"w{w}.npz"), S=np.stack(S), T=np.stack(T), F=F.astype(np.int16))

class Judge:
    def __init__(s, week, out, split=None):
        s.pool, s.C = pd.read_pickle(os.path.join(week, "cands_run.pkl")); s.pool = s.pool.reset_index(drop=True); s.names = s.pool.Name.values; s.ix = {n: i for i, n in enumerate(s.names)}
        s.pos, s.sal, s.team = s.pool.Pos.values, s.pool.Salary.values.astype(int), s.pool.Team.values; SS, TT = [], []; s.dup = []; s.nw = []
        for f in sorted(glob.glob(os.path.join(out, "w*.npz"))):
            Z = np.load(f); sel = range(len(Z["S"])) if split is None else [k for k in range(len(Z["S"])) if k % 2 == split]
            for k in sel: SS.append(Z["S"][k]); TT.append(Z["T"][k]); s.nw.append(len(Z["S"][k]))
            s.dup.append(Counter(map(tuple, np.sort(Z["F"], 1).tolist())))
        s.S = np.concatenate(SS).T.copy(); s.T = np.concatenate(TT).T.copy(); s.cache = {}
    def hit(s, L):
        x = s.S[list(L)].sum(0); d = np.mean([1 / (1 + c.get(tuple(sorted(L)), 0)) for c in s.dup]); return d * (WT[0] * (x >= s.T[0]) + WT[1] * (x >= s.T[1]) + (x >= s.T[2])).astype(np.float32), x
    def one(s, L):
        k = tuple(sorted(int(i) for i in L))
        if k not in s.cache: s.cache[k] = float(s.hit(k)[0].mean() * 1e3)
        return s.cache[k]
    def pair(s, Ls): return float(np.maximum.reduce([s.hit(L)[0] for L in Ls]).mean() * 1e3)
    def legal(s, L, rules):
        if len(set(L)) < 9 or s.sal[list(L)].sum() > 50000 or not slots_ok(list(s.pos[list(L)])): return False
        if max(Counter(s.team[list(L)]).values()) > int(os.environ.get('DFS_TEAMCAP', '3')): return False
        return not rules or not validate([tuple(s.names[list(L)])], s.pool)

def load(J, files):
    out = []
    for f in files:
        D = pd.read_csv(f)
        for k, d in D.groupby("Lineup"): out.append((os.path.basename(f)[:-4], k, tuple(sorted(J.ix[n] for n in d.Name))))
    return out

def climb(J, L, rules, t0, lim):
    cur, v = tuple(L), J.one(L); imp = True; grp = {p: np.where(J.pos == p)[0] for p in set(J.pos)}; flex = np.where(np.isin(J.pos, ["RB", "WR", "TE"]))[0]
    while imp and time.time() - t0 < lim:
        imp = False; best = (v * 1.01, None)
        for i in range(9):
            o = cur[i]; room = 50000 - J.sal[list(cur)].sum() + J.sal[o]
            for c in (grp[J.pos[o]] if J.pos[o] in ("QB", "DST") else flex):
                if c in cur or J.sal[c] > room or J.sal[c] < room - 2500: continue
                L2 = cur[:i] + (int(c),) + cur[i + 1:]
                if not J.legal(L2, rules): continue
                x = J.one(L2)
                if x > best[0]: best = (x, L2)
        if best[1] is None and v < 40:                              # double swap when stuck
            pass
        if best[1]: v, cur, imp = best[0], best[1], True
    return cur, v

def search(a):
    J, H = Judge(a.week, a.out, a.split), None; seed = int(a.arg[0]); r = np.random.default_rng(seed); t0 = time.time()
    st = [L for _, _, L in load(J, a.arg[1:])]; C = [tuple(int(i) for i in c) for c in J.C if J.legal(c, a.rules)]
    C = [C[i] for i in r.permutation(len(C))[:420]]; C.sort(key=lambda L: -J.one(L)); st = [L for L in st if J.legal(L, a.rules)][seed % 2::2] + C[:14]; done = {}
    for L in st:
        if time.time() - t0 > a.lim: break
        c, v = climb(J, L, a.rules, t0, a.lim); done[tuple(sorted(c))] = v
    pd.to_pickle(sorted(J.cache.items(), key=lambda z: -z[1])[:400], os.path.join(a.out, f"top_{a.rules}_{a.split}_{seed}.pkl"))
    print(f"seed {seed} split {a.split}: {len(J.cache)} lineups scored, {time.time()-t0:.0f}s, best {max(J.cache.values()):.1f}")

def table(a):
    J = Judge(a.week, a.out); n = J.nw[0]; sets = {}
    print("| Set | L | score | se | top-3/10k | top-15/1k | mean | sal | players |")
    for f, k, L in load(J, a.arg):
        h, x = J.hit(L); w = h.reshape(-1, n).mean(1) * 1e3; sets.setdefault(f, []).append(L)
        print(f"| {f} | {k} | {h.mean()*1e3:.1f} | {w.std()/np.sqrt(len(w)):.1f} | {(x>=J.T[0]).mean()*1e4:.2f} | {(x>=J.T[1]).mean()*1e3:.2f} | {x.mean():.1f} | {J.sal[list(L)].sum()} | {', '.join(J.names[list(L)])}")
    for f, Ls in sets.items():
        if len(Ls) > 1: print(f"SET {f}: {J.pair(Ls):.1f}")

if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("cmd"); p.add_argument("week"); p.add_argument("out"); p.add_argument("arg", nargs="*"); p.add_argument("--worlds", type=int, default=5); p.add_argument("--sims", type=int, default=25000)
    p.add_argument("--field", type=int, default=110000); p.add_argument("--sigma", type=float, default=.12); p.add_argument("--scripts", type=int, default=0); p.add_argument("--model", default="old"); p.add_argument("--split", type=int, default=0); p.add_argument("--rules", type=int, default=1); p.add_argument("--lim", type=float, default=200)
    a = p.parse_args(); {"build": build, "search": search, "grade": table}[a.cmd](a)
