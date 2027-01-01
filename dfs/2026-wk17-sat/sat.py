"""Real-payout grader for the Saturday slate. Plays both games (two simulators, one coach script per game per world), ranks lineups against a
full 56,470-entry simulated field and pays them from DraftKings' prize table, splitting ties and duplicates.
  python3 sat.py build <out> <worker> <worlds> <sims> [--stars]     python3 sat.py screen <out> <n_cands>    python3 sat.py grade <out> <names.json>"""
import sys, os, json, glob, numpy as np, pandas as pd
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "../engine"))
from sim import simulate; from gamesim import simulate_games; from field_classic import sample_field; from pipeline import estimate_own
SD = "/tmp/claude-0/s/635137505604/scratchpad/sat17/out/"; NF = 56470
P = pd.read_csv(os.path.join(H, "pool_run.csv")); P["Proj"] = P.Base; 
ADJ = json.loads(os.environ.get("SAT_ADJ", "{}"))
for _n, _v in ADJ.items(): P.loc[P.Name == _n, "Proj"] = _v
TEPEN = float(os.environ.get("SAT_TEPEN", "1.1"))
P["Status"] = P.Status.fillna(""); N = np.array(P.Name.tolist(), object); IX = {n: i for i, n in enumerate(N)}; SAL = P.Salary.values.astype(int); POS = np.array(P.Pos.tolist(), object); TM = np.array(P.Team.tolist(), object)
def payouts():
    c = json.load(open("/tmp/claude-0/s/635137505604/scratchpad/sat17/dk/ct.json"))["contestDetail"]["payoutSummary"]; v = np.zeros(NF + 1)
    for p in c: v[p["minPosition"]:p["maxPosition"] + 1] = p["payoutDescriptions"][0]["value"]
    return v
def scripts(r, u=None):
    m = np.ones(len(P)); tag = []
    for g, L in json.load(open(os.path.join(H, "scripts.json"))).items():
        p = np.array([x[1] for x in L]); p = p / p.sum(); k = int(np.searchsorted(np.cumsum(p), (u if u is not None else r.random(2))[len(tag)] * .9999)); tag.append(L[k][0])
        for n in {n for x in L for n in x[2]}: m[IX[n]] *= L[k][2].get(n, 1) / sum(q * x[2].get(n, 1) for q, x in zip(p, L))
    return m, " / ".join(tag)
def build(out, w, worlds, sims, stars):
    r = np.random.default_rng(abs(hash_(out)) + 77 * w); ow = {n: float(o) for n, o in zip(N, P.Own)}; ov = pd.read_csv(os.path.join(H, "overrides.csv")); ow = dict(zip(ov.Name, ov.Own.astype(float)))
    if stars:
        for n in ow: ow[n] = min(88, ow[n] * (1.2 if ow[n] >= 40 else .85 if ow[n] < 30 else 1))
    F = field(jig(ow, r), int(r.integers(1e6))); S, tags = [], []; pr = pd.read_csv(os.path.join(H, "props.csv"))
    U = np.random.default_rng(hash_(out)); U = np.column_stack([(U.permutation(4 * worlds) + U.random(4 * worlds)) / (4 * worlds) for _ in range(2)])[w % 4::4]
    for j in range(worlds):
        m, t = scripts(r, U[j]); Q = P.copy(); Q["Proj"] = P.Proj * m; sd = int(r.integers(1e8))
        if (j + w) % 2: s = simulate_games(Q, pr, sims, seed=sd, noise=.13)
        else: Q["Proj"] = Q.Proj * np.exp(r.normal(0, .13, len(Q))); s = simulate(Q, sims, seed=sd)
        S.append(np.asarray(s, np.float32)); tags.append(t)
    os.makedirs(SD + out, exist_ok=True); np.savez(SD + out + f"/w{w}.npz", S=np.stack(S), F=F.astype(np.int16), tags=np.array(tags))
    print(out, w, len(F), "sal", SAL[F.astype(int)].sum(1).mean().round()); 
    if w == 0: a = np.bincount(F.astype(int).ravel(), minlength=len(P)) / len(F) * 100; print("field own:", ", ".join(f"{N[i]} {a[i]:.0f}" for i in np.argsort(-a)[:24]))
def field(own, seed, n=NF, want=330000, tune=7):
    """Vectorised draw of real-looking entries (QB stacks, few DST-v-own-QB clashes, most salary spent); pick weights tuned over rounds, then a gentle re-weight to hit the ownership targets."""
    r = np.random.default_rng(seed); t = np.clip(np.array([own.get(x, .5) for x in N]), .3, 97); lw = np.log(t / (100 - t)); g = {p: np.where(POS == p)[0] for p in ("QB", "RB", "WR", "TE", "DST")}; opp = np.array(P.Opponent.tolist(), object)
    st = np.array([[(.75 if TM[i] == TM[q] and POS[i] in ("WR", "TE") else .15 if TM[i] == opp[q] and POS[i] in ("WR", "TE") else 0) for i in range(len(P))] for q in range(len(P))])
    def draw(lw, m):
        pq = np.exp(lw[g["QB"]]); q = r.choice(g["QB"], m, p=pq / pq.sum()); K = lw[None] + st[q] + r.gumbel(size=(m, len(P))).astype(np.float32); K[:, g["QB"]] = -99; out = [q[:, None]]
        D = K[:, g["DST"]].copy(); D[TM[g["DST"]][None] == opp[q][:, None]] -= 2.5; dst = g["DST"][D.argmax(1)]; K[:, g["DST"]] = -99; ar = np.arange(m)
        for p, k in (("RB", 2), ("WR", 3), ("TE", 1)): z = g[p][np.argpartition(-K[:, g[p]], k, axis=1)[:, :k]]; out.append(z); [K.__setitem__((ar, z[:, c]), -99) for c in range(k)]
        K[:, g["TE"]] -= TEPEN; L = np.column_stack(out + [K.argmax(1), dst]); s = SAL[L].sum(1); keep = (s <= 50000) & (r.random(m) < np.clip((s - 47300) / 2200, 0, 1) ** 1.5); return L[keep]
    lx = lw.copy()
    for k in range(tune + 1):
        F = draw(lx, 150000)
        if k == tune: break
        a = np.clip(np.bincount(F.ravel(), minlength=len(P)) / len(F) * 100, .2, 99); lx = lx + .6 * (lw - np.log(a / (100 - a)))
        for G in (g['QB'], g['DST'], np.concatenate([g['RB'], g['WR'], g['TE']])): lx[G] += lw[G].mean() - lx[G].mean()
    F = [F]
    while sum(map(len, F)) < want and len(F) < 40: F.append(draw(lx, 150000))
    F = np.concatenate(F); th = np.zeros(len(P))
    for _ in range(40):
        w = np.exp(np.clip(th[F].sum(1), -3, 3)); w /= w.sum(); a = np.clip(np.bincount(F.ravel(), weights=np.repeat(w, 9), minlength=len(P)) * 100, .05, 99.5); th += .15 * (lw - np.log(a / (100 - a)))
    return F[r.choice(len(F), n, p=w)]
def jig(ow, r, sal=49100):
    """Ownership noise on the odds scale; group totals held (QB 100, DST 100, flex 700); tilted toward pricier players until the field spends what real fields spend."""
    e = {n: r.normal(0, .25) for n in ow}; lo, hi = -1., 2.
    for _ in range(18):
        b = (lo + hi) / 2; z = {n: 100 / (1 + np.exp(-(np.log(o / (100 - o)) + e[n] + b * (SAL[IX[n]] - 5000) / 1000))) for n, o in ow.items()}
        for g, tot in ((["QB"], 100), (["DST"], 100), (["RB", "WR", "TE"], 700)):
            k = [n for n in z if POS[IX[n]] in g]
            for _ in range(25):
                f = tot / sum(z[n] for n in k)
                for n in k: q = z[n] / (100 - z[n]) * f ** 1.5; z[n] = min(85., 100 * q / (1 + q))
        v = sum(z[n] / 100 * SAL[IX[n]] for n in z); lo, hi = (b, hi) if v < sal else (lo, b)
    return {n: float(v) for n, v in z.items()}
def hash_(s): return sum(ord(c) * 31 ** i for i, c in enumerate(s)) % 10 ** 7
def score(f, C, step=1, full=False):
    """returns per-world EV, top50 rate, cash rate, win share for every candidate (C: k x 9)."""
    Z = np.load(f); F = Z["F"].astype(int); V = payouts(); cum = np.concatenate([[0], np.cumsum(V[1:])]); from collections import Counter
    d = Counter(map(tuple, np.sort(F, 1).tolist())); dup = np.array([d.get(tuple(sorted(c)), 0) for c in C.tolist()]); R = []
    for S in Z["S"]:
        ev = np.zeros(len(C)); t50 = np.zeros(len(C)); cash = np.zeros(len(C)); win = np.zeros(len(C)); k = 0; keep = []
        for s in S[::step]:
            fs = np.sort(s[F].sum(1)); x = s[C].sum(1); hi = NF - np.searchsorted(fs, x + 1e-4, "left"); ti = np.searchsorted(fs, x + 1e-4, "left") - np.searchsorted(fs, x - 1e-4, "left")
            ti = np.maximum(ti, dup); a = np.minimum(hi, NF - 1); b = np.minimum(hi + ti + 1, NF); pay = (cum[b] - cum[a]) / (ti + 1); ev += pay; t50 += hi < 50; cash += pay > 0; win += (hi == 0) / (ti + 1); k += 1
            if full: keep.append(pay)
        R.append((ev / k, t50 / k, cash / k, win / k, np.array(keep) if full else None))
    return R, dup
def cands(n, seed=5):
    r = np.random.default_rng(seed); g = {p: np.where(POS == p)[0] for p in ("QB", "RB", "WR", "TE", "DST")}; fx = np.where(np.isin(POS, ["RB", "WR", "TE"]))[0]; pj = P.Proj.values; out = {}
    w = np.where(POS == "DST", 1.0, np.maximum(pj / (SAL / 1000), .05) ** 2 * np.maximum(pj, 1) ** .6)
    while len(out) < n:
        q = r.choice(g["QB"], p=w[g["QB"]] / w[g["QB"]].sum()); L = [q]; ok = lambda G: G[~np.isin(G, L)]
        ww = w.copy(); ww[(TM == TM[q]) & np.isin(POS, ["WR", "TE"])] *= 2.0
        for p, k in (("RB", 2), ("WR", 3), ("TE", 1), ("FX", 1), ("DST", 1)):
            G = ok(fx if p == "FX" else g[p]); L += list(r.choice(G, k, replace=False, p=ww[G] / ww[G].sum()))
        t = SAL[L].sum()
        if not 47500 <= t <= 50000 or pj[L].sum() < 93: continue
        d = L[-1]; o = {"WAS": "JAX", "JAX": "WAS", "KC": "LAC", "LAC": "KC"}[TM[d]]
        if TM[q] == o or sum(TM[i] == o for i in L[:-1]) > 2 or len({TM[i] for i in L}) < 2: continue
        out[tuple(sorted(int(i) for i in L))] = 1
    return np.array(list(out))
def nm(L): o = {"QB": 0, "RB": 1, "WR": 2, "TE": 3, "DST": 4}; return ", ".join(N[i] for i in sorted(L, key=lambda i: (o[POS[i]], -SAL[i])))
if __name__ == "__main__":
    a = sys.argv
    if a[1] == "build": build(a[2], int(a[3]), int(a[4]), int(a[5]), "--stars" in a)
    if a[1] == "part":                                            # part <out> <worker> <cands.npy> <step> <save>
        C = np.load(a[4]); R, dup = score(SD + a[2] + f"/w{a[3]}.npz", C, int(a[5])); np.savez(a[6] + f"_{a[3]}.npz", ev=[x[0] for x in R], t50=[x[1] for x in R], cash=[x[2] for x in R], win=[x[3] for x in R], dup=dup)
