# Paper results

Updated 2026-12-24 04:05 UTC. 3845 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 94 | 88 | +$1.46 | 78 | +$1.04 |  | +$7.44 | +$6.78 |
| 15m, 3 min left, 90-95c, BTC $50+ | 69 | 63 | -$0.78 | 54 | -$1.08 |  | +$1.12 | -$4.24 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 54 | 51 | +$3.57 | 38 | +$1.81 |  | +$15.65 | +$16.26 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 182 | 120 | -$4.31 | 122 | -$8.11 |  | -$22.83 | -$24.25 |
| 5m underdog, 2 min left, 25-40c | 233 | 69 | -$0.84 | 148 | -$12.30 |  | -$4.92 | +$23.72 |
| 5m volatility gap 3 sigma, 4 min left | 62 | 59 | +$4.34 | 47 | +$3.59 |  | +$21.75 | +$24.22 |
| 15m momentum, 11 min left | 731 | 450 | +$12.30 | 611 | -$3.68 |  | +$5.42 | +$15.63 |
| 15m fade, 1 min left | 72 | 30 | -$29.87 | 53 | -$32.05 |  | -$55.58 | -$85.45 |
| 15m BTC-only model, 2 min left, 12c edge | 163 | 41 | -$36.78 | 122 | -$40.79 |  | -$58.28 | -$74.65 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 348 | 312 | +$15.60 | 274 | +$10.07 |  | +$56.45 | +$76.33 |
| 5m buy the 15c dip, sell +10% | 2621 | 1912 | -$289.37 | 2244 | -$394.68 |  | -$817.87 | -$1240.43 |
| JUMP, sell when bid beats model [Up] | 997 | 674 | -$24.20 | 697 | -$22.34 | -$71.67 | -$77.57 | -$106.45 |
| JUMP, sell when bid beats model [No] | 1023 | 650 | +$4.38 | 735 | -$12.48 | +$26.21 | +$18.89 | +$27.91 |
| JUMP, sell when bid beats model [Both] | 1744 | 1158 | -$21.60 | 1288 | -$25.70 | -$47.24 | -$76.05 | -$90.02 |
| JUMP, sell +50% / -50% [Up] | 997 | 708 | -$15.23 | 697 | -$26.08 | -$68.67 | -$20.43 | -$53.35 |
| JUMP, sell +50% / -50% [No] | 1023 | 754 | +$2.01 | 735 | -$9.92 | +$14.91 | +$26.68 | +$16.65 |
| JUMP, sell +50% / -50% [Both] | 1744 | 1279 | -$9.51 | 1288 | -$25.77 | -$48.69 | +$19.36 | -$30.96 |
| JUMP, hold to end [Up] | 1003 | 775 | -$43.33 | 702 | -$36.85 | -$138.08 | -$174.30 | -$203.08 |
| JUMP, hold to end [No] | 1029 | 829 | +$2.02 | 738 | -$3.39 | +$39.13 | +$38.75 | +$7.09 |
| JUMP, hold to end [Both] | 1753 | 1409 | -$26.39 | 1295 | -$30.45 | -$72.32 | -$46.03 | -$109.57 |
| JUMP any second, sell when bid beats model [Up] | 1896 | 1040 | -$28.62 | 1887 | -$68.11 | -$52.10 | -$66.91 | -$85.85 |
| JUMP any second, sell when bid beats model [No] | 1882 | 866 | -$22.05 | 1871 | -$68.62 | -$9.52 | -$63.78 | -$66.79 |
| JUMP any second, sell when bid beats model [Both] | 2719 | 1479 | -$45.31 | 2708 | -$92.05 | -$48.50 | -$146.93 | -$171.81 |
| stream copy: lock at 92%+ | 2441 | 2255 | -$12.34 | 2428 | -$16.58 |  | -$31.31 | -$56.65 |
| stream copy: 92%+ or call at 1:00 | 2861 | 2553 | -$25.42 | 2836 | -$25.96 |  | -$50.21 | -$107.14 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 556 | 522 | +$2.20 | 444 | +$1.56 |  | -$1.15 | +$8.62 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 554 | 397 | +$1.86 | 442 | +$1.57 |  | -$3.99 | +$4.96 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 554 | 459 | +$2.86 | 442 | +$0.76 |  | +$6.27 | +$11.35 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 554 | 517 | +$1.55 | 442 | +$0.61 |  | -$5.76 | +$4.91 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 554 | 476 | +$6.51 | 442 | +$3.25 |  | +$19.20 | +$29.17 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 554 | 502 | +$4.70 | 442 | +$2.42 |  | +$11.65 | +$21.40 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 554 | 520 | +$2.58 | 442 | +$1.83 |  | +$0.39 | +$10.53 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 554 | 397 | +$1.82 | 442 | +$1.57 |  | -$4.15 | +$4.79 |
| SL 5m, 3 min left, fav 90-97c, no stop | 434 | 413 | +$10.23 | 377 | +$10.62 |  | +$45.37 | +$48.95 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 430 | 301 | +$2.36 | 375 | +$2.27 |  | +$3.79 | +$8.83 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 430 | 355 | +$5.57 | 375 | +$4.82 |  | +$12.19 | +$24.08 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 430 | 406 | +$9.12 | 375 | +$10.61 |  | +$41.82 | +$43.95 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 430 | 347 | +$5.94 | 375 | +$5.53 |  | +$18.41 | +$26.16 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 430 | 384 | +$7.29 | 375 | +$8.60 |  | +$20.59 | +$32.61 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 430 | 408 | +$9.78 | 375 | +$10.11 |  | +$42.35 | +$46.65 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 430 | 301 | +$2.36 | 375 | +$2.27 |  | +$3.79 | +$8.83 |
| SL 15m, 3 min left, fav 90-97c, no stop | 160 | 148 | -$1.48 | 137 | -$2.05 |  | -$11.04 | -$8.09 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 160 | 112 | +$1.07 | 137 | +$0.28 |  | +$0.67 | +$2.45 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 160 | 129 | +$0.04 | 137 | -$1.30 |  | -$0.48 | -$1.28 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 160 | 148 | +$0.89 | 137 | +$0.21 |  | +$0.54 | +$3.72 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 160 | 126 | -$0.71 | 137 | -$1.65 |  | -$7.38 | -$6.15 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 160 | 138 | -$1.44 | 137 | -$2.08 |  | -$6.17 | -$8.05 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 160 | 148 | -$0.40 | 137 | -$1.07 |  | -$5.61 | -$2.66 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 160 | 112 | +$1.07 | 137 | +$0.28 |  | +$0.67 | +$2.45 |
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
| rest: at best bid | 5608 | 2731 | -$494.85 |
| rest: favorite 70-90c | 3076 | 2169 | -$181.49 |
| rest: 3c under model | 5495 | 2617 | -$496.10 |
| rest: 15m at best bid | 1924 | 961 | -$87.21 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 23822 | $115577.10 | -$8997.10 | 99470 | 101c |
| pair bot: bid and 2c under | 39620 | $196283.70 | -$15223.70 | 171770 | 103c |
| pair bot: tight balance | 19501 | $98522.90 | -$7222.90 | 86660 | 104c |
| pair bot: all window, no balancing | 124619 | $538471.60 | -$48571.60 | 475150 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 15 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$10.62 | 212 | +$4.03 | 165 | +$6.59 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$10.61 | 211 | +$3.66 | 164 | +$6.94 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$10.11 | 211 | +$3.47 | 164 | +$6.64 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$10.07 | 156 | +$5.53 | 118 | +$4.53 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.60 | 211 | +$1.87 | 164 | +$6.73 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$5.53 | 211 | +$1.88 | 164 | +$3.65 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$4.82 | 211 | +$1.83 | 164 | +$3.00 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$3.65 | 81 | -$0.68 | 82 | +$4.33 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$3.59 | 25 | +$1.79 | 22 | +$1.80 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.25 | 210 | +$3.70 | 232 | -$0.45 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$3.08 | 80 | +$0.18 | 82 | +$2.90 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$3.01 | 80 | -$1.14 | 82 | +$4.15 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.53 | 80 | -$1.27 | 82 | +$3.80 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.42 | 210 | +$3.46 | 232 | -$1.04 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$2.27 | 211 | +$0.77 | 164 | +$1.50 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$2.27 | 211 | +$0.77 | 164 | +$1.50 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$2.18 | 80 | -$0.20 | 82 | +$2.38 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.13 | 80 | -$0.05 | 82 | +$2.18 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.83 | 210 | +$0.75 | 232 | +$1.08 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.81 | 23 | -$0.29 | 15 | +$2.11 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.57 | 210 | +$1.43 | 232 | +$0.14 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.57 | 210 | +$1.43 | 232 | +$0.14 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$1.56 | 211 | +$0.43 | 233 | +$1.13 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$1.15 | 80 | -$0.09 | 82 | +$1.24 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$1.15 | 80 | -$0.09 | 82 | +$1.24 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.04 | 39 | +$3.26 | 39 | -$2.22 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.76 | 210 | +$1.48 | 232 | -$0.72 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$0.61 | 210 | +$1.02 | 232 | -$0.41 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.28 | 60 | +$0.74 | 77 | -$0.46 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.28 | 60 | +$0.74 | 77 | -$0.46 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.21 | 60 | +$0.58 | 77 | -$0.38 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.07 | 60 | +$0.34 | 77 | -$1.41 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.08 | 33 | +$2.68 | 21 | -$3.76 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$1.30 | 60 | -$0.26 | 77 | -$1.04 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.65 | 60 | -$0.72 | 77 | -$0.93 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.05 | 60 | +$0.15 | 77 | -$2.21 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.08 | 60 | -$0.41 | 77 | -$1.67 | losing |
| JUMP, hold to end [No] | -$3.39 | 360 | -$2.62 | 378 | -$0.77 | losing |
| 15m momentum, 11 min left | -$3.68 | 310 | -$11.35 | 301 | +$7.67 | losing |
| near close underdog 5m | -$7.46 | 4 | -$4.27 | 3 | -$3.20 | unproven: under 30 trades |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$8.11 | 57 | -$3.74 | 65 | -$4.37 | losing |
| JUMP, sell +50% / -50% [No] | -$9.92 | 359 | -$8.24 | 376 | -$1.68 | losing |
| 5m underdog, 2 min left, 25-40c | -$12.30 | 74 | +$5.84 | 74 | -$18.14 | losing |
| JUMP, sell when bid beats model [No] | -$12.48 | 359 | -$3.73 | 376 | -$8.75 | losing |
| stream copy: lock at 92%+ | -$16.58 | 1243 | -$11.85 | 1185 | -$4.73 | losing |
| JUMP, sell when bid beats model [Up] | -$22.34 | 343 | -$24.24 | 354 | +$1.90 | losing |
| JUMP, sell when bid beats model [Both] | -$25.70 | 625 | -$20.05 | 663 | -$5.65 | losing |
| JUMP, sell +50% / -50% [Both] | -$25.77 | 625 | -$24.48 | 663 | -$1.29 | losing |
| stream copy: 92%+ or call at 1:00 | -$25.96 | 1426 | -$12.55 | 1410 | -$13.41 | losing |
| JUMP, sell +50% / -50% [Up] | -$26.08 | 343 | -$23.80 | 354 | -$2.28 | losing |
| JUMP, hold to end [Both] | -$30.45 | 626 | -$20.81 | 669 | -$9.64 | losing |
| 15m fade, 1 min left | -$32.05 | 22 | -$15.16 | 31 | -$16.88 | losing |
| JUMP, hold to end [Up] | -$36.85 | 343 | -$27.15 | 359 | -$9.71 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$40.79 | 55 | -$14.98 | 67 | -$25.80 | losing |
| JUMP any second, sell when bid beats model [Up] | -$68.11 | 949 | -$48.55 | 938 | -$19.56 | losing |
| JUMP any second, sell when bid beats model [No] | -$68.62 | 947 | -$20.10 | 924 | -$48.52 | losing |
| JUMP any second, sell when bid beats model [Both] | -$92.05 | 1357 | -$47.55 | 1351 | -$44.50 | losing |
| 5m buy the 15c dip, sell +10% | -$394.68 | 1114 | -$212.37 | 1130 | -$182.31 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 562 | 369 | +$17.73 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 413 | 273 | -$1.13 | -$22.75 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 552 | 366 | +$17.39 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 405 | 273 | +$4.85 | -$23.30 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 514 | 361 | +$35.67 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 379 | 268 | +$17.02 | -$12.95 | -$1.62 |
