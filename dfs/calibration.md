# Model calibration (6 slates, 809 player-games)

| Pos | n | mean proj | mean actual | actual/proj | realized CV | model CV | hit 2x proj |
|---|---|---|---|---|---|---|---|
| DST | 108 | 6.2 | 6.2 | 1.00 | 1.21 | 0.85 | 13% |
| QB | 104 | 17.5 | 18.2 | 1.04 | 0.50 | 0.40 | 8% |
| RB | 186 | 12.6 | 12.1 | 0.96 | 0.64 | 0.55 | 6% |
| TE | 128 | 7.9 | 7.1 | 0.90 | 0.76 | 0.70 | 7% |
| WR | 283 | 10.3 | 10.5 | 1.01 | 0.84 | 0.65 | 11% |

## By salary tier (bias)
| Tier | n | actual/proj |
|---|---|---|
| $0–4,000 | 258 | 0.98 |
| $4,000–6,000 | 371 | 0.99 |
| $6,000–8,000 | 157 | 1.00 |
| $8,000–99,999 | 23 | 0.99 |

## Favorites vs underdogs (RB)
| Spread | n | actual/proj |
|---|---|---|
| fav ≤ -3.5 | 74 | 0.98 |
| close | 45 | 0.98 |
| dog ≥ +3.5 | 67 | 0.92 |

## Ownership: low-owned (<5%) vs chalk (≥20%)
| Group | n | actual/proj |
|---|---|---|
| <5% | 668 | 0.99 |
| 5–20% | 107 | 0.89 |
| ≥20% | 34 | 1.32 |

How to use: realized CV well above model CV -> raise CV in sim.py; actual/proj far from 1.00 for a group -> add a
multiplier for that group. Act only on groups with n ≥ 40 (noise otherwise).
