# Paper results

Updated 2026-12-25 06:14 UTC. 4263 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 11 | 0 | -$11.21 | 8 | -$8.53 |  | -$11.21 | -$11.21 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 107 | 100 | +$1.54 | 89 | +$0.96 |  | +$7.11 | +$7.13 |
| 15m, 3 min left, 90-95c, BTC $50+ | 80 | 73 | -$0.88 | 63 | -$1.33 |  | +$0.15 | -$4.80 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 65 | 60 | +$2.77 | 47 | +$0.70 |  | +$9.87 | +$11.90 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 206 | 138 | -$2.17 | 137 | -$5.70 |  | -$16.27 | -$15.35 |
| 5m underdog, 2 min left, 25-40c | 253 | 79 | +$10.74 | 160 | +$2.20 |  | +$12.42 | +$43.66 |
| 5m volatility gap 3 sigma, 4 min left | 73 | 70 | +$5.34 | 55 | +$4.36 |  | +$26.72 | +$29.19 |
| 15m momentum, 11 min left | 808 | 497 | +$6.59 | 682 | -$11.57 |  | -$10.54 | -$16.28 |
| 15m fade, 1 min left | 77 | 32 | -$31.54 | 57 | -$32.37 |  | -$59.21 | -$90.11 |
| 15m BTC-only model, 2 min left, 12c edge | 177 | 43 | -$45.42 | 135 | -$48.14 |  | -$65.97 | -$83.36 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 396 | 349 | +$12.15 | 311 | +$7.23 |  | +$42.48 | +$58.83 |
| 5m buy the 15c dip, sell +10% | 2917 | 2111 | -$343.52 | 2496 | -$468.40 |  | -$964.21 | -$1472.46 |
| JUMP, sell when bid beats model [Up] | 1122 | 767 | -$22.20 | 787 | -$21.52 | -$59.37 | -$76.87 | -$100.54 |
| JUMP, sell when bid beats model [No] | 1126 | 708 | +$2.25 | 817 | -$14.61 | +$19.52 | +$13.63 | +$25.34 |
| JUMP, sell when bid beats model [Both] | 1940 | 1292 | -$20.34 | 1441 | -$26.87 | -$40.43 | -$79.22 | -$92.49 |
| JUMP, sell +50% / -50% [Up] | 1122 | 804 | -$12.61 | 787 | -$25.64 | -$52.98 | -$18.13 | -$42.01 |
| JUMP, sell +50% / -50% [No] | 1126 | 827 | +$3.52 | 817 | -$7.79 | +$19.39 | +$30.91 | +$22.35 |
| JUMP, sell +50% / -50% [Both] | 1940 | 1428 | -$5.28 | 1441 | -$23.43 | -$34.59 | +$21.01 | -$18.23 |
| JUMP, hold to end [Up] | 1128 | 877 | -$44.22 | 792 | -$40.06 | -$129.45 | -$183.00 | -$204.36 |
| JUMP, hold to end [No] | 1132 | 906 | +$1.25 | 820 | -$0.74 | +$34.27 | +$40.07 | +$2.44 |
| JUMP, hold to end [Both] | 1949 | 1567 | -$27.58 | 1448 | -$35.65 | -$76.93 | -$65.14 | -$121.97 |
| JUMP any second, sell when bid beats model [Up] | 2110 | 1166 | -$29.16 | 2100 | -$71.38 | -$40.30 | -$86.53 | -$101.20 |
| JUMP any second, sell when bid beats model [No] | 2072 | 952 | -$25.06 | 2059 | -$78.69 | -$15.02 | -$78.78 | -$79.85 |
| JUMP any second, sell when bid beats model [Both] | 3017 | 1651 | -$41.41 | 3004 | -$94.92 | -$37.67 | -$157.48 | -$165.75 |
| stream copy: lock at 92%+ | 2719 | 2510 | -$15.76 | 2703 | -$21.15 |  | -$55.31 | -$75.59 |
| stream copy: 92%+ or call at 1:00 | 3175 | 2836 | -$25.22 | 3146 | -$26.01 |  | -$66.91 | -$109.52 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 598 | 561 | +$2.27 | 476 | +$2.99 |  | -$3.58 | +$8.72 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 596 | 425 | +$1.99 | 474 | +$1.70 |  | -$3.94 | +$5.06 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 596 | 496 | +$4.44 | 474 | +$2.16 |  | +$10.88 | +$18.94 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 596 | 556 | +$1.63 | 474 | +$2.04 |  | -$8.14 | +$5.07 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 596 | 512 | +$7.43 | 474 | +$4.77 |  | +$21.66 | +$33.30 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 596 | 540 | +$5.15 | 474 | +$3.29 |  | +$11.09 | +$23.36 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 596 | 559 | +$2.66 | 474 | +$3.25 |  | -$2.04 | +$10.63 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 596 | 425 | +$1.96 | 474 | +$1.70 |  | -$4.10 | +$4.90 |
| SL 5m, 3 min left, fav 90-97c, no stop | 489 | 465 | +$11.05 | 428 | +$10.96 |  | +$47.40 | +$52.78 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 485 | 346 | +$4.00 | 426 | +$3.59 |  | +$10.51 | +$16.60 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 485 | 406 | +$8.03 | 426 | +$6.47 |  | +$21.47 | +$36.04 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 485 | 458 | +$10.04 | 426 | +$11.03 |  | +$44.34 | +$48.28 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 485 | 397 | +$7.69 | 426 | +$6.63 |  | +$23.42 | +$34.50 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 485 | 435 | +$8.71 | 426 | +$9.33 |  | +$24.65 | +$39.36 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 485 | 460 | +$10.80 | 426 | +$10.64 |  | +$45.36 | +$51.47 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 485 | 346 | +$4.00 | 426 | +$3.59 |  | +$10.51 | +$16.60 |
| SL 15m, 3 min left, fav 90-97c, no stop | 179 | 166 | -$1.10 | 153 | -$1.25 |  | -$9.87 | -$6.24 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 179 | 126 | +$1.21 | 153 | +$1.38 |  | +$1.51 | +$3.15 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 179 | 145 | +$0.40 | 153 | -$0.13 |  | +$1.84 | +$0.68 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 179 | 166 | +$1.71 | 153 | +$1.66 |  | +$3.87 | +$7.72 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 179 | 142 | -$0.29 | 153 | -$0.55 |  | -$5.33 | -$4.00 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 179 | 155 | -$0.96 | 153 | -$1.06 |  | -$4.79 | -$5.76 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 179 | 166 | +$0.33 | 153 | -$0.01 |  | -$2.71 | +$0.92 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 179 | 126 | +$1.21 | 153 | +$1.38 |  | +$1.51 | +$3.15 |
| SL 15m, 5 min left, fav 90-97c, no stop | 201 | 193 | +$5.62 | 183 | +$5.03 |  | +$21.16 | +$26.72 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 200 | 142 | +$2.57 | 182 | +$1.09 |  | +$7.30 | +$10.61 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 200 | 167 | +$3.04 | 182 | +$2.14 |  | +$8.85 | +$15.28 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 200 | 189 | +$5.08 | 182 | +$4.39 |  | +$16.98 | +$23.79 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 200 | 160 | +$2.61 | 182 | +$2.09 |  | +$5.74 | +$11.22 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 200 | 179 | +$3.76 | 182 | +$3.14 |  | +$11.44 | +$16.91 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 200 | 189 | +$4.94 | 182 | +$3.91 |  | +$16.19 | +$23.09 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 200 | 142 | +$2.57 | 182 | +$1.09 |  | +$7.30 | +$10.61 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 6217 | 3026 | -$548.34 |
| rest: favorite 70-90c | 3379 | 2393 | -$184.08 |
| rest: 3c under model | 6077 | 2885 | -$559.68 |
| rest: 15m at best bid | 2132 | 1065 | -$102.56 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 26306 | $127456.80 | -$9866.80 | 109750 | 101c |
| pair bot: bid and 2c under | 43806 | $216612.00 | -$16562.00 | 189700 | 102c |
| pair bot: tight balance | 21559 | $108774.00 | -$7904.00 | 95730 | 104c |
| pair bot: all window, no balancing | 137605 | $593900.90 | -$53990.90 | 523490 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 27 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$11.03 | 235 | +$5.81 | 191 | +$5.22 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$10.96 | 236 | +$6.18 | 192 | +$4.78 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$10.64 | 235 | +$5.61 | 191 | +$5.02 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$9.33 | 235 | +$2.33 | 191 | +$7.01 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$7.23 | 177 | +$6.45 | 134 | +$0.77 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$6.63 | 235 | +$1.73 | 191 | +$4.91 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$6.47 | 235 | +$1.80 | 191 | +$4.67 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$5.03 | 93 | +$0.28 | 90 | +$4.75 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.77 | 236 | +$4.26 | 238 | +$0.51 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$4.39 | 92 | -$0.18 | 90 | +$4.56 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$4.36 | 28 | +$2.07 | 27 | +$2.29 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.91 | 92 | -$0.31 | 90 | +$4.22 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.59 | 235 | +$0.57 | 191 | +$3.02 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.59 | 235 | +$0.57 | 191 | +$3.02 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.29 | 236 | +$4.16 | 238 | -$0.87 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.25 | 236 | +$1.67 | 238 | +$1.58 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$3.14 | 92 | +$1.14 | 90 | +$2.00 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$2.99 | 237 | +$1.35 | 239 | +$1.63 | holding up |
| 5m underdog, 2 min left, 25-40c | +$2.20 | 80 | +$12.14 | 80 | -$9.94 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$2.16 | 236 | +$1.64 | 238 | +$0.52 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$2.14 | 92 | +$0.44 | 90 | +$1.70 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.09 | 92 | +$0.75 | 90 | +$1.34 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$2.04 | 236 | +$1.94 | 238 | +$0.10 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.70 | 236 | +$1.60 | 238 | +$0.10 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.70 | 236 | +$1.60 | 238 | +$0.10 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.66 | 68 | +$0.06 | 85 | +$1.60 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.38 | 68 | +$0.68 | 85 | +$0.70 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$1.38 | 68 | +$0.68 | 85 | +$0.70 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$1.09 | 92 | +$0.29 | 90 | +$0.80 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$1.09 | 92 | +$0.29 | 90 | +$0.80 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.96 | 41 | +$2.32 | 48 | -$1.36 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.70 | 30 | +$0.54 | 17 | +$0.16 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.01 | 68 | -$0.25 | 85 | +$0.25 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.13 | 68 | -$0.10 | 85 | -$0.03 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.55 | 68 | -$0.49 | 85 | -$0.06 | losing |
| JUMP, hold to end [No] | -$0.74 | 397 | -$0.97 | 423 | +$0.23 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.06 | 68 | -$0.36 | 85 | -$0.69 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.25 | 68 | -$0.51 | 85 | -$0.75 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.33 | 34 | +$1.67 | 29 | -$3.00 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$5.70 | 65 | -$2.24 | 72 | -$3.45 | losing |
| JUMP, sell +50% / -50% [No] | -$7.79 | 396 | -$5.71 | 421 | -$2.07 | losing |
| near close underdog 5m | -$8.53 | 4 | -$4.27 | 4 | -$4.26 | unproven: under 30 trades |
| 15m momentum, 11 min left | -$11.57 | 345 | -$11.46 | 337 | -$0.11 | losing |
| JUMP, sell when bid beats model [No] | -$14.61 | 396 | -$0.78 | 421 | -$13.83 | losing |
| stream copy: lock at 92%+ | -$21.15 | 1370 | -$12.72 | 1333 | -$8.43 | losing |
| JUMP, sell when bid beats model [Up] | -$21.52 | 390 | -$26.63 | 397 | +$5.11 | losing |
| JUMP, sell +50% / -50% [Both] | -$23.43 | 700 | -$23.57 | 741 | +$0.15 | losing |
| JUMP, sell +50% / -50% [Up] | -$25.64 | 390 | -$26.63 | 397 | +$0.99 | losing |
| stream copy: 92%+ or call at 1:00 | -$26.01 | 1575 | -$11.76 | 1571 | -$14.25 | losing |
| JUMP, sell when bid beats model [Both] | -$26.87 | 700 | -$20.67 | 741 | -$6.20 | losing |
| 15m fade, 1 min left | -$32.37 | 30 | -$21.17 | 27 | -$11.20 | losing |
| JUMP, hold to end [Both] | -$35.65 | 702 | -$26.03 | 746 | -$9.62 | losing |
| JUMP, hold to end [Up] | -$40.06 | 391 | -$34.57 | 401 | -$5.50 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$48.14 | 62 | -$18.37 | 73 | -$29.77 | losing |
| JUMP any second, sell when bid beats model [Up] | -$71.38 | 1059 | -$54.60 | 1041 | -$16.77 | losing |
| JUMP any second, sell when bid beats model [No] | -$78.69 | 1042 | -$20.79 | 1017 | -$57.90 | losing |
| JUMP any second, sell when bid beats model [Both] | -$94.92 | 1501 | -$50.15 | 1503 | -$44.78 | losing |
| 5m buy the 15c dip, sell +10% | -$468.40 | 1235 | -$225.55 | 1261 | -$242.85 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 628 | 415 | +$26.45 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 461 | 308 | +$11.29 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 618 | 412 | +$26.12 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 453 | 308 | +$17.28 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 580 | 407 | +$44.68 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 427 | 303 | +$29.73 | -$14.90 | -$1.62 |
