# Paper results

Updated 2026-12-22 17:55 UTC. 3298 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 85 | 79 | +$0.64 | 69 | +$0.27 |  | +$3.34 | +$2.68 |
| 15m, 3 min left, 90-95c, BTC $50+ | 67 | 61 | -$0.93 | 52 | -$1.21 |  | +$0.38 | -$4.97 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 49 | 46 | +$2.79 | 35 | +$1.31 |  | +$11.78 | +$12.39 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 160 | 106 | -$3.09 | 106 | -$3.65 |  | -$20.17 | -$17.57 |
| 5m underdog, 2 min left, 25-40c | 202 | 60 | +$2.93 | 129 | -$2.97 |  | +$5.54 | +$30.72 |
| 5m volatility gap 3 sigma, 4 min left | 56 | 53 | +$3.26 | 43 | +$3.09 |  | +$16.37 | +$18.79 |
| 15m momentum, 11 min left | 626 | 383 | +$4.72 | 527 | -$11.58 |  | +$5.05 | +$1.68 |
| 15m fade, 1 min left | 65 | 28 | -$25.21 | 46 | -$27.05 |  | -$48.88 | -$68.44 |
| 15m BTC-only model, 2 min left, 12c edge | 142 | 39 | -$18.51 | 103 | -$24.06 |  | -$37.97 | -$53.33 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 308 | 275 | +$12.77 | 242 | +$8.33 |  | +$45.70 | +$62.55 |
| 5m buy the 15c dip, sell +10% | 2253 | 1649 | -$247.10 | 1924 | -$345.86 |  | -$701.91 | -$1045.69 |
| JUMP, sell when bid beats model [Up] | 847 | 557 | -$30.37 | 598 | -$30.05 | -$92.90 | -$93.76 | -$131.49 |
| JUMP, sell when bid beats model [No] | 899 | 571 | +$6.11 | 643 | -$8.25 | +$24.62 | +$23.85 | +$35.96 |
| JUMP, sell when bid beats model [Both] | 1502 | 984 | -$23.27 | 1109 | -$27.17 | -$61.17 | -$81.06 | -$94.37 |
| JUMP, sell +50% / -50% [Up] | 847 | 588 | -$21.01 | 598 | -$30.89 | -$82.91 | -$35.29 | -$78.73 |
| JUMP, sell +50% / -50% [No] | 899 | 667 | +$7.26 | 643 | -$3.29 | +$21.08 | +$36.41 | +$36.21 |
| JUMP, sell +50% / -50% [Both] | 1502 | 1096 | -$8.08 | 1109 | -$23.36 | -$50.42 | +$21.22 | -$25.75 |
| JUMP, hold to end [Up] | 852 | 648 | -$46.00 | 602 | -$44.14 | -$146.88 | -$169.46 | -$212.33 |
| JUMP, hold to end [No] | 904 | 731 | +$5.46 | 646 | +$1.35 | +$36.09 | +$53.12 | +$21.79 |
| JUMP, hold to end [Both] | 1509 | 1208 | -$24.03 | 1115 | -$29.01 | -$78.85 | -$45.19 | -$104.01 |
| JUMP any second, sell when bid beats model [Up] | 1632 | 869 | -$51.51 | 1623 | -$85.80 | -$83.19 | -$109.67 | -$171.41 |
| JUMP any second, sell when bid beats model [No] | 1628 | 754 | -$10.09 | 1620 | -$52.42 | +$4.88 | -$44.07 | -$36.80 |
| JUMP any second, sell when bid beats model [Both] | 2336 | 1261 | -$47.05 | 2326 | -$89.86 | -$45.74 | -$136.88 | -$163.07 |
| stream copy: lock at 92%+ | 2091 | 1925 | -$18.28 | 2079 | -$21.63 |  | -$58.28 | -$85.79 |
| stream copy: 92%+ or call at 1:00 | 2452 | 2181 | -$28.93 | 2432 | -$31.24 |  | -$69.27 | -$123.37 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 480 | 450 | +$1.44 | 388 | +$0.88 |  | -$4.73 | +$5.02 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 478 | 343 | +$1.78 | 386 | +$1.69 |  | -$5.52 | +$4.59 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 478 | 397 | +$2.96 | 386 | +$1.08 |  | +$5.42 | +$11.67 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 478 | 445 | +$0.66 | 386 | -$0.16 |  | -$9.79 | +$0.65 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 478 | 413 | +$6.10 | 386 | +$3.25 |  | +$16.75 | +$27.13 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 478 | 433 | +$4.00 | 386 | +$1.35 |  | +$6.35 | +$16.56 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 478 | 448 | +$1.83 | 386 | +$1.14 |  | -$3.19 | +$6.94 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 478 | 343 | +$1.75 | 386 | +$1.69 |  | -$5.69 | +$4.43 |
| SL 5m, 3 min left, fav 90-97c, no stop | 367 | 350 | +$9.44 | 321 | +$9.49 |  | +$41.21 | +$45.46 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 363 | 252 | +$1.19 | 319 | +$1.22 |  | +$1.28 | +$4.29 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 363 | 297 | +$3.52 | 319 | +$3.03 |  | +$2.70 | +$14.43 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 363 | 343 | +$8.09 | 319 | +$9.29 |  | +$36.39 | +$39.20 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 363 | 289 | +$3.96 | 319 | +$3.88 |  | +$9.92 | +$16.82 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 363 | 322 | +$4.60 | 319 | +$5.85 |  | +$7.79 | +$19.66 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 363 | 345 | +$9.00 | 319 | +$8.98 |  | +$38.19 | +$43.16 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 363 | 252 | +$1.19 | 319 | +$1.22 |  | +$1.28 | +$4.29 |
| SL 15m, 3 min left, fav 90-97c, no stop | 139 | 127 | -$2.82 | 118 | -$3.29 |  | -$17.42 | -$14.75 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 139 | 97 | +$0.83 | 118 | -$0.17 |  | +$0.36 | +$1.61 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 139 | 111 | -$0.28 | 118 | -$1.39 |  | -$0.76 | -$2.63 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 139 | 127 | -$0.44 | 118 | -$1.03 |  | -$5.84 | -$2.94 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 139 | 108 | -$1.06 | 118 | -$1.90 |  | -$7.97 | -$7.67 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 139 | 119 | -$1.58 | 118 | -$2.16 |  | -$6.63 | -$8.58 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 139 | 127 | -$1.73 | 118 | -$2.30 |  | -$11.99 | -$9.32 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 139 | 97 | +$0.83 | 118 | -$0.17 |  | +$0.36 | +$1.61 |
| SL 15m, 5 min left, fav 90-97c, no stop | 150 | 143 | +$3.06 | 137 | +$2.96 |  | +$9.02 | +$13.97 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 149 | 103 | +$1.40 | 136 | +$0.42 |  | +$4.24 | +$5.44 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 149 | 124 | +$2.11 | 136 | +$1.98 |  | +$6.03 | +$10.97 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 149 | 140 | +$2.66 | 136 | +$2.50 |  | +$6.38 | +$11.86 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 149 | 119 | +$2.21 | 136 | +$2.13 |  | +$5.18 | +$9.69 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 149 | 135 | +$3.52 | 136 | +$2.98 |  | +$10.70 | +$15.76 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 149 | 140 | +$2.61 | 136 | +$2.37 |  | +$6.04 | +$11.60 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 149 | 103 | +$1.40 | 136 | +$0.42 |  | +$4.24 | +$5.44 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 4802 | 2335 | -$432.99 |
| rest: favorite 70-90c | 2645 | 1857 | -$164.66 |
| rest: 3c under model | 4702 | 2234 | -$432.41 |
| rest: 15m at best bid | 1650 | 824 | -$79.23 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 20398 | $99015.00 | -$7715.00 | 85290 | 101c |
| pair bot: bid and 2c under | 33973 | $168350.20 | -$13090.20 | 147140 | 103c |
| pair bot: tight balance | 16760 | $84681.50 | -$6181.50 | 74500 | 104c |
| pair bot: all window, no balancing | 107049 | $463078.50 | -$41308.50 | 408940 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 17 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$9.49 | 182 | +$2.92 | 139 | +$6.57 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$9.29 | 181 | +$2.13 | 138 | +$7.17 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$8.98 | 181 | +$2.33 | 138 | +$6.65 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$8.33 | 134 | +$5.65 | 108 | +$2.67 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$5.85 | 181 | +$0.29 | 138 | +$5.56 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$3.88 | 181 | +$1.47 | 138 | +$2.42 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.25 | 176 | +$2.78 | 210 | +$0.46 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.09 | 17 | +$0.99 | 26 | +$2.09 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$3.03 | 181 | +$0.86 | 138 | +$2.17 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.98 | 68 | +$0.24 | 68 | +$2.75 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$2.96 | 69 | -$0.43 | 68 | +$3.39 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$2.50 | 68 | -$0.89 | 68 | +$3.39 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.37 | 68 | -$1.02 | 68 | +$3.39 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.13 | 68 | +$0.05 | 68 | +$2.08 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.98 | 68 | -$0.36 | 68 | +$2.34 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.69 | 176 | +$1.38 | 210 | +$0.31 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.69 | 176 | +$1.38 | 210 | +$0.31 | holding up |
| JUMP, hold to end [No] | +$1.35 | 313 | -$2.19 | 333 | +$3.54 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$1.35 | 176 | +$1.53 | 210 | -$0.18 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.31 | 20 | +$0.48 | 15 | +$0.83 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.22 | 181 | +$1.00 | 138 | +$0.23 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.22 | 181 | +$1.00 | 138 | +$0.23 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.14 | 176 | -$1.54 | 210 | +$2.69 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.08 | 176 | +$1.02 | 210 | +$0.06 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$0.88 | 176 | -$1.90 | 212 | +$2.78 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.42 | 68 | -$0.18 | 68 | +$0.60 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.42 | 68 | -$0.18 | 68 | +$0.60 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.27 | 33 | +$2.80 | 36 | -$2.53 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$0.16 | 176 | -$1.27 | 210 | +$1.11 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.17 | 48 | +$0.88 | 70 | -$1.05 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.17 | 48 | +$0.88 | 70 | -$1.05 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$1.03 | 48 | +$1.71 | 70 | -$2.73 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.21 | 27 | +$2.22 | 25 | -$3.44 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$1.39 | 48 | +$0.16 | 70 | -$1.55 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.90 | 48 | +$0.19 | 70 | -$2.09 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.16 | 48 | +$0.52 | 70 | -$2.67 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.30 | 48 | +$1.58 | 70 | -$3.88 | losing |
| 5m underdog, 2 min left, 25-40c | -$2.97 | 67 | +$5.78 | 62 | -$8.75 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.29 | 48 | +$1.53 | 70 | -$4.82 | losing |
| JUMP, sell +50% / -50% [No] | -$3.29 | 312 | -$7.85 | 331 | +$4.56 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$3.65 | 57 | -$3.74 | 49 | +$0.08 | losing |
| near close underdog 5m | -$6.40 | 4 | -$4.27 | 2 | -$2.13 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$8.25 | 312 | -$4.45 | 331 | -$3.79 | losing |
| 15m momentum, 11 min left | -$11.58 | 269 | +$5.51 | 258 | -$17.09 | losing |
| stream copy: lock at 92%+ | -$21.63 | 1061 | -$19.43 | 1018 | -$2.20 | losing |
| JUMP, sell +50% / -50% [Both] | -$23.36 | 543 | -$23.15 | 566 | -$0.21 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$24.06 | 48 | -$20.93 | 55 | -$3.13 | losing |
| 15m fade, 1 min left | -$27.05 | 20 | -$13.03 | 26 | -$14.02 | losing |
| JUMP, sell when bid beats model [Both] | -$27.17 | 543 | -$19.38 | 566 | -$7.79 | losing |
| JUMP, hold to end [Both] | -$29.01 | 544 | -$17.64 | 571 | -$11.37 | losing |
| JUMP, sell when bid beats model [Up] | -$30.05 | 300 | -$21.57 | 298 | -$8.49 | losing |
| JUMP, sell +50% / -50% [Up] | -$30.89 | 300 | -$21.06 | 298 | -$9.83 | losing |
| stream copy: 92%+ or call at 1:00 | -$31.24 | 1225 | -$19.68 | 1207 | -$11.56 | losing |
| JUMP, hold to end [Up] | -$44.14 | 300 | -$21.63 | 302 | -$22.50 | losing |
| JUMP any second, sell when bid beats model [No] | -$52.42 | 824 | -$20.96 | 796 | -$31.46 | losing |
| JUMP any second, sell when bid beats model [Up] | -$85.80 | 815 | -$46.02 | 808 | -$39.78 | losing |
| JUMP any second, sell when bid beats model [Both] | -$89.86 | 1166 | -$46.78 | 1160 | -$43.07 | losing |
| 5m buy the 15c dip, sell +10% | -$345.86 | 964 | -$195.36 | 960 | -$150.50 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 492 | 324 | +$18.85 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 363 | 242 | +$6.65 | -$18.76 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 483 | 321 | +$17.51 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 356 | 242 | +$11.58 | -$17.71 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 447 | 316 | +$33.75 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 332 | 237 | +$21.66 | -$12.52 | -$1.62 |
