# Wk16 Christmas slate (Fri 12/25): GB @ CHI 1:00 (CHI -3, 47.5) · BUF @ DEN 4:30 (BUF -3, 52.5) · LAR @ SEA 8:15 ET (SEA -3.5, 38.5). 2 lineups.
Contest: $2.25M Merry Millionaire, $1M to 1st, 21,250 paid (DK Network).

## FINAL: `lineups_FINAL.csv`
- **L1 ($49,700):** Allen, Jacobs, Harvey, Bryant, Shakir, JSN, Parkinson, FLEX E. Wilson, Packers DST
- **L2 ($49,900):** Love, Swift, J. Coleman, Golden, Savion Williams, JSN, Parkinson, FLEX E. Wilson, Broncos DST

## How it was picked
Engine v4 (1,632 candidates, 20 starts) -> warm restarts -> `engine/robust.py`: six independent sets of simulated worlds
(all = base, 48 worlds; clay = ESPN projections only; chalk = popular players 30% more owned; fresh = wider error, higher Nix/Allen ownership;
hot = popular players +8%, Allen +12%; bufwin = Buffalo controls the game). Score = 120 x top-3 + 10 x top-15 + top-150, duplicate-adjusted.

| Set | all | clay | chalk | fresh | hot | bufwin | avg | any cash | any top-3 /10k |
|---|---|---|---|---|---|---|---|---|---|
| **FINAL (L1 + L2)** | 201 | 205 | 178 | 117 | 263 | 183 | 191 | 59% | 11.9 |
| Love + Nix | 233 | 213 | 243 | 134 | 219 | 128 | 195 | 52% | 14.2 |
| Kendall gut 1 + 2 | 19 | 9 | 18 | 17 | 25 | 30 | 20 | 33% | 1.0 |
| Kendall gut 1 + 3 | 25 | 18 | 25 | 19 | 30 | 35 | 26 | 33% | 1.3 |

Love + Nix and the final pair are a statistical tie. The final pair was chosen for cash rate, less overlap (3 vs 4) and surviving a Buffalo win; this was a judgment made after seeing the table.

| Lineup | mean pts | cash % | top-3 /10k |
|---|---|---|---|
| L1 | 126.7 | 39.6 | 5.62 |
| L2 | 122.4 | 34.0 | 6.28 |
| Gut 1 | 116.4 | 22.5 | 0.77 |
| Gut 2 | 111.0 | 14.2 | 0.27 |
| Gut 3 | 114.9 | 18.6 | 0.52 |

## Data
- Salaries: FantasyPros DK page, matched to Kendall's screenshots. Projections: `props.csv` (DK Sportsbook boards) .55, ESPN Clay .30, FantasyPros .15.
- **Estimates, not data:** ownership (`overrides.csv`), DST projections, projections for players with no prop (Trautman, Engram, Raymond, Mixon).
- OUT: Charbonnet, D. Adams, Nacua (IR), Singleton, J. Cooper, C. Gordon, C. Phillips III. Loveland returns. Mixon likely to debut behind Wilson (CBS).
- Weather: Chicago 36-38F, wind 15-20 mph, gusts to 30.

## Swap plan
| If OUT | L1 | L2 |
|---|---|---|
| Jacobs (before 1:00) | J. Coleman | – |
| E. Wilson (8:15) | Kyren Williams | Kyren Williams |
| Parkinson (8:15) | Higbee | Higbee does not fit; use Klare |

## Rerun, 2 AM ET Friday: NO CHANGE
- Fresh pull: spreads, totals and injury list unchanged; props moved by less than 1.5 DK points for everyone (Mumpfield -1.4, Higbee +1.3 are changes in which props are posted). Packers CBs Cisse and Hadden OUT.
- New `engine/gamesim.py` plays each game at stat level (pace, script, catches, yards, TDs), independent of `sim.py`. Its QB/RB/DST spread is a little below realized.
- **Nix for Allen:** beat the final pair on the first unseen sets in both simulators, which met the change rule set beforehand. A further check on 48 new worlds cut the edge to +13 +/- 10, and it lost badly if Buffalo controls the game (56 v 121, 67 v 167). Rejected on that extra check.
- **Caleb + Burden for Love:** 12 world sets, 198 worlds, average edge about +3, better in some sets and worse in others. A tie; kept Love for the higher mean.
- Guts 1+2 averaged 15 and guts 1+3 averaged 24 v 130 for the final pair on the 7 new sets.
