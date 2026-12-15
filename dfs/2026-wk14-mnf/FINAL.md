# Wk14 MNF PIT @ JAX showdown (JAX -6.5, total 38.5)

**Play:** CPT Steelers DST, Bhayshul Tuten, Jaylen Warren, Jaguars DST, Cam Little, Chris Boswell (about $38,100 on estimated salaries; leaves about $11,900 unused)

Pool notes: Parker Washington is OUT. Chris Rodriguez Jr. is inactive, so Tuten is the lead back. Rodgers is out (Rudolph starts) and Drew Allar is inactive. All showdown salaries are estimates.

Fresh-world grades (3 seeds each, 4 Vegas scenarios: base .35, JAX control .35, PIT upset .15, low-scoring slog .15):
- Default settings: 98.2 per 10k (#1). Repeat run: 98.9 (#1).
- DST/K captain ownership at 4% instead of 1-1.5%: 100.4 (#1).
- Old (pre-Wk14) score-spread settings: 87.0, the best valid lineup.

Trap caught: the all-Jaguars build (CPT Lawrence, Tuten, Meyers, Strange, Jaguars DST, Little) graded 88-127. That was only because DK forbids single-team lineups, so the simulated field never duplicated it. Every legal two-team Lawrence version graded 0.7-1.7, because they are heavily duplicated.

Engine fixes made during this run (sim.py):
- Per-position score caps. DST CV 1.12 had produced 195-point DST sims.
- DST mean bias fix. The -2 shift had made a DST's mean Proj-2.

## Kendall's build check (real salaries from his screenshot; pool2.csv)
Real salaries: Jaguars DST 5,800, Cameron 6,800, Little 5,400, Meyers 8,800, Tuten 10,000, Warren 9,600.
Kendall's build (CPT Jaguars DST, Tuten, Warren, Meyers, Cameron, Little) scored 1.3/10k, rank 37 of 38.
Ours scored 55.6, still #1. Keeping the Jaguars DST captain but playing Boswell + Steelers DST instead of Meyers + Cameron scored 31.1 (#12).
