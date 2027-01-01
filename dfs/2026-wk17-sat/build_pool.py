"""Wk17 Saturday (WAS@JAX 4:30, KC@LAC 8:00 ET, 1/2/27). Prices from DraftKings' own list (dg 158903).
Base = DK Sportsbook props .55 / ESPN Clay .30 / DK Network .15; ADD = receiving, rushing TDs or interceptions with no prop posted (last-4-game usage)."""
import os, csv, json
H = os.path.dirname(os.path.abspath(__file__)); T = {"WAS": "JAX", "JAX": "WAS", "KC": "LAC", "LAC": "KC"}
ADD = {"Patrick Mahomes": .2, "Trevor Lawrence": .6, "Jayden Daniels": 1.0, "Justin Herbert": .5, "Kenneth Walker III": 4.4, "Bhayshul Tuten": 1.3, "J.K. Dobbins": 1.2, "Jacory Croskey-Merritt": 1.6, "Omarion Hampton": 3.5,
       "Emmett Johnson": 2.9, "Austin Ekeler": 3.1, "Keaton Mitchell": 1.8, "Chig Okonkwo": .9, "David Njoku": 1.0}
CLAY = {"Trevor Lawrence": 16.0, "Jayden Daniels": 13.1, "Patrick Mahomes": 16.8, "Justin Herbert": 12.4, "Bhayshul Tuten": 12.8, "Jacory Croskey-Merritt": 9.6, "Kenneth Walker III": 21.2, "Omarion Hampton": 11.4, "Parker Washington": 15.1,
        "Antonio Williams": 10.8, "Jakobi Meyers": 10.3, "Stefon Diggs": 9.1, "Ladd McConkey": 10.8, "Rashee Rice": 10.6, "Quentin Johnston": 7.8, "Josh Downs": 7.6, "Travis Kelce": 13.9}
DK = {"Patrick Mahomes": 20.6, "Trevor Lawrence": 19.9, "Jayden Daniels": 15.4, "Justin Herbert": 12.8, "Kenneth Walker III": 27.1, "Bhayshul Tuten": 15.4, "Jacory Croskey-Merritt": 10.7, "Omarion Hampton": 9.9, "J.K. Dobbins": 8.1,
      "Emmett Johnson": 4.9, "Austin Ekeler": 4.6, "Parker Washington": 15.4, "Antonio Williams": 12.5, "Jakobi Meyers": 11.5, "Rashee Rice": 11.5, "Ladd McConkey": 10.7, "Stefon Diggs": 11.0, "Josh Downs": 9.3, "Quentin Johnston": 7.1,
      "Travis Kelce": 13.5, "Brenton Strange": 7.6, "Chig Okonkwo": 5.6}
MANUAL = {"Cyrus Allen": 5.4, "Josh Cameron": 5.3, "Chris Rodriguez Jr.": 4.4, "Rachaad White": 3.0, "Charlie Kolar": 5.8, "Oronde Gadsden II": 3.3, "Noah Gray": 3.8, "Ben Sinnott": 2.9, "Nate Boerkircher": 2.9, "Derius Davis": 3.0,
          "KeAndre Lambert-Smith": 2.4, "Tre' Harris": 3.0, "Jauan Jennings": 3.2, "Jaden Bradley": 3.1, "Van Jefferson": 2.9, "Travis Hunter": 1.9, "CJ Williams": 1.8, "Andrew Armstrong": 2.0,
          "Chiefs": 7.9, "Jaguars": 7.2, "Commanders": 4.9, "Chargers": 3.9}
OWN = {'Patrick Mahomes': 42, 'Trevor Lawrence': 33, 'Jayden Daniels': 12, 'Justin Herbert': 13, 'Kenneth Walker III': 82, 'Bhayshul Tuten': 45, 'Jacory Croskey-Merritt': 33, 'Omarion Hampton': 34, 'J.K. Dobbins': 18, 'Emmett Johnson': 8, 'Austin Ekeler': 4, 'Chris Rodriguez Jr.': 2, 'Rachaad White': 1, 'Keaton Mitchell': 1, 'Parker Washington': 62, 'Jakobi Meyers': 46, 'Ladd McConkey': 42, 'Rashee Rice': 47, 'Antonio Williams': 48, 'Stefon Diggs': 32, 'Josh Downs': 27, 'Quentin Johnston': 26, 'Josh Cameron': 6, 'Cyrus Allen': 9, 'Derius Davis': 1, "Tre' Harris": 1, 'KeAndre Lambert-Smith': 0.6, 'Jauan Jennings': 1, 'Jaden Bradley': 0.8, 'Van Jefferson': 0.8, 'Travis Hunter': 0.6, 'CJ Williams': 0.4, 'Andrew Armstrong': 0.5, 'Travis Kelce': 62, 'Brenton Strange': 36, 'Chig Okonkwo': 9, 'David Njoku': 7, 'Charlie Kolar': 6, 'Oronde Gadsden II': 1.2, 'Noah Gray': 1.5, 'Ben Sinnott': 0.8, 'Nate Boerkircher': 0.8, 'Chiefs': 37, 'Jaguars': 36, 'Commanders': 17, 'Chargers': 10}
NUDGE = {"Brenton Strange": .3, "Bhayshul Tuten": -.4, "Omarion Hampton": -.3, "David Njoku": -.5, "Chig Okonkwo": -.5, "Kenneth Walker III": .2}   # own play-by-play read: WAS v TE, JAX goal-line split, LAC v RB, LAC tight-end committee
SCR = {"WAS-JAX": [
  ["Strange over the middle, Washington safeties out", .12, {"Brenton Strange": 1.45, "Trevor Lawrence": 1.06, "Parker Washington": .95}],
  ["Rodriguez takes the goal line", .09, {"Chris Rodriguez Jr.": 1.9, "Bhayshul Tuten": .72}],
  ["Jags lead, run split", .30, {"Bhayshul Tuten": 1.18, "J.K. Dobbins": 1.3, "Chris Rodriguez Jr.": 1.2, "Jaguars": 1.3, "Trevor Lawrence": .95, "Antonio Williams": 1.06, "Stefon Diggs": 1.06, "Jacory Croskey-Merritt": .8}],
  ["Lawrence throws on a bad pass defense", .26, {"Trevor Lawrence": 1.15, "Parker Washington": 1.15, "Jakobi Meyers": 1.12, "Brenton Strange": 1.12, "Josh Cameron": 1.15, "Bhayshul Tuten": .93, "J.K. Dobbins": .85, "Commanders": .8}],
  ["Both throw, shootout", .16, {"Trevor Lawrence": 1.12, "Parker Washington": 1.1, "Jakobi Meyers": 1.1, "Jayden Daniels": 1.18, "Antonio Williams": 1.18, "Stefon Diggs": 1.15, "Chig Okonkwo": 1.1, "Jaguars": .7, "Commanders": .7}],
  ["Dobbins takes over the backfield", .12, {"Bhayshul Tuten": .68, "J.K. Dobbins": 1.65}],
  ["Washington ball control, upset", .16, {"Jacory Croskey-Merritt": 1.35, "Jayden Daniels": 1.08, "Commanders": 1.7, "Trevor Lawrence": .87, "Bhayshul Tuten": .82, "J.K. Dobbins": .8, "Jaguars": .65}]],
 "KC-LAC": [
  ["Walker breaks a big one on a soft run defense", .12, {"Kenneth Walker III": 1.3, "Chiefs": 1.1, "Patrick Mahomes": .93, "Travis Kelce": .93}],
  ["Herbert chases all night", .10, {"Justin Herbert": 1.08, "Ladd McConkey": 1.2, "Quentin Johnston": 1.2, "Charlie Kolar": 1.1, "Omarion Hampton": .75, "Chiefs": 1.25}],
  ["Chiefs lead, Walker closes", .36, {"Kenneth Walker III": 1.15, "Emmett Johnson": 1.3, "Chiefs": 1.25, "Patrick Mahomes": .93, "Omarion Hampton": .88, "Ladd McConkey": 1.05}],
  ["Mahomes short passing", .26, {"Patrick Mahomes": 1.15, "Travis Kelce": 1.13, "Rashee Rice": 1.18, "Josh Downs": 1.15, "Cyrus Allen": 1.15, "Kenneth Walker III": .92}],
  ["Herbert keeps it close", .20, {"Justin Herbert": 1.25, "Ladd McConkey": 1.15, "Quentin Johnston": 1.25, "Charlie Kolar": 1.15, "David Njoku": 1.1, "Patrick Mahomes": 1.08, "Chiefs": .6}],
  ["Downs and Allen take the Worthy snaps", .08, {"Josh Downs": 1.25, "Cyrus Allen": 1.5, "Rashee Rice": .95}],
  ["Chargers slow it down with Hampton", .10, {"Omarion Hampton": 1.35, "Chargers": 1.6, "Patrick Mahomes": .85, "Kenneth Walker III": .88, "Chiefs": .8}]]}
json.dump(SCR, open(os.path.join(H, "scripts.json"), "w"), indent=1)
pr = {r["Name"]: float(r["PropDK"]) for r in csv.DictReader(open(os.path.join(H, "props.csv")))}; rows = []
for r in csv.DictReader(open(os.path.join(H, "dk_salaries.csv"))):
    n, s, t, p = r["Name"].strip(), int(r["Salary"]), r["Team"], r["Pos"]
    if r["Status"] in ("OUT", "IR"): continue
    parts = [(w, d[n] + a) for w, d, a in ((.55, pr, ADD.get(n, 0)), (.30, CLAY, 0), (.15, DK, 0)) if n in d]
    b = MANUAL[n] if n in MANUAL else sum(w * v for w, v in parts) / sum(w for w, _ in parts) if parts else None
    if b: b += NUDGE.get(n, 0)
    if b: rows.append((n, "", t, T[t], p, round(b, 1), s))
have = {r[0] for r in rows}; need = (set(MANUAL) | set(CLAY) | set(DK) | set(pr) | set(OWN) | set(ADD) | {n for L in SCR.values() for x in L for n in x[2]}) - have; assert not need, need
rows.sort(key=lambda r: (r[4], -r[6], r[0])); w = csv.writer(open(os.path.join(H, "espn_pool.csv"), "w", newline="")); w.writerow("Name Rating Team Opponent Pos Base Salary".split()); w.writerows(rows)
w = csv.writer(open(os.path.join(H, "overrides.csv"), "w", newline="")); w.writerow("Name Base Mult Own Status Tag Note".split()); w.writerows([n, "", "", o, "", "", "our ownership estimate"] for n, o in OWN.items())
open(os.path.join(H, "lines.csv"), "w").write("Team,Opponent,Spread,Total,OpenTotal,Kick,PROE,Pace,WxPass,WxRun,WxDST\nWAS,JAX,6.5,43.5,,4:30,,,,,\nJAX,WAS,-6.5,43.5,,4:30,,,,,\nKC,LAC,-7,43.5,,8:00,,,,,\nLAC,KC,7,43.5,,8:00,,,,,\n")
open(os.path.join(H, "injuries.csv"), "w").write("Name,Status\nStefon Diggs,Q\nTravis Hunter,Q\nTre' Harris,Q\n")
for r in rows: print(f"{r[4]:3s} {r[0]:22s} {r[2]:3s} ${r[6]:>5} {r[5]:5.1f} {r[5]/r[6]*1000:.2f}x own {OWN[r[0]] if r[0] in OWN else 0}")
