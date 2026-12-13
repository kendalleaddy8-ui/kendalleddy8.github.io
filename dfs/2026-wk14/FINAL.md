# Wk14 Sunday FINAL (2 lineups) = v4 pair (Milton/Stroud)
Head-to-head on 6 fresh worlds under the CALIBRATED model (KG_SEED 9191):
- v4 pair (Milton/Stroud): 212.8 (worst 101.2), top-3 12.24/10k   <- FINAL
- v5b pair (Mendoza/Richardson): 170.7 (worst 47.4), top-3 9.75/10k
- v5 pair (Goff/Richardson): 157.3 (worst 108.1), top-3 8.82/10k
Best single lineup: v4 L2 (Stroud) 130.6, top-3 7.58/10k.

## If Gibbs is OUT -> play gout/lineups_FINAL.csv (full rebuild)
Fresh worlds (gout, KG_SEED 5151): rebuild 152.7, top-3 8.31/10k vs swap-only (Irving / JSN) 54.6, top-3 2.75/10k.
L1 Goff/Walker/Coleman/St. Brown/MHJ/Restrepo/Otton/Hampton/Seahawks · L2 Richardson/Walker/Hubbard/D.Smith/Coker/Cooper/Warren/Hampton/Browns

## v6 check (injury-adjusted trenches + coverage), fresh worlds KG_SEED 31337 under the v6 model
- v4 pair 205.2 (worst 137.1), top-3 11.71/10k  <- still FINAL
- v5b 139.7 · v5 136.6 · v6 pick (Caleb/Daniels) 118.1

---
## SUNDAY FINAL (3 lineups, Sun 10:20 AM ET) — `lineups_FINAL_SUNDAY.csv`
Inputs: Gibbs "unlikely" + Swift "not expected to play" (Schefter/Rapoport, ~8 AM), Vaki own 55, Monangai starter (16.0, own 28), FP-consensus ensemble (35%), site-sweep ownership (Hubbard 38, Tate 28, Charbonnet 18, Restrepo 12...), weather re-confirmed from ESPN game-day data.
Engine v7 (gout fork, n=3) → regrade kept PICK over all 5 finalists (260 vs 219). qbslot test of 7 QBs in L3 → fresh-world head-to-heads (2 seeds):

| Set (L1+L2 fixed, L3 varies) | seed 121326 | seed 777013 | sum |
|---|---|---|---|
| **Milton L3** | 331.4 | 189.1 | **520.5** |
| Model L3 (Goff + CLE WRs) | 328.6 | 176.5 | 505.1 |
| Goff L3 | 311.4 | 193.4 | 504.8 |
| Young / Mahomes / Richardson L3 | 298 / 298 / 294 | — | — |
| Kendall Sanders lineups as L3 | 258 / 247 | — | — |

Scenario layer (kscen): L1 = CAR-NO script, L2 = late games / chalk busts / KC-CIN, Milton L3 = PHI-IND shootout → three distinct scripts (model L3 overlapped L2). Set has zero Vaki/Monangai/Gibbs/Swift exposure → unaffected by the DET/CHI inactives either way.
Late swap: Bowers (Q) → if inactive at 2:35 PM ET, pivot within $6,800.

### Ownership correction + confirmation (Sun ~11:10 AM ET)
Field model had Chase/D.Smith at the 30% cap, Bowers 28, LaPorta 23; site consensus lower → gout_b fork (Chase 9, Smith 18, Bowers 15, LaPorta 12, Evans 8, Kittle 8), new field npz.
| L3 | seed 31415 | seed 8675309 | sum |
|---|---|---|---|
| **Milton** | 213.1 | 208.1 | **421.2** |
| Model L3 | 216.3 | 158.7 | 375.0 |
| Mahomes | 218.7 | 148.1 | 366.8 |
Milton L3 confirmed. `lineups_FINAL_SUNDAY.csv` unchanged.

### Pre-lock (11:59 AM ET)
Inactives: Gibbs OUT, Swift OUT, Godwin OUT (Egbuka up, L2/L3), Waller OUT; all FINAL_SUNDAY players active; Bowers expected (late swap → Michael Mayer).
Kendall singles (seed 8675309): his Mahomes lineup 25.0 (top-3 1.33/10k) > suggested Mahomes 17.9 > his Richardson/Monangai/Vaki 11.1. Ours alone: L3 5.23, L2 4.25, L1 2.71 /10k.
Advice: play our three; if Mahomes wanted, his Mahomes lineup replaces L1 (Rattler).
