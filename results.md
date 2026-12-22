# Paper results

Updated 2026-12-22 07:52 UTC. 3168 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 8 | 0 | -$8.16 | 6 | -$6.40 |  | -$8.16 | -$8.16 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 83 | 77 | +$0.44 | 67 | +$0.01 |  | +$2.44 | +$1.70 |
| 15m, 3 min left, 90-95c, BTC $50+ | 65 | 59 | -$1.12 | 50 | -$1.47 |  | -$0.52 | -$5.95 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 48 | 45 | +$2.67 | 34 | +$1.19 |  | +$11.17 | +$11.78 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 159 | 105 | -$3.42 | 106 | -$3.65 |  | -$21.48 | -$19.21 |
| 5m underdog, 2 min left, 25-40c | 187 | 55 | +$4.35 | 119 | +$1.88 |  | +$8.40 | +$33.45 |
| 5m volatility gap 3 sigma, 4 min left | 52 | 50 | +$3.81 | 40 | +$3.76 |  | +$20.35 | +$21.66 |
| 15m momentum, 11 min left | 600 | 368 | +$7.81 | 505 | -$7.11 |  | +$13.00 | +$13.42 |
| 15m fade, 1 min left | 61 | 26 | -$24.10 | 44 | -$27.05 |  | -$44.01 | -$62.00 |
| 15m BTC-only model, 2 min left, 12c edge | 136 | 36 | -$21.80 | 97 | -$27.18 |  | -$37.50 | -$52.86 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 303 | 271 | +$12.94 | 238 | +$8.54 |  | +$47.19 | +$63.56 |
| 5m buy the 15c dip, sell +10% | 2164 | 1574 | -$250.02 | 1849 | -$337.98 |  | -$699.36 | -$1057.62 |
| JUMP, sell when bid beats model [Up] | 813 | 530 | -$32.33 | 581 | -$29.85 | -$95.92 | -$96.85 | -$139.89 |
| JUMP, sell when bid beats model [No] | 866 | 552 | +$7.69 | 619 | -$5.02 | +$26.01 | +$24.29 | +$42.94 |
| JUMP, sell when bid beats model [Both] | 1443 | 943 | -$23.87 | 1072 | -$24.34 | -$64.25 | -$86.41 | -$95.88 |
| JUMP, sell +50% / -50% [Up] | 813 | 561 | -$22.53 | 581 | -$30.27 | -$85.53 | -$36.65 | -$84.89 |
| JUMP, sell +50% / -50% [No] | 866 | 644 | +$6.83 | 619 | -$2.77 | +$17.85 | +$33.30 | +$33.29 |
| JUMP, sell +50% / -50% [Both] | 1443 | 1052 | -$9.60 | 1072 | -$22.01 | -$54.46 | +$11.42 | -$32.88 |
| JUMP, hold to end [Up] | 818 | 620 | -$45.96 | 585 | -$41.47 | -$147.08 | -$162.52 | -$210.71 |
| JUMP, hold to end [No] | 870 | 703 | +$3.28 | 621 | -$0.44 | +$32.06 | +$37.58 | +$10.00 |
| JUMP, hold to end [Both] | 1449 | 1159 | -$25.31 | 1077 | -$27.37 | -$79.17 | -$49.46 | -$109.63 |
| JUMP any second, sell when bid beats model [Up] | 1566 | 830 | -$54.10 | 1557 | -$86.96 | -$88.63 | -$115.31 | -$178.03 |
| JUMP any second, sell when bid beats model [No] | 1565 | 728 | -$6.71 | 1558 | -$46.36 | +$9.55 | -$36.65 | -$26.06 |
| JUMP any second, sell when bid beats model [Both] | 2243 | 1211 | -$44.90 | 2234 | -$85.59 | -$46.55 | -$131.52 | -$156.93 |
| stream copy: lock at 92%+ | 2010 | 1851 | -$17.54 | 1998 | -$20.57 |  | -$58.80 | -$83.43 |
| stream copy: 92%+ or call at 1:00 | 2356 | 2093 | -$30.39 | 2337 | -$34.86 |  | -$79.74 | -$131.88 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 464 | 435 | +$1.20 | 372 | +$0.50 |  | -$5.11 | +$3.91 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 463 | 332 | +$1.48 | 371 | +$1.42 |  | -$4.88 | +$3.35 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 463 | 385 | +$2.74 | 371 | +$0.89 |  | +$5.47 | +$10.79 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 463 | 431 | +$0.45 | 371 | -$0.47 |  | -$9.97 | -$0.27 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 463 | 401 | +$6.37 | 371 | +$3.39 |  | +$18.94 | +$28.64 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 463 | 421 | +$4.26 | 371 | +$1.50 |  | +$8.53 | +$18.07 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 463 | 434 | +$1.63 | 371 | +$0.83 |  | -$3.31 | +$6.08 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 463 | 332 | +$1.45 | 371 | +$1.42 |  | -$5.04 | +$3.19 |
| SL 5m, 3 min left, fav 90-97c, no stop | 359 | 342 | +$8.86 | 313 | +$8.88 |  | +$38.31 | +$42.56 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 355 | 245 | +$0.81 | 311 | +$0.81 |  | +$0.24 | +$2.51 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 355 | 289 | +$2.94 | 311 | +$2.42 |  | -$0.02 | +$11.53 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 355 | 335 | +$7.51 | 311 | +$8.68 |  | +$33.48 | +$36.29 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 355 | 281 | +$3.38 | 311 | +$3.27 |  | +$7.21 | +$13.91 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 355 | 314 | +$4.02 | 311 | +$5.24 |  | +$5.07 | +$16.76 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 355 | 337 | +$8.42 | 311 | +$8.36 |  | +$35.28 | +$40.26 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 355 | 245 | +$0.81 | 311 | +$0.81 |  | +$0.24 | +$2.51 |
| SL 15m, 3 min left, fav 90-97c, no stop | 134 | 123 | -$2.12 | 114 | -$2.64 |  | -$13.43 | -$11.13 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 134 | 94 | +$0.80 | 114 | -$0.38 |  | +$0.63 | +$1.68 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 134 | 107 | -$0.25 | 114 | -$1.38 |  | -$0.14 | -$2.37 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 134 | 123 | +$0.15 | 114 | -$0.45 |  | -$2.41 | +$0.12 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 134 | 104 | -$0.96 | 114 | -$1.80 |  | -$6.98 | -$7.04 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 134 | 115 | -$1.39 | 114 | -$2.08 |  | -$5.16 | -$7.48 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 134 | 123 | -$1.03 | 114 | -$1.66 |  | -$8.01 | -$5.70 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 134 | 94 | +$0.80 | 114 | -$0.38 |  | +$0.63 | +$1.68 |
| SL 15m, 5 min left, fav 90-97c, no stop | 145 | 138 | +$2.68 | 133 | +$2.69 |  | +$7.15 | +$12.10 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 144 | 99 | +$1.22 | 132 | +$0.35 |  | +$4.25 | +$4.69 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 144 | 120 | +$2.07 | 132 | +$2.02 |  | +$6.57 | +$10.88 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 144 | 135 | +$2.29 | 132 | +$2.23 |  | +$4.51 | +$9.98 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 144 | 115 | +$2.14 | 132 | +$2.19 |  | +$5.61 | +$9.50 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 144 | 130 | +$3.14 | 132 | +$2.72 |  | +$8.82 | +$13.89 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 144 | 135 | +$2.24 | 132 | +$2.10 |  | +$4.17 | +$9.72 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 144 | 99 | +$1.22 | 132 | +$0.35 |  | +$4.25 | +$4.69 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 4611 | 2240 | -$440.58 |
| rest: favorite 70-90c | 2530 | 1780 | -$152.04 |
| rest: 3c under model | 4514 | 2142 | -$438.13 |
| rest: 15m at best bid | 1584 | 791 | -$77.12 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 19542 | $94739.00 | -$7359.00 | 81620 | 101c |
| pair bot: bid and 2c under | 32488 | $160862.30 | -$12502.30 | 140580 | 103c |
| pair bot: tight balance | 16027 | $80907.50 | -$5927.50 | 71190 | 104c |
| pair bot: all window, no balancing | 102410 | $442754.00 | -$39074.00 | 391130 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 14 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$8.88 | 175 | +$2.31 | 138 | +$6.57 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$8.68 | 174 | +$1.52 | 137 | +$7.17 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$8.54 | 127 | +$5.53 | 111 | +$3.01 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$8.36 | 174 | +$1.72 | 137 | +$6.65 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$5.24 | 174 | -$0.32 | 137 | +$5.56 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$3.76 | 17 | +$0.99 | 23 | +$2.77 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.39 | 172 | +$2.11 | 199 | +$1.28 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$3.27 | 174 | +$1.08 | 137 | +$2.19 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.72 | 67 | +$0.20 | 65 | +$2.52 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$2.69 | 68 | -$0.47 | 65 | +$3.16 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$2.42 | 174 | +$0.67 | 137 | +$1.75 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$2.23 | 67 | -$0.93 | 65 | +$3.16 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.19 | 67 | +$0.01 | 65 | +$2.18 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.10 | 67 | -$1.06 | 65 | +$3.16 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$2.02 | 67 | -$0.40 | 65 | +$2.42 | watch: only one half is positive |
| 5m underdog, 2 min left, 25-40c | +$1.88 | 63 | +$9.97 | 56 | -$8.09 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$1.50 | 172 | +$0.86 | 199 | +$0.64 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.42 | 172 | +$0.71 | 199 | +$0.72 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.42 | 172 | +$0.71 | 199 | +$0.72 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.19 | 18 | +$1.36 | 16 | -$0.17 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.89 | 172 | +$0.35 | 199 | +$0.54 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.83 | 172 | -$2.22 | 199 | +$3.05 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.81 | 174 | +$0.90 | 137 | -$0.08 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.81 | 174 | +$0.90 | 137 | -$0.08 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$0.50 | 172 | -$2.57 | 200 | +$3.07 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.35 | 67 | -$0.22 | 65 | +$0.58 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.35 | 67 | -$0.22 | 65 | +$0.58 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.01 | 32 | +$2.70 | 35 | -$2.69 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.38 | 45 | +$1.07 | 69 | -$1.45 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.38 | 45 | +$1.07 | 69 | -$1.45 | losing |
| JUMP, hold to end [No] | -$0.44 | 296 | -$1.51 | 325 | +$1.07 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.45 | 45 | +$2.50 | 69 | -$2.95 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$0.47 | 172 | -$1.94 | 199 | +$1.47 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$1.38 | 45 | +$0.96 | 69 | -$2.34 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.47 | 27 | +$2.22 | 23 | -$3.69 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.66 | 45 | +$2.43 | 69 | -$4.09 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.80 | 45 | +$0.96 | 69 | -$2.76 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.08 | 45 | +$1.57 | 69 | -$3.65 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.64 | 45 | +$2.39 | 69 | -$5.04 | losing |
| JUMP, sell +50% / -50% [No] | -$2.77 | 295 | -$7.36 | 324 | +$4.60 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$3.65 | 54 | -$2.24 | 52 | -$1.41 | losing |
| JUMP, sell when bid beats model [No] | -$5.02 | 295 | -$5.05 | 324 | +$0.03 | losing |
| near close underdog 5m | -$6.40 | 4 | -$4.27 | 2 | -$2.13 | unproven: under 30 trades |
| 15m momentum, 11 min left | -$7.11 | 256 | +$5.22 | 249 | -$12.34 | losing |
| stream copy: lock at 92%+ | -$20.57 | 1022 | -$20.44 | 976 | -$0.13 | losing |
| JUMP, sell +50% / -50% [Both] | -$22.01 | 518 | -$22.73 | 554 | +$0.72 | losing |
| JUMP, sell when bid beats model [Both] | -$24.34 | 518 | -$19.74 | 554 | -$4.60 | losing |
| 15m fade, 1 min left | -$27.05 | 17 | -$9.83 | 27 | -$17.22 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$27.18 | 46 | -$22.81 | 51 | -$4.36 | losing |
| JUMP, hold to end [Both] | -$27.37 | 519 | -$18.97 | 558 | -$8.40 | losing |
| JUMP, sell when bid beats model [Up] | -$29.85 | 289 | -$20.84 | 292 | -$9.01 | losing |
| JUMP, sell +50% / -50% [Up] | -$30.27 | 289 | -$20.54 | 292 | -$9.73 | losing |
| stream copy: 92%+ or call at 1:00 | -$34.86 | 1176 | -$22.43 | 1161 | -$12.43 | losing |
| JUMP, hold to end [Up] | -$41.47 | 289 | -$23.39 | 296 | -$18.08 | losing |
| JUMP any second, sell when bid beats model [No] | -$46.36 | 789 | -$20.03 | 769 | -$26.33 | losing |
| JUMP any second, sell when bid beats model [Both] | -$85.59 | 1119 | -$46.09 | 1115 | -$39.50 | losing |
| JUMP any second, sell when bid beats model [Up] | -$86.96 | 783 | -$47.78 | 774 | -$39.18 | losing |
| 5m buy the 15c dip, sell +10% | -$337.98 | 928 | -$188.03 | 921 | -$149.95 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 472 | 315 | +$20.45 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 349 | 237 | +$11.72 | -$18.76 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 465 | 314 | +$22.44 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 342 | 237 | +$16.66 | -$17.71 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 436 | 310 | +$34.65 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 325 | 234 | +$25.03 | -$12.52 | -$1.62 |
