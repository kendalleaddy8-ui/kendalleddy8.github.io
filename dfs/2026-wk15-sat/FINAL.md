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
