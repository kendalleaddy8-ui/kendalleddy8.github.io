"""QB duel: compare chosen QBs (and their natural stacks) on the same simulated slates.
Usage: python3 qbduel.py <week> "QB1,QB2,..." [extra players to profile...]
Per QB: salary, own, median/p90/p99, P(>=25/30/35), P(5x salary value), and his best 2-pass-catcher stack:
P(stack >= 75 / 90) and stack-points per $1k at p95. Also P(this QB is the top scorer among the listed QBs)."""
import os, sys, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sim import simulate
W = sys.argv[1]; qbs = [q.strip() for q in sys.argv[2].split(",")]; extra = sys.argv[3:]
pool = pd.read_csv(os.path.join(W, "pool_run.csv")).reset_index(drop=True); ix = {n: i for i, n in enumerate(pool.Name)}
N = int(os.environ.get("QD_SIMS", 100000)); S = np.vstack([simulate(pool, N // 4, seed=31000 + k) for k in range(4)])
rows = []; Q = np.stack([S[:, ix[q]] for q in qbs], 1); best = Q.argmax(1)
for j, q in enumerate(qbs):
    r = pool.iloc[ix[q]]; x = S[:, ix[q]]
    mates = pool[(pool.Team == r.Team) & pool.Pos.isin(["WR", "TE"])].sort_values("Proj", ascending=False).head(2)
    st = x + S[:, [ix[m] for m in mates.Name]].sum(1); sal = r.Salary + mates.Salary.sum()
    rows.append(dict(QB=q, Tm=r.Team, Opp=r.Opponent, Sal=r.Salary, Own=r.Own, Proj=round(r.Proj, 1), Med=round(np.median(x), 1),
                     P90=round(np.percentile(x, 90), 1), P99=round(np.percentile(x, 99), 1),
                     **{"P>=25": f"{(x>=25).mean():.1%}", "P>=30": f"{(x>=30).mean():.1%}", "P>=35": f"{(x>=35).mean():.1%}"},
                     **{"P(5x)": f"{(x >= 5 * r.Salary / 1000).mean():.1%}", "P(top QB)": f"{(best == j).mean():.1%}"},
                     Stack=" + ".join(mates.Name), **{"Stk>=75": f"{(st>=75).mean():.1%}", "Stk>=90": f"{(st>=90).mean():.1%}",
                     "Stk p95/$1k": round(np.percentile(st, 95) / sal * 1000, 2)}))
pd.set_option("display.width", 250); print(pd.DataFrame(rows).to_string(index=False))
for n in extra:
    r = pool.iloc[ix[n]]; x = S[:, ix[n]]
    print(f"{n:22s} {r.Team} vs {r.Opponent} ${r.Salary} own {r.Own}% proj {r.Proj:.1f} · med {np.median(x):.1f} · p90 {np.percentile(x,90):.1f} · P>=20 {(x>=20).mean():.1%} · P>=25 {(x>=25).mean():.1%} · P>=30 {(x>=30).mean():.1%} · P(4x) {(x>=4*r.Salary/1000).mean():.1%}")
