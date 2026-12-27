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

## 10:24 AM ET Sat Dec 26: CHANGED, lineup 2 only. This is the current final.
1. $50,000 (same): Richardson; Taylor, C. Brown; Chase, Higgins, Treadwell; Warren; FLEX Croskey-Merritt; Commanders
2. $50,000 (Jefferson -> Chase, Diggs -> Addison): Cousins; Taylor, A. Jones; Chase, Higgins, Addison; Hockenson; FLEX Warren; Colts

- **New information:** CIN -9.5 / 54.5 (was -8.5 / 53.5); props up for Chase, Taylor, Jefferson, Addison; FTN (search summary) has Jefferson, Chase and Taylor above 65% owned and Burrow near 60%. Other ownership is still our estimate.
- New search, graded on two new unseen sets (48 worlds). Old lineup 2 v new: 41 v 172 score, 4.8 v 13.4 top-3 per 10k, 27% v 30% cash; new one ahead in both simulators and both ownership mixes, and in 7 of 8 test sets overall.

| Pair | score | top-3 /10k | any cash |
|---|---|---|---|
| **Lineup 1 + new 2** | 224 | 23.0 | 54% |
| Lineup 1 + old 2 | 92 | 14.3 | 55% |
| Kendall's Richardson as built + new 2 | 227 | 17.5 | 48% |
| Kendall's Burrow + Richardson | 109 | 8.8 | 50% |

- Main risk: no Jefferson in either lineup (about 67% owned), and Taylor, Chase, Higgins, Warren are in both.
- If Brown is OUT: lineup 1 swaps Brown -> Perine and Treadwell -> A. Williams ($49,900). Lineup 2 has no Brown.
- Validator: lineup 2 breaks the house bring-back rule (no Commander with Cousins). Legal on DraftKings; accepted because it graded best without one.

## 11:49 AM ET Sat Dec 26: rerun, NO CHANGE to either lineup; Brown plan sharpened
Lines unchanged (CIN -9.5 / 54.5, MIN -7 / 42.5). Props: Brown -0.26, Jefferson +0.31 DK points. No inactives yet. 24 new worlds per scenario.

| Lineup 1 version, paired with the Cousins lineup | Brown normal | Brown limited (12.3) | Brown out |
|---|---|---|---|
| Brown + Treadwell: top-3 /10k, any cash | 35.5, 57% | 13.7, 49% | 8.8, 34% |
| Perine + A. Williams | 31.1, 54% | 21.3, 53% | 17.6, 52% |

- Rule: Brown active with no workload worry -> keep. Out, or reported on a snap limit -> Perine + Williams. If Kendall cannot check between 1:00 and 2:30 PM MST -> enter Perine + Williams.
- Cousins lineup (Chase/Addison) v old one (Jefferson/Diggs): 277 v 42, 116 v 32, 114 v 35; ahead in both simulators each time.
- Perine had a hip listing during the week; a limited role for Perine too would send work to Tahj Brooks.

## 11:53 AM ET Sat Dec 26: Kendall's new Richardson lineup replaces lineup 1. CURRENT FINAL.
Kendall's build K3 ($50,000): Richardson, Perine, Taylor, Chase, Gould, Jefferson, Hockenson, Warren, Vikings.
1. K3 with Gould -> A. Williams and Vikings -> Commanders ($50,000)
2. Cousins lineup, unchanged ($50,000)

Each paired with the Cousins lineup; Brown normal / limited / out (24 worlds each, same sets as the 9:49 AM MST run):

| Lineup 1 | any cash | top-3 /10k | est. copies |
|---|---|---|---|
| K3 as built | 57 / 60 / 56% | 25.1 / 25.6 / 19.4 | 10 / 23 / 29 |
| **K3 + two swaps** | 56 / 59 / 55% | 23.3 / 19.5 / 16.2 | 2 / 4 / 6 |
| Brown + Treadwell | 57 / 49 / 34% | 35.5 / 13.7 / 8.8 | 1 / 46 / 0 |
| Perine + Williams + Higgins | 54 / 53 / 52% | 31.1 / 21.3 / 17.6 | 0 / 2 / 3 |

Chosen for steadiness across all three Brown outcomes and because it has Jefferson. If Brown is fully healthy the Brown build has more upside.
Perine must be active: he had a hip listing. If Perine is OUT, go back to the Brown + Treadwell build.

## 12:10 PM ET Sat Dec 26: full game and coaching rerun. Lineups 1 and 2 unchanged, optional third added.
- Scripts rewritten from play logs (wk 10-15), `scripts_coaching_v2.json`: Taylor gets 24% of Colts targets when they trail by 9+; Jefferson 47% of Vikings targets when they lead by 9+; Perine 10 red-zone carries v C. Brown 4; script odds are still judgment.
- **Lineup 3 (optional, $49,900):** Burrow; Taylor, Perine; Jefferson, Higgins, Gould; Warren; FLEX Croskey-Merritt; Commanders.
- Weights: Brown normal .60, limited .22, out .18 (judgment). 54 new worlds.

| Set | any cash | top-3 /10k | Brown normal / limited / out, any cash |
|---|---|---|---|
| Lineups 1 + 2 | 52% | 13.3 | 49 / 56 / 59 |
| Lineups 1 + 2 + 3 | 65% | 21.3 | 60 / 70 / 72 |
| Kendall's two guts as built | 45% | 8.7 | 45 / 47 / 43 |

- Guts: GA = Richardson, Ekeler, Taylor, Chase, Higgins, Jefferson, Endries, Gesicki, Vikings (22 / 18 / 13% cash). K3 as built 36 / 41 / 38%, about 20 / 14 / 190 est. copies.
- Rejected higher score pairs (Burrow + Brown + Perine) because they need Brown active; score differences were within noise.
- Risks: Taylor and Warren in all three; Perine in 1 and 3 (hip listing). If Perine is OUT, rebuild 1 and 3.
- Injury update 10:15 AM MST: Perine practiced in full Thursday and carries no game status on the Bengals' report. C. Brown questionable, "real doubt" per Rapoport; Milton elevated. The three-lineup set does best with Brown limited or out (70 / 72% any cash).

## 3:04 PM ET Sat Dec 26: rerun after "Chase Brown expected to play" (Rapoport). Lineup 3 changed.
- Lines: CIN -9.5, total 53.5 (was 54.5); MIN -7, total 41.5 (was 42.5). Perine still 40.8 rushing yards in props.
- Weights now Brown normal .78, limited .22. 84 judging worlds: first set (36), then brand-new sets per simulator (24 old, 24 game).
- **Lineup 3 is now** Richardson; Taylor, Croskey-Merritt; Chase, Higgins, Diggs; Hockenson; FLEX Warren; Commanders ($49,700). No Bengals back in it.

| Set (pooled) | score | top-3 /10k | any cash |
|---|---|---|---|
| 1 + 2 + new 3 | 299 | 25.8 | 63% |
| 1 + 2 + old Burrow 3 | 245 | 21.7 | 65% |
| 1 + 2 + Brown/Treadwell build | 240 | 27.3 | 66% (about 5-20 copies) |
| 1 + 2 | 187 | 16.2 | 53% |
| 2 + new 3 | 253 | 20.2 | 50% |

- New 3 beat old 3 on score and top-3 in all three sets. Two Burrow/Chase/Higgins builds led the first set and failed on new worlds, so rejected.
- Notes: shares 6 with lineup 1 and repeats Richardson (house rules, legal on DraftKings).

## 3:11 PM ET Sat Dec 26: FINAL. Chase Brown officially INACTIVE (ankle, failed pregame test). Supersedes the section above.
- Perine is the lead back (15.2 projected, 45-62% owned assumed). Colbie Young also inactive.
- Lineups 1 and 2 unchanged. **Lineup 3:** Burrow; Perine, Croskey-Merritt; Chase, Higgins, Diggs; Williams (FLEX); Warren; Commanders ($49,800).
- 60 judging worlds with Brown out (24 of them brand new after the search); average of four sets:

| Set | score | top-3 /10k | any cash |
|---|---|---|---|
| 1 + 2 | 108 | 13.0 | 57% |
| 1 + 2 + Burrow/Chase/Higgins (chosen) | 158 | 22.0 | 73% |
| 1 + 2 + Richardson/Diggs/Croskey-Merritt | 164 | 20.2 | 65% |
| 1 + 2 + Burrow/Jefferson/Taylor (old third) | 141 | 19.5 | 72% |
| 2 + chosen 3 + Richardson/Perine/Higgins | 210 | 24.9 | 62% |

- On the brand-new worlds the chosen third and the old third were about level (18.6 v 19.3 top-3, 74 v 73% cash). Tie-break: chosen one leaves Taylor out, has no shared-core problem.
- Last row has more upside but no Jefferson anywhere and cashes 11 points less.

## 4:10 PM ET Sat Dec 26: pre-lock rerun. No changes.
- Lines unchanged (CIN -9.5 / 53.5, MIN -7 / 41.5). Perine props with Brown out: 65 rush yds, 3.5 rec, .94 TD = 16.1 (we have 15.2).
- 24 more new worlds. All six sets: lineup 1 cash 42% (44 new), 2 26% (27), 3 32% (31). All three 73% any cash, 26.2 top-3 /10k.
- Kendall's last guts: Richardson/Ekeler/Endries/Gesicki/Vikings 17% cash; with Perine + Commanders 26%. Cousins/Brooks about 10% (Brooks not in pool, R. White used as stand-in).

## RESULT (CIN 41-23, WAS 17-10)
| Lineup | Points |
|---|---|
| Kendall's own Perine build (Gould, Vikings) | **144.42**, 8,353rd, $40 |
| Ours 1: same with A. Williams + Commanders | 161.42 |
| Ours 3: Burrow | 158.88 |
| Ours 2: Cousins | 97.54 |
| Rejected: Richardson, Taylor, Perine, Croskey-Merritt, Chase, Higgins, Williams, Warren, Commanders | 170.62 |

- Hits: Perine 34.6, A. Williams 24.3, Croskey-Merritt 24.2, Warren 21.3. Misses: Diggs 1.7, Addison 7.2, Higgins 7.3, Jefferson 11.9, Chase 14.0.
- Real ownership v ours (A/B sets): Chase 79 v 69/74, Jefferson 66 v 67/70, Perine 63 v 45/62, Taylor 62 v 69/74, Warren 56 v 48, Hockenson 50 v 45/40, Vikings 46 v 42/34, Richardson 27 v 17/15, Gould 24 v 21.
- Showdown gut (CPT Jefferson, Cousins, Addison, Hockenson, Vikings, Bates) scores about 56.8 if entered as shown; I called it a good lineup and it was not.
