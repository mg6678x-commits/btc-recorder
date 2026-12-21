# Paper results

Updated 2026-12-21 09:44 UTC. 2813 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 75 | 70 | +$0.85 | 59 | +$0.46 |  | +$5.46 | +$3.80 |
| 15m, 3 min left, 90-95c, BTC $50+ | 59 | 54 | -$0.57 | 44 | -$0.88 |  | +$3.28 | -$3.12 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 47 | 44 | +$2.52 | 33 | +$1.06 |  | +$10.44 | +$11.05 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 138 | 91 | -$2.49 | 92 | -$2.97 |  | -$17.12 | -$13.80 |
| 5m underdog, 2 min left, 25-40c | 168 | 49 | +$0.46 | 102 | -$3.42 |  | +$4.42 | +$30.49 |
| 5m volatility gap 3 sigma, 4 min left | 49 | 47 | +$3.42 | 38 | +$3.47 |  | +$18.37 | +$19.68 |
| 15m momentum, 11 min left | 538 | 329 | +$4.95 | 451 | -$11.45 |  | +$14.50 | +$9.79 |
| 15m fade, 1 min left | 54 | 22 | -$21.60 | 39 | -$25.44 |  | -$39.52 | -$53.99 |
| 15m BTC-only model, 2 min left, 12c edge | 122 | 32 | -$20.76 | 90 | -$27.19 |  | -$33.98 | -$48.33 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 272 | 243 | +$11.20 | 210 | +$6.30 |  | +$41.61 | +$55.18 |
| 5m buy the 15c dip, sell +10% | 1917 | 1381 | -$239.05 | 1640 | -$299.12 |  | -$647.29 | -$996.31 |
| JUMP, sell when bid beats model [Up] | 717 | 466 | -$30.04 | 513 | -$26.13 | -$85.10 | -$85.36 | -$122.95 |
| JUMP, sell when bid beats model [No] | 763 | 484 | +$6.52 | 542 | -$4.91 | +$25.44 | +$16.07 | +$33.30 |
| JUMP, sell when bid beats model [Both] | 1269 | 827 | -$22.25 | 941 | -$20.30 | -$53.87 | -$82.49 | -$90.91 |
| JUMP, sell +50% / -50% [Up] | 717 | 493 | -$21.26 | 513 | -$27.26 | -$71.19 | -$32.46 | -$76.70 |
| JUMP, sell +50% / -50% [No] | 763 | 566 | +$4.92 | 542 | -$1.85 | +$14.57 | +$28.34 | +$22.29 |
| JUMP, sell +50% / -50% [Both] | 1269 | 922 | -$11.46 | 941 | -$18.80 | -$48.71 | +$4.43 | -$40.94 |
| JUMP, hold to end [Up] | 721 | 548 | -$37.17 | 516 | -$31.77 | -$115.25 | -$131.97 | -$164.75 |
| JUMP, hold to end [No] | 766 | 617 | +$0.77 | 544 | -$0.04 | +$33.65 | +$28.71 | -$4.12 |
| JUMP, hold to end [Both] | 1274 | 1021 | -$18.98 | 945 | -$19.24 | -$47.07 | -$44.46 | -$83.05 |
| JUMP any second, sell when bid beats model [Up] | 1391 | 736 | -$52.31 | 1383 | -$80.86 | -$88.46 | -$122.29 | -$188.36 |
| JUMP any second, sell when bid beats model [No] | 1386 | 647 | -$4.24 | 1379 | -$41.22 | +$8.94 | -$26.63 | -$18.56 |
| JUMP any second, sell when bid beats model [Both] | 1989 | 1073 | -$44.91 | 1980 | -$82.36 | -$53.36 | -$142.56 | -$174.80 |
| stream copy: lock at 92%+ | 1781 | 1641 | -$13.98 | 1771 | -$16.71 |  | -$49.35 | -$66.79 |
| stream copy: 92%+ or call at 1:00 | 2091 | 1858 | -$24.44 | 2074 | -$29.22 |  | -$45.78 | -$102.06 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 398 | 375 | +$3.05 | 316 | +$2.82 |  | +$8.31 | +$13.60 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 397 | 286 | +$1.51 | 315 | +$2.07 |  | -$5.93 | +$2.91 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 397 | 333 | +$3.43 | 315 | +$1.61 |  | +$8.16 | +$14.70 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 397 | 372 | +$2.70 | 315 | +$2.39 |  | +$4.46 | +$11.57 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 397 | 346 | +$6.21 | 315 | +$3.96 |  | +$20.53 | +$28.67 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 397 | 365 | +$6.18 | 315 | +$3.87 |  | +$17.72 | +$28.43 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 397 | 374 | +$3.48 | 315 | +$3.16 |  | +$10.11 | +$15.77 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 397 | 286 | +$1.48 | 315 | +$2.07 |  | -$6.10 | +$2.75 |
| SL 5m, 3 min left, fav 90-97c, no stop | 327 | 311 | +$7.57 | 287 | +$8.07 |  | +$32.59 | +$36.16 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 323 | 220 | +$0.41 | 285 | +$0.88 |  | -$0.65 | +$0.94 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 323 | 262 | +$2.46 | 285 | +$2.14 |  | -$1.38 | +$9.27 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 323 | 304 | +$6.09 | 285 | +$7.82 |  | +$27.13 | +$29.26 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 323 | 254 | +$2.49 | 285 | +$2.72 |  | +$4.43 | +$9.84 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 323 | 286 | +$3.61 | 285 | +$4.79 |  | +$4.95 | +$14.99 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 323 | 306 | +$7.13 | 285 | +$7.56 |  | +$29.56 | +$33.86 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 323 | 220 | +$0.41 | 285 | +$0.88 |  | -$0.65 | +$0.94 |
| SL 15m, 3 min left, fav 90-97c, no stop | 115 | 106 | -$1.23 | 97 | -$1.68 |  | -$7.50 | -$6.55 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 115 | 80 | +$0.75 | 97 | -$0.54 |  | +$1.16 | +$1.88 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 115 | 93 | +$0.24 | 97 | -$0.98 |  | +$1.66 | +$0.18 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 115 | 106 | +$0.57 | 97 | -$0.02 |  | +$1.20 | +$2.38 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 115 | 89 | -$0.55 | 97 | -$1.36 |  | -$4.40 | -$4.66 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 115 | 98 | -$1.20 | 97 | -$1.67 |  | -$3.20 | -$6.34 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 115 | 106 | -$0.67 | 97 | -$1.24 |  | -$4.71 | -$3.75 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 115 | 80 | +$0.75 | 97 | -$0.54 |  | +$1.16 | +$1.88 |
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
| rest: at best bid | 4093 | 1987 | -$399.39 |
| rest: favorite 70-90c | 2246 | 1588 | -$125.31 |
| rest: 3c under model | 4006 | 1900 | -$394.45 |
| rest: 15m at best bid | 1406 | 702 | -$65.55 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 17274 | $83699.10 | -$6689.10 | 72020 | 101c |
| pair bot: bid and 2c under | 28705 | $142133.40 | -$11353.40 | 124100 | 103c |
| pair bot: tight balance | 14183 | $71619.80 | -$5269.80 | 63000 | 104c |
| pair bot: all window, no balancing | 90749 | $392651.00 | -$35161.00 | 345940 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 11 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$8.07 | 151 | +$0.51 | 136 | +$7.56 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$7.82 | 151 | -$0.22 | 134 | +$8.04 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.56 | 151 | -$0.02 | 134 | +$7.57 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$6.30 | 111 | +$4.40 | 99 | +$1.90 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$4.79 | 151 | -$0.68 | 134 | +$5.46 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.96 | 152 | +$1.29 | 163 | +$2.67 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.87 | 152 | +$0.40 | 163 | +$3.47 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.47 | 15 | +$0.76 | 23 | +$2.71 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.16 | 152 | -$2.47 | 163 | +$5.63 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$2.82 | 152 | -$2.83 | 164 | +$5.65 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$2.72 | 151 | +$1.40 | 134 | +$1.32 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$2.39 | 152 | -$2.20 | 163 | +$4.59 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$2.14 | 151 | +$0.58 | 134 | +$1.56 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$2.07 | 152 | +$0.70 | 163 | +$1.36 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$2.07 | 152 | +$0.70 | 163 | +$1.36 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$1.94 | 59 | -$0.04 | 60 | +$1.98 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$1.92 | 60 | +$0.05 | 60 | +$1.87 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.61 | 152 | +$0.01 | 163 | +$1.60 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$1.45 | 59 | -$0.41 | 60 | +$1.87 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.41 | 59 | -$0.36 | 60 | +$1.77 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.33 | 59 | -$0.54 | 60 | +$1.87 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.24 | 59 | -$0.64 | 60 | +$1.88 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.06 | 18 | +$1.36 | 15 | -$0.30 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.88 | 151 | +$1.10 | 134 | -$0.22 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.88 | 151 | +$1.10 | 134 | -$0.22 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.46 | 30 | +$2.49 | 29 | -$2.03 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.02 | 41 | +$2.15 | 56 | -$2.17 | losing |
| JUMP, hold to end [No] | -$0.04 | 258 | +$0.19 | 286 | -$0.23 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.12 | 59 | -$0.56 | 60 | +$0.44 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.12 | 59 | -$0.56 | 60 | +$0.44 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.54 | 41 | +$0.95 | 56 | -$1.49 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.54 | 41 | +$0.95 | 56 | -$1.49 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.88 | 25 | +$2.01 | 19 | -$2.90 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.98 | 41 | +$0.60 | 56 | -$1.58 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.24 | 41 | +$2.08 | 56 | -$3.32 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.36 | 41 | +$0.84 | 56 | -$2.21 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.67 | 41 | +$1.22 | 56 | -$2.88 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.68 | 41 | +$2.04 | 56 | -$3.72 | losing |
| JUMP, sell +50% / -50% [No] | -$1.85 | 257 | -$4.42 | 285 | +$2.57 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$2.97 | 48 | -$0.78 | 44 | -$2.19 | losing |
| 5m underdog, 2 min left, 25-40c | -$3.42 | 61 | +$12.07 | 41 | -$15.50 | losing |
| JUMP, sell when bid beats model [No] | -$4.91 | 257 | -$4.55 | 285 | -$0.36 | losing |
| near close underdog 5m | -$5.33 | 4 | -$4.27 | 1 | -$1.07 | unproven: under 30 trades |
| 15m momentum, 11 min left | -$11.45 | 220 | -$4.80 | 231 | -$6.65 | losing |
| stream copy: lock at 92%+ | -$16.71 | 903 | -$16.40 | 868 | -$0.30 | losing |
| JUMP, sell +50% / -50% [Both] | -$18.80 | 446 | -$18.87 | 495 | +$0.07 | losing |
| JUMP, hold to end [Both] | -$19.24 | 447 | -$16.18 | 498 | -$3.05 | losing |
| JUMP, sell when bid beats model [Both] | -$20.30 | 446 | -$16.18 | 495 | -$4.12 | losing |
| 15m fade, 1 min left | -$25.44 | 16 | -$9.91 | 23 | -$15.53 | losing |
| JUMP, sell when bid beats model [Up] | -$26.13 | 247 | -$19.10 | 266 | -$7.03 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$27.19 | 43 | -$22.85 | 47 | -$4.34 | losing |
| JUMP, sell +50% / -50% [Up] | -$27.26 | 247 | -$20.82 | 266 | -$6.44 | losing |
| stream copy: 92%+ or call at 1:00 | -$29.22 | 1036 | -$21.74 | 1038 | -$7.48 | losing |
| JUMP, hold to end [Up] | -$31.77 | 247 | -$22.76 | 269 | -$9.02 | losing |
| JUMP any second, sell when bid beats model [No] | -$41.22 | 693 | -$13.89 | 686 | -$27.32 | losing |
| JUMP any second, sell when bid beats model [Up] | -$80.86 | 691 | -$44.08 | 692 | -$36.79 | losing |
| JUMP any second, sell when bid beats model [Both] | -$82.36 | 986 | -$41.17 | 994 | -$41.19 | losing |
| 5m buy the 15c dip, sell +10% | -$299.12 | 812 | -$163.85 | 828 | -$135.27 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 423 | 282 | +$14.97 | -$20.87 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 305 | 206 | +$4.32 | -$17.64 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 416 | 281 | +$16.96 | -$18.84 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 299 | 207 | +$11.91 | -$16.59 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 390 | 278 | +$29.58 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 284 | 204 | +$17.94 | -$12.52 | -$1.62 |
