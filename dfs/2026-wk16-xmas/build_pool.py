"""Wk16 Christmas slate (GB@CHI 1:00, BUF@DEN 4:30, LAR@SEA 8:15 ET, Fri 12/25). Verified DK salaries (FantasyPros page = Kendall's screenshots).
Base = weighted blend: DraftKings Sportsbook props .55 / ESPN Clay .30 / FantasyPros .15 (weights renormalised when one is missing).
RB receiving + TDs with no prop posted are added from wk11-15 usage (ADD). Players without props or Clay: MANUAL from box-score usage.
  python3 -I build_pool.py <fantasypros salary txt>"""
import re, sys, os, csv
H = os.path.dirname(os.path.abspath(__file__)); T = {"GB": "CHI", "CHI": "GB", "BUF": "DEN", "DEN": "BUF", "LAR": "SEA", "SEA": "LAR"}
KICK = {"GB": "1:00", "CHI": "1:00", "BUF": "4:30", "DEN": "4:30", "LAR": "8:15", "SEA": "8:15"}
NICK = {"Seattle Seahawks": "Seahawks", "Los Angeles Rams": "Rams", "Chicago Bears": "Bears", "Green Bay Packers": "Packers", "Buffalo Bills": "Bills", "Denver Broncos": "Broncos"}
sal = []
for l in open(sys.argv[1], errors="ignore"):
    m = re.match(r"\s*(?:\d+|-) (.+?) \((GB|CHI|BUF|DEN|LAR|SEA) - (QB|RB|WR|TE|DST)\) Fri .*?\$([\d,]+) ", l)
    if m: sal.append((NICK.get(m[1], m[1]), m[2], m[3], int(m[4].replace(",", ""))))
ADD = {"James Cook III": 3.1, "Blake Corum": 2.9, "Emanuel Wilson": 2.7, "Josh Jacobs": 3.7, "Jonah Coleman": 3.7, "D'Andre Swift": 5.4, "Kyle Monangai": 2.1,
       "Kyren Williams": 1.5, "Jaylen Waddle": 1.8, "Savion Williams": 1.1, "Colby Parkinson": 1.35, "Konata Mumpfield": 1.35, "Joe Mixon": 1.6, "Cooper Kupp": 2.3, "Josh Allen": -0.2}
CLAY = {"Caleb Williams": 19.6, "Jordan Love": 17.8, "D'Andre Swift": 15.9, "Josh Jacobs": 15.9, "Kyle Monangai": 11.2, "Matthew Golden": 16.5, "Christian Watson": 16.3,
        "Luther Burden III": 13.2, "Rome Odunze": 12.5, "Savion Williams": 9.4, "Kalif Raymond": 7.7, "Colston Loveland": 9.9, "Josh Allen": 20.8, "Bo Nix": 17.1,
        "James Cook III": 16.0, "Jonah Coleman": 14.8, "RJ Harvey": 12.4, "Pat Bryant": 12.7, "DJ Moore": 12.7, "Khalil Shakir": 11.9, "Jaylen Waddle": 9.8,
        "Dalton Kincaid": 7.7, "Sam Darnold": 12.9, "Matthew Stafford": 10.5, "Blake Corum": 16.4, "Emanuel Wilson": 11.0, "Joe Mixon": 5.5, "Kyren Williams": 9.4,
        "Jaxon Smith-Njigba": 19.9, "Konata Mumpfield": 9.0, "Cooper Kupp": 7.2, "Colby Parkinson": 8.8, "AJ Barner": 7.2}
FP = {"Josh Allen": 23.2, "Caleb Williams": 20.4, "James Cook III": 17.6, "Jaxon Smith-Njigba": 22.6, "Christian Watson": 17.6, "Matthew Golden": 17.6, "Colston Loveland": 9.8}  # DK bonuses added
MANUAL = {"Evan Engram": 5.0, "Adam Trautman": 4.3, "Troy Franklin": 4.8, "Courtland Sutton": 3.6, "Keon Coleman": 4.6, "Jonnu Smith": 4.4, "Max Klare": 3.5, "Sam Roush": 3.5,
          "Xavier Smith": 3.6, "Tutu Atwell": 3.8, "Rashid Shaheed": 3.5, "Zavion Thomas": 3.8, "Chris Brooks": 5.2, "Ty Johnson": 4.0, "Kalif Raymond": 6.8,
          "Seahawks": 7.2, "Rams": 6.7, "Bears": 5.3, "Packers": 4.8, "Bills": 4.6, "Broncos": 4.5}
pr = {r["Name"]: float(r["PropDK"]) for r in csv.DictReader(open(os.path.join(H, "props.csv")))}
rows, S = [], []
for n, t, p, s in sal:
    S.append((n, t, T[t], p, s, KICK[t])); parts = []
    if n in pr and n not in ("Chris Brooks", "Ty Johnson"): parts.append((.55, pr[n] + ADD.get(n, 0)))
    if n in CLAY: parts.append((.30, CLAY[n]))
    if n in FP: parts.append((.15, FP[n]))
    b = MANUAL[n] if n in MANUAL else sum(w * v for w, v in parts) / sum(w for w, _ in parts) if parts else None
    if b: rows.append((n, "", t, T[t], p, round(b, 1), s))
need = (set(MANUAL) | set(CLAY)) - {r[0] for r in rows}
assert not need, f"no salary row for {need}"
w = csv.writer(open(os.path.join(H, "fp_salaries.csv"), "w", newline="")); w.writerow("Name Team Opponent Pos Salary Kick".split()); w.writerows(S)
rows.sort(key=lambda r: -r[5]); w = csv.writer(open(os.path.join(H, "espn_pool.csv"), "w", newline="")); w.writerow("Name Rating Team Opponent Pos Base Salary".split()); w.writerows(rows)
for r in rows: print(f"{r[4]:3s} {r[0]:22s} {r[2]:3s} ${r[6]:>5} {r[5]:5.1f}  {r[5]/r[6]*1000:.2f}x")
