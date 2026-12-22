# Week 15 MNF showdown: NE @ KC (total 36.5, KC −10.5)

**Pool:** salaries for Walker, Mahomes, Downs, Rice, the Chiefs DST and K. Williams are real (from Kendall's screenshot); the rest are estimated (SalEst=1).

**Sources:**
- Fantasy Life MNF article:
  - Walker has 90%+ of KC's carries and averages 30.5 DK points as a 7+ point favorite.
  - Mahomes is projected 16.4; nobody else is above 10.9.
  - Downs (acquired by KC from IND) is now running 73% of routes.
  - Doubs is NE's best pass catcher, under $5k.
  - The Chiefs DST faces DeVito, who has a rib injury.
- ESPN: Maye OUT, Henderson OUT, Pacheco OUT.

**Engine** (showdown.py, target 125, 236 lineups):

| Lineup | Chance of 125+ |
|---|---|
| Best: CPT Walker · Mahomes · Downs · Chiefs DST · Doubs · Butker ($49,700 est.) | 8.03% |
| Kendall's: CPT Walker · Chiefs DST · Downs · Mahomes · Rice · K. Williams ($49,500) | 6.77% |

**By captain (chance of 125+):** Walker 8.0%, Downs 5.7%, Mahomes 5.6%, Kelce 5.5%, Rice 5.4%, Chiefs DST 5.1%.

**Recommendation:** swap Rice + K. Williams ($9,200) for Doubs + Butker. It needs Doubs + Butker ≤ $9,700 in real salary; otherwise keep his lineup.

**SNF result:** 98.88, 23,100th, $0.
- Chalk build: Gibbs CPT 69% owned, Jefferson 72%, Cousins 65%. St. Brown busted (6.4).
- Lesson: four studs with min-salary punts in a showdown gets heavily duplicated. Differentiate on the punts or the CPT.

## Correction (re-evaluated against ESPN depth charts)

- **KC kicker:** the starter is **Justin Tucker**; Butker is #2. The earlier Butker pick was wrong.
- **NE kicker:** Andy Borregales.
- **Other depth-chart facts:**
  - KC's backup RB is Emmett Johnson. KC WRs: Rice, Downs, Worthy.
  - NE WRs: Doubs, Hollins / K. Williams (WR3 depth), Douglas. Kyle Williams is behind Hollins, and his projection was cut to 2.8.
- **Wording fix:** "Walker 8.0%" was the chance a Walker-CPT *lineup* reaches 125, not Walker scoring 125 himself.

**Re-run** (267 lineups, target 125):

| Lineup | Chance of 125+ |
|---|---|
| CPT Walker · Mahomes · Downs · Chiefs DST · Doubs · Tucker ($49,700 est.) | 7.96% |
| Kendall's lineup | 6.69% |

**Recommendation:** swap Rice + K. Williams for Doubs + Tucker if their real salaries total ≤ $9,700.

## Real salaries found (DK Network, RotoBaller)

**Found:**

| Player | DK salary |
|---|---|
| Romeo Doubs | $4,600 FLEX ($6,900 CPT) |
| Chiefs DST | $5,000 |
| Hunter Henry | $5,400 |
| DeVito / Morton | $8,800 / $8,400 |
| Stevenson | $9,800 FLEX ($14.7K CPT) |
| Mack Hollins | $5,800 |
| Cyrus Allen | $3,400 |
| Rice | $7,400 |
| Mahomes | $10,000 ($15K CPT) |

**Not published anywhere I can reach:** Justin Tucker. It must be ≤ $5,100 for the swap.

**Scores** (same Walker CPT / Mahomes / Downs / Chiefs DST core; chance of 125+):

| Last two FLEX spots | Salary | Chance |
|---|---|---|
| Doubs + Tucker | $49,500 if Tucker costs $4,600 | 7.81% |
| Doubs + Cyrus Allen | $48,300, fits for sure | 6.62% |
| Rice + K. Williams (Kendall's) | $49,500 | 6.23% |

## All-layers run (7:20 PM ET)

**Weather:** a 20 mph S wind all game (DKN forecast), 60°F, dry. Wind adjustment: passing ×0.94, kickers ×0.90, RBs ×1.04, DSTs ×1.06.

**Scripts:**
- **wind:** the base case.
- **blowout:** KC RB ×1.15, Chiefs DST ×1.3, K ×1.1, E. Johnson ×1.6; NE ×0.85 except Doubs and Henry.
- **close:** NE ×1.15; KC RB ×0.9, Chiefs DST ×0.7.

**Chance of reaching the target, by script:**

| Lineup | wind 115 | wind 130 | blowout 115 | blowout 130 | close 115 | close 130 |
|---|---|---|---|---|---|---|
| Walker CPT · Mahomes · Downs · Chiefs · Doubs · Tucker | 12.16 | 5.50 | 18.63 | 9.20 | 9.90 | 4.30 |
| Same with Cyrus Allen in place of Tucker | 10.58 | 4.71 | 16.03 | 7.66 | 8.61 | 3.62 |
| Kendall's (Rice + K. Williams) | 10.18 | 4.49 | 14.83 | 7.19 | 7.92 | 3.48 |
| Engine best in that cell | 12.21 | 5.54 | 18.79 | 9.38 | 11.23 | 5.36 |

- The engine's best uses Kelce (estimated $6,600) in place of Downs, which is a wash.
- Walker is the best captain in all 6 cells.

**FINAL:** CPT Walker · Mahomes · Downs · Chiefs DST · Doubs · Justin Tucker, if Tucker ≤ $5,100. Otherwise use Cyrus Allen in place of Tucker.

## Football/props layer (7:27 PM ET): DK Sportsbook props + DKN notes

**What the props and DKN notes say:**
- **Mahomes:** knee and hamstring injuries (no designation); passing-attempt line 32.5, with the money on the under.
- **Walker:** 87.5 rushing yards, anytime TD −170.
- **Kelce:** 3.5 catches / 43.5 yards, ATD +215; leads KC in every receiving stat.
- **Downs:** 41.5 yards. **Rice:** 34.5 yards. **Worthy:** only 14.5 yards.
- **Doubs:** 2.5 catches (70% on the under), 28.5 yards. **His 8.5 projection was too high; it's now 5.6.**
- **Hollins:** 9 targets last week, 28.5 yards.
- **Douglas:** leads NE in targets (63), 2.5 catches (money on the over).
- **Stevenson:** 3.5 catches, 12 catches on 15 targets in DeVito's three starts (the checkdown back). Projection raised to 12.8.
- **DeVito:** 161.5 yards, 0.5 TD, chest injury. KC allows the fewest passing TDs in the league.

**Re-run with prop-calibrated projections** (chance of 125+, by target):

| Lineup | 115 | 130 |
|---|---|---|
| Walker CPT · Mahomes · Downs · Kelce · Tucker · Douglas | — | **4.30 (best)** |
| Same with Rice in place of Downs | **9.43 (best)** | — |
| Walker CPT · Mahomes · Downs · Chiefs DST · Douglas · Tucker | 8.16 | 3.48 |
| Walker CPT · Mahomes · Downs · Chiefs DST · Doubs · Tucker | 7.90 | 3.44 |
| Kendall's original | 7.76 | 3.40 |

**FINAL rule** (Kelce, Tucker and Douglas salaries are estimates):
1. If Kelce + Tucker + Douglas ≤ $14,700, play Walker CPT · Mahomes · Downs · Kelce · Tucker · Douglas.
2. Otherwise, if Douglas + Tucker ≤ $9,700, play Walker CPT · Mahomes · Downs · Chiefs DST · Douglas · Tucker.
3. Otherwise, keep the original.

## Real salaries from Kendall (7:40 PM ET): Kelce $8,600, Douglas $6,600

Re-run on the props pool with these real salaries.

**Best lineup at both 115 and 130:** CPT Walker · Mahomes · Downs · Rice · Chiefs DST · **Eli Raridon** (salary estimated at $2,200; must be ≤ $2,300).

**Chance of reaching the target:**

| Lineup | 130 | 115 |
|---|---|---|
| Best (Raridon) | 3.78% | 8.47% |
| Doubs + Tucker | 3.44% | 7.90% |
| Kendall's original (K. Williams) | 3.40% | 7.76% |
| Kelce + Tucker + E. Johnson builds | 3.1–3.2% | — |

- Kelce at $8,600 and Douglas at $6,600 are now too expensive.

**FINAL:** Kendall's original lineup, with Kyle Williams swapped for Eli Raridon if Raridon is ≤ $2,300.

## VERIFIED-salary run (7:50 PM ET)

**Salaries** come from Fantasy Life, DKN, RotoBaller and Kendall's screen. Emmett Johnson's is corrected to $4,000; I had estimated $1,400.

**Projections** are calibrated to DK Sportsbook props, which already price in the 20 mph wind.

**Scripts:** base, blowout and close, each run at targets 130 and 145, using verified-salary players only.

| Script | Best lineup |
|---|---|
| Base 130 / 145 | Kendall's original (Walker CPT · Mahomes · Downs · Rice · Chiefs · K. Williams): 3.31% / 1.21% |
| Blowout 130 / 145 | Kendall's original: 5.47% / 2.04% |
| Close 130 / 145 | Mahomes-CPT variant; Walker-CPT builds are within 0.05 |

The one possible upgrade is Raridon in place of K. Williams (3.78% vs 3.31% at 130). His showdown salary is unverified, and his classic salary is $3,300.

**FINAL:** Kendall's original lineup.

## Mini run (7:56 PM ET)

Eight builds were scored across three scripts, weighted blowout 45% / base 35% / close 20%, at a target of 130.

| Build | Weighted chance of 130+ |
|---|---|
| Raridon variant (needs Raridon at or under $2,300) | 4.57% |
| Original | **4.17%** |
| Next valid build | 3.05% |

The two Kelce builds came out at $50,500 and $50,700, both over the cap, so they are invalid.

**FINAL:** the original lineup.

## RESULT: NE 23, KC 20 (upset)

| Lineup | DK pts |
|---|---|
| Optimal (DeVito or Walker CPT + Stevenson, Henry, Raridon, Borregales) | 114.8 |
| Raridon variant | 75.0 |
| Doubs + Tucker (earlier rec) | 70.5 |
| Kelce two-DST (Kendall's idea) | 66.2 |
| **Kendall's final (entered rec)** | **61.8** |
| Larison version | 58.7 |

Kickers are approximate: Borregales went 3/3 with a long of 56 and 2 XP, about 13 points. Tucker went 2/3 with a long of 48 and 2 XP, about 9 points.

See HANDBOOK lesson 43.
