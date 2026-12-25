"""Single-game drive simulator for showdowns. Each team gets ~11 drives; every drive ends TD / FG / turnover / nothing, so skill TDs, kickers, sacks, turnovers
and points-allowed all come from the SAME scoreboard (the lognormal sim.py treats kickers/DST as loosely linked). Sims x players DK points, natural means (no rescale).
G = {team: dict(td, fg, to, sk, att, car, qb, qbrush, k, dst, ret)}; U = {player: dict(team, pos, rec, ypr, car, ypc, td, prush)}; td = expected TDs, prush = share by rush."""
import numpy as np
def pa(p): return np.select([p == 0, p <= 6, p <= 13, p <= 20, p <= 27, p <= 34], [10, 7, 4, 1, 0, -1], -4)

def drive_sim(G, U, order, sims=20000, seed=1, noise=.10, mult=None, tilt=0.0, pace=1.0):
    """noise = projection error (one draw per 1/20th of sims); tilt >0 pushes toward teams[0]; mult = {name: x} usage multiplier."""
    r = np.random.default_rng(seed); T = list(G); mult = mult or {}; blk = np.repeat(np.arange(20), int(np.ceil(sims / 20)))[:sims]
    pn = {n: np.exp(r.normal(0, noise, 20) - noise ** 2 / 2)[blk] * mult.get(n, 1) for n in order}
    g = r.standard_normal(sims); e = {T[0]: .3 * g + .95 * r.standard_normal(sims) + tilt, T[1]: .3 * g + .95 * r.standard_normal(sims) - tilt}
    nd = np.clip(np.round(11 * pace + r.normal(0, 1.1, sims)), 7, 15).astype(int); act = np.arange(15)[None] < nd[:, None]
    td, fg, to = {}, {}, {}
    for t in T:
        q = G[t]; pt = q['td'] / 11 * np.exp(.33 * e[t] - .055); pf = q['fg'] / 11 * np.exp(.08 * e[t]); po = q['to'] / 11 * np.exp(-.28 * e[t] - .04)
        x = r.random((sims, 15)); a, b, c = pt[:, None], (pt + pf)[:, None], (pt + pf + po)[:, None]
        td[t] = ((x < a) & act).sum(1); fg[t] = ((x >= a) & (x < b) & act).sum(1); to[t] = ((x >= b) & (x < c) & act).sum(1)
    dtd = {t: (r.random(sims) < 1 - .90 ** (to[o] + .35)).astype(int) for t, o in (T, T[::-1])}
    xp = {t: r.binomial(td[t] + dtd[t], .93) for t in T}; pts = {t: 6 * (td[t] + dtd[t]) + xp[t] + 3 * fg[t] for t in T}
    lead = {T[0]: (pts[T[0]] - pts[T[1]]) / 11.0}; lead[T[1]] = -lead[T[0]]; out = np.zeros((sims, len(order))); ix = {n: i for i, n in enumerate(order)}; info = dict(pts=pts)
    for t, o in (T, T[::-1]):
        q = G[t]; L = np.clip(lead[t], -2.2, 2.2); pv = np.exp(.09 * r.standard_normal(sims) - .11 * L) * pace; rv = np.exp(.10 * r.standard_normal(sims) + .19 * L) * pace; ye = np.exp(.10 * e[t] + .06 * (td[t] - q['td']) / 1.4)
        me = [n for n in U if U[n]['team'] == t]; W = np.stack([U[n]['td'] * r.gamma(5, .2, sims) * pn[n] if n in pn else np.full(sims, U[n]['td']) for n in me], 1); C = np.cumsum(W, 1) / W.sum(1, keepdims=True)
        tds = np.zeros((sims, len(me)), int); prtd = np.zeros(sims)
        for k in range(8):
            on = td[t] > k; j = (r.random(sims)[:, None] > C).sum(1).clip(0, len(me) - 1); np.add.at(tds, (np.arange(sims)[on], j[on]), 1)
        py = np.zeros(sims); rbs = [n for n in me if U[n].get('car', 0) > 3]; tot = sum(U[n]['car'] for n in rbs); sh = {n: U[n]['car'] * r.gamma(7, 1 / 7, sims) * pn.get(n, 1) for n in rbs}; ss = sum(sh.values())
        for j, n in enumerate(me):
            u = U[n]; k = pn.get(n, np.ones(sims)); rate = r.gamma(6, 1 / 6, sims); c = r.poisson(u['rec'] * k * pv * rate); y = np.where(c > 0, r.gamma(np.maximum(c, 1) * u.get('shape', 1.2), 1 / u.get('shape', 1.2)) * u['ypr'], 0) * ye
            rt = r.binomial(tds[:, j], u.get('prush', 0)); ct = tds[:, j] - rt; c = np.maximum(c, ct); y = np.maximum(y, 4. * ct); py += y; prtd += ct; ry = np.zeros(sims)
            if n in rbs: m = tot * sh[n] / ss ** .8 / tot ** .2 * rv; ry = m * u['ypc'] * ye * np.exp(.22 * r.standard_normal(sims) - .024)
            if n in ix and u['pos'] != 'QB': out[:, ix[n]] = c + y / 10 + ry / 10 + 6 * tds[:, j] + 3 * (y >= 100) + 3 * (ry >= 100)
            if u['pos'] == 'QB': qt, qn = rt, n
        it = r.binomial(to[t], .62); qr = q['qbrush'] * np.exp(.7 * r.standard_normal(sims) - .245)
        if qn in ix: out[:, ix[qn]] = py / 25 + 4 * prtd - it + 3 * (py >= 300) + qr / 10 + 6 * qt - .5 * (to[t] - it)
        d = r.choice([3, 4, 5], (sims, 8), p=q.get('dist', [.55, .30, .15])); f = (d * (np.arange(8)[None] < fg[t][:, None])).sum(1)
        if q['k'] in ix: out[:, ix[q['k']]] = f + xp[t]
        sk = r.poisson(G[o]['sk'] * np.exp(-.14 * e[o] + .16 * L)); out[:, ix[q['dst']]] = sk + 2 * to[o] + 6 * dtd[t] + pa(pts[o] - 0 * dtd[o])
        info[t] = dict(py=py, td=td[t], fg=fg[t], to=to[t])
    return out, info
