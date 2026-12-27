"""Football-view multipliers (Sunday morning read of injuries, matchups, coaching). Used as a separate set of test worlds, not in the base projections.
python3 football_view.py <out cands_run.pkl>"""
import pandas as pd, sys, os
H = os.path.dirname(os.path.abspath(__file__))
M = {"Kenneth Walker III": .94, "Patrick Mahomes": .98, "Christian McCaffrey": 1.04, "George Kittle": 1.05,          # SF allows fewest rush yds (83/g); Evans + Samuel out
 "Garrett Wilson": .92, "Adonai Mitchell": 1.05, "Rhamondre Stevenson": .97, "Breece Hall": 1.03, "Braelon Allen": 1.05,    # Gonzalez has allowed Wilson 10-92 on 68 matchups; Barmore out
 "Chuba Hubbard": 1.04, "Bryce Young": 1.05, "Tetairoa McMillan": 1.03,                                                    # Benton + Harmon out; Young two straight 300-yd, 4-TD games
 "Spencer Rattler": 1.03, "Chris Olave": 1.03, "Juwan Johnson": 1.12, "Tyler Allgeier": .92, "Trey McBride": 1.02, "Saints": 1.05,  # ARI last in EPA/dropback, bad v TEs; Love back
 "Justin Herbert": 1.04, "Ladd McConkey": 1.05, "Quentin Johnston": 1.06, "Ollie Gordon II": 1.03, "Chargers": 1.04,       # Herbert 27.5/g since the coordinator change; Harris, Henley, MIA guard out
 "Zay Flowers": 1.05, "Jacoby Brissett": 1.04, "Shedeur Sanders": 1.04, "KC Concepcion": 1.05, "Denzel Boston": 1.05, "Harold Fannin Jr.": 1.03, "Ravens": .90, "Browns": .97,  # Green, Hendrickson, Wiggins, Hawkins out; Campbell, Hall out
 "Cam Ward": 1.04, "Elic Ayomanor": 1.05, "Tony Pollard": 1.02, "Brock Bowers": 1.04, "Tre Tucker": 1.06, "Fernando Mendoza": 1.02,  # LV 31st v run, worst red zone; TEN most pass yds allowed; Mayer, Chinn out
 "Sean Tucker": .96, "Baker Mayfield": .96, "Brian Robinson Jr.": 1.03, "Falcons": 1.08}                                    # Wirfs + Vea on IR
if __name__ == "__main__":
    p, C = pd.read_pickle(os.path.join(H, "cands_run.pkl")); p = p.copy(); assert not set(M) - set(p.Name), set(M) - set(p.Name)
    p["Proj"] = (p.Proj * p.Name.map(M).fillna(1)).round(2); pd.to_pickle((p, C), sys.argv[1])
