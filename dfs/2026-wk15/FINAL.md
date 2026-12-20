# Week 15 Sunday main slate (11 games), 3 lineups — FINAL (Sat 11:00 PM ET run)

## Lineups (lineups_FINAL.csv)
| | L1 (Richardson) | L2 (Ward) | L3 (Slovis) |
|---|---|---|---|
| QB | Anthony Richardson | Cam Ward | Kedon Slovis |
| RB | Tony Pollard | Jonathan Taylor | Jonathan Taylor |
| RB | Sean Tucker | Sean Tucker | Josh Jacobs |
| WR | Carnell Tate | Carnell Tate | KC Concepcion |
| WR | Anthony Gould | Ted Hurst | Adonai Mitchell |
| WR | CeeDee Lamb | CeeDee Lamb | Harrison Wallace III |
| TE | Tyler Warren | Gunnar Helm | Trey McBride |
| FLEX | Jonah Coleman | Josh Jacobs | Jonah Coleman |
| DST | Giants | Bengals | Broncos |

## Layers
- Pool and salaries: ESPN DK values (173 players). Injuries: DKN report, final designations.
  - Lawrence OUT and Ewers starting: JAC passing game x0.88, Texans DST x1.10.
  - Love not activated (Allgeier x1.05).
- Lines: ESPN odds, including open totals. CIN-CAR moved 47.5 -> 55.5; DEN-LV 41.5 -> 45.5.
- Weather: PIT wind 17 mph, GB 38F/12 mph.
- Matchups: Clay notes (Henry x0.95, Collins x0.95, C. Brown x1.05). DKN boards for role and ownership.
- FP projection ensemble at 35% (fp_ensemble.csv).
- Trenches: 12 of 22 teams, from wk14 ESPN win-rate ranks.
- Ownership: explicit for about 70 players (fantasyalarm, FantasyLabs, DKN buzz).
- Engine: 1,493 candidates, 3 sim sets with 3 noisy fields, 20 ILS starts. Top-3 line ~245.

## Results
- Regrade (10 worlds): PICK 159.1 +/- 19.3 was #1 of 7.
  - finalist1: 145.8.
  - Kendall core test (Chase+Golden+Pollard+Taylor): 125.4.
- Stress worlds: PICK ranked #1 in 3 of 4. In the Corum/Chase-bust world it was 165.7 vs finalist1 168.5.
- Head-to-head (seeds 1501/1502, h2h_v1.out):
  - ours: 383.5 / 263.7
  - Kendall gut + L1 + L2: 308.4 / 215.5
  - Kendall gut alone: 7.7 / 9.8 (top-3 0.36-0.44 per 10k)
  - our L3 alone: 83.2 / 58.2
- kscen (kscen_v1.out): the set wins in IND-TEN shootout (68/10k) and chalk busts. Weakest script: CIN-CAR shootout (9% of sims).
  - Kendall gut: 0.0 even in a CLE smash (naked Sanders).
- P(>=1 cash) 83%.
