"""Stat-level game simulator (independent of sim.py's lognormal model). Plays each game: shared pace/shootout, each offense's efficiency, game script
(leader runs, trailer throws), receptions -> yards -> TDs per receiver, rushing split, QB stats = the sum of what receivers did, DST scored from the opposing
offense's sacks / turnovers / points. Rates come from props.csv (DK Sportsbook); players without a prop are decomposed from Base. Scaled to pool Proj.
  simulate_games(pool, props, sims, seed, rng_noise=.12, ext={}) -> sims x players DK points.   Output shape matches sim.simulate()."""
import numpy as np, pandas as pd
RB_REC = {"James Cook III": (1.7, 12), "Blake Corum": (1.6, 10), "Emanuel Wilson": (1.8, 14), "Josh Jacobs": (2.1, 15), "Jonah Coleman": (2.2, 15), "D'Andre Swift": (3.0, 24),
          "Kyle Monangai": (1.0, 9), "Kyren Williams": (2.5, 15), "Chris Brooks": (2.0, 16), "Ty Johnson": (1.8, 15), "Joe Mixon": (1.0, 7),
          "Chase Brown": (3.6, 24), "Samaje Perine": (1.7, 15), "Aaron Jones Sr.": (2.6, 20), "Jordan Mason": (.7, 3), "Jacory Croskey-Merritt": (1.1, 7), "Austin Ekeler": (2.0, 11), "Rachaad White": (1.0, 8), "Seth McGowan": (.4, 3),
          "Kenneth Walker III": (2.5, 19), "Bhayshul Tuten": (.8, 5), "J.K. Dobbins": (.7, 5), "Omarion Hampton": (2.2, 14), "Emmett Johnson": (1.5, 13), "Keaton Mitchell": (.9, 6)}
def pa_pts(p): return np.select([p == 0, p <= 6, p <= 13, p <= 20, p <= 27, p <= 34], [10, 7, 4, 1, 0, -1], -4)

def simulate_games(pool, props, sims=20000, seed=1, noise=.12, ext=None):
    r = np.random.default_rng(seed); P = pool.reset_index(drop=True); pr = props.set_index("Name"); n = len(P); out = np.zeros((sims, n)); ext = ext or {}
    v = lambda nm, c: float(pr.at[nm, c]) if nm in pr.index and pd.notna(pr.at[nm, c]) else None
    team, opp, pos = P.Team.values, P.Opponent.values, P.Pos.values; imp = {t: float(P[P.Team == t].Implied.iloc[0]) for t in set(team)}
    PN = {i: float(np.exp(r.normal(0, noise))) * ext.get(P.Name[i], 1.0) for i in range(n)}      # projection-error world
    TT = sorted(set(team)); eff, st = {}, {}
    for t in TT:
        if t in eff: continue
        o = opp[np.where(team == t)[0][0]]; g = r.standard_normal(sims); a, b = r.standard_normal(sims), r.standard_normal(sims)
        eff[t], eff[o] = .45 * g + .89 * a, .45 * g + .89 * b; m = (eff[t] - eff[o]); m = m / m.std(); lead = .75 * m + .66 * r.standard_normal(sims); st[t], st[o] = lead, -lead
    ints, tds, sk = {}, {}, {}
    for t in TT:
        I = [i for i in range(n) if team[i] == t and pos[i] != "DST"]; e, L = eff[t], st[t]; q = [i for i in I if pos[i] == "QB"][0]
        passvol = np.exp(.10 * r.standard_normal(sims) - .07 * L); yeff = np.exp(.16 * e - .013); rushvol = np.exp(.20 * L + .10 * r.standard_normal(sims) - .025); tdf = np.exp(.30 * e - .045)
        ryd, rtd = np.zeros(sims), np.zeros(sims); rutd = np.zeros(sims); rb = [i for i in I if pos[i] == "RB"]; split = {i: r.gamma(3.6, 1 / 3.6, sims) for i in rb}
        w = {i: max(v(P.Name[i], "RushYds") or (P.Proj[i] * 3.2 if P.Proj[i] > 3 else 3), 1) for i in rb}; tw = sum(w.values()); norm = sum(w[i] * split[i] for i in rb) / tw
        for i in I:
            nm, p = P.Name[i], pos[i]; k = PN[i]; td = v(nm, "TDs"); x = np.zeros(sims)
            if p in ("WR", "TE") or p == "RB":
                if p == "RB": rec, yd = RB_REC.get(nm, (v(nm, "Rec") or 1.0, v(nm, "RecYds") or 8.0)); rec, yd = v(nm, "Rec") or rec, v(nm, "RecYds") or yd
                else: rec = v(nm, "Rec") or P.Proj[i] * .27; yd = v(nm, "RecYds") or rec * (11.5 if p == "WR" else 9.8)
                td_ = td if td is not None else P.Proj[i] * .032; tr = td_ if p != "RB" else td_ * min(.5, rec * .045); rate = r.gamma(4.2, 1 / 4.2, sims)
                c = r.poisson(rec * k * passvol * rate); y = np.where(c > 0, r.gamma(np.maximum(c, 1) * 1.15, 1 / 1.15) * (yd / rec), 0) * yeff
                T = r.poisson(tr * k * tdf * rate ** .6); x += c + y / 10 + 6 * T + 3 * (y >= 100); ryd += y; rtd += T
            if p == "RB":
                y = w[i] * k * rushvol * (split[i] / norm ** .75) * np.exp(.10 * e + .16 * r.standard_normal(sims) - .018); T = r.poisson(max(td_ - tr, .02) * k * tdf * np.exp(.12 * L) * (split[i] / norm ** .75))
                x += y / 10 + 6 * T + 3 * (y >= 100); rutd += T
            if p != "QB": out[:, i] = x
        k = PN[q]; nm = P.Name[q]; mu_y, mu_t = v(nm, "PassYds"), v(nm, "PassTD"); y = (.78 * ryd / ryd.mean() + .22 * np.exp(.3 * r.standard_normal(sims) - .045)) * mu_y * k ** .5; keep = min(1.0, mu_t / max(rtd.mean(), 1e-6)); T = r.binomial(rtd.astype(int), keep) + r.poisson(max(mu_t - rtd.mean(), 0), sims)
        ints[t] = r.poisson(.75 * np.exp(-.18 * e - .15 * L)); qr = (v(nm, "RushYds") or 8) * np.exp(.55 * r.standard_normal(sims) - .15); qt = r.poisson((v(nm, "TDs") or .12) * tdf)
        out[:, q] = y / 25 + 4 * T - ints[t] + 3 * (y >= 300) + qr / 10 + 6 * qt; fg = r.poisson(1.6, sims); tds[t] = 7 * (T + rutd + qt) + 3 * fg; tds[t] = np.round(tds[t] * imp[t] / tds[t].mean())
        sk[t] = r.poisson(2.35 * np.exp(-.12 * e - .16 * L))
    for i in np.where(pos == "DST")[0]:
        o = opp[i]; fr = r.poisson(.5 * np.exp(-.1 * eff[o])); to = ints[o] + fr; out[:, i] = sk[o] + 2 * to + 6 * (r.random(sims) < 1 - .91 ** (to + .6)) + pa_pts(tds[o])
    d = pos == "DST"; m = out.mean(0); tgt = np.array([P.Proj[i] * PN[i] for i in range(n)])
    return np.where(d, out + (tgt - m), out * tgt / np.maximum(m, .1))                # DST shifted (keeps real spread), others scaled
