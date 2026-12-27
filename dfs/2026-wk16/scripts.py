import json,csv
G={
"TEN-LV":[["Shootout: both bad pass defenses fold",.38,{"Fernando Mendoza":1.14,"Cam Ward":1.14,"Brock Bowers":1.10,"Ashton Jeanty":1.05,"Tony Pollard":1.03,"Elic Ayomanor":1.14,"Xavier Restrepo":1.08,"Gunnar Helm":1.10,"Tre Tucker":1.16,"Calvin Ridley":1.15,"Raiders":.6,"Titans":.6}],
 ["Titans lead, Pollard 25+ carries",.22,{"Tony Pollard":1.22,"Cam Ward":.94,"Xavier Restrepo":.93,"Elic Ayomanor":.95,"Fernando Mendoza":1.02,"Brock Bowers":1.08,"Ashton Jeanty":1.0,"Tre Tucker":1.05,"Mike Washington Jr.":.65,"Titans":1.5,"Raiders":.7}],
 ["Raiders lead, Jeanty + Washington close",.25,{"Ashton Jeanty":1.14,"Mike Washington Jr.":1.5,"Fernando Mendoza":.97,"Brock Bowers":.97,"Tony Pollard":.84,"Cam Ward":1.04,"Xavier Restrepo":1.12,"Gunnar Helm":1.08,"Elic Ayomanor":1.05,"Raiders":1.5,"Titans":.7}],
 ["Drives stall, field goals",.15,{"Fernando Mendoza":.76,"Cam Ward":.76,"Brock Bowers":.84,"Ashton Jeanty":.84,"Tony Pollard":.92,"Elic Ayomanor":.8,"Xavier Restrepo":.92,"Tre Tucker":.75,"Raiders":1.6,"Titans":1.6}]],
"SF-KC":[["Shanahan controls it: McCaffrey, Black late",.32,{"Christian McCaffrey":1.12,"Kaelon Black":1.35,"Brock Purdy":.97,"George Kittle":1.0,"Keenan Allen":.94,"Patrick Mahomes":1.0,"Travis Kelce":1.06,"Kenneth Walker III":.82,"Rashee Rice":1.08,"49ers":1.35,"Chiefs":.7}],
 ["Shootout",.26,{"Brock Purdy":1.16,"Patrick Mahomes":1.20,"George Kittle":1.12,"Christian McCaffrey":1.06,"Keenan Allen":1.14,"Jordan Watkins":1.2,"Travis Kelce":1.14,"Rashee Rice":1.14,"Josh Downs":1.14,"Kenneth Walker III":1.0,"49ers":.6,"Chiefs":.6}],
 ["Reid leans on Walker, shortens the game",.26,{"Kenneth Walker III":1.24,"Patrick Mahomes":.9,"Travis Kelce":.95,"Christian McCaffrey":.94,"Brock Purdy":.95,"George Kittle":.98,"Keenan Allen":1.03,"Rashee Rice":.9,"Chiefs":1.4,"49ers":.85}],
 ["Spagnuolo's blitz and thin 49ers receivers: slog",.16,{"Brock Purdy":.78,"Keenan Allen":.85,"Jordan Watkins":.75,"George Kittle":.92,"Christian McCaffrey":.95,"Patrick Mahomes":.8,"Kenneth Walker III":.97,"Chiefs":1.6,"49ers":1.5}]],
"NO-ARI":[["Saints lead, Etienne and Estime grind",.40,{"Travis Etienne Jr.":1.18,"Audric Estime":1.35,"Spencer Rattler":.94,"Chris Olave":.95,"Juwan Johnson":.95,"Trey McBride":1.06,"Harrison Wallace III":1.08,"Reggie Virgil":1.06,"Carson Beck":.98,"Tyler Allgeier":.82,"Saints":1.3,"Cardinals":.6}],
 ["Moore attacks a pass-funnel defense",.28,{"Spencer Rattler":1.17,"Chris Olave":1.16,"Juwan Johnson":1.12,"Jordyn Tyson":1.16,"Devaughn Vele":1.12,"Travis Etienne Jr.":.94,"Trey McBride":1.08,"Harrison Wallace III":1.1,"Carson Beck":1.08,"Saints":.9,"Cardinals":.6}],
 ["LaFleur runs it, Cardinals hang around",.18,{"Tyler Allgeier":1.35,"Jeremiyah Love":1.3,"Trey McBride":.97,"Carson Beck":.95,"Spencer Rattler":1.02,"Chris Olave":1.05,"Travis Etienne Jr.":.86,"Cardinals":1.4,"Saints":.6}],
 ["Two backup QBs, turnovers",.14,{"Spencer Rattler":.77,"Carson Beck":.75,"Chris Olave":.86,"Juwan Johnson":.9,"Trey McBride":.92,"Travis Etienne Jr.":1.0,"Saints":1.4,"Cardinals":1.7}]],
"TB-ATL":[["Bucs lead, Tucker 20 carries",.40,{"Sean Tucker":1.20,"Josh Williams":.9,"Baker Mayfield":.93,"Ted Hurst":.95,"Emeka Egbuka":.95,"Brian Robinson Jr.":.86,"Kyle Pitts Sr.":1.06,"Jahan Dotson":1.05,"Zachariah Branch":1.05,"Buccaneers":1.35,"Falcons":.7}],
 ["Mayfield throws on a soft secondary",.24,{"Baker Mayfield":1.2,"Ted Hurst":1.18,"Emeka Egbuka":1.18,"Cade Otton":1.18,"Sean Tucker":.92,"Kyle Pitts Sr.":1.08,"Jahan Dotson":1.12,"Daniel Jones":1.1,"Brian Robinson Jr.":.95,"Buccaneers":1.0,"Falcons":.65}],
 ["Stefanski hides Jones, B. Robinson 20 carries",.22,{"Brian Robinson Jr.":1.25,"Daniel Jones":.92,"Kyle Pitts Sr.":.95,"Sean Tucker":.86,"Baker Mayfield":.98,"Falcons":1.4,"Buccaneers":.65}],
 ["Jones turnovers, ugly game",.14,{"Daniel Jones":.72,"Kyle Pitts Sr.":.85,"Jahan Dotson":.82,"Brian Robinson Jr.":.88,"Baker Mayfield":.85,"Sean Tucker":1.05,"Buccaneers":1.8,"Falcons":1.4}]],
"LAC-MIA":[["Day keeps throwing",.36,{"Justin Herbert":1.13,"Ladd McConkey":1.12,"Quentin Johnston":1.18,"David Njoku":1.08,"Omarion Hampton":.95,"Malik Willis":1.04,"Caleb Douglas":1.08,"Greg Dulcich":1.06,"Chargers":1.05,"Dolphins":.7}],
 ["Chargers lead, Hampton grinds",.32,{"Omarion Hampton":1.22,"Justin Herbert":.9,"Ladd McConkey":.93,"Quentin Johnston":.9,"Ollie Gordon II":.88,"Malik Willis":1.0,"Caleb Douglas":1.04,"Chris Bell":1.05,"Chargers":1.3,"Dolphins":.7}],
 ["Miami runs Gordon and Willis, steals it",.20,{"Ollie Gordon II":1.28,"Malik Willis":1.12,"Greg Dulcich":1.02,"Omarion Hampton":.82,"Justin Herbert":1.0,"Ladd McConkey":1.03,"Dolphins":1.7,"Chargers":.6}],
 ["2-12 v 1-13: sloppy",.12,{"Justin Herbert":.78,"Malik Willis":.76,"Ladd McConkey":.86,"Quentin Johnston":.78,"Caleb Douglas":.82,"Chargers":1.5,"Dolphins":1.6}]],
"CAR-PIT":[["Hubbard 25 carries, Panthers defense on a first-time QB",.42,{"Chuba Hubbard":1.17,"Jonathon Brooks":1.3,"Bryce Young":.92,"Tetairoa McMillan":.96,"Tommy Tremble":.97,"Will Howard":.98,"DK Metcalf":1.02,"Jaylen Warren":.86,"Rico Dowdle":1.05,"Panthers":1.4,"Steelers":.6}],
 ["Young stays hot, McMillan over the top",.18,{"Bryce Young":1.25,"Tetairoa McMillan":1.25,"Tommy Tremble":1.12,"John Metchie III":1.25,"Chuba Hubbard":.98,"Will Howard":1.1,"DK Metcalf":1.12,"Germie Bernard":1.1,"Steelers":.4,"Panthers":1.0}],
 ["Steelers win ugly at home on the ground",.25,{"Jaylen Warren":1.25,"Rico Dowdle":1.12,"Will Howard":1.0,"DK Metcalf":.92,"Chuba Hubbard":.8,"Bryce Young":.92,"Tetairoa McMillan":.98,"Steelers":1.7,"Panthers":.7}],
 ["Howard's legs keep them alive",.15,{"Will Howard":1.25,"DK Metcalf":1.1,"Chuba Hubbard":.95,"Bryce Young":1.05,"Tetairoa McMillan":1.04,"Panthers":.7,"Steelers":.9}]],
"CLE-BAL":[["Browns pass rush controls it",.28,{"Browns":1.55,"Jacoby Brissett":.82,"Zay Flowers":.93,"Derrick Henry":.86,"Justice Hill":1.05,"Quinshon Judkins":1.18,"Shedeur Sanders":.95,"Harold Fannin Jr.":.98,"Ravens":.7}],
 ["Banged-up Ravens secondary, Sanders lets it fly",.27,{"Shedeur Sanders":1.17,"Harold Fannin Jr.":1.14,"KC Concepcion":1.18,"Denzel Boston":1.18,"Zay Flowers":1.12,"Jacoby Brissett":1.12,"Ja'Kobi Lane":1.12,"Browns":.7,"Ravens":.6}],
 ["Henry and Hill at home, Ravens win",.27,{"Derrick Henry":1.22,"Justice Hill":1.08,"Zay Flowers":.98,"Jacoby Brissett":.97,"Shedeur Sanders":.93,"Harold Fannin Jr.":1.04,"Quinshon Judkins":.82,"Ravens":1.4,"Browns":.7}],
 ["Division slog",.18,{"Shedeur Sanders":.82,"Jacoby Brissett":.8,"Zay Flowers":.92,"KC Concepcion":.86,"Harold Fannin Jr.":.92,"Browns":1.35,"Ravens":1.5}]],
"NE-NYJ":[["Jets run it with Allen and Hall",.34,{"Braelon Allen":1.22,"Breece Hall":1.18,"Geno Smith":.95,"Garrett Wilson":.95,"Rhamondre Stevenson":.93,"Tommy DeVito":1.03,"Jets":1.25,"Patriots":.75}],
 ["Stevenson 23+ touches carries New England",.32,{"Rhamondre Stevenson":1.18,"Tommy DeVito":.96,"Hunter Henry":1.02,"Braelon Allen":.85,"Breece Hall":.92,"Garrett Wilson":1.05,"Geno Smith":1.02,"Patriots":1.4,"Jets":.75}],
 ["Both QBs find space",.20,{"Geno Smith":1.2,"Garrett Wilson":1.2,"Adonai Mitchell":1.15,"Mason Taylor":1.12,"Tommy DeVito":1.18,"Mack Hollins":1.15,"Hunter Henry":1.12,"Eli Raridon":1.15,"Jets":.6,"Patriots":.6}],
 ["Punts and turnovers",.14,{"Geno Smith":.76,"Tommy DeVito":.72,"Garrett Wilson":.84,"Mack Hollins":.84,"Rhamondre Stevenson":.96,"Jets":1.7,"Patriots":1.8}]]}

# ---- 6 scripts per game (Kendall's request): two more storylines each; W = the six odds in order
X={
"TEN-LV":([.30,.17,.19,.10,.13,.11],
 ["One-sided: Raiders bury them early, Titans throw 45 times",{"Cam Ward":1.12,"Elic Ayomanor":1.15,"Xavier Restrepo":1.18,"Gunnar Helm":1.15,"Calvin Ridley":1.12,"Tony Pollard":.74,"Fernando Mendoza":1.08,"Brock Bowers":1.08,"Ashton Jeanty":1.1,"Mike Washington Jr.":1.3,"Raiders":1.5,"Titans":.5}],
 ["Titans double Bowers: Jeanty and Tucker eat",{"Brock Bowers":.72,"Ashton Jeanty":1.18,"Tre Tucker":1.35,"Jack Bech":1.35,"Jalen Nailor":1.25,"Fernando Mendoza":1.0,"Tony Pollard":1.04,"Cam Ward":1.02}]),
"SF-KC":([.25,.21,.21,.13,.10,.10],
 ["49ers blow it open, Mahomes chases",{"Brock Purdy":1.1,"Christian McCaffrey":1.16,"Kaelon Black":1.6,"George Kittle":1.06,"Kenneth Walker III":.66,"Patrick Mahomes":1.1,"Travis Kelce":1.14,"Rashee Rice":1.2,"Josh Downs":1.2,"49ers":1.7,"Chiefs":.4}],
 ["Two-man target game: Kittle and McCaffrey get everything",{"George Kittle":1.25,"Christian McCaffrey":1.15,"Keenan Allen":.8,"Jordan Watkins":.7,"Demarcus Robinson":.8,"Brock Purdy":1.04,"Kenneth Walker III":1.03,"Travis Kelce":1.03}]),
"NO-ARI":([.30,.22,.14,.10,.12,.12],
 ["Arizona falls behind: McBride and Wallace volume",{"Trey McBride":1.24,"Harrison Wallace III":1.25,"Reggie Virgil":1.2,"Carson Beck":1.18,"Tyler Allgeier":.66,"Chris Olave":1.06,"Spencer Rattler":1.05,"Travis Etienne Jr.":1.08,"Audric Estime":1.15,"Saints":1.1,"Cardinals":.5}],
 ["Rattler lives on Juwan Johnson, Olave bracketed",{"Juwan Johnson":1.35,"Jordyn Tyson":1.25,"Devaughn Vele":1.15,"Chris Olave":.74,"Spencer Rattler":1.0,"Travis Etienne Jr.":1.03,"Saints":1.0}]),
"TB-ATL":([.31,.19,.17,.11,.12,.10],
 ["Falcons load the box, Josh Williams takes passing downs",{"Sean Tucker":.72,"Josh Williams":1.5,"Baker Mayfield":1.06,"Emeka Egbuka":1.1,"Ted Hurst":1.08,"Cade Otton":1.1,"Falcons":1.15}],
 ["Bucs roll, Jones throws in garbage time",{"Sean Tucker":1.16,"Baker Mayfield":1.03,"Daniel Jones":1.15,"Kyle Pitts Sr.":1.22,"Jahan Dotson":1.2,"Zachariah Branch":1.25,"Brian Robinson Jr.":.72,"Buccaneers":1.4,"Falcons":.5}]),
"LAC-MIA":([.28,.25,.16,.09,.12,.10],
 ["Shootout nobody sees coming",{"Justin Herbert":1.2,"Malik Willis":1.25,"Ladd McConkey":1.14,"Quentin Johnston":1.25,"Caleb Douglas":1.22,"Chris Bell":1.15,"Greg Dulcich":1.12,"Omarion Hampton":1.02,"Ollie Gordon II":1.02,"Chargers":.5,"Dolphins":.5}],
 ["Chargers romp, starters rest in the fourth",{"Omarion Hampton":1.12,"Justin Herbert":1.02,"Ladd McConkey":.98,"Quentin Johnston":1.0,"Ollie Gordon II":.72,"Malik Willis":.92,"Caleb Douglas":1.02,"Chargers":1.7,"Dolphins":.4}]),
"CAR-PIT":([.33,.14,.19,.12,.12,.10],
 ["Panthers blowout: Hubbard early, Brooks late",{"Chuba Hubbard":1.12,"Jonathon Brooks":1.9,"Bryce Young":1.02,"Tetairoa McMillan":1.03,"Jaylen Warren":.7,"Will Howard":.9,"Germie Bernard":1.15,"DK Metcalf":1.05,"Panthers":1.7,"Steelers":.4}],
 ["Steelers stack the run, Young has to win it",{"Chuba Hubbard":.72,"Bryce Young":1.06,"Tetairoa McMillan":1.12,"Tommy Tremble":1.18,"John Metchie III":1.15,"Jaylen Warren":1.05,"Steelers":1.2,"Panthers":1.0}]),
"CLE-BAL":([.23,.21,.21,.13,.12,.10],
 ["Brissett throws 40 times to Flowers and Hill",{"Jacoby Brissett":1.2,"Zay Flowers":1.24,"Justice Hill":1.25,"Ja'Kobi Lane":1.2,"Mark Andrews":1.1,"Derrick Henry":.78,"Quinshon Judkins":1.08,"Shedeur Sanders":1.0,"Browns":1.0,"Ravens":.6}],
 ["Browns backfield splits three ways, Sanders runs",{"Shedeur Sanders":1.12,"Quinshon Judkins":.8,"Dylan Sampson":1.25,"Raheim Sanders":1.4,"Harold Fannin Jr.":1.06,"KC Concepcion":1.0,"Derrick Henry":.98,"Browns":1.1,"Ravens":.85}]),
"NE-NYJ":([.27,.25,.15,.11,.12,.10],
 ["Stevenson limited by the knee",{"Rhamondre Stevenson":.55,"Tommy DeVito":1.04,"Hunter Henry":1.1,"Mack Hollins":1.08,"Eli Raridon":1.1,"DeMario Douglas":1.1,"Braelon Allen":1.08,"Breece Hall":1.05,"Jets":1.15,"Patriots":.9}],
 ["Jets chase: Wilson peppered, Hall catches passes",{"Garrett Wilson":1.26,"Geno Smith":1.12,"Breece Hall":1.15,"Braelon Allen":.75,"Mason Taylor":1.15,"Adonai Mitchell":1.12,"Rhamondre Stevenson":1.12,"Patriots":1.2,"Jets":.7}])}
for g,(w,a,b) in X.items():
    G[g]+= [[a[0],0,a[1]],[b[0],0,b[1]]]; assert len(G[g])==len(w)==6
    for L,p in zip(G[g],w): L[1]=p
P={r['Name'] for r in csv.DictReader(open('espn_pool.csv'))}
bad={n for L in G.values() for x in L for n in x[2]}-P; assert not bad,bad
for k,L in G.items(): assert abs(sum(x[1] for x in L)-1)<1e-6,k
json.dump(G,open('scripts.json','w'),indent=1); print('ok',len(G))
