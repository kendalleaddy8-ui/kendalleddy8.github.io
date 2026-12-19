# Wk15 Saturday slate: SEA @ PHI 5:00 (SEA -11.5, 38.5) · CHI @ BUF 8:20 (BUF -3.5, 56.5). 2 lineups.

## FINAL (engine v4 chain, n=2, tag v2): `lineups_FINAL.csv`
- **L1:** Allen, Charbonnet, Swift, JSN, Raymond, Coleman, Barner, FLEX Cook, Eagles DST ($49,800)
- **L2:** Milton, Charbonnet, Swift, D. Smith, DJ Moore, Odunze, Barner, FLEX Cook, Bears DST ($50,000)

Regrade (10 projection-noise worlds): 210.4, worst 149.4. #1 of 6 finalists; next best 157.1.
Stress worlds: PICK was best in the Milton boom world (269.6) and best in the Allen+Caleb boom world (195.8).

## Head-to-head on fresh worlds (`kgrade`, 4 worlds, seed 1219; `h2h.out`)

| Set | Score | P(any top-3) |
|---|---|---|
| Ours (L1 + L2) | 262.6 | 16.8/10k |
| Kendall's + our L2 | 154.1 | 12.2/10k |
| Kendall's + our L1 | 130.2 | 10.5/10k |

Single lineups:

| Lineup | Score | Top-3 rate | Mean pts |
|---|---|---|---|
| Kendall's (Caleb, Cook, Swift, Moore, Raymond, JSN, Roush, Kincaid, Eagles) | 10.8 | 2.94/10k | 119.0 |
| Our L1 | 119.4 | 7.60/10k | 120.7 |
| Our L2 | 143.3 | 9.21/10k | 115.7 |

Kendall's lineup has the same mean as ours but is heavily duplicated by the field: it is built from the slate's most popular pieces.

## Data
- Salaries: FantasyPros DK salary page (matches Kendall's screenshot).
- Lines: ESPN scoreboard.
- Projections: wk13/14 ESPN Base rescaled to implied totals, plus manual role changes, blended 35% with FP stat projections (top 10 only).
- Injuries (ESPN 12/17):
  - OUT: Loveland, Goedert, Darius Cooper.
  - IR: Hurts (Milton starts), Kmet, Carlson.
  - Questionable: Charbonnet (expected to play).
- Ownership: explicit 2-game-slate estimates in `overrides.csv`.

## Pre-lock to-do (Sat)
- Charbonnet active? He plays at 5:00, so it is known at inactives (~3:30 PM). If OUT, pivot to Joe Mixon ($5,000).
- Buffalo weather (8:20).
- DKN Saturday articles for ownership.

## Kendall's second gut lineup (fresh worlds, seed 1220; `h2h_k2.out`)
Lineup: Allen, Swift, E. Wilson, Coleman, Shakir, JSN, Ertz, Cook, Seahawks DST ($49,900).

| Set / lineup | Score | Top-3 rate | Mean pts |
|---|---|---|---|
| Ours (L1 + L2) | 479.2 | 30.9/10k | |
| Kendall 1 + Kendall 2 | 18.4 | 2.75/10k | |
| Kendall 2 + our L1 | 304.8 | | |
| Kendall 2 + our L2 | 196.7 | | |
| Kendall 2 alone | 11.0 | 0.81/10k | 114.5 |
| Our L1 alone | 293.9 | 19.0/10k | |
| Our L2 alone | 185.7 | 11.9/10k | |

Absolute scores differ by seed (this run vs seed 1219), but the order is the same.
E. Wilson ($4.5k) only makes sense if Charbonnet is OUT.

## Pre-lock check (1:30 PM ET) — NO CHANGE
- Injuries (ESPN): unchanged. Charbonnet still Q (expected to play), no new OUTs.
- Weather (Buffalo, 8:20): 30°F, cloudy, wind 8 mph, no snow. No impact.
- Lines: SEA -11.5 / 39.5 (+1), BUF -3 / 56.5. Minor.
- Ownership: public projections came in higher on Allen (>50%) and SEA DST (~65%), so overrides were raised to 52 / 62 and the chain re-run as v3.
  - v3 kept L2 identical. It swapped L1's Raymond/Barner for Kupp/Ertz (lineups_v3_final.csv).
  - Fresh-world head-to-head on the v3 field (h2h_v3.out, h2h_v3_sets.out):
    - L1 alone, old vs new: 235.8 vs 156.5 (seed 1301), 254.7 vs 235.6 (seed 1302).
    - Full set: 355.6 vs 367.3 (seed 1303).
  - Old L1 wins 2 of 3 runs and has higher mean points (125.7 vs 123.8), so the original lineups stand.
  - SEA DST chalk at ~65% is extra leverage for us, since neither lineup uses it.
- Contingency: Charbonnet OUT at inactives -> Joe Mixon ($5,000) in both lineups.

## Final re-run (3:50-4:36 PM ET), all layers — NO CHANGE
- Inactives: Charbonnet ACTIVE. SEA's DeMarcus Lawrence OUT (Seahawks DST mult 0.95).
- v4 chain: cands 1100, 20 starts, 4 stress scripts (PHI upset, CHI-BUF shootout, SEA blowout, Allen/Cook bust).
  - v4 PICK kept L2 again. L1 became Allen/Charbonnet/Cook/JSN/Kupp/DJ Moore/Ertz/Raymond/Eagles.
- Regrade (10 worlds):
  - finalist2 196.6 (Allen/D.Smith/Raymond/Barner/Eagles + Milton/JSN/Shaheed/Ertz/Bears).
  - finalist5 185.1 (contains our original L1 exactly).
  - v4 PICK 168.4.
- Fresh-world head-to-head, seeds 1401/1402/1403 (h2h_v4.out):
  - ours: 316.5 / 484.6 / 325.1 = 1126.2
  - v3: 357.6 / 434.0 / 335.2 = 1126.8
  - v4: 323.9 / 394.1 / 296.7 = 1014.7
- The finalist2 head-to-head did not finish before the lock-time cutoff and was stopped.
- Decision: original set stands.
  - It is tied for best in the head-to-head and has the best single run (484.6).
  - Its L1 shows up in the #2 regrade finalist and in every run.
  - L2 has been identical in all 4 engine runs.

## Kendall gut pair (4:45 PM)
- Seed 1501, 2 worlds: ours 400.2 · gut1 + our L2 154.7 · gut pair 8.9 (h2h_gut.out).
- Gut1 has the same mean as our L1 (125.8 vs 126.3) but its top-3 rate is 3.4 vs 16.2 per 10k. Cause: chalk Seahawks DST and Roush in place of Charbonnet, Barner and Eagles.
- Gut2 (Emanuel Wilson as backup RB, Z. Thomas) has a mean of 107.9.
