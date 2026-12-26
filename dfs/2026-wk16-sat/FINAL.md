# Wk16 Saturday Dec 26 2026, two games (CIN @ IND, WAS @ MIN)

Decided Friday night Dec 25. Inactives still to be checked Saturday.

1. $50,000: Richardson; Taylor, C. Brown; Chase, Higgins, Treadwell; Warren; FLEX Croskey-Merritt; Commanders
2. $50,000: Cousins; Taylor, A. Jones; Jefferson, Higgins, Diggs; Hockenson; FLEX Warren; Colts

Final test (set E: new games, 14 finalists; "cash" = top 20% of the simulated field):

| Lineup | top 3 per 10k | cash | score |
|---|---|---|---|
| 1 | 7.6 | 33% | 48 |
| 2 | 5.1 | 25% | 59 |
| Kendall's gut | 0.9 | 16% | 15 |
| Gut's five stars + Croskey-Merritt, Gould, Gesicki, Colts | 5.2 | 23% | 60 |

Pair: 12.7 per 10k, any cash 53%. Several pairs were within noise of each other; this one was chosen for the
best mix of top-3 rate, cash rate, different QBs and different game scripts.

Lessons
- 46: check the simulated field's ownership against the targets on EVERY slate. Here the old sampler had Jefferson at 35%
  against a 62% target, which flattered him in our lineups. `field_classic.py` now tunes weights until the field matches (DFS_RAKE=0 turns it off).
- Ownership numbers and coach-script odds are our estimates.
- If Chase Brown is out: Perine ($5,500) replaces him, and lineup 1 is re-run with the $1,000 saved.

## 11:20 PM ET Friday: stress test, stars more owned (Chase and Taylor 74, Jefferson 68, Vikings DST 34). NO CHANGE tonight.
- Lineup 1: 5.8 top-3 per 10k, 34% cash, but about 27 copies in the simulated field, so score falls to 5. Lineup 2: 2.2, 23%, score 14. Gut: 1.4, 18%, score 22.
- Average score over the four unseen sets (B, C, E, G): Richardson/Taylor/Jones/Chase/Higgins/Diggs/A. Williams/Warren/Colts 94, lineup 2 72, lineup 1 67. Inside the noise.
- That Jones build is the first alternative to re-test at the inactives check. It has no Chase Brown exposure.

## Kendall's two later lineups, graded on all four unseen sets (B, C, E, G)
KA: Burrow, Jones, Taylor, Addison, Chase, Jefferson, Gesicki, Yurosek, Vikings. KB: Richardson, Ekeler, Taylor, Chase, Higgins, Jefferson, Warren, Yurosek, Commanders. Both $50,000.

| Lineup | score | top-3 /10k | cash |
|---|---|---|---|
| KA | 28 | 2.5 | 27% |
| KB | 41 | 2.8 | 22% |
| KB, Ekeler -> Croskey-Merritt and Warren -> Treadwell ($50,000) | 70 | 4.8 | 24% |
| Lineup 1 / 2 | 67 / 71 | 13.3 / 6.1 | 35% / 26% |

Pairs: KA + KB 69, 43%, 5.3 · lineups 1 + 2 138, 55%, 19.4. No swap set improved KA.

## 12:45 AM ET Sat Dec 26: full rerun, NO CHANGE
- Fresh pull: CIN -8.5 / 53.5, MIN -7 / 42.5, unchanged. Only prop move: Warren 12.35 -> 12.85. C. Brown and Colbie Young still questionable.
- New search on fresh worlds (four QBs), finalists graded on six other sets (H, B, C, E, G, I).

| Averages over six sets | top-3 /10k | cash |
|---|---|---|
| Lineup 1 | 11.3 | 35% |
| Lineup 2 | 5.7 | 26% |
| Kendall Burrow / Richardson | 2.3 / 2.6 | 27% / 22% |
| Lineups 1 + 2 | 17.0 | 55% |
| Kendall's two | 5.0 | 43% |

- **Challenger for lineup 2:** Jefferson -> Chase and Diggs -> Addison. Pair 20.3, 53%. Won four of the first five sets; on the confirmation set it lost in one of the two simulators, so by the rule set beforehand it was not adopted. It would also leave Jefferson out of both lineups.
- **If Brown is OUT (tested, 20 unseen worlds):** lineup 1 becomes Perine for Brown AND Antonio Williams for Treadwell, $49,900: 14.3 top-3 per 10k, 38% cash. Lineup 2 unchanged.
