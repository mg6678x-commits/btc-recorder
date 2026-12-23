# Paper results

Updated 2026-12-23 20:03 UTC. 3717 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 10 | 0 | -$10.20 | 7 | -$7.46 |  | -$10.20 | -$10.20 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 91 | 85 | +$1.17 | 75 | +$0.76 |  | +$5.98 | +$5.32 |
| 15m, 3 min left, 90-95c, BTC $50+ | 69 | 63 | -$0.78 | 54 | -$1.08 |  | +$1.12 | -$4.24 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 54 | 51 | +$3.57 | 38 | +$1.81 |  | +$15.65 | +$16.26 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 182 | 120 | -$4.31 | 122 | -$8.11 |  | -$22.83 | -$24.25 |
| 5m underdog, 2 min left, 25-40c | 227 | 68 | +$2.98 | 144 | -$8.11 |  | -$0.10 | +$28.55 |
| 5m volatility gap 3 sigma, 4 min left | 59 | 56 | +$3.97 | 45 | +$3.32 |  | +$19.89 | +$22.36 |
| 15m momentum, 11 min left | 708 | 438 | +$16.95 | 591 | +$0.72 |  | +$20.72 | +$41.90 |
| 15m fade, 1 min left | 71 | 30 | -$28.85 | 52 | -$30.98 |  | -$54.56 | -$83.42 |
| 15m BTC-only model, 2 min left, 12c edge | 158 | 41 | -$31.69 | 117 | -$35.48 |  | -$53.19 | -$69.56 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 337 | 302 | +$15.00 | 264 | +$9.58 |  | +$54.37 | +$73.41 |
| 5m buy the 15c dip, sell +10% | 2537 | 1855 | -$272.56 | 2166 | -$373.90 |  | -$768.44 | -$1167.18 |
| JUMP, sell when bid beats model [Up] | 960 | 645 | -$26.29 | 667 | -$26.46 | -$75.20 | -$82.29 | -$114.27 |
| JUMP, sell when bid beats model [No] | 994 | 630 | +$2.64 | 714 | -$12.01 | +$20.28 | +$17.87 | +$21.31 |
| JUMP, sell when bid beats model [Both] | 1684 | 1113 | -$23.75 | 1240 | -$28.20 | -$52.13 | -$82.63 | -$99.60 |
| JUMP, sell +50% / -50% [Up] | 960 | 679 | -$16.17 | 667 | -$27.80 | -$65.94 | -$23.39 | -$56.19 |
| JUMP, sell +50% / -50% [No] | 994 | 733 | +$2.92 | 714 | -$8.37 | +$14.95 | +$32.45 | +$21.38 |
| JUMP, sell +50% / -50% [Both] | 1684 | 1233 | -$9.54 | 1240 | -$26.31 | -$45.28 | +$22.71 | -$28.95 |
| JUMP, hold to end [Up] | 966 | 745 | -$42.45 | 672 | -$40.51 | -$135.05 | -$167.49 | -$197.27 |
| JUMP, hold to end [No] | 1000 | 807 | +$3.93 | 717 | -$1.52 | +$37.91 | +$47.98 | +$16.05 |
| JUMP, hold to end [Both] | 1693 | 1361 | -$23.16 | 1247 | -$31.62 | -$68.83 | -$39.12 | -$95.17 |
| JUMP any second, sell when bid beats model [Up] | 1837 | 1002 | -$32.34 | 1828 | -$71.17 | -$58.54 | -$68.39 | -$99.06 |
| JUMP any second, sell when bid beats model [No] | 1828 | 840 | -$19.65 | 1817 | -$65.05 | -$5.30 | -$59.02 | -$60.27 |
| JUMP any second, sell when bid beats model [Both] | 2631 | 1429 | -$42.40 | 2620 | -$88.44 | -$41.76 | -$137.23 | -$157.84 |
| stream copy: lock at 92%+ | 2357 | 2178 | -$11.17 | 2344 | -$15.18 |  | -$29.65 | -$51.24 |
| stream copy: 92%+ or call at 1:00 | 2765 | 2469 | -$21.78 | 2740 | -$21.69 |  | -$43.54 | -$90.19 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 542 | 508 | +$1.28 | 434 | +$0.89 |  | -$5.74 | +$4.03 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 540 | 389 | +$2.13 | 432 | +$2.14 |  | -$3.45 | +$6.31 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 540 | 447 | +$2.62 | 432 | +$0.79 |  | +$5.41 | +$10.29 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 540 | 503 | +$0.63 | 432 | -$0.06 |  | -$10.35 | +$0.33 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 540 | 465 | +$6.33 | 432 | +$3.01 |  | +$19.54 | +$28.48 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 540 | 488 | +$3.78 | 432 | +$1.74 |  | +$7.06 | +$16.81 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 540 | 506 | +$1.67 | 432 | +$1.15 |  | -$4.20 | +$5.94 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 540 | 389 | +$2.10 | 432 | +$2.14 |  | -$3.62 | +$6.15 |
| SL 5m, 3 min left, fav 90-97c, no stop | 419 | 401 | +$12.31 | 364 | +$11.84 |  | +$54.56 | +$59.65 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 415 | 290 | +$2.10 | 362 | +$1.90 |  | +$3.80 | +$7.88 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 415 | 344 | +$5.76 | 362 | +$4.82 |  | +$13.63 | +$25.37 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 415 | 394 | +$11.06 | 362 | +$11.73 |  | +$50.30 | +$53.95 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 415 | 336 | +$6.31 | 362 | +$5.78 |  | +$20.32 | +$28.38 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 415 | 373 | +$8.11 | 362 | +$8.84 |  | +$24.34 | +$37.05 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 415 | 396 | +$11.86 | 362 | +$11.33 |  | +$51.53 | +$57.35 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 415 | 290 | +$2.10 | 362 | +$1.90 |  | +$3.80 | +$7.88 |
| SL 15m, 3 min left, fav 90-97c, no stop | 152 | 140 | -$1.99 | 129 | -$2.56 |  | -$13.57 | -$10.62 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 152 | 105 | +$0.81 | 129 | -$0.06 |  | -$0.14 | +$1.20 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 152 | 122 | +$0.00 | 129 | -$1.29 |  | -$0.17 | -$1.41 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 152 | 140 | +$0.39 | 129 | -$0.30 |  | -$1.99 | +$1.19 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 152 | 119 | -$0.77 | 129 | -$1.75 |  | -$7.19 | -$6.40 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 152 | 130 | -$1.95 | 129 | -$2.58 |  | -$8.39 | -$10.59 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 152 | 140 | -$0.91 | 129 | -$1.58 |  | -$8.14 | -$5.19 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 152 | 105 | +$0.81 | 129 | -$0.06 |  | -$0.14 | +$1.20 |
| SL 15m, 5 min left, fav 90-97c, no stop | 172 | 164 | +$3.54 | 156 | +$3.10 |  | +$10.78 | +$16.33 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 171 | 120 | +$1.91 | 155 | +$0.60 |  | +$5.24 | +$7.65 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 171 | 142 | +$2.21 | 155 | +$1.63 |  | +$5.80 | +$11.39 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 171 | 160 | +$3.01 | 155 | +$2.45 |  | +$6.88 | +$13.40 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 171 | 136 | +$1.98 | 155 | +$1.58 |  | +$4.05 | +$8.44 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 171 | 154 | +$3.39 | 155 | +$2.53 |  | +$10.73 | +$15.27 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 171 | 160 | +$2.87 | 155 | +$1.98 |  | +$6.09 | +$12.70 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 171 | 120 | +$1.91 | 155 | +$0.60 |  | +$5.24 | +$7.65 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 5421 | 2640 | -$475.01 |
| rest: favorite 70-90c | 2979 | 2098 | -$177.76 |
| rest: 3c under model | 5309 | 2527 | -$473.68 |
| rest: 15m at best bid | 1860 | 929 | -$84.08 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 23022 | $111667.70 | -$8637.70 | 96180 | 101c |
| pair bot: bid and 2c under | 38342 | $189973.50 | -$14733.50 | 166300 | 103c |
| pair bot: tight balance | 18850 | $95229.30 | -$6969.30 | 83780 | 104c |
| pair bot: all window, no balancing | 120635 | $521541.40 | -$46441.40 | 460690 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 18 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$11.84 | 207 | +$3.54 | 157 | +$8.29 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$11.73 | 206 | +$3.17 | 156 | +$8.56 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$11.33 | 206 | +$2.98 | 156 | +$8.35 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$9.58 | 153 | +$5.81 | 111 | +$3.76 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.84 | 206 | +$1.38 | 156 | +$7.45 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$5.78 | 206 | +$1.78 | 156 | +$4.01 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$4.82 | 206 | +$1.34 | 156 | +$3.48 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.32 | 24 | +$1.71 | 21 | +$1.61 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$3.10 | 77 | +$0.11 | 79 | +$2.99 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.01 | 201 | +$3.47 | 231 | -$0.47 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.53 | 76 | +$0.78 | 79 | +$1.74 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$2.45 | 76 | -$0.35 | 79 | +$2.80 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$2.14 | 201 | +$1.68 | 231 | +$0.46 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$2.14 | 201 | +$1.68 | 231 | +$0.46 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.98 | 76 | -$0.48 | 79 | +$2.46 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.90 | 206 | +$0.58 | 156 | +$1.32 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.90 | 206 | +$0.58 | 156 | +$1.32 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.81 | 23 | -$0.29 | 15 | +$2.11 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$1.74 | 201 | +$2.92 | 231 | -$1.18 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.63 | 76 | -$0.14 | 79 | +$1.77 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.58 | 76 | +$0.21 | 79 | +$1.37 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.15 | 201 | +$0.21 | 231 | +$0.95 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$0.89 | 202 | -$0.11 | 232 | +$1.00 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.79 | 201 | +$1.28 | 231 | -$0.49 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.76 | 38 | +$3.18 | 37 | -$2.42 | watch: only one half is positive |
| 15m momentum, 11 min left | +$0.72 | 299 | -$8.54 | 292 | +$9.26 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.60 | 76 | +$0.20 | 79 | +$0.40 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.60 | 76 | +$0.20 | 79 | +$0.40 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.06 | 57 | +$0.75 | 72 | -$0.81 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.06 | 57 | +$0.75 | 72 | -$0.81 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$0.06 | 201 | +$0.48 | 231 | -$0.54 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.30 | 57 | +$0.42 | 72 | -$0.72 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.08 | 32 | +$2.60 | 22 | -$3.68 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$1.29 | 57 | -$0.42 | 72 | -$0.88 | losing |
| JUMP, hold to end [No] | -$1.52 | 346 | -$0.05 | 371 | -$1.47 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.58 | 57 | +$0.18 | 72 | -$1.76 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.75 | 57 | -$0.88 | 72 | -$0.87 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.56 | 57 | -$0.00 | 72 | -$2.55 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.58 | 57 | -$0.57 | 72 | -$2.01 | losing |
| near close underdog 5m | -$7.46 | 4 | -$4.27 | 3 | -$3.20 | unproven: under 30 trades |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$8.11 | 57 | -$3.74 | 65 | -$4.37 | losing |
| 5m underdog, 2 min left, 25-40c | -$8.11 | 73 | +$6.89 | 71 | -$15.00 | losing |
| JUMP, sell +50% / -50% [No] | -$8.37 | 345 | -$6.82 | 369 | -$1.54 | losing |
| JUMP, sell when bid beats model [No] | -$12.01 | 345 | -$3.62 | 369 | -$8.39 | losing |
| stream copy: lock at 92%+ | -$15.18 | 1202 | -$11.56 | 1142 | -$3.61 | losing |
| stream copy: 92%+ or call at 1:00 | -$21.69 | 1379 | -$13.21 | 1361 | -$8.47 | losing |
| JUMP, sell +50% / -50% [Both] | -$26.31 | 602 | -$23.33 | 638 | -$2.98 | losing |
| JUMP, sell when bid beats model [Up] | -$26.46 | 332 | -$23.29 | 335 | -$3.16 | losing |
| JUMP, sell +50% / -50% [Up] | -$27.80 | 332 | -$23.57 | 335 | -$4.23 | losing |
| JUMP, sell when bid beats model [Both] | -$28.20 | 602 | -$19.01 | 638 | -$9.19 | losing |
| 15m fade, 1 min left | -$30.98 | 22 | -$15.16 | 30 | -$15.82 | losing |
| JUMP, hold to end [Both] | -$31.62 | 603 | -$18.15 | 644 | -$13.47 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$35.48 | 51 | -$22.28 | 66 | -$13.21 | losing |
| JUMP, hold to end [Up] | -$40.51 | 332 | -$26.12 | 340 | -$14.39 | losing |
| JUMP any second, sell when bid beats model [No] | -$65.05 | 918 | -$21.77 | 899 | -$43.27 | losing |
| JUMP any second, sell when bid beats model [Up] | -$71.17 | 916 | -$47.69 | 912 | -$23.48 | losing |
| JUMP any second, sell when bid beats model [Both] | -$88.44 | 1311 | -$45.23 | 1309 | -$43.21 | losing |
| 5m buy the 15c dip, sell +10% | -$373.90 | 1074 | -$212.69 | 1092 | -$161.21 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 545 | 358 | +$20.94 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 399 | 264 | +$2.57 | -$19.04 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 535 | 355 | +$20.61 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 392 | 264 | +$7.51 | -$20.65 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 497 | 350 | +$38.88 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 365 | 259 | +$20.72 | -$12.52 | -$1.62 |
