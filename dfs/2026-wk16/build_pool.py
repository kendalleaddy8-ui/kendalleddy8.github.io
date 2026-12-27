"""Wk16 Sunday main (8 games, 12/27). DK salaries from ESPN's table (42 key names confirmed on DK Network / FantasyLabs / CBS).
Base = .60 DraftKings Sportsbook props (gaps filled below from wk11-15 usage) + .40 ESPN/Clay. Players with no prop: MANUAL role number."""
import csv, os
H = os.path.dirname(os.path.abspath(__file__)); J = lambda f: os.path.join(H, f)
raw = {r["Name"].replace("Ted Hurst III", "Ted Hurst"): r for r in csv.DictReader(open(J("props_raw.csv")))}
F = lambda x: float(x) if x not in ("", None) else None
# (receptions, receiving yards, TDs) for pieces the book did not post; None = keep the posted number
FILL = {"Kenneth Walker III": (2.4, 17, None), "Chuba Hubbard": (None, 20, None), "Tony Pollard": (None, 18, None), "Rhamondre Stevenson": (None, 23, None), "Travis Etienne Jr.": (None, 17, None),
 "Derrick Henry": (1.6, 9, None), "Omarion Hampton": (1.8, 12, None), "Jaylen Warren": (2.2, 14, None), "Sean Tucker": (1.0, 7, None), "Emmett Johnson": (.8, 7, .14), "Braelon Allen": (1.2, 9, None),
 "Brian Robinson Jr.": (1.7, 12, None), "Breece Hall": (2.1, 14, None), "Ollie Gordon II": (2.3, 15, None), "Dylan Sampson": (None, 21, .24), "Jeremiyah Love": (1.4, 11, .28), "Quinshon Judkins": (1.7, 14, None),
 "Justice Hill": (3.4, 24, None), "Tyler Allgeier": (.9, 7, None), "Raheim Sanders": (.5, 4, .2), "Rico Dowdle": (2.4, 14, None), "Josh Williams": (2.6, 21, .17), "Mike Washington Jr.": (.6, 5, None),
 "Jonathon Brooks": (1.0, 9, .2), "Kaelon Black": (.6, 5, None), "Audric Estime": (.6, 5, None), "Khalil Herbert": (1.7, 13, .14),
 "Josh Downs": (None, None, .22), "Omar Cooper Jr.": (3.0, None, .2), "DeMario Douglas": (None, None, .17), "Harrison Wallace III": (None, None, .3), "Adonai Mitchell": (2.5, None, None), "Tre Tucker": (3.1, None, None),
 "Reggie Virgil": (2.8, None, .27), "Germie Bernard": (None, None, .18), "Chris Bell": (None, None, .2), "Ja'Kobi Lane": (None, None, .25), "Zachariah Branch": (None, None, .22), "Greg Dulcich": (None, None, .2)}
QBTD = {"Fernando Mendoza": .18, "Cam Ward": .14, "Brock Purdy": .17, "Shedeur Sanders": .19, "Patrick Mahomes": .12, "Bryce Young": .06, "Baker Mayfield": .11, "Tommy DeVito": .09, "Geno Smith": .08, "Daniel Jones": .12, "Carson Beck": .08, "Jacoby Brissett": .07}
MANUAL = {"Jordan Watkins": 8.3, "John Metchie III": 6.2, "Chris Blair": 5.2, "Cade Otton": 7.6, "Jack Bech": 5.6, "Calvin Ridley": 6.8, "Devaughn Vele": 5.8, "Romeo Doubs": 6.6, "Mason Taylor": 6.6, "Eli Raridon": 6.6, "Simi Fehoko": 5.4,
 "Demarcus Robinson": 5.0, "Jalen Nailor": 4.6, "Kevin Coleman Jr.": 6.0, "Brycen Tremayne": 3.6, "Kenyon Sadiq": 5.4, "Noah Gray": 4.8, "Alvin Kamara": 4.0, "Jaylen Wright": 4.0, "Panthers": 7.0, "Buccaneers": 7.8, "Saints": 8.0, "Dolphins": 5.9, "Falcons": 6.2}
OUT = {"Pat Freiermuth"}; rows, props = [], []
for r in csv.DictReader(open(J("espn_raw.csv"))):
    n, e = r["Name"], float(r["Base"])
    if n in OUT: continue
    if n in raw and n not in MANUAL:
        q = dict(raw[n]); q["Name"] = n; m = float(q["PropDK"]); rec, yd, td = FILL.get(n, (None,) * 3)
        if rec is not None and F(q["Rec"]) is None: q["Rec"] = rec; m += rec
        if yd is not None and F(q["RecYds"]) is None: q["RecYds"] = yd; m += yd / 10
        if td is not None and F(q["TDs"]) is None: q["TDs"] = td; m += 6 * td
        if n in QBTD: q["TDs"] = QBTD[n]; m += 6 * QBTD[n]
        if n == "Jacoby Brissett": q["RushYds"] = 4
        q["PropDK"] = round(m, 2); props.append(q); b = .6 * m + .4 * e
    else: b = MANUAL.get(n, e * (1 if r["Pos"] == "DST" else .85)); m = None
    rows.append([n, r["Rating"], r["Team"], r["Opponent"], r["Pos"], round(b, 1), int(r["Salary"])]); rows[-1].append((m, e))
w = csv.writer(open(J("espn_pool.csv"), "w", newline="")); w.writerow("Name Rating Team Opponent Pos Base Salary".split()); w.writerows(x[:7] for x in rows)
w = csv.DictWriter(open(J("props.csv"), "w", newline=""), fieldnames=list(props[0])); w.writeheader(); w.writerows(props)
for p in "QB RB WR TE DST".split():
    print("--", p); [print(f"{x[0]:22s}{x[2]:4s}${x[6]:<6}{x[5]:5.1f}  mkt {x[7][0] if x[7][0] else 0:5.1f} espn {x[7][1]:5.1f}  {x[5]/x[6]*1000:.2f}x") for x in sorted((x for x in rows if x[4] == p), key=lambda x: -x[5])[:{"QB": 16, "RB": 24, "WR": 34, "TE": 16, "DST": 16}[p]]]
