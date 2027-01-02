# NFL DFS GPP Handbook v4 — Kendall × Claude
**DraftKings Classic & Showdown · 2026–27 season · large-field GPPs (Millionaire Maker, $20 TNF/MNF showdowns) · 1–3 lineups**

> **How to use:** paste this whole file into a new chat at the start of each slate, along with the kickoff prompt in §0.
> **Code:** repo `kendalleaddy8-ui/kendalleddy8.github.io`, folder `dfs/`. The engine is in `dfs/engine/`, and each week gets a folder `dfs/2026-wkNN/`.
> **v3 (Week 9, after the DK Network + ESPN access was turned on):** rebuilt around a real data pipeline (ESPN full salary table + DK Network injury report → simulator → rules check). This replaces v1/v2, so don't paste older versions alongside it.

---

## 0. Kickoff prompt (paste with the handbook)

```
Week __ · Slate: [Main Classic / TNF Showdown / MNF Showdown / other] · Contest: [Milly / $20 SD / other], field ~____
Lineups: __ · DKSalaries.csv attached: [yes/no] · Time now: ____ ET
My hunches / players to test: ____            (every one gets a number in the angle table)
Always exclude: Omar Cooper Jr., ____
Last week's results (scores, finishes, notes): ____
Run Handbook v3: fetch → verify → model → sim + angle matrix → portfolio → self-evaluation → handoff. Best overall lineup first.
```

**Upload `DKSalaries.csv` when you can** (DK lobby → contest → Export). It's the only source that settles salary conflicts (Week 9 example: DK Network listed Tyler Shough at $6,000 and ESPN at $5,700). Without it, ESPN's table is the fallback (§3).

---

## 1. Edge philosophy

1. **GPPs pay the top.** Maximize **P(lineup reaches the first-place score range)**, not average points. A lineup that scores 150 typically but can't reach 240 is worth less than one that scores 140 typically and reaches 240 one week in fifty.
2. **Three levers:** **Ceiling** (players who can score 2–3× their median) × **Correlation** (ceilings that happen together) × **Uniqueness** (when we hit, we don't split first place).
3. **Role changes are the most repeatable edge.** DK prices are set by Wednesday, and injury news after that creates mispriced players (Lesson 2: Bernard 25.7 on a 5.5 average).
4. **Field awareness.** Fade chalk that's *fragile* (a narrow path to points). Play chalk that's *robust* (workhorse RB on a big favorite: Lesson 1, Gibbs 32.7 when faded).
5. **Test Kendall's hunches with numbers** (Lesson 5). Week 9: the sim on its own picked workhorse RBs (Walker, McCaffrey, Gibbs). On full ESPN data, the Shedeur angle ranked #2 of 13 QBs.
6. **Honesty about uncertainty.** The top ~10 QB angles are usually within ~0.5 points of each other. That's smaller than our projection error, so inside that band football judgment and Kendall's read break the tie.

---

## 2. Weekly timeline (ET)

| When | Task |
|---|---|
| **Mon/Tue** | Post-mortem (§13). Log results in `dfs/results.csv`. Update lessons. |
| **Tue–Wed** | Salaries post. ESPN DK values article + DK Network first looks. Record **opening lines** in `lines.csv` (`OpenTotal`). |
| **Wed–Fri** | Practice reports. Role-change board (§5.3). Line moves. |
| **Fri PM** | First full run (§3–§9). |
| **Sat** | DK Network injury report (final statuses + IR lists). Ownership firms up. Second run. |
| **Sun 9:30** | Weather, final line moves, morning reports. Third run. |
| **Sun 11:30** | 1:00 inactives → swap → re-run with 1:00 players locked. |
| **Sun ~2:35/2:55** | Late inactives → late swap (§11). |
| **TNF/MNF** | Showdown (§10). Inactives ~90 min before kick. |

---

## 3. Data pipeline (what runs, in order)

### 3.1 Source map: who gives what
| Source | Access | What it reliably gives | Watch out for |
|---|---|---|---|
| **DKSalaries.csv** (user upload) | upload | Truth for salary, position, team, game | Not available unless uploaded |
| **ESPN "DraftKings DFS values"** (weekly article, `espn.com/fantasy/football/story/...draftkings-nfl-dfs-values-week-N`) | ✅ curl | **Full slate table, ~170 players: name, team, opponent, position, projection, DK salary, value rating.** The backbone of the pool. | Projections can lag injury news (Week 9: listed Treylon Burks, who was OUT). Team assignments are correct for 2026, so trust them over memory. |
| **DK Network injury report** (`dknetwork.draftkings.com/YYYY/MM/DD/nfl-injury-report-week-N/`) | ✅ curl | Per-team Out/Doubtful/Questionable with beat-writer notes, plus **"On IR/Reserve" lists**. Parsed automatically. | Grep by full name; surnames collide (Luke vs Christian McCaffrey). |
| **DK Network DvP** (`nfl-defense-vs-position-week-N-draftkings-dfs`) | ✅ curl | Yards and targets allowed per position with salary context → DvP multipliers. | Article covers selected players only. |
| **DK Network value / tournament / Millionaire / best plays** | ✅ curl | Season stats, snap shares, stack ideas, contrarian angles → role overrides and ownership hints. | Writers disagree. Use them for facts, not conclusions. |
| **Web search** (CBS/Fox/Covers/VegasInsider/SportsBettingDime) | search | Spreads, totals, **opening vs current lines**, sharp/public splits. | Snippets mix in older seasons. Confirm the year. |
| **ESPN Sunday inactives page** (`espn.com/fantasy/football/story/_/page/FFSundayInactives-<id>/...week-N-inactive-active`) | ✅ curl | **More current than the DK report on Sunday** (Week 9: Hunter Henry OUT while DK still said Q). It also gives DvP notes. | It's a live page, so re-fetch at 11:30 and 2:30. |
| **4for4 weekly OL/DL matchups** (via chat or a future allowed host) | chat | Pressure rate, PROE, blown-block rate, adjusted line yards → `trenches.csv` | Don't also put the same trench factors in `Mult` |
| **DK lobby screen / CSV** | user | **Kickoff times** (Week 9: SF–LV was 4:25, though articles said 4:05) | Articles are unreliable for kickoffs |
| **NFL.com / Yahoo / CBS live trackers** | search | Sunday inactives, starting-QB news. | Verify within 72 hours. |

**Access notes:** `dknetwork.draftkings.com` and `www.espn.com` are allowed in the Default environment. Fetch them with `curl` (`engine/fetch.py get`), because the `WebFetch` tool still can't reach them. To add more sites (rotowire, fantasylabs, footballguys, nfl.com, 4for4), ask Claude to add the host to the environment.

### 3.2 Commands
```bash
pip install pulp==2.8.0 pandas numpy                     # pulp v4 breaks cat=
DL=<scratch>/dl; W=dfs/2026-wkNN; mkdir -p $DL $W
python3 -I dfs/engine/fetch.py get "<ESPN DK values URL>"      $DL/espn.html
python3 -I dfs/engine/fetch.py get "<DK Network injury URL>"   $DL/inj.html
python3 -I dfs/engine/fetch.py espn     $DL/espn.html $W/espn_pool.csv      # salaries+proj+teams
python3 -I dfs/engine/fetch.py injuries $DL/inj.html  $W/injuries.csv       # Out/Doubtful/Q/IR
python3 -I dfs/engine/fetch.py text     $DL/<article>.html $DL/<article>.txt # read DK picks/DvP
# write $W/lines.csv and $W/overrides.csv (formats below), then:
cd dfs/engine && python3 run_week.py ../2026-wkNN --target 240 --cands 600 --shared 3 --compare-shared 2 \
       --qbs "Hunch QB1,Hunch QB2" --tag run                       # main slate
python3 run_week.py ../2026-wkNN --teams late --n 1 --target 200 --cands 300 --tag late   # 4pm-only slate
```
- `--teams late` keeps only the 4:05/4:25 games. `--teams HOU,LAC,...` takes an explicit list.
- `--compare-shared` reports what a tighter overlap cap costs.
- `--tag` names the outputs (`lineups_<tag>.csv`, `<tag>.txt`, `cands_<tag>.pkl` for re-picking pairs without re-solving).
- **Optional `trenches.csv`** (`Team,PassProEdge,RunBlockEdge,Source`, edges −2..+2) is auto-applied:
  - pass pro: QB/WR/TE ×(1+0.025·e), opposing DST ×(1−0.05·e)
  - run block: RB ×(1+0.04·e)
  - Use it *instead of* trench factors in `Mult`. Week 9's edges are saved as `2026-wk09-sun/trenches_reference.csv` (not applied, since that week's Mult values already include them).
- The pipeline prints a **WARNING** for any override that matches no player in the salary table (a silent no-op: Week 9 Jeudy).
- Downloads stay in a separate data directory, and anything that parses them runs with `python3 -I`.
- `run_week.py` = pipeline → sim portfolio → angle table → validator → `lineups_run.csv` + `report.txt` in the week folder.

### 3.3 The two hand-made files
**`lines.csv`** (one row per team): `Team,Opponent,Spread,Total,OpenTotal,Kick,PROE`
- `Spread` is negative for the favorite. Implied total = Total/2 − Spread/2.
- `OpenTotal` drives the Vegas money signal.
- `Kick` = 1:00 / 4:05 / 4:25.

**`overrides.csv`**: `Name,Base,Mult,Own,Status,Tag,Note`
- `Base` = role-change projection (replaces ESPN's).
- `Mult` = DvP/trench/red-zone multiplier (§4.2).
- `Own` = projected ownership %.
- `Status` = OUT etc. when news beats the injury report.
- `Tag` ∈ {`rushQB`, `alphaWR`, `leadRB`, `exclude`}.
- `Note` = the reason (always fill it in, since it's our audit trail).

### 3.4 Verification rules (non-negotiable)
1. **Salary:** CSV, or ESPN plus one other source. Conflicts → CSV wins, otherwise flag and use the higher salary.
2. **Team:** from the salary table, never from memory (Week 9: Walker is a **Chief**, not a Seahawk).
3. **Starting QB for all teams:** news less than 72 hours old (Week 9: Joe Milton III was named the PHI starter over McKee, and J.J. McCarthy starts for NYG because Dart is on IR).
4. **Status:** DK Network injury report > ESPN projection. If a player is OUT anywhere credible, exclude him.
5. **Names:** normalize spellings across sources before joining ("DeMario"/"Demario", Jr./II, curly apostrophes). The pipeline does this for injuries; check overrides by hand.
6. **Unknown salary → exclude the player.** Never guess.

---

## 4. Projection model

### 4.1 Base
- `Base` = ESPN projection (already includes Vegas). A role-change override replaces it.
- If blending a second source, take the median and drop outliers more than 25% off.
- ⚠️ Apply `× implied/22` **only** to a season average, never to a published projection (no double-counting Vegas).
- DST base = average × (22 / opponent implied total), used only when no projection exists.

### 4.2 Multipliers (`pipeline.py` applies the automatic ones; the rest go in `overrides.Mult`)
The combined multiplier is capped at 0.80–1.25× Base.

| Factor | Rule | Auto? |
|---|---|---|
| Favorite's lead RB | ×1.06 (spread ≤ −7) · ×1.03 (≤ −3.5) | ✅ (lead RB = top-projected RB per team, or `leadRB` tag) |
| Underdog lead RB | ×0.92 (spread ≥ +7) | ✅ |
| Trailing WR/TE | ×0.94 (spread ≥ +7) | ✅ |
| Big-favorite WRs | ×0.96 (spread ≤ −9: TDs spread out, starters sit late) | ✅ |
| PROE | ≥ +3: WR/TE ×1.03 · ≤ −4.5: WR/TE ×0.97, RB ×1.02 | ✅ if `PROE` filled |
| **Vegas money signal** | Total up ≥3 from open: offense ×1.03 · down ≥3: ×0.98 | ✅ |
| Red zone | Heavy inside-10/inside-5 usage ×1.03–1.08 ("due" players at the top) | `Mult` |
| DvP | (points allowed to position / league avg)^0.35, capped 0.85–1.15. DK Network DvP gives the yards/targets. | `Mult` |
| Trenches | Bad pass-pro vs strong rush: QB/WR/TE ×0.90–0.95 · run-block edge: RB ×1.05–1.10 · DST vs a broken offense ×1.15 | `Mult` |
| Weather | Wind ≥15 mph: QB/WR/TE ×0.92 · heavy rain: pass ×0.95, RB ×1.02 | `Mult` |
| Pace | Both teams top-8 pace ×1.03 · both bottom-8 ×0.97 | `Mult` |
| First game back from soft-tissue injury | ×0.80–0.90 (Week 9: Breece Hall) | `Mult` |
| Backup QB on team | Own pass catchers ×0.90 · opposing DST only ×1.05 (Lesson 4) | `Mult` |

### 4.3 Ceiling (deterministic model A)
Proj × position volatility: **QB 1.45, RB 1.5, WR 1.65, TE 1.6, DST 2.0**, plus +0.05 for `rushQB` and alpha WRs (projected ≥18, or tagged).

### 4.4 Distribution (sim model B)
Lognormal with **mean = Proj** and coefficient of variation (sd/mean) **QB 0.40 · RB 0.55 · WR 0.65 · TE 0.70 · DST 0.85**.
- **Calibration check:** a good lineup should show median ~135–145, p90 ~190 and p99 ~235–250, which matches real Milly winners. If p99 runs past ~270, the CVs are too high.
- Re-fit the CVs from `results.csv` every 4 weeks.

---

## 5. Roles, ownership & leverage

### 5.1 Ownership (fill `overrides.Own` for the 25–40 most relevant players)
- Sources: Fantasy Footballers GPP article, FantasyLabs, Fantasy Team Advice, DK Network chalk notes.
- **The default heuristic in `pipeline.py` is weak for studs** (it gave Lamb and St. Brown ~6%). Always override the top-salary players at each position.
- Typical chalk:
  - a cheap RB inheriting a role → 20–35%
  - the top RB in the best spot → 20–30%
  - a min-priced starting QB → 8–15%
  - the most-written-about WR → 25–30%
  - a TE with vacated targets → "very chalky"
  - anyone featured in 4+ outlets → +5–10%

### 5.2 Leverage
`Leverage = P(player reaches his ceiling, from the sim) − Own%`.
- Fade fragile chalk in at least one lineup.
- Keep robust chalk and get unique elsewhere.
- **Total lineup ownership targets** (sum of 9 players):

| Contest | Target total | Requirement |
|---|---|---|
| Milly | 90–140% | ≥2 players under 5% owned |
| Mid-size GPP | 110–160% | |
| Showdown | Captain ownership is the main lever (§10) | |

- In big fields, leaving **$200–$1,000** unused cuts duplicate lineups when it costs under ~1.5 ceiling points.

### 5.3 Role-change engine
When a starter is OUT, reallocate his targets, carries and red-zone looks:
- 50–60% to the direct replacement, 20–30% to the next man, the rest spread out.
- Rebuild the projection: targets × catch rate × yards per target + TD share × team implied TDs.
- Apply a ×0.90 rookie discount unless snaps confirm the role.
- Put it in `overrides.Base` with a `Note`.

Week 9 board, for reference:

| Out | Who gains |
|---|---|
| NE A.J. Brown | Douglas, Chism, Hollins, Raridon |
| NE Henderson | Stevenson |
| SF Evans & Deebo (plus Pearsall, out for the season) | Kittle, McCaffrey, Watkins, Robinson |
| PHI Smith & Wicks, with Milton at QB | Makai Lemon |
| NYJ G. Wilson | Adonai Mitchell, Mason Taylor |
| NYG Skattebo (Tracy on IR, Harris released) | Singletary |
| MIA Achane (out for the season) | Ollie Gordon II |
| WAS McLaurin and Burks | Antonio Williams, Diggs, Okonkwo |
| SEA Darnold and Shaheed | Lock, Smith-Njigba |

---

## 6. Correlation & game stories

### 6.1 Approximate DK correlations (industry-typical; refine from our logs)
| Pair | r |
|---|---|
| QB – own WR1 | **+0.45** |
| QB – own TE1 | +0.35 |
| QB – own WR2 | +0.30 |
| QB – opposing WR1 | +0.20 |
| QB – own RB1 | +0.10 (pass-catching RB +0.20) |
| RB1 – own DST | +0.15 to 0.20 |
| WR1 – WR2 (same team) | ~0 to +0.10 |
| RB1 – same-team RB2 | **−0.20** |
| DST – opposing offense | **−0.30 to −0.40** (hard rule: never) |

The sim produces these through shared game, team-pass and team-rush factors. DSTs are negatively tied to the opposing offense.

### 6.2 Build each lineup around a story
| Story | Recipe | Week 9 example |
|---|---|---|
| **Shootout** | QB + 2 pass catchers + 1–2 bring-backs; high total, close spread | Lions–Dolphins 50.5 (sharp money on the over): Willis + Bell + Dulcich vs Gibbs + St. Brown + LaPorta |
| **Blowout** | Favorite's QB + RB + 1–2 pass catchers (+ DST); no bring-back | 49ers −9.5: Purdy + Kittle (+ McCaffrey) |
| **Role-change smash** | Promoted player + his QB | Maye + Douglas/Chism |
| **Contrarian QB** | Low-owned QB + top 2 targets + bring-back | Shedeur + Boston + Fannin + Kendre Miller |
| **Slog fade** | Skip the game; use its DST and/or workhorse RB | Giants–Eagles 38.5 |

Each of your 1–3 lineups tells a **different story**.

---

## 7. Construction rules (Classic)

### 7.1 Hard rules (enforced in code by `engine/validate.py`)
- $50,000 cap. Positions: QB, 2 RB, 3 WR, TE, FLEX (RB/WR/TE), DST.
- **≤3 players per team** (Lesson 3).
- **No offensive player against your own DST.**
- **QB + ≥1 own pass catcher**, and ≥2 when the team has two viable ones.
- **Bring-back required** unless the QB's team is favored by 9 or more.
- Nobody OUT, IR or Doubtful. 
- Across lineups: **a different QB in each lineup**, at most 3–4 shared players per pair, and nobody in every lineup (3+ lineups).

### 7.2 Strong defaults (break only with a stated reason)
- Lead RB on a −7 or bigger favorite is a core play.
- DSTs vs backup/rookie QBs get only a modest boost.
- At most 2 near-punts (projected under ~6 with no new role).
- Questionable players only with a late-game pivot or "expected to play" news.
- Late-window players in FLEX.
- No same-team RB+RB.
- A second TE only with a target/red-zone path.

---

## 8. Simulation engine & angle matrix

**`engine/sim.py`:**
1. 20,000 correlated slate simulations.
2. ~250–500 **sim-optimal candidates**: the optimizer solved against a blend of one simulated world and the median projections, with all hard rules, bring-backs and forced players.
3. **Greedy portfolio pick** maximizing P(at least one lineup ≥ target), with overlap and exposure caps and a distinct QB per lineup.

**Angle matrix (every week, and always for Kendall's hunches):**
- Every relevant QB × a set of star requirements, for example: Gibbs + (Smith-Njigba or Nacua), Gibbs only, (Smith-Njigba or Nacua), Open.
- Print P(≥240) for each cell. That turns "what about Shedeur / Milton / Lock / McCarthy?" into a number.
- Week 9 full matrix (ESPN pool), chance of 240+:

| QB | Chance |
|---|---|
| Malik Willis | 1.39% |
| Shedeur Sanders | 1.12% |
| Brock Purdy | 1.07% |
| Patrick Mahomes | 0.94% |
| J.J. McCarthy | 0.86% |
| Drew Lock | 0.85% |
| Joe Milton III | 0.71% |

- `run_week.py --qbs "..."` does a quick version.

**Search breadth matters.** Week 9: 310 candidates found a best of 1.04% where 512 candidates (with forced-star configs) found 1.39%. Use **≥500 candidates** for the final portfolio, and treat gaps under ~0.3 points as ties.

**Targets:**
- Milly first-place range ≈ 230–260, so use `--target 240`.
- For a top-1% balance use 215. Mid-size GPPs: ~200.
- **P(≥240) is not P(win).** You also have to outscore everyone else who hits that week.

**Two-model rule:** show both the deterministic ceiling optimizer (model A, `2026-wk09/model.py` style) and the sim portfolio (model B). Where they agree = core. Where they disagree = decide with football reasoning plus Kendall's read.

### 8A. Engine v4 — the full stack (built Thanksgiving 2026; use every slate)

**One command (preferred):** `DFS_SCRATCH=<scratch> python3 slate.py $W` runs everything below from `$W/slate.json`, including the forks, the regrade pick and the self-evaluation (see `ENGINE.md`).

**Run order by hand** (`W=../2026-wkNN`, from `engine/`):
```
python3 run_week.py $W --n 3 --target 200 --cands 900 --shared 4 --qbs "<every QB>" --tag run   # candidates
python3 $W/gen_hunch.py $W              # forced builds: Kendall's hunches + DvP angles (copy from 2026-wk12-tg)
python3 fieldprep.py $W thr.npz         # 3 sim sets x 3 noisy-ownership fields, places 3/15/150, fields saved
python3 portfolio.py $W thr.npz --n 3 --tag v4 --starts 12 --hunch "A+B" --force "Name"
python3 regrade.py $W thr.npz v4        # MANDATORY tie-breaker: 4 new projection-noise worlds; final = best 6-world mean
python3 stress.py $W thr.npz v4 --boost "Name:1.15"   # Kendall's 'X has a day' world
python3 cashline.py $W thr.npz lineups_<pick>.csv      # P(cash) for the self-evaluation
```
Run every injury fork as its own folder (e.g. `wout/` = Walker OUT) and give Kendall both portfolios plus the swap rule.

**What the sim models (`sim.py`, SCRIPT layers on by default):**
- Game environment (shootout vs slog), team pass/rush success, own noise. Lognormal with mean = Proj.
- **Game script:** the leading team's RBs and DST go up. The trailing team's QB/WR/TE get garbage-time volume.
- **Backfield split:** same-team RBs are about −0.10 correlated (the Walker/Johnson lesson).
- **Target competition:** a zero-sum component among a team's WR/TE.
- **QB goal-line vulture:** for teams in `QBRUN` (edit per slate: Allen, Milton, Caleb, Hurts, Lamar, Daniels…), the lead RB loses TD equity to the QB.

**What the objective rewards (`portfolio.py`):**
- P(best lineup reaches top-3 / top-15 / top-150), weighted 40 / 10 / 1. Top-3 stands in for 1st place, which is too rare to simulate.
- Each hit is divided by (1 + exact duplicates in the synthetic field). A duplicated lineup splits the prize.
- Ownership noise: 3 fields with σ 0.30 on every explicit Own.
- Projection noise: holdout sets B and C, σ 0.12.
- Pick = best mean(B, C) over 12 iterated-local-search starts. **Never pick on one holdout set** (lesson 26).
- Hunch tests: lock Kendall's players, re-optimize the rest, and report the score vs the pick.
- Slot order puts the latest-kicking flex-eligible player in FLEX, for late swap.

**Angle checklist (every slate; each angle → a number, a multiplier or a lock test):**

| Layer | Source | How it enters |
|---|---|---|
| Vegas implied totals, spread, open → now movement | ESPN odds page | `lines.csv` (OpenTotal ±3 → ±3%/−2%) |
| Injuries / role changes / snap shares | DK Network report + player articles | Status, Base, separate fork folders |
| DvP: points allowed by position | FantasyPros `nfl/points-allowed.php` (free rows) + ESPN notes | `overrides.Mult` 0.93–1.10 |
| Coaching: play-caller, PROE, pace, 4th-down aggression, revenge/scheme familiarity, short week | articles + coach history | `lines.csv` PROE/Pace + Mult ≤ ±3% |
| Weather: rain, wind (gusts ≥ 20 = real), cold; domes neutral | web search, NWS | `lines.csv` WxPass/WxRun/WxDST (wk12 BUF rain/gusts: 0.91 / 1.03 / 1.08) |
| Trenches: pass-pro / run-block edges | 4for4-type notes | `trenches.csv` |
| Props / ATD market vs projection | ESPN Clay vs DK market | ΔDK = 0.7·6·(λ_mkt − λ_proj) |
| Ownership (explicit for every player ≥ $4k on short slates) | judgment + field chatter | `overrides.Own` + σ 0.30 noise |
| Field: size, stacking habits, duplicates | `field_classic.sample_field` | `fieldprep.py` |
| Late swap: staggered kicks | `lateswap.py` | latest player in FLEX; re-run after each window |
| Trench win rates: each OL vs the opposing DL (PBWR vs PRWR, RBWR vs RSWR ranks) | ESPN 'win rates' page (`espn.com/nfl/story/_/id/49742016/...`) | `trenches.csv` edges −2..+2, plus late OL/DL injury news |
| WR vs CB (shadow coverage, slot/outside) + scheme vs scheme (recent-5-week defense, post-bye changes) | Clay playbook MATCHUP column + ESPN Matchup Rankings (Cockcroft) | residual Mult: Great +3 / Good +1.5 / Shaky −1.5 / Poor −3%, ±2% for independent upgrades |
| DST vs offense: opposing QB turnover/sack rate, OL injuries, weather fumbles, pass rush vs pass pro | game logs, ESPN win rates, injury report | DST Mult ±3–5% (on top of the implied-total formula) |
| TE vs LB/S coverage (TE yds/targets allowed, coverage LB/S injuries) | FantasyPros points allowed + injury reports | residual Mult ±2–4% |
| Stress tests: "X has a day" (mean ×1.15, fatter tail) | `2026-wk12-tg/milton_stress.py` pattern | the pick must stay top in the stress world too |

---

## 9. Portfolio for 1–3 lineups

- **1 lineup:** the highest P(≥target) lineup that passes the story test. Robust chalk plus 1–2 leverage spots.
- **2 lineups:** two stories, different QBs, ≤3 shared players. One chalk-robust, one contrarian.
- **3 lineups:** three stories (for example blowout / shootout / contrarian QB), ≤3–4 shared players per pair, nobody in all 3.
- Each lineup should differ at QB, the main stack, the DST, and at least 2 RB/WR spots.

---

## 10. Showdown (TNF/MNF)

- **Format:** CPT (1.5× points and salary) + 5 FLEX, $50,000, both teams represented. **Never** a DST with the opposing QB or opposing pass catchers at CPT.
- **Captain choice:** P(top scorer in the game) × (1 − CPT ownership). The field over-captains the QB and WR1. Pivot captains: the favorite's workhorse RB, a WR2 with a role change, a red-zone TE.
- **Team splits by story:**
  - Favorite dominates → 5-1 or 4-2 (CPT the favorite's RB or WR1).
  - Shootout → 3-3 or 4-2 with both QBs.
  - Slog → DST + K in FLEX, CPT a RB.
- **Kickers:** fine as FLEX in low totals. Rarely CPT.
- **Backup-QB games:** the opposing DST is strong, and the backup's WR1 still gets catch-up targets.
- **Salary:** leaving $1,000–$2,500 unused is a legitimate way to avoid duplicates.
- **Multiple lineups:** a different CPT in each, ≤4 shared FLEX.

---

## 11. Sunday protocol & late swap

1. **11:30:** 1:00 inactives. Re-fetch the injury report → swap → re-run with 1:00 players locked.
2. Keep 4:05/4:25 players in FLEX and the late RB/WR slots.
3. **~3:30:**
   - A lineup that needs a ceiling → pivot its late slots to higher-variance, lower-owned players.
   - A lineup that's already strong → stay robust.
4. **~2:35/2:55:** late inactives → swap.
5. After **every** swap, re-run `validate.py` (DST conflict, stack, team caps).

---

## 12. Self-evaluation protocol (before EVERY handoff, and shown in the answer)

1. **Validator** on the final lineups and every alternate → PASS or the exact failures.
2. **Data-freshness audit:**
   - starting QBs verified less than 72 hours ago
   - injury report re-fetched today
   - single-source salaries listed
   - lines compared open → now
3. **Player-status sweep:** grep the DK injury report for **every rostered player's full name**, and report any Q/D/OUT with a quote.
4. **Soft-rule deviations** (§7.2), each with its reason.
5. **Adversarial pass:** how does each lineup lose? Name the most fragile piece and any cheap hedge.
6. **Requested angles:** every player/QB Kendall named has a number in the angle table, and is either in the portfolio or listed as an alternate with a reason.
7. **Blind spots, stated plainly:** heuristic ownership, CVs/correlations not yet calibrated, TD scoring lumpier than the lognormal shows, projections that are proxies when no ESPN table exists, B-vs-C holdout disagreement (report both), how much results depend on search breadth.
8. **What changed because of this review.** If nothing changed, say why.

---

## 13. Post-mortem & calibration

`dfs/results.csv`: `Week,Name,Pos,Salary,Base,Proj,Own_proj,Own_actual,Actual,Rostered,Note`. Log the rostered players plus the top 30 projected.
1. Misses of more than 50%: role, script, injury, or TD variance? Is it repeatable or noise?
2. Multipliers that consistently push the wrong way → adjust by up to ±0.02 every 4 weeks.
3. Sim p99 vs actual winning scores → re-fit the CVs.
4. Where was ownership wrong (ours vs the field's)?
5. Kendall hunch log, hit or miss. The hit rate is data.
6. Add a lesson in §14 **only if it changes a rule.**

---

## 14. Lessons (each one is a rule)

| # | Week | What happened | Rule |
|---|---|---|---|
| 1 | 5 | Faded Gibbs on a big favorite → 32.7 | Lead RBs on big favorites = core |
| 2 | 6 | Bernard 25.7 on a 5.5 average | Current role > season average |
| 3 | 6 | Four Rams in a busted game | ≤3 per team |
| 4 | 6 | Panthers DST vs a backup QB scored 4 | Modest DST boost vs backups |
| 5 | — | Kendall's instincts hit (Bernard, Chase/Ravens, Walker) | Test hunches in the model |
| 6 | 9 | No CSV → ~15 relevant players unpriceable | Upload the CSV, or parse ESPN's full table. Never guess salaries |
| 7 | 9 | Projections already include Vegas | `implied/22` only on season averages |
| 8 | 9 | Same players in all 3 lineups by eye | Exposure and distinct-QB rules enforced in code |
| 9 | 9 | Stale QB (McKee vs Milton); Walker's team from memory (SEA vs KC); McCarthy's NYG start missed | Teams from the salary table; QBs from news less than 72 hours old |
| 10 | 9 | ESPN projected Burks, who was OUT | The injury report overrides projections |
| 11 | 9 | Search breadth changed the best angle 1.04% → 1.39% | ≥500 candidates; gaps under 0.3 points are ties |
| 12 | 9 | The trench layer (4for4 OL/DL: pressure, PROE, blown blocks, adjusted line yards) reshuffled the QB ranking (Purdy up; Willis, Shedeur down) | Trench edges go in **every week**, stored in `trenches.csv` and auto-applied by `pipeline.py` |
| 13 | 9 | Model A (trenches: MIA OL vs DET rush) and the sim (DET–MIA 50.5, sharp money on the over) disagreed on Willis | The canonical two-model case (§8). Log Willis' result to calibrate |
| 14 | 9 | SF–LV listed 4:05 in articles, actually 4:25 | Kickoffs come from the DK screen/CSV |
| 15 | 9 | DK report had Hunter Henry Q; ESPN's Sunday page had him OUT | On Sunday, re-fetch ESPN's inactives page. When sources disagree, the more recent, more restrictive status wins |
| 16 | 9 | Jeudy override silently did nothing (not in the salary table); the chat's 4pm lineup used Cody White (LV practice squad, no confirmed salary) | The pipeline warns on unmatched overrides; any player without a confirmed salary is excluded from final lineups |
| 17 | 9 | Overlap cap 2 vs 3 cost only 0.04–0.09 points; best 2-lineup Milly pair = Purdy L1 + Willis L2 (2.23%) vs the McCarthy alt (2.19%) | Overlap/hedge choices that cost under 0.1 points are free. Pick by football story and hedging the contested angle |
| 19 | 9 SNF | The field sim showed Kendall's chalk showdown build would be duplicated ~35 times (P(1st) 0.24 per 10k) vs 8.7 per 10k for a Burden-CPT build; a DST-captain 'edge' disappeared once the DST tail was made realistic (CV 0.85→0.60) | Rank GPP lineups by **P(1st) against a simulated field**, not raw ceiling. Always re-run with conservative DST/K variance before trusting a DST/K-captain result. Field-only filler players (estimated) are allowed to make the field realistic, never in our lineup |
| 20 | 10 | **Kendall's own Milly lineup: 191.76 pts, 19,467th, cashed $37.50** (projected 141). Hits: McCaffrey 49.3 (proj 24.2), Emmett Johnson 38.1 (proj 16.0, the role-change override was right), Purdy 34.7 (SF–DAL 55.5 total went 46–40). Ownership: our projections said 140% total, actual was 208%. Jefferson 41% vs 22% proj (target-funnel chalk), Tank Dell 17% vs 1.5% (default heuristic), EJ 65% vs 50% | Chalk built on role changes and target funnels runs **hotter** than projected, so push those up 10–20 points. The salary-based default ownership badly underrates value plays, so it was replaced in Week 11 by `estimate_own()` (projection + points-per-dollar model with caps). Highest-total shootouts (SF–DAL) deliver the QB/RB ceilings: keep one lineup on the top-total game |
| 21 | 10 | **2nd lineup: 155.70, 73,752nd, $0.** Bryce Young + Waller + Hubbard (CAR, 23.5 implied): Hubbard 34.2 took the rushing TDs while Young (8.1) and Waller (4.4) busted. Lineup 1's Purdy + McCaffrey in a 55.5-total shootout worked. Tank Dell (17% owned, 5.1) was in **both** lineups. Dolphins DST 12.0 at 8.8% was a good call | **QB + own RB only when the RB has a real receiving role AND the game total is ~50+**; never QB+RB+TE from one team in a mid-total game (rushing TDs eat the passing TDs). A punt in both of a 2-lineup portfolio doubles the damage when it busts, so vary the cheap WR/TE spots across lineups |
| 22 | 11 | **Kendall's Dak lineup 175.10 (cashed $40) beat all of ours (146–163).** Same Dak+Lamb+Pickens core (98.9 pts); he kept chalk EJ (27.3), we faded him on market TD odds. Our cheap Q TEs (Waller 7.2, Tremble 2.8) and G. Wilson 6.9 busted. Late swap Coleman→Hall/Jeanty cost 1.3 | Market TD calibration trims chalk projections but **don't fade a chalk workhorse RB in a smash spot purely on ownership** (Lesson 1 again). Avoid two questionable same-team punts in one lineup. Kendall's own builds are now 3-for-4 on cashing core reads: score them first, change only with a clear edge |
| 23 | 11 MNF | Okonkwo-CPT 'edge' (27 wins/10k, 0 dupes) vanished when the field was resampled (4 dupes, 5 wins/10k) | **Duplicate counts from one sampled field are noise for rare lineups.** Average dupes over ≥3 field samples (or use expected dupes = N × P(lineup)) before trusting a uniqueness edge |
| 24 | 11 | Omar Cooper Jr. exclusion was for one game only | Removed from engine and checklist (Kendall, Wk11 MNF) |
| 25 | 12 TG | Short slates (≤3 games): `estimate_own` caps saturate (every RB 40%, every WR 30%), and FantasyPros only gives out its top-10 projections | Set explicit Own for every player ≥$4k in overrides. Build the Base from prior ESPN Base × (implied now / implied then)^0.85, blended 35% with FP top-10 (`2026-wk12-tg/build_pool.py`). Swap in the ESPN table once it's published |
| 26 | 12 TG | The holdout winner on set B was mid-pack on set C. Projection noise dominates the ranking | Pick by mean(B, C) over all finalists and report the worst case. A tweak that only wins on the set used to find it (the 2nd-Milton swap) is rejected |
| 27 | 12 TG | The old sim made same-team RBs (Walker/E. Johnson) positively correlated and ignored game script, QB vultures and duplicate prize-splitting | sim SCRIPT layers + dup-aware, top-3-weighted objective (`portfolio.py`) are the default from Wk12 on |
| 28 | 12 TG | Mike Clay's weekly **Fantasy Playbook** (`espn.com/fantasy/football/story/_/id/<id>/fantasy-playbook-projections-lineup-locks-week-N-shadow`) has projections for EVERY game, including Thursday/holiday slates, where the DK values table has none | Parse the `<td>POS##</td><td>player</td><td>proj</td>` rows. Blend team totals halfway to Vegas. Do NOT stack DvP multipliers on top (Clay already prices matchups) |
| 29 | 12 TG | Switching to Clay's projections, I dropped the coaching layer along with the DvP multipliers. Clay prices talent and matchup, not in-game coaching behavior (4th-down aggression, tempo, protection breakdowns from late OL news). The §7.2 defaults were never checked in code | Coaching stays in `lines.csv` Pace/PROE + `trenches.csv` + Mult ≤ ±2% even on Clay weeks. `selfeval.py` now warns on: > 2 near-punts, same-team RB+RB, 2 TEs, a DST facing 27+ implied |
| 30 | 12 TG | Kendall added three matchup layers on the eve of Thanksgiving: trenches (ESPN win rates), WR vs CB + scheme (Clay grades, ESPN Matchup Rankings: BUF post-bye scheme turnaround), TE vs LB/S (DET most TE yds, coverage-LB injuries) | Every slate: all three in the angle checklist (§8A). On Clay weeks, apply them as small RESIDUAL nudges (Clay already prices matchups). Warm-start the search from the previous best lineups after any layer change (`warmstart.py`) |
| 31 | 12 TG | A top-3-weighted 'million' search (120/10/1) beat the balanced pick on FRESH worlds (top-3 odds 18.5 vs 15.6 per 10k, cash 83% vs 78%) but with a worse worst case | For Milly entries, also run `million.py` and settle finalists with `fairtest.py` (fresh worlds never searched on). Report both, and recommend the one that fits Kendall's goal (the grand prize) |
| 32 | 12 SUN | Kendall: Week 5 SEA@SF, 49ers DST 18.0 and JSN 25.8 while Darnold scored 10.3. A DST hurts the opposing QB far more than an alpha target-hog WR1 | DST vs the opposing QB = hard rule. DST vs an opposing alpha WR = soft (test it): Kendall's late lineup with the 49ers DST + JSN beat the same lineup with the Commanders DST on fresh worlds (top-3 7.3 vs 5.7 per 10k) |
| 33 | 12 MNF | CAR won 38-20 as +3 dogs. Winner: CPT Hubbard 70.5, Coker 31.2, Young 23.2, Panthers DST 11 (179.46). Ours: CPT Irving 49.05, Hubbard 47 (126.17, 29,001st). The Panthers-DST/Hubbard/Young/Coker story topped our first stable run, but was dropped when real salaries put that exact lineup over the cap | (1) Showdown scenario weights come from the Vegas spread (a 3-pt line is ~45/55, not a 30% blowout vs 15% upset). (2) When the winning STORY doesn't fit the cap, re-solve that story with every captain before switching stories. (3) With 2+ entries, always keep one upset-story lineup. (4) Don't override the market with one analyst's fade (Clay: 'avoid Bryce Young') |
| 34 | 16 SUN | Kendall's own builds won $95 (163.82, 138.52, 137.34) and beat our highest-graded trio on total points (439.7 v 389.8); the version that kept Kendall's cores tied them (439.0). Our set leaned on Geno (injured, 5.4), Willis 7.3 and Stevenson 8.4 in two lineups. The Beck fix we suggested scored 121.7 v 137.34 as Kendall had it. Popular players were 10-15 points more owned than we projected (Olave, Tucker, Jeanty, Pollard, Bowers) and held up better (0.90 of projection v 0.64 for under 5% owned) | One slate, so a lean and not proof: (1) at most one QB under 5% owned in three lineups unless the football case is strong; (2) no questionable RB in two of three; (3) start from Kendall's cores and fix the cheap receivers; (4) raise top-end ownership in the field model; (5) a sim score gap is not proof, so say so |
| 18 | 9 | **Partial results (Kendall's own cards):** Walker 39.3 and Shedeur 22.7 (Kendall hunches ✅) · Willis 4.8, Gibbs 13.4, Dulcich 3.4, Judkins 5.5 · Jeudy 5.7, Cody White 0.0 (unverified player, as flagged) | **Trench model A beat the sim on Willis** → when the trench layer and Vegas disagree on a QB, trust the trench read. Kendall's QB/RB hunches went 2-for-2: give hunch angles at least one lineup |

---

## 15. Kendall's profile & output format

- **Goal:** win large-field GPPs with 1–3 lineups. Wants every angle: film-style reasoning, coaching tendencies, trenches, Vegas (including money movement), DK Network, stats.
- **Likes:** workhorse RBs (Gibbs, Walker, McCaffrey), contrarian QBs (Shedeur, Milton, Lock, McCarthy), sleepers with history (Jeudy–Shedeur).
- **Output order:**
  1. Self-evaluation (§12)
  2. **Best overall lineup**
  3. The portfolio table (salary, chance of 240+, ownership, kickoff)
  4. Alternates for requested angles
  5. Before-lock checklist
  6. Sources
- **When reviewing Kendall's lineups:** positives before negatives.
- **Season rule:** 2026–27 only. The uploaded CSV beats articles.

---

## 16. Final checklist

- [ ] 9 players · ≤ $50,000 · valid positions · ≤3 per team · no DST conflict · QB stack · bring-back or a blowout reason → `validate.py` PASS
- [ ] Every rostered player grepped in today's injury report · nobody OUT/IR/D · Questionables have a pivot
- [ ] Salaries confirmed (CSV, or ESPN plus one) · teams from the salary table · starting QBs less than 72 hours old · no 2025 data
- [ ] Lines open → now recorded · Vegas signal applied · weather checked
- [ ] Angle table shown with Kendall's hunches · ≥500 candidates for the final portfolio
- [ ] Different stories and QBs across lineups · overlap ≤3–4 · nobody in all 3
- [ ] Total ownership in the contest range · ≥1 leverage spot per lineup
- [ ] Kickoff times listed · late players in FLEX

---

## 17. Engine reference

| File | Purpose |
|---|---|
| `engine/fetch.py` | `get` (curl through proxy) · `espn` (table → pool CSV) · `injuries` (DK report → statuses + IR) · `text` (article → text) |
| `engine/pipeline.py` | pool + injuries + lines + overrides → `pool_v3.csv` (status filter, multipliers, caps, implied totals, ownership) |
| `engine/sim.py` | correlated simulation · `solve()` (rules, bring-backs, `require_any`, `qbs`, `lock`/`exclude`, overlap) · `candidates()` · `pick()` |
| `engine/validate.py` | hard-rule checker (§7.1) |
| `engine/run_week.py` | one command: pipeline → sim → angles → validator → `lineups_run.csv` + `report.txt` |
| `2026-wk09-sun/` | Sunday re-run: kickoff fix, trench overrides, ESPN inactives, `run.txt`, `late.txt`, `milly_pair.txt`, `late_lock.txt`, `trenches_reference.csv` |
| `2026-wk09/` | worked example: `lines.csv`, `overrides.csv`, `espn_pool.csv`, `injuries.csv`, `scenarios.py` (full angle matrix), `rebuild_espn.py`, outputs |

**Roadmap:**
- [x] `--teams` slate filter (`late` = 4:05/4:25) · [x] overlap cap `--shared` / `--compare-shared` · [x] `trenches.csv` auto-multiplier · [x] unmatched-override warning (Week 9 Sunday)
- [x] Field-ownership sim for showdown (`engine/field.py`, Week 9 SNF): synthetic 59.5k-entry field from ownership → P(1st) with duplicate splits. Next: Classic version.
- [ ] Better default ownership (salary rank × game total × projection value) to replace the weak heuristic.
- [ ] Field simulation (5k field lineups from ownership) → the real target score and a duplicate penalty.
- [ ] Showdown mode in `sim.py`.
- [ ] Auto-fetch lines.
- [ ] Parse the DK Network DvP article into `Mult` suggestions.
- [ ] CV/correlation calibration from `results.csv`.

---

## 18. Responsible play
DFS GPPs are long shots even with optimal lineups. Week 9's best 3-lineup portfolio had about a 3% chance that *any* lineup reaches the first-place score range, and winning outright is far rarer. Set a fixed weekly budget you're comfortable losing, don't chase losses, and treat a big week as variance, not proof.

34. (Wk13) Never drop a game from the pool because of the ESPN odds kick time. CAR@MIN was flexed to 4:25 PM but ESPN still showed SNF, so the main-slate pool was missing it. DK's own lobby times are the source of truth: confirm the slate's game list on DK, or from Kendall's screenshot, before building.
35. (Wk14) **The results loop.** `engine/results.py` pulls ESPN box scores, scores every pool player in DK points (`<week>/actuals.csv`), grades any lineup file, keeps a money ledger (`dfs/contests.csv`) and writes `dfs/calibration.md`. The first calibration covered 5 slates (622 player-games). TEs came in at 0.81× projection, players under $4k at 0.93×, and realized volatility was higher than the model's: WR CV 0.82 vs 0.65, RB 0.63 vs 0.55, DST 1.22 vs 0.85. I moved each halfway: TE ×0.90 and <$4k ×0.965 in `pipeline.py` (`DFS_CALIB=0` disables), new CVs in `sim.py` (`DFS_CV_OLD=1` restores). After every slate: `results.py fetch <week> <n>` → `calibrate` → re-shrink when a group has n ≥ 40.
36. (Wk14 Sat night) **Injury-adjusted trenches and coverage.** ESPN team win rates describe the season-long lines, not the five who will actually play Sunday. Every slate, walk the final injury report and change (a) `trenches.csv` for OL/DL starters who are OUT or doubtful: a starting OT out = −0.5 pass-pro (both OTs = −1.0), a top edge rusher out = +0.5 for the opponent's pass-pro, a DT doubtful = +0.25 for the opponent's run-blocking; and (b) `overrides.Mult` for depleted secondaries/LBs: two starting CBs out = opposing WR/TE ×1.05, one CB or S out = ×1.03, a coverage LB out = opposing TE/RB ×1.02–1.03. Wk14: HOU lost both OTs (Stroud downgrade), CAR LT Ekwonu out (Hubbard run-blocking at the floor), SEA RT Lucas out (Giants DST up), PHI lost CBs Woolen and J. Jones (IND passing up).
37. (Wk14 Sun AM) **Projection ensemble + the Sunday-morning insider sweep.** (a) FantasyPros consensus (www.fantasypros.com/nfl/projections/{qb,rb,wr,te}.php?week=N&scoring=PPR) server-renders only the top ~12 per position; convert to DK points, take each player's FP/Base ratio, divide by the position median (FP runs ~5–10% lower across the board), and blend 35%: `Mult *= clip(1 + 0.35·(ratio/median − 1), 0.95, 1.05)`. Saved per week as `fp_ensemble.csv`. Biggest Wk14 fades: Chase ×0.95, Irving ×0.965; boosts: Bijan ×1.05, Warren ×1.04, Mahomes ×1.04. (b) Between 8 and 10 AM ET, Schefter/Rapoport report which game-time decisions will sit. Search for that **before** inactives (90 min pre-kick) and rebuild the fork then. Waiting until 11:30 leaves no time for a full chain (~80–100 min). Wk14: Gibbs "unlikely" and Swift "not expected to play" both broke around 8 AM, so the OUT-fork became the primary build, with Vaki at 48% owned and Monangai as a 28%-owned starter for a 16.5-point favorite.
38. (Wk14 Sun AM) **Scenario layer: `engine/kscen.py`.** After the head-to-head, break each candidate set down by game script on fresh worlds. Scripts are defined from team DK-point percentiles inside each sim, so they keep the sim's correlations: DET smash/dud, TEN-DET shootout, CHI wind rout, KC-CIN and PHI-IND shootouts, CAR smash, late games explode, chalk busts/hits. Read three things: (1) each lineup's top-3/top-15 rate conditional on each script, (2) whether the lineups of a set win in *different* scripts (coverage), and (3) the set's weakest script. The portfolio objective already rewards coverage, because it scores the best lineup in each sim; kscen makes that visible and catches a set that collapses in a likely script. Wk14 example: the Gibbs-active v4 pair won mainly in DET smash and PHI-IND shootout, and was weakest when DET duds (30% of sims).
39. (Wk14 Sun) **Ownership cap and the high-total underdog game.**
    (a) The ownership model capped Chase and D. Smith at 30%. Site consensus was about 6-10% for Chase and 18% for Smith. Always cross-check the model's top-10 ownership against site consensus (DKN, FantasyPros), and fork with corrected ownership (`gout_b`) whenever a mid-priced star is off by more than 2x.
    (b) Results: NO@CAR went 35-52 (87 points) and was the slate's decisive game. Our L1 game stack (Rattler 35.9, Olave 30.6, Hubbard 42.5, McMillan 18.1) scored 172.98, the best of our lineups. Kendall's cashing lineup (170.04, 17,020th) had the CAR side plus Tremble (25.7 at 7% owned) and the TEN-DET stack.
    (c) Busts: Milton scored 2.96 and D. Smith 0.0, so L3 (the PHI-IND bet) scored 70.96. Walker scored 10.5 in all three lineups where he appeared.
    (d) Lessons: (1) A cheap TE in a high-total game is the leverage spot. Tremble, at 7% owned, outscored every chalk TE. (2) Don't put the same RB in two or more of three lineups when the set is built to cover different game scripts; Walker in L2+L3 tied both to one outcome. Cap exposure at 1 of 3 unless the player is the slate's best per-dollar ceiling.
40. (Wk14 4 PM) **When the slate is short, stack the favorite's QB.** LAC beat LV 41-18. Herbert (33.6 at $5,000, 2% owned), Q. Johnston 27.6, McConkey 18 and the Chargers DST 26 were the winning core, along with JSN at 45.1. Our lineup took Mendoza (LV, the losing side) plus LAC skill players and scored 100.8 (about 102.8 with DK's DST scoring). Kendall's Purdy build scored 108.2. Neither cashed. Rule for 3-game slates: if a team is a 3+ point favorite and its QB is under 5% owned, the cheap favorite QB + 2 receivers + DST stack must be one of the candidates graded. The box-score DST parser undercounted the Seahawks (14 vs DK 16), so check the DST scoring rules in `boxscore.py`.
41. (Wk14 post-slate) **The full box-score study** (`engine/postmortem.py <week> [--late]`: optimal lineups, game environments vs Vegas, beats/misses, value plays; output in `<week>/postmortem_*.txt`).
    (a) **Cheap QBs win.** The top five main-slate QBs were all $4.6–5.9k: Rattler 35.9, Herbert 33.6, Mayfield 31.2, Young 31.2, Darnold 29.4. Our two highest-projected QBs, Mendoza (20.8) and Milton (20.6), scored 10.3 and 3.0. Across 6 slates, QBs ≤$5.3k scored 1.13x projection (n=46), so `pipeline.py` now applies ×1.06 (CALIB_CHEAPQB). QB projection rank correlation is only 0.24 (Spearman), the weakest of any position. Don't pay up for QB certainty, because it doesn't exist.
    (b) **Vegas totals barely predict the winning game.** CAR-NO (45.5, mid-pack) produced 264 DK points. DET-TEN (53.5, highest) produced 198. PHI-IND (42.5) was last at 102. Spread a 3-lineup set across at least 3 different game environments and don't double up on the highest total.
    (c) **The optimal lineup (294 pts)** had 8 of 9 players at ≤8% owned. It included two game stacks (NO-CAR: Rattler + Olave + Hubbard + Tremble; LAC: Johnston + DST) and a $2.3k DST that scored 26. Our L1 had 4 of those 9 players.
    (d) **Ownership model is too flat at the bottom.** DK ownership vs model: Tremble 7.3 vs 1.5, Giants 7.8 vs 1.5, Ward 15.6 vs 3.6, McMillan 14.5 vs 3.7, Tate 38.9 vs 22 (`own_check.csv`). The field concentrates on narrative stacks (TEN-DET), and the model underestimates them by 1.3-5x. Until `own_est` is refit, blend 50/50 with site consensus for every player above $4k, and floor viable starters at 4%, not 1.5%.
    (e) **Calibration rerun with inactives excluded** (`Played` column in actuals; 802 games). Realized CV: QB .50, RB .63, WR .83, TE .76, DST 1.21. `sim.py` CVs are moved ~2/3 of the way to QB .47, RB .61, WR .79, TE .73, DST 1.12, so there are more blowup outcomes in every sim.
    (f) **Winning-score context.** The Wk13 Milly was won with 213.3 (DKN breakdown). Wk14's optimal was 294 and Kendall's 170.04 placed 17,020th. Check DKN's Wk14 breakdown on Monday for the actual winning score.
42. (Wk15 main, post-slate) **When Kendall flags a game and it's the highest total, one lineup must stack it.**
    - **What happened:** CAR-CIN (55.5, the slate-high total) produced 214 DK points, the most on the slate. The optimal lineup (228) was built on Bryce Young 33.5 + McMillan 37.1 + Hubbard 29.0, with Chase 30.1 on the other side. Kendall asked us to "add in if CAR vs CIN is a shootout."
    - **What we did:** we kept v5 because the hedge only won if P(shootout) > 50%. v5 scored 116.4 / 89.1 / 101.3. Kendall's gut lineups scored about 119.6 (gut #1: Hubbard, Chase, Tremble, Helm) and about 135.0 (gut #2: Chase, Olave, Pollard, Tremble). Both beat all three of ours.
    - **Rule:** in a 3-lineup set, when the slate-high total is ≥ 7 points above the next game, or Kendall names a game, at least one lineup carries a 3+ player stack from that game with a bring-back, regardless of the blended EV.
    - **Misses:** Lamb 4.1 (proj 22.2), Tate 5.1, Taylor 9.6, Mayfield 6.9, London 0. Our IND-TEN and TB builds were the miss.
    - **Kendall's head-to-head questions, scored:**

      | Question | Result |
      |---|---|
      | Taylor vs Corum | Wrong (Corum 26.4) |
      | Pollard vs Corum | Wrong |
      | London vs Taylor | Right |
      | Brown vs Hubbard | Right |
      | Burrow vs Young | Wrong (Young 33.5 vs Burrow 17.2) |
      | Hubbard vs Chase | About even (29.0 vs 30.1) |

    - **Pattern:** the cheaper-for-ownership pick lost to the chalky RB in the slate's best game script (Corum).
43. (Wk15 MNF) **Showdowns need verified salaries before any run, and an upset script.**
    - **Errors:** we named Butker (backup) instead of Tucker and estimated about 10 salaries. Kelce, Douglas, E. Johnson and Raridon were each off by $1–3k, so recommendations flip-flopped 5 times.
    - **Result:** NE won 23-20 as a 10.5-point dog, total 43 vs 37.5. Our blowout weight was 45%, and the actual game was the opposite.
    - **Actuals vs projection:**

      | Group | Players | Actual | Projected |
      |---|---|---|---|
      | KC pass game | Mahomes | 6.5 | 16.0 |
      | | Downs | 1.6 | 9.5 |
      | | Rice | 2.7 | 9.4 |
      | NE | DeVito | 17.4 | 9.0 |
      | | Henry | 15.0 | 5.9 |
      | | Raridon | 16.5 | 3.4 |
      | | Stevenson | 16.4 | 12.8 |
      | Hit | Walker | 27.8 | 20.0 |

    - **Optimal:** 114.8 (DeVito or Walker CPT + Stevenson/Henry/Raridon/Borregales). Kendall's final scored 61.8. Our earlier Doubs + Tucker build would have scored 70.5, the Raridon variant 75.0, the Kelce two-DST build 66.2.
    - **Rules:**
      - (a) Get a full showdown salary list before the first run: Kendall's screenshot of the player pool, or the FantasyPros/RotoBaller tables. Never recommend a player with an estimated salary.
      - (b) Never put more than 35% weight on a blowout for a backup-QB underdog. NFL underdogs of 10+ cover about 50%, and big favorites with a banged-up QB are fragile.
      - (c) In showdowns, the underdog's TE / checkdown RB gets the backup-QB volume (DeVito → Stevenson, Henry, Raridon). At least one build should carry 2 underdog pass-catchers.
      - (d) Stop answering one-player swaps after lock minus 30 minutes, give one lineup, and hold it.
44. (Wk16 TNF, HOU 17 - PHI 13) **When Kendall names a player, grade a build with that player; don't argue them off it.**
    - **Actuals:** Harrison Jr. 18.6 (proj 8.2, top score of the game), Stroud 14.1, Bigsby 13.7, Marks 9.9, Texans DST 9.0, Dillon 7.8, Smith 7.4, Demercado 7.2, Collins 4.3 (our captain, proj 12.6).
    - **Scored:** Kendall's Dillon + Harrison build 59.4; our recommended backup 44.6; the last lineup Kendall posted 42.7.
    - **Kendall's reads:** Harrison going off: right. Smith busting with McKee: right. Demercado doing nothing: wrong (14 carries).
    - **Rules:**
      - (a) A named player gets their best legal build graded and shown next to our pick, with the gap stated.
      - (b) With a WR ruled out late, the vacated targets go to the next WR by role and price (Harrison, 8 targets), not to the punt.
      - (c) A P(score) edge measured on our own projections is not proof when the projections of the players in dispute are the disagreement.

- **Second simulator (Wk16 Christmas):** `robust.py build ... --model game` uses `gamesim.py`. Replace a chosen lineup only if the edge survives brand-new worlds in both simulators AND the scenario where its game script fails.

**Lesson 45 (Wk16 Christmas):** re-pull news and props on game morning before calling a lineup final. The 2 AM rerun had Wilson in both lineups; by 10:30 AM Mixon was reported as the starter and Wilson had lost 14 yards off his line.

**Lesson 46 (Wk16 Saturday):** check the simulated field's ownership against targets on every slate (`DFS_RAKE`). The old sampler had Jefferson at 35% against a 62% target.

**Lesson 47 (Wk16 Christmas result, one slate):** when grading Kendall's lineup, say first which top projected player it leaves out.
- Kendall's Allen lineup scored 131.9 (50,214th, $0). It had no Smith-Njigba (30.2); Golden + Watson cost $13,900 and scored 26.6.
- We flagged Golden + Watson being in all three lineups, but never flagged the missing Smith-Njigba.
- We suggested Engram (4.6 projection) as a last-minute punt tight end: 0 points on 4 targets.
- We kept Jacobs in the first two grades, then switched to Swift 8 minutes before lock (22.0 against 5.6).

**Lesson 48 (Wk16 Christmas night, Kendall cashed $40 on their own CPT Smith-Njigba build):** our showdown ownership guesses were too flat on the star and too high on the favorite's defense.

| Player | DraftKings showed | Our guess |
|---|---|---|
| Smith-Njigba | 86% | 74% |
| Corum | 59% | 50% |
| E. Wilson | 46% | 42% |
| Parkinson | 41% | 55% |
| Seahawks DST | 27% | 48% |
| Rams DST | 21% | 26% |

- Assumes DraftKings' % is total (captain + flex). Always run a "stars more popular, favorite DST less popular" ownership set.
- The top projected star at captain can be the right cash build even when it is duplicated.

**Lesson 49 (Wk16 Saturday, one slate):** a cheap defense that pays for a better receiver was worth 17 points (Williams + Commanders 34.3 v Gould + Vikings 17.3). Popular cheap rushing QBs draw more ownership than we guess (Richardson 27% v 15-17%).

**Lesson 50 (Wk16 MNF): pull prices from DraftKings itself.** `www.draftkings.com/lobby/getcontests?sport=NFL` gives the draft group and contests; `api.draftkings.com/draftgroups/v1/draftgroups/<id>/draftables` gives every price; `api.draftkings.com/contests/v1/contests/<id>` gives the payout table. No more guessed prices. Showdown lineups need both teams: drop one-team lineups before grading.

**Lesson 51 (Wk17 Saturday): ownership targets must add up to a real salary.** Our first guesses implied $46,800 per lineup, which pushed the simulated field to 97% Walker. Check sum(own x salary) is about $49,100 before grading. `2026-wk17-sat/sat.py` does this and pays lineups from DraftKings' real prize table.

**Lesson 52 (Wk17 Saturday): saved lineups are row numbers, so the player order must be stored with them.** Rebuilding projections re-sorted the pool and a whole search graded the wrong players. `sat.py` now refuses to load candidates if the order changed. Also: before adopting a build that leans on one cheap player, make that player worse and twice as popular and grade it again (Njoku build: best in four sets, gone in the fifth).

**Lesson 53 (Wk17 Saturday): with two entries, search for the best PAIR, not two good singles.** `duo.py` ranks every pair on what they win together, `duo2.py` confirms on fresh and hostile sets. It lifted "cash at least once" from 58% to 66% and $100+ from 3.9% to 4.4%. Testing one-swap changes only ("Hampton for Tuten: no gain") had hidden a better three-swap build.
