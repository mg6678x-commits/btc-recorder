# Paper results

Updated 2026-12-24 06:06 UTC. 3878 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 95 | 89 | +$1.53 | 79 | +$1.10 |  | +$7.81 | +$7.15 |
| 15m, 3 min left, 90-95c, BTC $50+ | 69 | 63 | -$0.78 | 54 | -$1.08 |  | +$1.12 | -$4.24 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 54 | 51 | +$3.57 | 38 | +$1.81 |  | +$15.65 | +$16.26 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 191 | 128 | -$1.47 | 128 | -$5.40 |  | -$12.16 | -$11.37 |
| 5m underdog, 2 min left, 25-40c | 235 | 70 | +$0.17 | 149 | -$13.35 |  | -$4.93 | +$23.71 |
| 5m volatility gap 3 sigma, 4 min left | 63 | 60 | +$4.44 | 48 | +$3.69 |  | +$22.24 | +$24.71 |
| 15m momentum, 11 min left | 737 | 455 | +$14.78 | 617 | -$1.37 |  | +$7.46 | +$25.13 |
| 15m fade, 1 min left | 72 | 30 | -$29.87 | 53 | -$32.05 |  | -$55.58 | -$85.45 |
| 15m BTC-only model, 2 min left, 12c edge | 163 | 41 | -$36.78 | 122 | -$40.79 |  | -$58.28 | -$74.65 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 349 | 313 | +$15.69 | 275 | +$10.16 |  | +$56.65 | +$76.82 |
| 5m buy the 15c dip, sell +10% | 2644 | 1926 | -$294.85 | 2264 | -$403.16 |  | -$835.05 | -$1267.11 |
| JUMP, sell when bid beats model [Up] | 1007 | 684 | -$22.55 | 703 | -$21.41 | -$68.47 | -$69.33 | -$98.20 |
| JUMP, sell when bid beats model [No] | 1027 | 653 | +$4.70 | 739 | -$12.16 | +$26.70 | +$19.29 | +$29.20 |
| JUMP, sell when bid beats model [Both] | 1758 | 1171 | -$19.63 | 1298 | -$24.46 | -$43.54 | -$67.95 | -$80.28 |
| JUMP, sell +50% / -50% [Up] | 1007 | 718 | -$13.58 | 703 | -$25.15 | -$65.47 | -$12.19 | -$45.11 |
| JUMP, sell +50% / -50% [No] | 1027 | 758 | +$3.05 | 739 | -$8.82 | +$16.57 | +$31.36 | +$21.84 |
| JUMP, sell +50% / -50% [Both] | 1758 | 1293 | -$6.83 | 1298 | -$23.74 | -$43.83 | +$32.80 | -$17.52 |
| JUMP, hold to end [Up] | 1013 | 785 | -$41.68 | 708 | -$35.92 | -$134.87 | -$166.05 | -$194.84 |
| JUMP, hold to end [No] | 1033 | 833 | +$3.24 | 742 | -$2.18 | +$40.96 | +$44.12 | +$13.14 |
| JUMP, hold to end [Both] | 1767 | 1423 | -$23.53 | 1305 | -$28.31 | -$67.28 | -$31.74 | -$95.27 |
| JUMP any second, sell when bid beats model [Up] | 1913 | 1052 | -$26.21 | 1904 | -$65.69 | -$49.24 | -$60.46 | -$75.49 |
| JUMP any second, sell when bid beats model [No] | 1897 | 872 | -$24.00 | 1886 | -$71.08 | -$12.59 | -$67.55 | -$71.78 |
| JUMP any second, sell when bid beats model [Both] | 2744 | 1495 | -$42.90 | 2733 | -$89.88 | -$46.01 | -$143.32 | -$162.86 |
| stream copy: lock at 92%+ | 2463 | 2276 | -$11.61 | 2450 | -$15.94 |  | -$28.48 | -$53.07 |
| stream copy: 92%+ or call at 1:00 | 2886 | 2576 | -$24.82 | 2860 | -$26.14 |  | -$45.63 | -$104.28 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 560 | 526 | +$2.52 | 447 | +$1.79 |  | +$0.46 | +$10.23 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 558 | 401 | +$2.18 | 445 | +$1.80 |  | -$2.38 | +$6.57 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 558 | 463 | +$3.18 | 445 | +$0.98 |  | +$7.88 | +$12.96 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 558 | 521 | +$1.87 | 445 | +$0.84 |  | -$4.15 | +$6.52 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 558 | 480 | +$6.84 | 445 | +$3.47 |  | +$20.81 | +$30.77 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 558 | 506 | +$5.02 | 445 | +$2.64 |  | +$13.26 | +$23.01 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 558 | 524 | +$2.91 | 445 | +$2.05 |  | +$2.00 | +$12.14 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 558 | 401 | +$2.15 | 445 | +$1.80 |  | -$2.54 | +$6.40 |
| SL 5m, 3 min left, fav 90-97c, no stop | 436 | 415 | +$10.36 | 378 | +$10.72 |  | +$45.96 | +$49.65 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 432 | 303 | +$2.50 | 376 | +$2.37 |  | +$4.38 | +$9.53 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 432 | 357 | +$5.71 | 376 | +$4.93 |  | +$12.78 | +$24.78 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 432 | 408 | +$9.26 | 376 | +$10.71 |  | +$42.41 | +$44.65 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 432 | 349 | +$6.08 | 376 | +$5.63 |  | +$19.00 | +$26.86 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 432 | 386 | +$7.43 | 376 | +$8.71 |  | +$21.18 | +$33.31 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 432 | 410 | +$9.92 | 376 | +$10.21 |  | +$42.94 | +$47.35 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 432 | 303 | +$2.50 | 376 | +$2.37 |  | +$4.38 | +$9.53 |
| SL 15m, 3 min left, fav 90-97c, no stop | 161 | 149 | -$1.41 | 138 | -$2.00 |  | -$10.67 | -$7.72 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 161 | 113 | +$1.14 | 138 | +$0.24 |  | +$0.82 | +$2.82 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 161 | 130 | +$0.11 | 138 | -$1.24 |  | -$0.33 | -$0.91 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 161 | 149 | +$0.97 | 138 | +$0.27 |  | +$0.91 | +$4.09 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 161 | 127 | -$0.64 | 138 | -$1.59 |  | -$7.23 | -$5.78 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 161 | 139 | -$1.37 | 138 | -$2.02 |  | -$5.81 | -$7.68 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 161 | 149 | -$0.33 | 138 | -$1.01 |  | -$5.24 | -$2.29 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 161 | 113 | +$1.14 | 138 | +$0.24 |  | +$0.82 | +$2.82 |
| SL 15m, 5 min left, fav 90-97c, no stop | 179 | 171 | +$4.12 | 163 | +$3.65 |  | +$13.67 | +$19.22 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 178 | 127 | +$2.49 | 162 | +$1.15 |  | +$7.84 | +$10.54 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 178 | 149 | +$2.78 | 162 | +$2.18 |  | +$8.40 | +$14.28 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 178 | 167 | +$3.58 | 162 | +$3.01 |  | +$9.48 | +$16.30 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 178 | 143 | +$2.56 | 162 | +$2.13 |  | +$6.65 | +$11.33 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 178 | 161 | +$3.97 | 162 | +$3.08 |  | +$13.33 | +$18.16 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 178 | 167 | +$3.44 | 162 | +$2.53 |  | +$8.69 | +$15.59 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 178 | 127 | +$2.49 | 162 | +$1.15 |  | +$7.84 | +$10.54 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 5657 | 2755 | -$495.70 |
| rest: favorite 70-90c | 3098 | 2187 | -$180.06 |
| rest: 3c under model | 5541 | 2638 | -$502.82 |
| rest: 15m at best bid | 1940 | 969 | -$87.79 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 24007 | $116447.50 | -$9097.50 | 100200 | 101c |
| pair bot: bid and 2c under | 39937 | $197814.80 | -$15384.80 | 173080 | 103c |
| pair bot: tight balance | 19653 | $99287.90 | -$7297.90 | 87330 | 104c |
| pair bot: all window, no balancing | 125572 | $542431.10 | -$49301.10 | 478350 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 15 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$10.72 | 213 | +$4.06 | 165 | +$6.66 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$10.71 | 212 | +$3.69 | 164 | +$7.02 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$10.21 | 212 | +$3.50 | 164 | +$6.72 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$10.16 | 159 | +$5.91 | 116 | +$4.25 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.71 | 212 | +$1.48 | 164 | +$7.22 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$5.63 | 212 | +$1.59 | 164 | +$4.05 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$4.93 | 212 | +$1.44 | 164 | +$3.49 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.69 | 26 | +$1.85 | 22 | +$1.83 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$3.65 | 81 | -$0.68 | 82 | +$4.33 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.47 | 211 | +$3.78 | 234 | -$0.31 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$3.08 | 80 | +$0.18 | 82 | +$2.90 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$3.01 | 80 | -$1.14 | 82 | +$4.15 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.64 | 211 | +$3.54 | 234 | -$0.90 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.53 | 80 | -$1.27 | 82 | +$3.80 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$2.37 | 212 | +$0.38 | 164 | +$1.99 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$2.37 | 212 | +$0.38 | 164 | +$1.99 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$2.18 | 80 | -$0.20 | 82 | +$2.38 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.13 | 80 | -$0.05 | 82 | +$2.18 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.05 | 211 | +$0.83 | 234 | +$1.23 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.81 | 23 | -$0.29 | 15 | +$2.11 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.80 | 211 | +$1.52 | 234 | +$0.28 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.80 | 211 | +$1.52 | 234 | +$0.28 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$1.79 | 212 | +$0.51 | 235 | +$1.28 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$1.15 | 80 | -$0.09 | 82 | +$1.24 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$1.15 | 80 | -$0.09 | 82 | +$1.24 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.10 | 39 | +$3.26 | 40 | -$2.16 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.98 | 211 | +$1.56 | 234 | -$0.58 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$0.84 | 211 | +$1.10 | 234 | -$0.26 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.27 | 60 | +$0.58 | 78 | -$0.32 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.24 | 60 | +$0.74 | 78 | -$0.51 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.24 | 60 | +$0.74 | 78 | -$0.51 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.01 | 60 | +$0.34 | 78 | -$1.35 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.08 | 33 | +$2.68 | 21 | -$3.76 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$1.24 | 60 | -$0.26 | 78 | -$0.98 | losing |
| 15m momentum, 11 min left | -$1.37 | 314 | -$9.60 | 303 | +$8.23 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.59 | 60 | -$0.72 | 78 | -$0.87 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.00 | 60 | +$0.15 | 78 | -$2.15 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.02 | 60 | -$0.41 | 78 | -$1.61 | losing |
| JUMP, hold to end [No] | -$2.18 | 361 | -$2.56 | 381 | +$0.38 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$5.40 | 57 | -$3.74 | 71 | -$1.66 | losing |
| near close underdog 5m | -$7.46 | 4 | -$4.27 | 3 | -$3.20 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$8.82 | 360 | -$8.18 | 379 | -$0.64 | losing |
| JUMP, sell when bid beats model [No] | -$12.16 | 360 | -$4.10 | 379 | -$8.06 | losing |
| 5m underdog, 2 min left, 25-40c | -$13.35 | 74 | +$5.84 | 75 | -$19.19 | losing |
| stream copy: lock at 92%+ | -$15.94 | 1252 | -$11.24 | 1198 | -$4.69 | losing |
| JUMP, sell when bid beats model [Up] | -$21.41 | 346 | -$23.22 | 357 | +$1.81 | losing |
| JUMP, sell +50% / -50% [Both] | -$23.74 | 629 | -$23.39 | 669 | -$0.34 | losing |
| JUMP, sell when bid beats model [Both] | -$24.46 | 629 | -$19.40 | 669 | -$5.06 | losing |
| JUMP, sell +50% / -50% [Up] | -$25.15 | 346 | -$22.78 | 357 | -$2.37 | losing |
| stream copy: 92%+ or call at 1:00 | -$26.14 | 1438 | -$11.00 | 1422 | -$15.14 | losing |
| JUMP, hold to end [Both] | -$28.31 | 630 | -$19.73 | 675 | -$8.58 | losing |
| 15m fade, 1 min left | -$32.05 | 24 | -$17.28 | 29 | -$14.76 | losing |
| JUMP, hold to end [Up] | -$35.92 | 346 | -$26.13 | 362 | -$9.80 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$40.79 | 57 | -$15.55 | 65 | -$25.24 | losing |
| JUMP any second, sell when bid beats model [Up] | -$65.69 | 959 | -$49.30 | 945 | -$16.39 | losing |
| JUMP any second, sell when bid beats model [No] | -$71.08 | 953 | -$20.30 | 933 | -$50.78 | losing |
| JUMP any second, sell when bid beats model [Both] | -$89.88 | 1367 | -$49.30 | 1366 | -$40.58 | losing |
| 5m buy the 15c dip, sell +10% | -$403.16 | 1122 | -$211.63 | 1142 | -$191.52 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 565 | 371 | +$18.83 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 415 | 274 | -$2.08 | -$23.79 | -$2.18 |
| COMBO + pause underdog 1h after 6 losses | simple | 555 | 368 | +$18.49 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 407 | 274 | +$3.90 | -$24.35 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 517 | 363 | +$36.77 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 381 | 269 | +$16.07 | -$14.00 | -$1.62 |
