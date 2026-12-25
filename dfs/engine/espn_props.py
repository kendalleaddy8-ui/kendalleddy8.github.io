"""ESPN odds page (DraftKings Sportsbook board) -> prop-implied DK points.  python3 -I espn_props.py <odds.html> [...] > props.csv
Over/unders + milestone ladders are de-vigged; ladder survival curves are integrated for mean yards and the 100/300-yard bonus.
TDs: Poisson mean from the anytime-TD price. Missing pieces are left blank (never guessed)."""
import re, sys, json, math, collections
def load(f):
    t = open(f, encoding="utf-8", errors="ignore").read()
    return json.loads(re.search(r"__espnfitt__'\]=(\{.*?\});</script>", t, re.S).group(1))
def p(o):
    try: o = float(str(o).replace("+", ""))
    except (TypeError, ValueError): return None
    return 100 / (o + 100) if o > 0 else -o / (-o + 100)
LAD, TDV = 0.955, 0.92                                             # one-sided prices: typical hold removed
def fair(a, b): return a / (a + b)
def pois_over(line, target):                                       # Poisson mean with P(X > line) = target
    lo, hi = 0.01, 60.0; k = int(math.floor(line))
    for _ in range(60):
        m = (lo + hi) / 2; q = 1 - sum(math.exp(-m) * m ** i / math.factorial(i) for i in range(k + 1))
        lo, hi = (m, hi) if q < target else (lo, m)
    return m
def main(files):
    R = collections.defaultdict(dict)
    for f in files:
        pb = load(f)["page"]["content"]["gamepackage"]["propBets"]; nm, tm = {}, {}
        def walk(o):
            if isinstance(o, dict):
                if o.get("entityType") == "athlete" and "id" in o and "displayName" in o:
                    nm[o["id"]] = o["displayName"]; m = re.search(r"scoreboard/(\w+)\.png", o.get("logo") or ""); tm[o["id"]] = m.group(1).upper() if m else ""
                for v in o.values(): walk(v)
            elif isinstance(o, list):
                for v in o: walk(v)
        walk(pb)
        for cat in pb:
            for blk in cat.get("odds", []):
                h, t = blk.get("headers") or [], blk.get("displayName", "")
                for a in blk.get("athletes", []):
                    k = (nm.get(a["id"], a["id"]), tm.get(a["id"], "")); v = a["values"]
                    if cat["displayName"].startswith("Touchdown"):
                        for lab, x in zip(h, v):
                            if x.get("odds"): R[k][lab] = p(x["odds"])
                    elif "Milestones" in t:
                        L = [(float(lab.rstrip("+")), p(x["odds"])) for lab, x in zip(h, v) if x.get("odds") and p(x["odds"])]
                        if L: R[k][t.replace(" Milestones", "") + "|lad"] = L
                    elif len(v) >= 2 and v[0].get("line") and v[0].get("odds") and v[1].get("odds"):
                        R[k][t + "|ou"] = (float(v[0]["line"][1:]), fair(p(v[0]["odds"]), p(v[1]["odds"])))
    def yards(r, key, cap):                                        # (mean, P(bonus)) from ladder, anchored on the O/U
        L = sorted(r.get(key + "|lad", [])); ou = r.get(key + "|ou")
        if not L and not ou: return None
        S = {x: q * LAD for x, q in L}
        if ou: S[ou[0]] = ou[1]
        xs = sorted(S); ys = []; m = 1.0
        for x in xs: m = min(m, S[x]); ys.append(m)
        X, Y = [0.0] + xs, [max(0.97, ys[0])] + ys; area = sum((X[i + 1] - X[i]) * (Y[i] + Y[i + 1]) / 2 for i in range(len(X) - 1))
        if len(xs) == 1: area = xs[0] * 1.12                       # O/U only: right-skewed yards, mean ~12% above the median
        else:
            s = max(xs[-1] - xs[-2], 1); r_ = min(max(Y[-1] / max(Y[-2], 1e-6), 0.3), 0.9); area += Y[-1] * s / max(-math.log(r_), .1)
        b = None
        for i in range(len(X) - 1):
            if X[i] <= cap <= X[i + 1]: b = Y[i] + (Y[i + 1] - Y[i]) * (cap - X[i]) / max(X[i + 1] - X[i], 1e-9)
        if b is None: b = Y[-1] * 0.4 if X[-1] < cap else 0.0
        return area, b
    print("Name,Team,PropDK,RecYds,Rec,RushYds,PassYds,PassTD,TDs,P100rec,P100rush,P300,Parts")
    for (n, t), r in sorted(R.items(), key=lambda z: z[0]):
        ry, ru, py = yards(r, "Receiving Yards", 100), yards(r, "Rushing Yards", 100), yards(r, "Passing Yards", 300)
        rc = pois_over(*r["Receptions|ou"]) if "Receptions|ou" in r else None
        if rc is None and r.get("Receptions|lad"):
            x, q = min(r["Receptions|lad"], key=lambda z: abs(z[1] - .5)); rc = pois_over(x - 1, q * LAD)
        pt = pois_over(*r["Passing Touchdowns|ou"]) if "Passing Touchdowns|ou" in r else None
        td = -math.log(1 - min(r["Anytime TD"] * TDV, .97)) if r.get("Anytime TD") else None
        if not (ry or ru or py): continue
        dk = 0.0
        if ry: dk += ry[0] / 10 + 3 * ry[1]
        if rc: dk += rc
        if ru: dk += ru[0] / 10 + 3 * ru[1]
        if py: dk += py[0] / 25 + 3 * py[1] - 0.75
        if pt: dk += 4 * pt
        if td: dk += 6 * td
        g = lambda z, d=2: "" if z is None else round(z, d)
        parts = "+".join(k for k, z in [("recyd", ry), ("rec", rc), ("rush", ru), ("pass", py), ("ptd", pt), ("td", td)] if z)
        print(",".join(map(str, [n, t, round(dk, 2), g(ry and ry[0], 1), g(rc), g(ru and ru[0], 1), g(py and py[0], 1), g(pt), g(td), g(ry and ry[1]), g(ru and ru[1]), g(py and py[1]), parts])))
main(sys.argv[1:])
