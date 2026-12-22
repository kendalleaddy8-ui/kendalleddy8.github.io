# Model calibration (8 slates, 998 player-games)

| Pos | n | mean proj | mean actual | actual/proj | realized CV | model CV | hit 2x proj |
|---|---|---|---|---|---|---|---|
| DST | 134 | 6.1 | 6.1 | 1.00 | 1.12 | 1.12 | 11% |
| QB | 129 | 17.6 | 18.3 | 1.04 | 0.50 | 0.47 | 6% |
| RB | 229 | 12.4 | 12.0 | 0.97 | 0.63 | 0.61 | 6% |
| TE | 159 | 7.7 | 7.4 | 0.97 | 0.80 | 0.73 | 11% |
| WR | 347 | 10.4 | 10.7 | 1.04 | 0.82 | 0.79 | 12% |

## By salary tier (bias)
| Tier | n | actual/proj |
|---|---|---|
| $0–4,000 | 325 | 1.04 |
| $4,000–6,000 | 449 | 1.00 |
| $6,000–8,000 | 198 | 1.00 |
| $8,000–99,999 | 26 | 1.03 |

## Favorites vs underdogs (RB)
| Spread | n | actual/proj |
|---|---|---|
| fav ≤ -3.5 | 89 | 0.99 |
| close | 60 | 0.97 |
| dog ≥ +3.5 | 80 | 0.92 |

## Ownership: low-owned (<5%) vs chalk (≥20%)
| Group | n | actual/proj |
|---|---|---|
| <5% | 774 | 1.00 |
| 5–20% | 169 | 0.92 |
| ≥20% | 55 | 1.26 |

How to use: realized CV well above model CV -> raise CV in sim.py; actual/proj far from 1.00 for a group -> add a
multiplier for that group. Act only on groups with n ≥ 40 (noise otherwise).
