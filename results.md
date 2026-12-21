# Paper results

Updated 2026-12-21 11:45 UTC. 2845 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 7 | 0 | -$7.14 | 5 | -$5.33 |  | -$7.14 | -$7.14 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 77 | 72 | +$1.00 | 61 | +$0.60 |  | +$5.98 | +$4.54 |
| 15m, 3 min left, 90-95c, BTC $50+ | 60 | 55 | -$0.50 | 45 | -$0.81 |  | +$3.50 | -$2.75 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 47 | 44 | +$2.52 | 33 | +$1.06 |  | +$10.44 | +$11.05 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 138 | 91 | -$2.49 | 92 | -$2.97 |  | -$17.12 | -$13.80 |
| 5m underdog, 2 min left, 25-40c | 169 | 49 | -$0.55 | 103 | -$4.47 |  | +$3.40 | +$29.47 |
| 5m volatility gap 3 sigma, 4 min left | 49 | 47 | +$3.42 | 38 | +$3.47 |  | +$18.37 | +$19.68 |
| 15m momentum, 11 min left | 542 | 332 | +$5.97 | 454 | -$11.39 |  | +$14.55 | +$14.40 |
| 15m fade, 1 min left | 55 | 22 | -$22.60 | 40 | -$26.46 |  | -$40.52 | -$57.01 |
| 15m BTC-only model, 2 min left, 12c edge | 123 | 32 | -$21.77 | 90 | -$27.19 |  | -$34.99 | -$49.34 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 272 | 243 | +$11.20 | 210 | +$6.30 |  | +$41.61 | +$55.18 |
| 5m buy the 15c dip, sell +10% | 1939 | 1399 | -$239.77 | 1659 | -$303.27 |  | -$651.17 | -$1000.08 |
| JUMP, sell when bid beats model [Up] | 726 | 471 | -$30.28 | 518 | -$26.54 | -$89.08 | -$85.90 | -$126.82 |
| JUMP, sell when bid beats model [No] | 773 | 491 | +$7.21 | 550 | -$4.56 | +$27.98 | +$15.56 | +$36.12 |
| JUMP, sell when bid beats model [Both] | 1287 | 839 | -$21.30 | 953 | -$19.86 | -$53.31 | -$82.40 | -$87.31 |
| JUMP, sell +50% / -50% [Up] | 726 | 499 | -$21.55 | 518 | -$28.42 | -$75.65 | -$33.85 | -$78.91 |
| JUMP, sell +50% / -50% [No] | 773 | 574 | +$5.60 | 550 | -$1.59 | +$17.44 | +$28.46 | +$25.20 |
| JUMP, sell +50% / -50% [Both] | 1287 | 936 | -$10.54 | 953 | -$19.19 | -$48.16 | +$9.33 | -$36.71 |
| JUMP, hold to end [Up] | 731 | 553 | -$40.33 | 522 | -$34.29 | -$129.44 | -$136.14 | -$179.89 |
| JUMP, hold to end [No] | 777 | 627 | +$2.20 | 552 | +$1.08 | +$37.22 | +$31.94 | +$2.62 |
| JUMP, hold to end [Both] | 1293 | 1035 | -$19.78 | 958 | -$19.61 | -$54.03 | -$39.51 | -$85.66 |
| JUMP any second, sell when bid beats model [Up] | 1403 | 743 | -$52.03 | 1395 | -$80.87 | -$87.69 | -$121.95 | -$188.92 |
| JUMP any second, sell when bid beats model [No] | 1403 | 656 | -$4.01 | 1396 | -$41.74 | +$9.65 | -$27.55 | -$19.80 |
| JUMP any second, sell when bid beats model [Both] | 2012 | 1087 | -$42.72 | 2003 | -$80.92 | -$49.86 | -$139.99 | -$167.79 |
| stream copy: lock at 92%+ | 1802 | 1659 | -$15.73 | 1792 | -$18.54 |  | -$57.08 | -$75.79 |
| stream copy: 92%+ or call at 1:00 | 2115 | 1878 | -$26.49 | 2098 | -$31.34 |  | -$54.64 | -$113.23 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 405 | 381 | +$2.43 | 323 | +$2.25 |  | +$4.57 | +$10.40 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 404 | 291 | +$1.55 | 322 | +$2.07 |  | -$5.87 | +$3.13 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 404 | 339 | +$3.49 | 322 | +$1.69 |  | +$7.83 | +$14.91 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 404 | 378 | +$2.09 | 322 | +$1.82 |  | +$0.72 | +$8.36 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 404 | 352 | +$6.33 | 322 | +$4.13 |  | +$20.46 | +$29.15 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 404 | 371 | +$5.97 | 322 | +$3.75 |  | +$16.04 | +$27.28 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 404 | 380 | +$2.87 | 322 | +$2.58 |  | +$6.37 | +$12.57 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 404 | 291 | +$1.52 | 322 | +$2.07 |  | -$6.04 | +$2.97 |
| SL 5m, 3 min left, fav 90-97c, no stop | 328 | 312 | +$7.65 | 287 | +$8.07 |  | +$32.96 | +$36.53 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 324 | 221 | +$0.49 | 285 | +$0.88 |  | -$0.42 | +$1.31 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 324 | 263 | +$2.54 | 285 | +$2.14 |  | -$1.16 | +$9.64 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 324 | 305 | +$6.16 | 285 | +$7.82 |  | +$27.50 | +$29.63 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 324 | 255 | +$2.56 | 285 | +$2.72 |  | +$4.80 | +$10.21 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 324 | 287 | +$3.68 | 285 | +$4.79 |  | +$5.32 | +$15.36 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 324 | 307 | +$7.20 | 285 | +$7.56 |  | +$29.93 | +$34.23 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 324 | 221 | +$0.49 | 285 | +$0.88 |  | -$0.42 | +$1.31 |
| SL 15m, 3 min left, fav 90-97c, no stop | 118 | 108 | -$2.09 | 100 | -$2.54 |  | -$11.84 | -$10.82 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 118 | 82 | +$0.78 | 100 | -$0.63 |  | +$1.02 | +$1.79 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 118 | 95 | +$0.17 | 100 | -$1.10 |  | +$1.22 | -$0.25 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 118 | 108 | +$0.18 | 100 | -$0.35 |  | -$0.82 | +$0.43 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 118 | 91 | -$0.82 | 100 | -$1.56 |  | -$5.45 | -$6.10 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 118 | 100 | -$1.51 | 100 | -$2.12 |  | -$4.34 | -$7.94 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 118 | 108 | -$1.00 | 100 | -$1.56 |  | -$6.42 | -$5.39 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 118 | 82 | +$0.78 | 100 | -$0.63 |  | +$1.02 | +$1.79 |
| SL 15m, 5 min left, fav 90-97c, no stop | 130 | 124 | +$2.81 | 120 | +$1.92 |  | +$8.37 | +$12.79 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 129 | 87 | +$0.81 | 119 | -$0.12 |  | +$3.44 | +$2.94 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 129 | 106 | +$1.51 | 119 | +$1.24 |  | +$4.97 | +$8.18 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 129 | 121 | +$2.42 | 119 | +$1.45 |  | +$5.73 | +$10.67 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 129 | 101 | +$2.09 | 119 | +$1.41 |  | +$6.55 | +$9.34 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 129 | 116 | +$2.79 | 119 | +$1.94 |  | +$8.26 | +$12.23 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 129 | 121 | +$2.37 | 119 | +$1.33 |  | +$5.39 | +$10.41 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 129 | 87 | +$0.81 | 119 | -$0.12 |  | +$3.44 | +$2.94 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 4139 | 2009 | -$403.72 |
| rest: favorite 70-90c | 2274 | 1607 | -$127.23 |
| rest: 3c under model | 4052 | 1922 | -$396.31 |
| rest: 15m at best bid | 1422 | 710 | -$66.51 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 17445 | $84520.00 | -$6760.00 | 72710 | 101c |
| pair bot: bid and 2c under | 29002 | $143579.20 | -$11399.20 | 125380 | 103c |
| pair bot: tight balance | 14324 | $72318.60 | -$5318.60 | 63620 | 104c |
| pair bot: all window, no balancing | 91772 | $397079.40 | -$35599.40 | 349810 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 13 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$8.07 | 152 | +$0.59 | 135 | +$7.48 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$7.82 | 152 | -$0.14 | 133 | +$7.96 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.56 | 152 | +$0.06 | 133 | +$7.49 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$6.30 | 111 | +$4.40 | 99 | +$1.90 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$4.79 | 152 | -$0.59 | 133 | +$5.38 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.13 | 153 | +$1.33 | 169 | +$2.80 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.75 | 153 | +$0.44 | 169 | +$3.31 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.47 | 15 | +$0.76 | 23 | +$2.71 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$2.72 | 152 | +$1.48 | 133 | +$1.23 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.58 | 153 | -$2.43 | 169 | +$5.02 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$2.25 | 153 | -$2.79 | 170 | +$5.04 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$2.14 | 152 | +$0.66 | 133 | +$1.48 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$2.07 | 153 | +$0.74 | 169 | +$1.33 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$2.07 | 153 | +$0.74 | 169 | +$1.33 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$1.94 | 59 | -$0.04 | 60 | +$1.98 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$1.92 | 60 | +$0.05 | 60 | +$1.87 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$1.82 | 153 | -$2.16 | 169 | +$3.98 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.69 | 153 | +$0.05 | 169 | +$1.64 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$1.45 | 59 | -$0.41 | 60 | +$1.87 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.41 | 59 | -$0.36 | 60 | +$1.77 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.33 | 59 | -$0.54 | 60 | +$1.87 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.24 | 59 | -$0.64 | 60 | +$1.88 | watch: only one half is positive |
| JUMP, hold to end [No] | +$1.08 | 260 | +$0.74 | 292 | +$0.33 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.06 | 18 | +$1.36 | 15 | -$0.30 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.88 | 152 | +$1.18 | 133 | -$0.30 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.88 | 152 | +$1.18 | 133 | -$0.30 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.60 | 30 | +$2.49 | 31 | -$1.89 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.12 | 59 | -$0.56 | 60 | +$0.44 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.12 | 59 | -$0.56 | 60 | +$0.44 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.35 | 41 | +$2.15 | 59 | -$2.50 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.63 | 41 | +$0.95 | 59 | -$1.58 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.63 | 41 | +$0.95 | 59 | -$1.58 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.81 | 25 | +$2.01 | 20 | -$2.83 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$1.10 | 41 | +$0.60 | 59 | -$1.71 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.56 | 41 | +$2.08 | 59 | -$3.64 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.56 | 41 | +$0.84 | 59 | -$2.41 | losing |
| JUMP, sell +50% / -50% [No] | -$1.59 | 259 | -$3.87 | 291 | +$2.28 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.12 | 41 | +$1.22 | 59 | -$3.34 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.54 | 41 | +$2.04 | 59 | -$4.58 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$2.97 | 48 | -$0.78 | 44 | -$2.19 | losing |
| 5m underdog, 2 min left, 25-40c | -$4.47 | 61 | +$12.07 | 42 | -$16.55 | losing |
| JUMP, sell when bid beats model [No] | -$4.56 | 259 | -$4.00 | 291 | -$0.57 | losing |
| near close underdog 5m | -$5.33 | 4 | -$4.27 | 1 | -$1.07 | unproven: under 30 trades |
| 15m momentum, 11 min left | -$11.39 | 224 | -$5.02 | 230 | -$6.37 | losing |
| stream copy: lock at 92%+ | -$18.54 | 916 | -$16.39 | 876 | -$2.15 | losing |
| JUMP, sell +50% / -50% [Both] | -$19.19 | 452 | -$18.18 | 501 | -$1.01 | losing |
| JUMP, hold to end [Both] | -$19.61 | 453 | -$15.91 | 505 | -$3.70 | losing |
| JUMP, sell when bid beats model [Both] | -$19.86 | 452 | -$16.44 | 501 | -$3.42 | losing |
| 15m fade, 1 min left | -$26.46 | 16 | -$9.91 | 24 | -$16.55 | losing |
| JUMP, sell when bid beats model [Up] | -$26.54 | 252 | -$19.59 | 266 | -$6.95 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$27.19 | 43 | -$22.85 | 47 | -$4.34 | losing |
| JUMP, sell +50% / -50% [Up] | -$28.42 | 252 | -$20.36 | 266 | -$8.06 | losing |
| stream copy: 92%+ or call at 1:00 | -$31.34 | 1049 | -$21.72 | 1049 | -$9.62 | losing |
| JUMP, hold to end [Up] | -$34.29 | 252 | -$22.72 | 270 | -$11.57 | losing |
| JUMP any second, sell when bid beats model [No] | -$41.74 | 700 | -$13.43 | 696 | -$28.31 | losing |
| JUMP any second, sell when bid beats model [Up] | -$80.87 | 699 | -$44.26 | 696 | -$36.61 | losing |
| JUMP any second, sell when bid beats model [Both] | -$80.92 | 997 | -$40.75 | 1006 | -$40.18 | losing |
| 5m buy the 15c dip, sell +10% | -$303.27 | 822 | -$162.89 | 837 | -$140.39 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 424 | 282 | +$13.96 | -$21.89 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 306 | 206 | +$3.28 | -$18.34 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 417 | 281 | +$15.94 | -$19.86 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 300 | 207 | +$10.87 | -$17.29 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 390 | 278 | +$29.58 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 284 | 204 | +$17.94 | -$12.52 | -$1.62 |
