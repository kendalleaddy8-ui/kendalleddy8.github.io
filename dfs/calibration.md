# Model calibration (5 slates, 622 player-games)

| Pos | n | mean proj | mean actual | actual/proj | realized CV | model CV | hit 2x proj |
|---|---|---|---|---|---|---|---|
| DST | 84 | 6.1 | 6.3 | 1.03 | 1.22 | 0.85 | 12% |
| QB | 80 | 17.6 | 17.7 | 1.00 | 0.44 | 0.40 | 4% |
| RB | 144 | 12.5 | 12.4 | 0.99 | 0.63 | 0.55 | 6% |
| TE | 95 | 8.4 | 6.9 | 0.81 | 0.57 | 0.70 | 3% |
| WR | 219 | 10.4 | 10.3 | 0.99 | 0.82 | 0.65 | 10% |

## By salary tier (bias)
| Tier | n | actual/proj |
|---|---|---|
| $0–4,000 | 194 | 0.93 |
| $4,000–6,000 | 291 | 0.96 |
| $6,000–8,000 | 120 | 1.00 |
| $8,000–99,999 | 17 | 1.06 |

## Favorites vs underdogs (RB)
| Spread | n | actual/proj |
|---|---|---|
| fav ≤ -3.5 | 61 | 0.99 |
| close | 28 | 1.07 |
| dog ≥ +3.5 | 55 | 0.96 |

## Ownership: low-owned (<5%) vs chalk (≥20%)
| Group | n | actual/proj |
|---|---|---|
| <5% | 497 | 0.96 |
| 5–20% | 94 | 0.90 |
| ≥20% | 31 | 1.29 |

How to use: realized CV well above model CV -> raise CV in sim.py; actual/proj far from 1.00 for a group -> add a
multiplier for that group. Act only on groups with n ≥ 40 (noise otherwise).
