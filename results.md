# Paper results

Updated 2026-12-21 01:41 UTC. 2680 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 67 | 64 | +$2.44 | 53 | +$1.14 |  | +$9.81 | +$10.93 |
| 15m, 3 min left, 90-95c, BTC $50+ | 52 | 49 | +$1.10 | 39 | -$0.13 |  | +$8.30 | +$4.44 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 44 | 41 | +$2.11 | 31 | +$0.72 |  | +$8.35 | +$8.95 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 112 | 76 | +$1.36 | 76 | -$0.28 |  | -$4.59 | +$4.44 |
| 5m underdog, 2 min left, 25-40c | 157 | 48 | +$8.40 | 95 | +$3.93 |  | +$13.37 | +$39.44 |
| 5m volatility gap 3 sigma, 4 min left | 47 | 45 | +$3.07 | 36 | +$3.12 |  | +$16.63 | +$17.94 |
| 15m momentum, 11 min left | 514 | 312 | +$1.45 | 429 | -$13.50 |  | +$11.47 | -$3.92 |
| 15m fade, 1 min left | 52 | 21 | -$21.11 | 39 | -$25.44 |  | -$37.04 | -$51.51 |
| 15m BTC-only model, 2 min left, 12c edge | 113 | 28 | -$25.25 | 82 | -$34.28 |  | -$39.23 | -$51.56 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 265 | 237 | +$11.09 | 205 | +$6.36 |  | +$40.86 | +$54.90 |
| 5m buy the 15c dip, sell +10% | 1827 | 1320 | -$222.29 | 1565 | -$277.55 |  | -$610.23 | -$923.03 |
| JUMP, sell when bid beats model [Up] | 687 | 444 | -$32.59 | 489 | -$27.28 | -$91.47 | -$86.41 | -$130.14 |
| JUMP, sell when bid beats model [No] | 728 | 463 | +$6.27 | 519 | -$3.58 | +$20.22 | +$18.74 | +$37.18 |
| JUMP, sell when bid beats model [Both] | 1211 | 789 | -$21.92 | 899 | -$20.99 | -$60.19 | -$82.36 | -$86.64 |
| JUMP, sell +50% / -50% [Up] | 687 | 471 | -$21.37 | 489 | -$25.77 | -$74.72 | -$30.48 | -$75.24 |
| JUMP, sell +50% / -50% [No] | 728 | 537 | +$2.33 | 519 | -$2.00 | +$5.53 | +$26.13 | +$11.60 |
| JUMP, sell +50% / -50% [Both] | 1211 | 876 | -$13.58 | 899 | -$18.36 | -$59.48 | -$2.86 | -$50.36 |
| JUMP, hold to end [Up] | 691 | 524 | -$38.76 | 492 | -$32.32 | -$121.56 | -$123.86 | -$169.19 |
| JUMP, hold to end [No] | 731 | 587 | -$1.99 | 521 | -$2.26 | +$23.64 | +$21.65 | -$15.93 |
| JUMP, hold to end [Both] | 1216 | 972 | -$21.13 | 903 | -$23.58 | -$60.64 | -$47.83 | -$92.06 |
| JUMP any second, sell when bid beats model [Up] | 1328 | 704 | -$49.09 | 1321 | -$75.76 | -$81.04 | -$117.36 | -$186.44 |
| JUMP any second, sell when bid beats model [No] | 1323 | 615 | -$3.39 | 1316 | -$39.47 | +$10.06 | -$23.90 | -$12.81 |
| JUMP any second, sell when bid beats model [Both] | 1894 | 1023 | -$41.26 | 1886 | -$76.64 | -$48.25 | -$137.49 | -$166.37 |
| stream copy: lock at 92%+ | 1698 | 1568 | -$9.43 | 1688 | -$11.90 |  | -$27.17 | -$44.15 |
| stream copy: 92%+ or call at 1:00 | 1992 | 1774 | -$17.82 | 1975 | -$21.68 |  | -$26.05 | -$72.20 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 378 | 358 | +$4.93 | 301 | +$2.85 |  | +$18.74 | +$23.32 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 377 | 272 | +$1.61 | 300 | +$1.54 |  | -$3.54 | +$3.91 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 377 | 316 | +$3.26 | 300 | +$1.07 |  | +$9.12 | +$14.17 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 377 | 355 | +$4.34 | 300 | +$2.39 |  | +$13.67 | +$20.06 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 377 | 329 | +$6.36 | 300 | +$3.75 |  | +$23.09 | +$29.73 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 377 | 348 | +$6.85 | 300 | +$3.50 |  | +$22.31 | +$32.08 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 377 | 357 | +$5.37 | 300 | +$3.19 |  | +$20.55 | +$25.49 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 377 | 272 | +$1.58 | 300 | +$1.54 |  | -$3.70 | +$3.74 |
| SL 5m, 3 min left, fav 90-97c, no stop | 319 | 304 | +$7.88 | 279 | +$8.48 |  | +$35.17 | +$37.80 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 315 | 215 | +$0.37 | 277 | +$1.08 |  | -$0.79 | +$0.90 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 315 | 256 | +$2.66 | 277 | +$2.51 |  | +$0.27 | +$10.44 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 315 | 297 | +$6.36 | 277 | +$8.19 |  | +$29.55 | +$30.74 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 315 | 248 | +$2.19 | 277 | +$2.50 |  | +$3.56 | +$8.55 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 315 | 279 | +$3.38 | 277 | +$4.77 |  | +$4.84 | +$13.93 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 315 | 299 | +$7.43 | 277 | +$7.97 |  | +$32.15 | +$35.50 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 315 | 215 | +$0.37 | 277 | +$1.08 |  | -$0.79 | +$0.90 |
| SL 15m, 3 min left, fav 90-97c, no stop | 105 | 98 | +$0.15 | 89 | -$1.23 |  | -$4.07 | -$0.47 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 105 | 76 | +$1.48 | 89 | +$0.78 |  | +$3.22 | +$5.23 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 105 | 88 | +$1.68 | 89 | +$0.24 |  | +$6.22 | +$7.48 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 105 | 98 | +$1.32 | 89 | -$0.12 |  | +$1.79 | +$5.39 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 105 | 84 | +$1.06 | 89 | -$0.16 |  | +$1.42 | +$3.60 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 105 | 92 | +$0.50 | 89 | -$0.33 |  | +$2.98 | +$1.91 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 105 | 98 | +$0.52 | 89 | -$0.98 |  | -$2.25 | +$1.36 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 105 | 76 | +$1.48 | 89 | +$0.78 |  | +$3.22 | +$5.23 |
| SL 15m, 5 min left, fav 90-97c, no stop | 122 | 116 | +$2.32 | 112 | +$1.44 |  | +$5.92 | +$10.33 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 121 | 82 | +$0.97 | 111 | +$0.66 |  | +$3.70 | +$3.63 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 121 | 99 | +$1.85 | 111 | +$1.59 |  | +$6.67 | +$9.89 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 121 | 113 | +$1.93 | 111 | +$0.97 |  | +$3.28 | +$8.21 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 121 | 94 | +$2.46 | 111 | +$1.58 |  | +$8.41 | +$11.21 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 121 | 109 | +$3.13 | 111 | +$2.29 |  | +$9.96 | +$13.93 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 121 | 113 | +$1.88 | 111 | +$0.85 |  | +$2.94 | +$7.96 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 121 | 82 | +$0.97 | 111 | +$0.66 |  | +$3.70 | +$3.63 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 3895 | 1889 | -$391.70 |
| rest: favorite 70-90c | 2154 | 1519 | -$126.88 |
| rest: 3c under model | 3810 | 1804 | -$390.08 |
| rest: 15m at best bid | 1340 | 669 | -$62.15 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 16423 | $79571.70 | -$6441.70 | 68450 | 101c |
| pair bot: bid and 2c under | 27230 | $134862.90 | -$10852.90 | 117680 | 103c |
| pair bot: tight balance | 13440 | $67911.10 | -$5071.10 | 59630 | 104c |
| pair bot: all window, no balancing | 86192 | $372779.90 | -$33359.90 | 328400 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 9 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$8.48 | 147 | +$0.24 | 132 | +$8.24 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$8.19 | 147 | -$0.48 | 130 | +$8.68 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.97 | 147 | -$0.28 | 130 | +$8.25 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$6.36 | 107 | +$3.94 | 98 | +$2.42 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$4.77 | 147 | -$0.94 | 130 | +$5.71 | watch: only one half is positive |
| 5m underdog, 2 min left, 25-40c | +$3.93 | 57 | +$9.10 | 38 | -$5.16 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.75 | 146 | +$0.68 | 154 | +$3.07 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.50 | 146 | -$0.21 | 154 | +$3.71 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.19 | 146 | -$3.08 | 154 | +$6.27 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$3.12 | 14 | +$0.69 | 22 | +$2.43 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$2.85 | 146 | -$3.43 | 155 | +$6.29 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$2.51 | 147 | +$0.31 | 130 | +$2.20 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$2.50 | 147 | +$1.14 | 130 | +$1.37 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$2.39 | 146 | -$2.81 | 154 | +$5.19 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.29 | 57 | +$0.15 | 54 | +$2.15 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.59 | 57 | -$0.44 | 54 | +$2.04 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.58 | 57 | -$0.26 | 54 | +$1.84 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.54 | 146 | +$0.31 | 154 | +$1.22 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.54 | 146 | +$0.31 | 154 | +$1.22 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$1.44 | 58 | -$0.09 | 54 | +$1.53 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.14 | 29 | +$2.44 | 24 | -$1.31 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.08 | 147 | +$1.08 | 130 | -$0.00 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.08 | 147 | +$1.08 | 130 | -$0.00 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.07 | 146 | -$0.60 | 154 | +$1.67 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$0.97 | 57 | -$0.56 | 54 | +$1.53 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.85 | 57 | -$0.68 | 54 | +$1.53 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.78 | 39 | +$0.84 | 50 | -$0.06 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.78 | 39 | +$0.84 | 50 | -$0.06 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.72 | 18 | +$1.36 | 13 | -$0.65 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.66 | 57 | -$0.50 | 54 | +$1.15 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.66 | 57 | -$0.50 | 54 | +$1.15 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | +$0.24 | 39 | +$0.50 | 50 | -$0.26 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.12 | 39 | +$2.04 | 50 | -$2.16 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.13 | 24 | +$1.97 | 15 | -$2.09 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.16 | 39 | +$0.73 | 50 | -$0.89 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$0.28 | 48 | -$0.78 | 28 | +$0.49 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.33 | 39 | +$1.11 | 50 | -$1.44 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.98 | 39 | +$1.97 | 50 | -$2.95 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.23 | 39 | +$1.93 | 50 | -$3.16 | losing |
| JUMP, sell +50% / -50% [No] | -$2.00 | 247 | -$2.46 | 272 | +$0.46 | losing |
| JUMP, hold to end [No] | -$2.26 | 248 | +$2.10 | 273 | -$4.36 | losing |
| JUMP, sell when bid beats model [No] | -$3.58 | 247 | -$2.73 | 272 | -$0.84 | losing |
| near close underdog 5m | -$5.33 | 4 | -$4.27 | 1 | -$1.07 | unproven: under 30 trades |
| stream copy: lock at 92%+ | -$11.90 | 864 | -$15.00 | 824 | +$3.11 | losing |
| 15m momentum, 11 min left | -$13.50 | 207 | -$1.86 | 222 | -$11.64 | losing |
| JUMP, sell +50% / -50% [Both] | -$18.36 | 428 | -$16.58 | 471 | -$1.78 | losing |
| JUMP, sell when bid beats model [Both] | -$20.99 | 428 | -$13.34 | 471 | -$7.65 | losing |
| stream copy: 92%+ or call at 1:00 | -$21.68 | 985 | -$17.32 | 990 | -$4.37 | losing |
| JUMP, hold to end [Both] | -$23.58 | 429 | -$13.79 | 474 | -$9.79 | losing |
| 15m fade, 1 min left | -$25.44 | 16 | -$9.91 | 23 | -$15.53 | losing |
| JUMP, sell +50% / -50% [Up] | -$25.77 | 236 | -$20.02 | 253 | -$5.75 | losing |
| JUMP, sell when bid beats model [Up] | -$27.28 | 236 | -$17.60 | 253 | -$9.68 | losing |
| JUMP, hold to end [Up] | -$32.32 | 236 | -$21.68 | 256 | -$10.64 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$34.28 | 41 | -$21.96 | 41 | -$12.32 | losing |
| JUMP any second, sell when bid beats model [No] | -$39.47 | 657 | -$11.64 | 659 | -$27.83 | losing |
| JUMP any second, sell when bid beats model [Up] | -$75.76 | 653 | -$38.98 | 668 | -$36.78 | losing |
| JUMP any second, sell when bid beats model [Both] | -$76.64 | 936 | -$33.74 | 950 | -$42.90 | losing |
| 5m buy the 15c dip, sell +10% | -$277.55 | 779 | -$159.88 | 786 | -$117.66 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 405 | 275 | +$22.80 | -$16.54 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 293 | 202 | +$11.74 | -$12.33 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 399 | 274 | +$23.77 | -$13.18 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 288 | 203 | +$18.28 | -$9.87 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 377 | 271 | +$32.33 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 275 | 200 | +$22.21 | -$12.23 | -$1.62 |
