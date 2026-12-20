"""Alternate-world builder for robustness checks (Wk15 2026). Copies a week's engine inputs into <out_dir>, applies
projection multipliers and/or ownership overrides, and rebuilds the field/sim npz there, so kgrade.py / kscen.py can grade
the same lineup sets under a different set of assumptions.
  python3 kworld.py <week> <out_dir> [--mult "Name:1.1,Name2:0.9"] [--own "Name:20,Name2:40"] [--own-scale 1.3] [--sims 30000]
--mult applies to Proj in the cands pool; --own sets explicit ownership; --own-scale multiplies every explicit Own >= 15 (chalk)."""
import os, sys, shutil, argparse, subprocess, pandas as pd

a = argparse.ArgumentParser(); a.add_argument("week"); a.add_argument("out")
a.add_argument("--mult", default=""); a.add_argument("--own", default=""); a.add_argument("--own-scale", type=float, default=1.0)
a.add_argument("--sims", type=int, default=30000); a.add_argument("--field", type=int, default=150000); a = a.parse_args()
os.makedirs(a.out, exist_ok=True)
for f in ["lines.csv", "overrides.csv", "own_est.csv", "pool_run.csv", "trenches.csv", "injuries.csv"]:
    if os.path.exists(os.path.join(a.week, f)): shutil.copy(os.path.join(a.week, f), a.out)
pool, C = pd.read_pickle(os.path.join(a.week, "cands_run.pkl"))
pool = pool.copy()
for kv in filter(None, a.mult.split(",")):
    n, m = kv.rsplit(":", 1); hit = pool.Name == n
    if not hit.any(): print("WARNING no player", n)
    pool.loc[hit, "Proj"] = pool.loc[hit, "Proj"] * float(m)
pd.to_pickle((pool, C), os.path.join(a.out, "cands_run.pkl"))
ov = pd.read_csv(os.path.join(a.out, "overrides.csv"))
if a.own_scale != 1.0:
    m = ov.Own.notna() & (ov.Own >= 15); ov.loc[m, "Own"] = (ov.loc[m, "Own"] * a.own_scale).clip(upper=70)
for kv in filter(None, a.own.split(",")):
    n, o = kv.rsplit(":", 1)
    if (ov.Name == n).any(): ov.loc[ov.Name == n, "Own"] = float(o)
    else: ov.loc[len(ov)] = {"Name": n, "Own": float(o)}
ov.to_csv(os.path.join(a.out, "overrides.csv"), index=False)
npz = os.path.join(a.out, "world.npz")
subprocess.run([sys.executable, "-u", os.path.join(os.path.dirname(os.path.abspath(__file__)), "fieldprep.py"), a.out, npz,
                "--sims", str(a.sims), "--field", str(a.field)], check=True)
print("world ready:", npz)
