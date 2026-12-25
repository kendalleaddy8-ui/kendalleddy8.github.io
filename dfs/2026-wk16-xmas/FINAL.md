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

## 10:45 AM ET Friday: CHANGED (Mixon news). This replaces the lineups and swap plan above.
- **News:** PFT reports Seattle plans to start Joe Mixon; ESPN/Rapoport still call E. Wilson the lead back. Props moved: Wilson 68 -> 54 rush yds, Mixon opened at 33. Wilson projection 14.1 -> 11.2.
- **L1 ($50,000):** Allen, Jacobs, J. Coleman, Bryant, Shakir, JSN, Higbee, FLEX Mumpfield, Packers DST
- **L2 ($49,400):** Love, Swift, J. Coleman, Golden, Bryant, Savion Williams, Parkinson, FLEX JSN, Broncos DST

| Pair (unseen worlds) | score | any cash | any top-3 /10k |
|---|---|---|---|
| New L1 + new L2 | 125 | 52% | 7.6 |
| New L1 + Love with Wilson kept | 135 | 52% | 8.2 |
| New L1 + Caleb/Corum/Odunze | 136 | 50% | 8.3 |
| 2 AM pair | 115 | 54% | 6.9 |
| Guts 1+3 / 1+2 | 21 / 15 | 34% / 33% | 1.1 / 0.7 |

The top three are within noise (about +/-19). Bryant over Wilson was a judgment: steadier alone (30.5% v 28.0% cash) and no Mixon exposure. Love over Caleb: Odunze's targets are 58% deep and the wind is 15-20 mph.
Main risk: J. Coleman, Bryant and JSN are in both. Coleman's carries: 24, 15, 18, 13, 10. Script probabilities (`scripts.json`) are my judgment. Per-script grades: `script_grades.csv`.

### Tendencies from play logs (`engine/pbp_parse.py`, `pbp_tendencies.py`; last 4-5 games)
- Inside the 5: Monangai 5 carries, Swift 1. Cook 5, Allen 5. Corum 8.
- Runs allowed per carry: SEA 2.12, LAR 2.62, DEN 2.91, BUF 3.27, CHI 3.58, GB 3.84. DEN and SEA: no rushing TDs allowed.
- Shakir 36 targets, 422 yds (11% deep). Bryant 34-327-4 TD. JSN 28-391. Harvey 18 targets in 3 games.

### Swap plan (all fit)
Jacobs -> Harvey (L1). Swift -> Monangai (L2). J. Coleman -> Harvey (both). Bryant -> Waddle (L1), E. Wilson (L2). Higbee -> Parkinson (L1). Parkinson -> Higbee (L2). Mumpfield -> Kupp (L1).

## 11:40 AM ET Friday: re-grade on 36 new worlds with fresh props. NO CHANGE.
| Pair | score | any cash | any top-3 /10k |
|---|---|---|---|
| **Final L1 + L2** | 177 | 57% | 9.9 |
| Final L1 + Love with Wilson for Bryant | 194 | 56% | 11.3 |
| 2 AM pair | 153 | 56% | 8.6 |
| Guts 1+3 / 1+2 | 30 / 19 | 34% / 33% | 1.7 / 1.1 |

Wilson over Bryant in L2 has scored a little higher on upside in 4 of 5 sets, inside the noise each time. Held Bryant because the Mixon workload is unresolved.

## 12:11 PM ET Friday: Kendall's two pre-lock lineups (104 worlds: h3 + n3 + z5)
KA: Love, Harvey, Monangai, Golden, JSN, Watson, Kincaid, Trautman, Rams. KB: Allen, J. Coleman, Jacobs, Golden, Shakir, Watson, Engram, Bryant, Seahawks.

| Lineup | score | cash | top-3 /10k |
|---|---|---|---|
| KB as built | 32 | 37% | 1.8 |
| KB, Seahawks -> Packers + Engram -> Parkinson ($50,000) | 71 | 39% | 4.1 |
| KA as built | 17 | 25% | 1.0 |
| KA, Kincaid -> Parkinson + Trautman -> Savion ($50,000) | 29 | 32% | 2.1 |
| L1 / L2 | 80 / 63 | 34% / 33% | 4.9 / 3.5 |

Pairs: L1+L2 143, 54%, 8.4 · fixed KB + L2 134, 56%, 7.6 · KB + L2 96, 56%, 5.4 · KA + KB 49, 52%, 2.8.
Recommended fixed KB + L2 (tied with L1 + L2). Both fixes use 4 Packers (KB counts the DST): breaks the house cap, legal on DraftKings.

## 12:17 PM ET Friday: third lineup (Kendall asked Caleb or Nix)
**L3 ($50,000):** Caleb Williams, Cook, Harvey, Golden, Odunze, Raymond, Higbee, FLEX Corum, Rams DST. With fixed KB + L2, on 104 unseen worlds:

| Third lineup | trio score | any cash | any top-3 /10k |
|---|---|---|---|
| None (pair) | 134 | 56% | 7.6 |
| **Caleb / Cook / Corum / Harvey** | 186 | 70% | 10.7 |
| Best Caleb by score (Coleman, Golden, Parkinson in all 3) | 202 | 64% | 11.7 |
| Best Nix (Coleman, Bryant in all 3; Bears DST) | 210 | 66% | 12.1 |

Upside is a tie within noise. Chosen for least overlap (only Golden in all 3) and to cover Bears-win and Bills-lead scripts.

## 12:45 PM ET: Kendall's three graded against a rebuilt trio (104 unseen worlds)
| Set | Score | Any cash | Top-3 per 10k |
|---|---|---|---|
| Kendall's three as posted | 61 | 58% | 3.2 |
| Recommended trio | 186 | 69% | 10.7 |

- Recommended Allen: Allen, J. Coleman, Jacobs, Golden, Shakir, Watson, Parkinson, FLEX Bryant, Packers ($50,000).
- Recommended Caleb: Caleb, Cook, Harvey, Golden, Raymond, Odunze, Higbee, FLEX Corum, Rams ($50,000).
- Recommended Love: Love, Swift, J. Coleman, Golden, Bryant, S. Williams, Parkinson, FLEX JSN, Broncos ($49,400).
- 12:50 PM: Kendall faded the Packers DST. Allen alternative: Engram for Knox, Swift for Jacobs, Seahawks DST kept (37% cash, 2.1 top-3 per 10k).
- Which lineups Kendall entered is unknown.
