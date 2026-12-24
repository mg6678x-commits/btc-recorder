# Paper results

Updated 2026-12-24 08:07 UTC. 3910 windows traded. No real money.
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
| 5m, 4 min left, 60-75c, 04-08 UTC | 197 | 132 | -$1.87 | 130 | -$4.48 |  | -$12.40 | -$13.35 |
| 5m underdog, 2 min left, 25-40c | 235 | 70 | +$0.17 | 149 | -$13.35 |  | -$4.93 | +$23.71 |
| 5m volatility gap 3 sigma, 4 min left | 63 | 60 | +$4.44 | 48 | +$3.69 |  | +$22.24 | +$24.71 |
| 15m momentum, 11 min left | 742 | 459 | +$15.67 | 622 | -$0.58 |  | +$9.83 | +$29.34 |
| 15m fade, 1 min left | 73 | 30 | -$30.89 | 54 | -$33.11 |  | -$56.60 | -$86.47 |
| 15m BTC-only model, 2 min left, 12c edge | 165 | 41 | -$38.82 | 124 | -$42.91 |  | -$60.31 | -$76.69 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 351 | 315 | +$15.97 | 276 | +$10.38 |  | +$57.60 | +$78.23 |
| 5m buy the 15c dip, sell +10% | 2667 | 1939 | -$302.30 | 2284 | -$410.16 |  | -$851.44 | -$1295.90 |
| JUMP, sell when bid beats model [Up] | 1018 | 694 | -$20.56 | 708 | -$20.66 | -$61.72 | -$62.72 | -$88.63 |
| JUMP, sell when bid beats model [No] | 1034 | 655 | +$3.19 | 742 | -$13.57 | +$22.80 | +$17.03 | +$22.97 |
| JUMP, sell when bid beats model [Both] | 1773 | 1181 | -$19.26 | 1305 | -$25.46 | -$42.71 | -$67.49 | -$79.04 |
| JUMP, sell +50% / -50% [Up] | 1018 | 728 | -$11.83 | 708 | -$24.81 | -$59.08 | -$6.66 | -$36.73 |
| JUMP, sell +50% / -50% [No] | 1034 | 761 | +$1.40 | 742 | -$9.92 | +$12.74 | +$26.10 | +$13.75 |
| JUMP, sell +50% / -50% [Both] | 1773 | 1304 | -$6.71 | 1305 | -$24.84 | -$43.17 | +$31.01 | -$17.13 |
| JUMP, hold to end [Up] | 1024 | 795 | -$40.24 | 713 | -$35.78 | -$128.68 | -$162.22 | -$188.03 |
| JUMP, hold to end [No] | 1040 | 838 | +$2.60 | 745 | -$2.59 | +$38.66 | +$40.75 | +$9.51 |
| JUMP, hold to end [Both] | 1782 | 1436 | -$22.29 | 1312 | -$28.94 | -$64.86 | -$30.70 | -$89.51 |
| JUMP any second, sell when bid beats model [Up] | 1932 | 1064 | -$26.33 | 1923 | -$66.35 | -$46.90 | -$62.25 | -$77.02 |
| JUMP any second, sell when bid beats model [No] | 1911 | 878 | -$24.41 | 1900 | -$72.63 | -$13.65 | -$68.75 | -$73.18 |
| JUMP any second, sell when bid beats model [Both] | 2767 | 1509 | -$42.14 | 2756 | -$90.01 | -$43.44 | -$138.54 | -$159.98 |
| stream copy: lock at 92%+ | 2484 | 2295 | -$12.16 | 2471 | -$16.61 |  | -$32.58 | -$55.94 |
| stream copy: 92%+ or call at 1:00 | 2910 | 2598 | -$24.45 | 2883 | -$26.05 |  | -$47.62 | -$103.20 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 561 | 527 | +$2.57 | 448 | +$1.83 |  | +$0.72 | +$10.48 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 559 | 401 | +$2.07 | 446 | +$1.73 |  | -$2.93 | +$6.02 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 559 | 464 | +$3.23 | 446 | +$1.02 |  | +$8.13 | +$13.22 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 559 | 522 | +$1.92 | 446 | +$0.88 |  | -$3.89 | +$6.78 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 559 | 481 | +$6.89 | 446 | +$3.51 |  | +$21.06 | +$31.03 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 559 | 507 | +$5.07 | 446 | +$2.68 |  | +$13.52 | +$23.27 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 559 | 525 | +$2.96 | 446 | +$2.09 |  | +$2.26 | +$12.40 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 559 | 401 | +$2.04 | 446 | +$1.73 |  | -$3.09 | +$5.86 |
| SL 5m, 3 min left, fav 90-97c, no stop | 440 | 419 | +$10.54 | 382 | +$10.89 |  | +$46.83 | +$50.52 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 436 | 306 | +$2.52 | 380 | +$2.40 |  | +$4.05 | +$9.56 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 436 | 361 | +$5.89 | 380 | +$5.09 |  | +$13.65 | +$25.65 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 436 | 412 | +$9.44 | 380 | +$10.88 |  | +$43.28 | +$45.52 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 436 | 353 | +$6.25 | 380 | +$5.80 |  | +$19.87 | +$27.73 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 436 | 390 | +$7.61 | 380 | +$8.87 |  | +$22.05 | +$34.18 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 436 | 414 | +$10.09 | 380 | +$10.38 |  | +$43.81 | +$48.22 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 436 | 306 | +$2.52 | 380 | +$2.40 |  | +$4.05 | +$9.56 |
| SL 15m, 3 min left, fav 90-97c, no stop | 163 | 151 | -$1.30 | 139 | -$1.94 |  | -$10.10 | -$7.15 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 163 | 114 | +$1.06 | 139 | +$0.14 |  | +$0.48 | +$2.36 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 163 | 132 | +$0.23 | 139 | -$1.18 |  | +$0.06 | -$0.34 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 163 | 151 | +$1.08 | 139 | +$0.33 |  | +$1.48 | +$4.66 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 163 | 129 | -$0.52 | 139 | -$1.53 |  | -$6.84 | -$5.21 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 163 | 141 | -$1.25 | 139 | -$1.96 |  | -$5.23 | -$7.11 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 163 | 151 | -$0.21 | 139 | -$0.95 |  | -$4.67 | -$1.72 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 163 | 114 | +$1.06 | 139 | +$0.14 |  | +$0.48 | +$2.36 |
| SL 15m, 5 min left, fav 90-97c, no stop | 181 | 173 | +$4.26 | 165 | +$3.78 |  | +$14.41 | +$19.96 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 180 | 127 | +$2.23 | 164 | +$0.85 |  | +$7.01 | +$9.37 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 180 | 151 | +$2.93 | 164 | +$2.08 |  | +$9.14 | +$15.02 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 180 | 169 | +$3.73 | 164 | +$3.14 |  | +$10.22 | +$17.03 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 180 | 144 | +$2.45 | 164 | +$2.00 |  | +$5.75 | +$10.69 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 180 | 163 | +$4.11 | 164 | +$3.21 |  | +$14.06 | +$18.90 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 180 | 169 | +$3.59 | 164 | +$2.66 |  | +$9.43 | +$16.33 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 180 | 127 | +$2.23 | 164 | +$0.85 |  | +$7.01 | +$9.37 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 5703 | 2777 | -$501.29 |
| rest: favorite 70-90c | 3121 | 2206 | -$177.87 |
| rest: 3c under model | 5584 | 2657 | -$511.38 |
| rest: 15m at best bid | 1956 | 977 | -$88.99 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 24187 | $117295.80 | -$9155.80 | 100940 | 101c |
| pair bot: bid and 2c under | 40248 | $199324.40 | -$15494.40 | 174390 | 103c |
| pair bot: tight balance | 19805 | $100050.80 | -$7350.80 | 87990 | 104c |
| pair bot: all window, no balancing | 126500 | $546264.30 | -$49884.30 | 481580 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 15 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$10.89 | 216 | +$4.27 | 166 | +$6.62 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$10.88 | 215 | +$3.90 | 165 | +$6.97 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$10.38 | 161 | +$6.15 | 115 | +$4.24 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$10.38 | 215 | +$3.71 | 165 | +$6.67 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.87 | 215 | +$1.69 | 165 | +$7.18 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$5.80 | 215 | +$1.57 | 165 | +$4.22 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$5.09 | 215 | +$1.65 | 165 | +$3.45 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$3.78 | 81 | -$0.68 | 84 | +$4.46 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$3.69 | 26 | +$1.85 | 22 | +$1.83 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.51 | 214 | +$3.27 | 232 | +$0.24 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$3.21 | 80 | +$0.18 | 84 | +$3.03 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$3.14 | 80 | -$1.14 | 84 | +$4.28 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.68 | 214 | +$3.03 | 232 | -$0.35 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.66 | 80 | -$1.27 | 84 | +$3.93 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$2.40 | 215 | +$0.40 | 165 | +$2.00 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$2.40 | 215 | +$0.40 | 165 | +$2.00 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.09 | 214 | -$0.07 | 232 | +$2.16 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$2.08 | 80 | -$0.20 | 84 | +$2.28 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.00 | 80 | -$0.05 | 84 | +$2.04 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$1.83 | 215 | -$0.39 | 233 | +$2.21 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.81 | 23 | -$0.29 | 15 | +$2.11 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.73 | 214 | +$1.36 | 232 | +$0.36 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.73 | 214 | +$1.36 | 232 | +$0.36 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.10 | 39 | +$3.26 | 40 | -$2.16 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.02 | 214 | +$1.33 | 232 | -$0.31 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$0.88 | 214 | +$0.20 | 232 | +$0.67 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.85 | 80 | -$0.09 | 84 | +$0.93 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.85 | 80 | -$0.09 | 84 | +$0.93 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.33 | 60 | +$0.58 | 79 | -$0.26 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.14 | 60 | +$0.74 | 79 | -$0.60 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.14 | 60 | +$0.74 | 79 | -$0.60 | watch: only one half is positive |
| 15m momentum, 11 min left | -$0.58 | 317 | -$7.66 | 305 | +$7.08 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.95 | 60 | +$0.34 | 79 | -$1.29 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.08 | 33 | +$2.68 | 21 | -$3.76 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$1.18 | 60 | -$0.26 | 79 | -$0.92 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.53 | 60 | -$0.72 | 79 | -$0.81 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.94 | 60 | +$0.15 | 79 | -$2.09 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.96 | 60 | -$0.41 | 79 | -$1.55 | losing |
| JUMP, hold to end [No] | -$2.59 | 364 | -$2.10 | 381 | -$0.50 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.48 | 60 | -$3.87 | 70 | -$0.61 | losing |
| near close underdog 5m | -$7.46 | 4 | -$4.27 | 3 | -$3.20 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$9.92 | 363 | -$7.72 | 379 | -$2.20 | losing |
| 5m underdog, 2 min left, 25-40c | -$13.35 | 74 | +$5.84 | 75 | -$19.19 | losing |
| JUMP, sell when bid beats model [No] | -$13.57 | 363 | -$3.64 | 379 | -$9.93 | losing |
| stream copy: lock at 92%+ | -$16.61 | 1262 | -$11.54 | 1209 | -$5.07 | losing |
| JUMP, sell when bid beats model [Up] | -$20.66 | 348 | -$22.84 | 360 | +$2.18 | losing |
| JUMP, sell +50% / -50% [Up] | -$24.81 | 348 | -$22.40 | 360 | -$2.41 | losing |
| JUMP, sell +50% / -50% [Both] | -$24.84 | 634 | -$22.55 | 671 | -$2.29 | losing |
| JUMP, sell when bid beats model [Both] | -$25.46 | 634 | -$18.56 | 671 | -$6.91 | losing |
| stream copy: 92%+ or call at 1:00 | -$26.05 | 1450 | -$9.93 | 1433 | -$16.12 | losing |
| JUMP, hold to end [Both] | -$28.94 | 635 | -$18.89 | 677 | -$10.05 | losing |
| 15m fade, 1 min left | -$33.11 | 25 | -$18.35 | 29 | -$14.76 | losing |
| JUMP, hold to end [Up] | -$35.78 | 348 | -$25.74 | 365 | -$10.03 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$42.91 | 57 | -$15.55 | 67 | -$27.36 | losing |
| JUMP any second, sell when bid beats model [Up] | -$66.35 | 967 | -$49.60 | 956 | -$16.75 | losing |
| JUMP any second, sell when bid beats model [No] | -$72.63 | 960 | -$19.61 | 940 | -$53.03 | losing |
| JUMP any second, sell when bid beats model [Both] | -$90.01 | 1379 | -$48.39 | 1377 | -$41.63 | losing |
| 5m buy the 15c dip, sell +10% | -$410.16 | 1132 | -$214.52 | 1152 | -$195.64 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 567 | 373 | +$19.11 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 416 | 275 | -$1.86 | -$23.79 | -$2.18 |
| COMBO + pause underdog 1h after 6 losses | simple | 557 | 370 | +$18.78 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 408 | 275 | +$4.12 | -$24.35 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 519 | 365 | +$37.05 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 382 | 270 | +$16.29 | -$14.00 | -$1.62 |
