# Paper results

Updated 2027-01-02 03:40 UTC. 7262 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), and every column charges the full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 13 | 0 | -$13.84 | 10 | -$10.66 |  | -$13.84 | -$13.84 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 180 | 166 | -$0.61 | 150 | -$0.49 |  | -$1.05 | -$3.27 |
| 15m, 3 min left, 90-95c, BTC $50+ | 115 | 106 | -$0.70 | 93 | -$1.17 |  | -$0.45 | -$3.92 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 105 | 95 | +$1.67 | 78 | -$0.92 |  | +$3.59 | +$6.00 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 330 | 224 | -$5.02 | 221 | -$6.46 |  | -$3.49 | -$15.94 |
| 5m underdog, 2 min left, 25-40c | 412 | 124 | -$22.70 | 268 | -$29.12 |  | -$51.08 | -$32.15 |
| 5m volatility gap 3 sigma, 4 min left | 128 | 119 | +$5.50 | 102 | +$4.11 |  | +$25.10 | +$29.43 |
| 15m momentum, 11 min left | 1332 | 818 | -$28.06 | 1129 | -$19.91 |  | -$81.59 | -$153.66 |
| 15m fade, 1 min left | 122 | 51 | -$0.52 | 90 | +$11.57 |  | -$44.71 | -$83.28 |
| 15m BTC-only model, 2 min left, 12c edge | 293 | 76 | -$22.26 | 213 | -$40.66 |  | -$12.88 | -$21.38 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.20 | 1 | +$0.32 |  | -$0.38 | -$0.38 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 621 | 546 | +$12.62 | 498 | +$9.91 |  | +$51.48 | +$61.99 |
| 5m buy the 15c dip, sell +10% | 4948 | 3422 | -$861.41 | 4256 | -$839.53 |  | -$2318.43 | -$3659.78 |
| JUMP, sell when bid beats model [Up] | 1911 | 1310 | -$64.47 | 1360 | -$39.50 | -$195.97 | -$188.74 | -$265.24 |
| JUMP, sell when bid beats model [No] | 1899 | 1198 | -$25.66 | 1397 | -$11.12 | -$30.98 | -$56.70 | -$67.57 |
| JUMP, sell when bid beats model [Both] | 3307 | 2210 | -$76.94 | 2484 | -$38.59 | -$180.02 | -$202.71 | -$316.33 |
| JUMP, sell +50% / -50% [Up] | 1911 | 1365 | -$65.71 | 1360 | -$53.79 | -$204.94 | -$160.68 | -$267.49 |
| JUMP, sell +50% / -50% [No] | 1899 | 1389 | -$34.91 | 1397 | -$10.46 | -$44.31 | -$86.80 | -$132.34 |
| JUMP, sell +50% / -50% [Both] | 3307 | 2427 | -$76.42 | 2484 | -$48.97 | -$184.82 | -$177.32 | -$323.22 |
| JUMP, hold to end [Up] | 1923 | 1498 | -$90.74 | 1369 | -$68.34 | -$272.32 | -$328.12 | -$407.13 |
| JUMP, hold to end [No] | 1913 | 1532 | -$20.52 | 1403 | -$0.29 | +$8.43 | -$27.79 | -$92.92 |
| JUMP, hold to end [Both] | 3328 | 2663 | -$99.71 | 2497 | -$66.95 | -$252.44 | -$319.70 | -$462.34 |
| JUMP any second, sell when bid beats model [Up] | 3563 | 1944 | -$156.35 | 3548 | -$157.14 | -$187.78 | -$316.19 | -$528.60 |
| JUMP any second, sell when bid beats model [No] | 3523 | 1625 | -$129.06 | 3500 | -$121.86 | -$156.95 | -$248.86 | -$323.33 |
| JUMP any second, sell when bid beats model [Both] | 5136 | 2814 | -$176.41 | 5117 | -$169.46 | -$197.61 | -$431.37 | -$582.86 |
| stream copy: lock at 92%+ | 4589 | 4249 | -$31.03 | 4563 | -$22.57 |  | -$139.71 | -$151.55 |
| stream copy: 92%+ or call at 1:00 | 5416 | 4828 | -$64.67 | 5368 | -$35.82 |  | -$223.79 | -$299.97 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 983 | 922 | +$1.36 | 792 | +$5.50 |  | -$0.84 | +$5.32 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 977 | 692 | -$4.21 | 788 | -$0.78 |  | -$14.16 | -$17.03 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 977 | 801 | -$0.86 | 788 | +$0.78 |  | -$4.38 | -$7.05 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 977 | 910 | -$0.74 | 788 | +$3.69 |  | -$17.14 | -$6.73 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 977 | 824 | +$4.38 | 788 | +$4.47 |  | +$13.57 | +$18.60 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 977 | 880 | +$2.32 | 788 | +$2.21 |  | +$4.57 | +$9.58 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 977 | 915 | +$0.72 | 788 | +$4.73 |  | -$5.33 | +$2.07 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 977 | 692 | -$4.25 | 788 | -$0.78 |  | -$14.31 | -$17.18 |
| SL 5m, 3 min left, fav 90-97c, no stop | 820 | 771 | +$5.71 | 715 | +$9.99 |  | +$28.09 | +$26.50 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 814 | 566 | -$0.32 | 712 | +$4.17 |  | +$0.95 | -$1.05 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 814 | 670 | +$3.75 | 712 | +$6.23 |  | +$13.38 | +$23.79 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 814 | 757 | +$3.00 | 712 | +$7.92 |  | +$19.48 | +$13.06 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 814 | 659 | +$3.36 | 712 | +$7.29 |  | +$19.88 | +$26.63 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 814 | 718 | +$2.39 | 712 | +$6.38 |  | +$12.73 | +$17.09 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 814 | 762 | +$3.98 | 712 | +$8.20 |  | +$22.90 | +$17.69 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 814 | 566 | -$0.32 | 712 | +$4.17 |  | +$0.95 | -$1.05 |
| SL 15m, 3 min left, fav 90-97c, no stop | 308 | 285 | -$3.47 | 264 | -$2.83 |  | -$23.37 | -$18.85 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 306 | 203 | -$4.41 | 263 | -$1.35 |  | -$12.82 | -$18.22 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 306 | 238 | -$4.92 | 263 | -$3.02 |  | -$16.57 | -$26.45 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 306 | 280 | -$1.78 | 263 | -$0.86 |  | -$15.12 | -$10.75 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 306 | 235 | -$6.92 | 263 | -$5.48 |  | -$29.38 | -$36.37 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 306 | 262 | -$4.14 | 263 | -$2.54 |  | -$19.00 | -$22.99 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 306 | 282 | -$2.28 | 263 | -$1.88 |  | -$18.24 | -$13.01 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 306 | 203 | -$4.41 | 263 | -$1.35 |  | -$12.82 | -$18.22 |
| SL 15m, 5 min left, fav 90-97c, no stop | 328 | 315 | +$7.97 | 302 | +$8.68 |  | +$30.58 | +$38.27 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 326 | 230 | +$1.85 | 300 | +$1.80 |  | +$4.34 | +$6.93 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 326 | 273 | +$3.22 | 300 | +$4.56 |  | +$9.21 | +$16.19 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 326 | 308 | +$6.73 | 300 | +$7.27 |  | +$21.53 | +$31.69 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 326 | 256 | +$0.89 | 300 | +$2.14 |  | -$1.02 | +$2.99 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 326 | 295 | +$6.17 | 300 | +$6.78 |  | +$18.44 | +$28.39 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 326 | 308 | +$6.85 | 300 | +$6.86 |  | +$22.02 | +$32.26 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 326 | 230 | +$1.85 | 300 | +$1.80 |  | +$4.34 | +$6.93 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 10613 | 5173 | -$936.03 |
| rest: favorite 70-90c | 5708 | 4050 | -$307.02 |
| rest: 3c under model | 10384 | 4943 | -$988.26 |
| rest: 15m at best bid | 3633 | 1815 | -$194.26 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 44467 | $215479.20 | -$16919.20 | 184890 | 102c |
| pair bot: bid and 2c under | 73943 | $366268.80 | -$28298.80 | 319950 | 103c |
| pair bot: tight balance | 36612 | $184784.30 | -$13454.30 | 162480 | 104c |
| pair bot: all window, no balancing | 232627 | $1003462.10 | -$95482.10 | 879830 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 18 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 15m fade, 1 min left | +$11.57 | 50 | -$28.85 | 40 | +$40.42 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, no stop | +$9.99 | 355 | +$11.11 | 360 | -$1.12 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$9.91 | 260 | +$9.83 | 238 | +$0.09 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$8.68 | 154 | +$2.96 | 148 | +$5.72 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$8.20 | 353 | +$10.60 | 359 | -$2.39 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$7.92 | 353 | +$11.00 | 359 | -$3.08 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$7.29 | 353 | +$5.26 | 359 | +$2.02 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.27 | 153 | +$2.98 | 147 | +$4.29 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$6.86 | 153 | +$2.49 | 147 | +$4.36 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$6.78 | 153 | +$3.01 | 147 | +$3.77 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$6.38 | 353 | +$8.11 | 359 | -$1.73 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$6.23 | 353 | +$4.56 | 359 | +$1.67 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$5.50 | 418 | -$0.09 | 374 | +$5.59 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.73 | 416 | +$0.17 | 372 | +$4.56 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.56 | 153 | +$2.04 | 147 | +$2.52 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.47 | 416 | +$2.68 | 372 | +$1.79 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$4.17 | 353 | +$2.14 | 359 | +$2.03 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$4.17 | 353 | +$2.14 | 359 | +$2.03 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$4.11 | 44 | +$3.13 | 58 | +$0.98 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$3.69 | 416 | -$1.04 | 372 | +$4.73 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.21 | 416 | +$1.41 | 372 | +$0.81 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.14 | 153 | +$1.85 | 147 | +$0.29 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$1.80 | 153 | +$0.71 | 147 | +$1.09 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$1.80 | 153 | +$0.71 | 147 | +$1.09 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.78 | 416 | +$0.57 | 372 | +$0.21 | holding up |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| JUMP, hold to end [No] | -$0.29 | 698 | +$0.29 | 705 | -$0.58 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$0.49 | 73 | +$0.61 | 77 | -$1.10 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$0.78 | 416 | +$1.96 | 372 | -$2.74 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$0.78 | 416 | +$1.96 | 372 | -$2.74 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.86 | 126 | -$0.49 | 137 | -$0.37 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.92 | 38 | +$1.81 | 40 | -$2.73 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.17 | 53 | -$1.15 | 40 | -$0.02 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$1.35 | 126 | +$0.05 | 137 | -$1.40 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$1.35 | 126 | +$0.05 | 137 | -$1.40 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.88 | 126 | -$1.77 | 137 | -$0.11 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.54 | 126 | -$2.02 | 137 | -$0.51 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.83 | 126 | -$2.75 | 138 | -$0.08 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$3.02 | 126 | -$1.11 | 137 | -$1.91 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.48 | 126 | -$1.56 | 137 | -$3.92 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$6.46 | 122 | -$8.11 | 99 | +$1.65 | losing |
| JUMP, sell +50% / -50% [No] | -$10.46 | 695 | -$5.01 | 702 | -$5.45 | losing |
| near close underdog 5m | -$10.66 | 7 | -$7.46 | 3 | -$3.19 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$11.12 | 695 | -$11.27 | 702 | +$0.15 | losing |
| 15m momentum, 11 min left | -$19.91 | 572 | -$4.23 | 557 | -$15.67 | losing |
| stream copy: lock at 92%+ | -$22.57 | 2269 | -$18.90 | 2294 | -$3.67 | losing |
| 5m underdog, 2 min left, 25-40c | -$29.12 | 138 | -$5.38 | 130 | -$23.74 | losing |
| stream copy: 92%+ or call at 1:00 | -$35.82 | 2650 | -$28.37 | 2718 | -$7.45 | losing |
| JUMP, sell when bid beats model [Both] | -$38.59 | 1203 | -$29.84 | 1281 | -$8.75 | losing |
| JUMP, sell when bid beats model [Up] | -$39.50 | 647 | -$29.17 | 713 | -$10.33 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$40.66 | 112 | -$30.19 | 101 | -$10.47 | losing |
| JUMP, sell +50% / -50% [Both] | -$48.97 | 1203 | -$25.10 | 1281 | -$23.87 | losing |
| JUMP, sell +50% / -50% [Up] | -$53.79 | 647 | -$29.66 | 713 | -$24.13 | losing |
| JUMP, hold to end [Both] | -$66.95 | 1210 | -$32.12 | 1287 | -$34.83 | losing |
| JUMP, hold to end [Up] | -$68.34 | 652 | -$42.19 | 717 | -$26.15 | losing |
| JUMP any second, sell when bid beats model [No] | -$121.86 | 1756 | -$60.94 | 1744 | -$60.92 | losing |
| JUMP any second, sell when bid beats model [Up] | -$157.14 | 1770 | -$75.75 | 1778 | -$81.38 | losing |
| JUMP any second, sell when bid beats model [Both] | -$169.46 | 2532 | -$90.56 | 2585 | -$78.90 | losing |
| 5m buy the 15c dip, sell +10% | -$839.53 | 2088 | -$365.49 | 2168 | -$474.04 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 1001 | 648 | -$6.05 | -$37.56 | -$7.96 |
| COMBO: 5m underdog, else early exit | realistic | 746 | 486 | -$17.00 | -$41.98 | -$20.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 988 | 643 | -$7.54 | -$39.22 | -$9.45 |
| COMBO + pause underdog 1h after 6 losses | realistic | 737 | 486 | -$9.96 | -$41.49 | -$13.33 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 924 | 634 | +$22.42 | -$18.80 | -$2.73 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 693 | 479 | +$12.88 | -$23.32 | -$1.62 |

## Live vs paper, same dates only

Dec 29 17:17 UTC (first real bet) to Jan 02 01:10 UTC. About $1 a bet, full fee everywhere. Paper also covers windows live skipped (calm markets, rule B after Dec 30, downtime).

| Rule | Real bets | Real $ | Paper, same bets $ | Orders missed | Paper $ on missed | Paper, all windows | Paper $, all windows |
|---|---|---|---|---|---|---|---|
| A | 42 | +$0.61 | +$0.61 | 10 | +$0.38 | 105 | -$1.34 |
| B | 22 | -$1.22 | -$1.40 | 1 | +$0.05 | 140 | -$4.88 |

Real total: -$0.62.

## Rule A buy limit test: 1c vs 2c over the price seen (paper only)

Realistic fills. 'Extra' = trades only the 2c limit caught.

| Period | 1c trades | 1c $ | 2c trades | 2c $ | Extra trades | Extra wins | Extra $ |
|---|---|---|---|---|---|---|---|
| All data | 498 | +$9.91 | 561 | +$11.80 | 63 | 58 | +$1.89 |
| Since live | 87 | -$1.75 | 95 | -$1.99 | 8 | 7 | -$0.24 |
