# Model calibration (6 slates, 802 player-games)

| Pos | n | mean proj | mean actual | actual/proj | realized CV | model CV | hit 2x proj |
|---|---|---|---|---|---|---|---|
| DST | 108 | 6.2 | 6.2 | 1.00 | 1.21 | 1.00 | 13% |
| QB | 104 | 17.5 | 18.2 | 1.04 | 0.50 | 0.42 | 8% |
| RB | 184 | 12.5 | 12.2 | 0.98 | 0.63 | 0.59 | 6% |
| TE | 126 | 7.9 | 7.2 | 0.91 | 0.76 | 0.70 | 7% |
| WR | 280 | 10.4 | 10.6 | 1.02 | 0.83 | 0.74 | 11% |

## By salary tier (bias)
| Tier | n | actual/proj |
|---|---|---|
| $0–4,000 | 255 | 0.99 |
| $4,000–6,000 | 369 | 1.00 |
| $6,000–8,000 | 156 | 1.00 |
| $8,000–99,999 | 22 | 1.05 |

## Favorites vs underdogs (RB)
| Spread | n | actual/proj |
|---|---|---|
| fav ≤ -3.5 | 72 | 1.02 |
| close | 45 | 0.98 |
| dog ≥ +3.5 | 67 | 0.92 |

## Ownership: low-owned (<5%) vs chalk (≥20%)
| Group | n | actual/proj |
|---|---|---|
| <5% | 662 | 0.99 |
| 5–20% | 106 | 0.90 |
| ≥20% | 34 | 1.32 |

How to use: realized CV well above model CV -> raise CV in sim.py; actual/proj far from 1.00 for a group -> add a
multiplier for that group. Act only on groups with n ≥ 40 (noise otherwise).
