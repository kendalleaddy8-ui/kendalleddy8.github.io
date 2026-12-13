"""Aggregate rb_*.csv: mean p1/pt across seeds; show top 15 + Kendall's build."""
import glob, pandas as pd
D = pd.concat([pd.read_csv(f).assign(seed=f) for f in glob.glob("rb_*.csv")])
n = D.seed.nunique()
A = D.groupby("key").agg(p1=("p1", "sum"), pt=("pt", "sum"), dup=("dup", "mean"), sal=("sal", "first"), k=("seed", "count"))
A["p1"] /= n; A["pt"] /= n
A = A.sort_values("p1", ascending=False); A["rank"] = range(1, len(A) + 1)
pd.set_option("display.width", 250); pd.set_option("display.max_colwidth", 140)
print(n, "seeds,", len(A), "lineups"); print(A.head(15).round(3))
print(A[A.index.str.startswith("Matthew Golden | Christian Watson, Josh Allen, Josh Jacobs, Keon Coleman, Ty Johnson")].round(3))
A["cpt"] = A.index.str.split(r" \| ").str[0]
print(A.groupby("cpt").p1.max().sort_values(ascending=False).round(3))
