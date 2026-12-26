# Paper results

Updated 2026-12-26 16:26 UTC. 4811 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 115 | 108 | +$2.21 | 96 | +$1.51 |  | +$10.31 | +$10.46 |
| 15m, 3 min left, 90-95c, BTC $50+ | 84 | 77 | -$0.51 | 66 | -$1.08 |  | +$1.61 | -$2.95 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 73 | 68 | +$3.77 | 52 | +$1.38 |  | +$14.89 | +$16.92 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 232 | 154 | -$4.66 | 155 | -$8.83 |  | -$24.74 | -$29.20 |
| 5m underdog, 2 min left, 25-40c | 288 | 89 | +$7.54 | 186 | -$6.17 |  | +$1.60 | +$30.31 |
| 5m volatility gap 3 sigma, 4 min left | 80 | 75 | +$3.69 | 61 | +$2.64 |  | +$20.56 | +$20.84 |
| 15m momentum, 11 min left | 908 | 554 | -$2.38 | 767 | -$19.31 |  | -$35.98 | -$58.06 |
| 15m fade, 1 min left | 84 | 34 | +$12.85 | 62 | +$12.31 |  | -$16.86 | -$47.75 |
| 15m BTC-only model, 2 min left, 12c edge | 198 | 49 | -$41.80 | 148 | -$57.40 |  | -$68.00 | -$86.40 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 428 | 378 | +$13.91 | 337 | +$8.80 |  | +$54.20 | +$68.51 |
| 5m buy the 15c dip, sell +10% | 3293 | 2392 | -$378.87 | 2813 | -$536.86 |  | -$1083.97 | -$1637.46 |
| JUMP, sell when bid beats model [Up] | 1270 | 869 | -$24.21 | 894 | -$25.36 | -$69.42 | -$83.84 | -$107.37 |
| JUMP, sell when bid beats model [No] | 1267 | 803 | +$3.15 | 927 | -$11.61 | +$19.51 | +$13.44 | +$34.92 |
| JUMP, sell when bid beats model [Both] | 2192 | 1468 | -$18.41 | 1641 | -$25.69 | -$37.37 | -$61.18 | -$75.28 |
| JUMP, sell +50% / -50% [Up] | 1270 | 908 | -$19.19 | 894 | -$34.41 | -$68.00 | -$34.87 | -$67.27 |
| JUMP, sell +50% / -50% [No] | 1267 | 937 | +$6.16 | 927 | -$1.42 | +$21.92 | +$41.21 | +$40.05 |
| JUMP, sell +50% / -50% [Both] | 2192 | 1618 | -$6.71 | 1641 | -$24.80 | -$32.51 | +$33.03 | -$24.02 |
| JUMP, hold to end [Up] | 1276 | 992 | -$49.66 | 899 | -$48.38 | -$147.69 | -$193.11 | -$215.06 |
| JUMP, hold to end [No] | 1275 | 1030 | +$10.57 | 930 | +$10.40 | +$54.14 | +$81.82 | +$49.82 |
| JUMP, hold to end [Both] | 2203 | 1778 | -$23.17 | 1648 | -$32.21 | -$66.15 | -$35.75 | -$96.76 |
| JUMP any second, sell when bid beats model [Up] | 2376 | 1306 | -$32.31 | 2365 | -$82.62 | -$40.56 | -$94.85 | -$130.23 |
| JUMP any second, sell when bid beats model [No] | 2348 | 1084 | -$24.43 | 2334 | -$84.47 | -$17.98 | -$79.71 | -$65.56 |
| JUMP any second, sell when bid beats model [Both] | 3408 | 1865 | -$40.33 | 3395 | -$104.03 | -$27.56 | -$167.45 | -$175.07 |
| stream copy: lock at 92%+ | 3061 | 2834 | -$7.90 | 3042 | -$13.95 |  | -$30.18 | -$37.72 |
| stream copy: 92%+ or call at 1:00 | 3586 | 3213 | -$16.02 | 3551 | -$16.31 |  | -$30.49 | -$64.28 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 674 | 636 | +$7.03 | 537 | +$7.00 |  | +$19.51 | +$32.39 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 670 | 475 | +$1.92 | 533 | +$0.93 |  | -$2.93 | +$5.48 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 670 | 554 | +$4.38 | 533 | +$1.03 |  | +$10.06 | +$18.84 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 670 | 628 | +$5.16 | 533 | +$4.81 |  | +$8.33 | +$22.57 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 670 | 571 | +$7.93 | 533 | +$4.42 |  | +$24.81 | +$35.87 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 670 | 609 | +$8.14 | 533 | +$5.12 |  | +$25.65 | +$38.23 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 670 | 631 | +$6.31 | 533 | +$6.14 |  | +$15.09 | +$28.79 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 670 | 475 | +$1.88 | 533 | +$0.93 |  | -$3.10 | +$5.32 |
| SL 5m, 3 min left, fav 90-97c, no stop | 550 | 521 | +$10.18 | 484 | +$10.12 |  | +$44.50 | +$48.11 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 546 | 384 | +$3.32 | 482 | +$2.94 |  | +$9.57 | +$12.82 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 546 | 456 | +$8.65 | 482 | +$6.53 |  | +$25.83 | +$39.50 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 546 | 513 | +$8.88 | 482 | +$10.21 |  | +$40.22 | +$41.95 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 546 | 446 | +$8.56 | 482 | +$7.02 |  | +$28.36 | +$38.96 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 546 | 488 | +$8.63 | 482 | +$8.38 |  | +$25.65 | +$39.47 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 546 | 516 | +$9.93 | 482 | +$9.80 |  | +$42.46 | +$46.80 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 546 | 384 | +$3.32 | 482 | +$2.94 |  | +$9.57 | +$12.82 |
| SL 15m, 3 min left, fav 90-97c, no stop | 197 | 183 | -$0.77 | 170 | -$0.90 |  | -$9.46 | -$4.73 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 197 | 137 | +$1.01 | 170 | +$1.27 |  | -$0.04 | +$1.77 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 197 | 158 | +$0.13 | 170 | -$0.27 |  | +$0.18 | -$1.05 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 197 | 182 | +$1.25 | 170 | +$1.25 |  | +$0.32 | +$5.16 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 197 | 154 | -$1.03 | 170 | -$1.36 |  | -$8.73 | -$8.10 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 197 | 170 | -$1.07 | 170 | -$1.09 |  | -$5.26 | -$6.63 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 197 | 182 | +$0.18 | 170 | -$0.25 |  | -$5.04 | -$0.11 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 197 | 137 | +$1.01 | 170 | +$1.27 |  | -$0.04 | +$1.77 |
| SL 15m, 5 min left, fav 90-97c, no stop | 225 | 216 | +$6.24 | 205 | +$5.45 |  | +$23.46 | +$29.78 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 223 | 157 | +$2.63 | 203 | +$1.10 |  | +$7.37 | +$10.22 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 223 | 186 | +$3.45 | 203 | +$2.66 |  | +$10.11 | +$17.25 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 223 | 210 | +$4.95 | 203 | +$4.07 |  | +$14.67 | +$22.98 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 223 | 177 | +$2.40 | 203 | +$1.90 |  | +$3.40 | +$9.71 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 223 | 200 | +$4.42 | 203 | +$3.52 |  | +$13.09 | +$20.04 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 223 | 210 | +$5.05 | 203 | +$3.72 |  | +$15.08 | +$23.47 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 223 | 157 | +$2.63 | 203 | +$1.10 |  | +$7.37 | +$10.22 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 7023 | 3421 | -$591.94 |
| rest: favorite 70-90c | 3815 | 2708 | -$197.52 |
| rest: 3c under model | 6874 | 3271 | -$615.47 |
| rest: 15m at best bid | 2406 | 1202 | -$123.76 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 29745 | $144183.90 | -$10993.90 | 124270 | 101c |
| pair bot: bid and 2c under | 49568 | $245419.80 | -$18499.80 | 215030 | 102c |
| pair bot: tight balance | 24444 | $123404.40 | -$8824.40 | 108690 | 104c |
| pair bot: all window, no balancing | 155593 | $671744.90 | -$61274.90 | 592210 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 26 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 15m fade, 1 min left | +$12.31 | 36 | -$25.05 | 26 | +$37.36 | watch: only one half is positive |
| JUMP, hold to end [No] | +$10.40 | 465 | -$2.28 | 465 | +$12.68 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$10.21 | 260 | +$6.83 | 222 | +$3.38 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$10.12 | 262 | +$7.12 | 222 | +$3.00 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$9.80 | 260 | +$6.61 | 222 | +$3.19 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$8.80 | 191 | +$5.97 | 146 | +$2.83 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.38 | 260 | +$3.41 | 222 | +$4.97 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$7.02 | 260 | +$1.84 | 222 | +$5.18 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$7.00 | 270 | +$1.69 | 267 | +$5.31 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$6.53 | 260 | +$1.93 | 222 | +$4.60 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$6.14 | 269 | +$2.02 | 264 | +$4.12 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$5.45 | 106 | +$1.13 | 99 | +$4.32 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$5.12 | 269 | +$3.03 | 264 | +$2.09 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$4.81 | 269 | +$1.99 | 264 | +$2.82 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.42 | 269 | +$3.77 | 264 | +$0.64 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$4.07 | 105 | +$0.67 | 98 | +$3.40 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.72 | 105 | +$0.54 | 98 | +$3.18 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$3.52 | 105 | +$1.99 | 98 | +$1.54 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$2.94 | 260 | +$0.51 | 222 | +$2.43 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$2.94 | 260 | +$0.51 | 222 | +$2.43 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$2.66 | 105 | +$1.29 | 98 | +$1.37 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$2.64 | 32 | +$2.57 | 29 | +$0.07 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.90 | 105 | +$1.27 | 98 | +$0.63 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.51 | 48 | +$1.85 | 48 | -$0.34 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.38 | 30 | +$0.54 | 22 | +$0.84 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.27 | 81 | +$0.88 | 89 | +$0.39 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$1.27 | 81 | +$0.88 | 89 | +$0.39 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.25 | 81 | -$0.10 | 89 | +$1.35 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$1.10 | 105 | +$0.48 | 98 | +$0.61 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$1.10 | 105 | +$0.48 | 98 | +$0.61 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.03 | 269 | +$1.10 | 264 | -$0.08 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.93 | 269 | +$1.17 | 264 | -$0.24 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.93 | 269 | +$1.17 | 264 | -$0.24 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.25 | 81 | -$0.41 | 89 | +$0.16 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.27 | 81 | +$0.22 | 89 | -$0.49 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.90 | 81 | -$0.66 | 89 | -$0.24 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.08 | 36 | +$0.74 | 30 | -$1.82 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.09 | 81 | -$0.27 | 89 | -$0.82 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.36 | 81 | -$0.40 | 89 | -$0.97 | losing |
| JUMP, sell +50% / -50% [No] | -$1.42 | 464 | -$3.21 | 463 | +$1.79 | losing |
| 5m underdog, 2 min left, 25-40c | -$6.17 | 86 | +$13.38 | 100 | -$19.55 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$8.83 | 76 | -$0.28 | 79 | -$8.54 | losing |
| JUMP, sell when bid beats model [No] | -$11.61 | 464 | -$3.35 | 463 | -$8.27 | losing |
| stream copy: lock at 92%+ | -$13.95 | 1542 | -$15.51 | 1500 | +$1.56 | losing |
| stream copy: 92%+ or call at 1:00 | -$16.31 | 1783 | -$18.57 | 1768 | +$2.25 | losing |
| 15m momentum, 11 min left | -$19.31 | 390 | -$11.77 | 377 | -$7.54 | losing |
| JUMP, sell +50% / -50% [Both] | -$24.80 | 807 | -$19.81 | 834 | -$4.98 | losing |
| JUMP, sell when bid beats model [Up] | -$25.36 | 444 | -$27.83 | 450 | +$2.46 | losing |
| JUMP, sell when bid beats model [Both] | -$25.69 | 807 | -$22.41 | 834 | -$3.28 | losing |
| JUMP, hold to end [Both] | -$32.21 | 810 | -$22.53 | 838 | -$9.68 | losing |
| JUMP, sell +50% / -50% [Up] | -$34.41 | 444 | -$24.92 | 450 | -$9.49 | losing |
| JUMP, hold to end [Up] | -$48.38 | 446 | -$34.38 | 453 | -$14.00 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$57.40 | 71 | -$26.03 | 77 | -$31.37 | losing |
| JUMP any second, sell when bid beats model [Up] | -$82.62 | 1196 | -$72.12 | 1169 | -$10.50 | losing |
| JUMP any second, sell when bid beats model [No] | -$84.47 | 1183 | -$27.33 | 1151 | -$57.14 | losing |
| JUMP any second, sell when bid beats model [Both] | -$104.03 | 1700 | -$68.59 | 1695 | -$35.45 | losing |
| 5m buy the 15c dip, sell +10% | -$536.86 | 1411 | -$253.09 | 1402 | -$283.77 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 693 | 453 | +$25.55 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 511 | 336 | +$5.06 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 682 | 449 | +$23.96 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 503 | 336 | +$11.04 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 637 | 443 | +$44.43 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 473 | 331 | +$26.01 | -$14.90 | -$1.62 |
