"""Wk16 Saturday (CIN@IND 4:30, WAS@MIN 8:00 ET, 12/26). DK salaries from the FantasyPros page (match Kendall's screenshot).
Base = DraftKings Sportsbook props .55 / ESPN Clay .30 / DK Network projections .15; ADD = receiving or TDs with no prop posted (wk10-15 usage)."""
import re, sys, os, csv
H = os.path.dirname(os.path.abspath(__file__)); T = {"CIN": "IND", "IND": "CIN", "WAS": "MIN", "MIN": "WAS"}; KICK = {"CIN": "4:30", "IND": "4:30", "WAS": "8:00", "MIN": "8:00"}
NICK = {"Cincinnati Bengals": "Bengals", "Indianapolis Colts": "Colts", "Minnesota Vikings": "Vikings", "Washington Commanders": "Commanders"}; sal = []
for l in open(sys.argv[1], errors="ignore"):
    m = re.match(r"\s*(?:\d+|-) (.+?) \((CIN|IND|WAS|MIN) - (QB|RB|WR|TE|DST)\) Sat .*?\$([\d,]+) ", l)
    if m: sal.append((NICK.get(m[1], m[1]), m[2], m[3], int(m[4].replace(",", ""))))
ADD = {"Chase Brown": 2.4, "Samaje Perine": 3.1, "Aaron Jones Sr.": 5.0, "Jordan Mason": 1.0, "Jacory Croskey-Merritt": 1.6, "Austin Ekeler": 4.6, "Rachaad White": 2.4, "Seth McGowan": 2.1, "Anthony Gould": 1.1,
       "Laquon Treadwell": 3.8, "Chig Okonkwo": 1.1, "Jayden Daniels": 1.5}
CLAY = {"Joe Burrow": 20.5, "Anthony Richardson Sr.": 17.8, "Kirk Cousins": 15.0, "Jayden Daniels": 13.9, "Jonathan Taylor": 18.1, "Chase Brown": 15.5, "Aaron Jones Sr.": 10.5, "Jacory Croskey-Merritt": 10.0, "Jordan Mason": 8.0,
        "Ja'Marr Chase": 21.9, "Tee Higgins": 14.8, "Justin Jefferson": 20.6, "Jordan Addison": 11.6, "Stefon Diggs": 10.5, "Antonio Williams": 8.9, "Anthony Gould": 7.9, "Laquon Treadwell": 7.4, "T.J. Hockenson": 11.8, "Tyler Warren": 10.4}
DK = {"Joe Burrow": 29.5, "Anthony Richardson Sr.": 17.0, "Kirk Cousins": 20.0, "Jayden Daniels": 15.0, "Jonathan Taylor": 17.6, "Chase Brown": 15.7, "Aaron Jones Sr.": 12.6, "Jacory Croskey-Merritt": 9.9, "Jordan Mason": 7.9, "Samaje Perine": 7.4,
      "Austin Ekeler": 4.8, "Ja'Marr Chase": 23.3, "Tee Higgins": 20.8, "Justin Jefferson": 17.4, "Stefon Diggs": 11.3, "Antonio Williams": 10.0, "Jordan Addison": 9.5, "Laquon Treadwell": 4.7, "Anthony Gould": 3.5, "T.J. Hockenson": 12.6, "Tyler Warren": 10.9, "Chig Okonkwo": 5.7}
MANUAL = {"Mike Gesicki": 6.2, "Andrei Iosivas": 4.0, "Drew Sample": 3.5, "Jack Endries": 3.0, "Dohnte Meyers": 3.0, "Colbie Young": 2.6, "Deion Burks": 2.6, "Ashton Dulin": 3.6, "Quez Watkins": 2.8, "Ben Yurosek": 3.7, "Myles Price": 4.7,
          "Tai Felton": 2.5, "Cody White": 2.2, "Ben Sinnott": 2.6, "Jaden Bradley": 3.0, "Brandon Aiyuk": 3.0, "Vikings": 8.0, "Commanders": 4.7, "Bengals": 5.0, "Colts": 2.9}
pr = {r["Name"]: float(r["PropDK"]) for r in csv.DictReader(open(os.path.join(H, "props.csv")))}; rows, S = [], []
for n, t, p, s in sal:
    S.append((n, t, T[t], p, s, KICK[t])); parts = [(w, d[n] + a) for w, d, a in ((.55, pr, ADD.get(n, 0)), (.30, CLAY, 0), (.15, DK, 0)) if n in d]
    b = MANUAL[n] if n in MANUAL else sum(w * v for w, v in parts) / sum(w for w, _ in parts) if parts else None
    if b: rows.append((n, "", t, T[t], p, round(b, 1), s))
need = (set(MANUAL) | set(CLAY) | set(DK) | set(pr)) - {r[0] for r in rows}; assert not need, f"no salary row for {need}"
w = csv.writer(open(os.path.join(H, "fp_salaries.csv"), "w", newline="")); w.writerow("Name Team Opponent Pos Salary Kick".split()); w.writerows(S)
rows.sort(key=lambda r: -r[5]); w = csv.writer(open(os.path.join(H, "espn_pool.csv"), "w", newline="")); w.writerow("Name Rating Team Opponent Pos Base Salary".split()); w.writerows(rows)
for r in rows: print(f"{r[4]:3s} {r[0]:22s} {r[2]:3s} ${r[6]:>5} {r[5]:5.1f}  {r[5]/r[6]*1000:.2f}x")
