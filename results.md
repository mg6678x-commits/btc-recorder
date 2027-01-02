# Paper results

Updated 2027-01-02 05:41 UTC. 7295 windows traded. No real money.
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
| 5m, 4 min left, 60-75c, 04-08 UTC | 337 | 231 | -$1.87 | 225 | -$4.53 |  | +$8.41 | -$0.51 |
| 5m underdog, 2 min left, 25-40c | 414 | 124 | -$24.78 | 269 | -$30.17 |  | -$53.15 | -$34.23 |
| 5m volatility gap 3 sigma, 4 min left | 128 | 119 | +$5.50 | 102 | +$4.11 |  | +$25.10 | +$29.43 |
| 15m momentum, 11 min left | 1339 | 822 | -$28.71 | 1134 | -$21.14 |  | -$83.64 | -$153.82 |
| 15m fade, 1 min left | 122 | 51 | -$0.52 | 90 | +$11.57 |  | -$44.71 | -$83.28 |
| 15m BTC-only model, 2 min left, 12c edge | 295 | 76 | -$24.38 | 214 | -$41.73 |  | -$15.00 | -$23.50 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.20 | 1 | +$0.32 |  | -$0.38 | -$0.38 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 622 | 547 | +$12.76 | 499 | +$10.08 |  | +$51.62 | +$62.55 |
| 5m buy the 15c dip, sell +10% | 4970 | 3438 | -$865.05 | 4273 | -$841.99 |  | -$2330.93 | -$3677.43 |
| JUMP, sell when bid beats model [Up] | 1919 | 1312 | -$66.92 | 1366 | -$40.91 | -$200.37 | -$191.94 | -$270.78 |
| JUMP, sell when bid beats model [No] | 1913 | 1203 | -$28.24 | 1407 | -$13.51 | -$36.65 | -$60.84 | -$76.14 |
| JUMP, sell when bid beats model [Both] | 3323 | 2217 | -$79.54 | 2497 | -$41.30 | -$186.77 | -$207.07 | -$324.18 |
| JUMP, sell +50% / -50% [Up] | 1919 | 1367 | -$69.33 | 1366 | -$56.16 | -$210.51 | -$165.50 | -$275.73 |
| JUMP, sell +50% / -50% [No] | 1913 | 1399 | -$34.55 | 1407 | -$10.41 | -$47.08 | -$82.09 | -$129.22 |
| JUMP, sell +50% / -50% [Both] | 3323 | 2438 | -$76.70 | 2497 | -$49.24 | -$188.17 | -$177.67 | -$324.14 |
| JUMP, hold to end [Up] | 1931 | 1502 | -$93.93 | 1375 | -$72.11 | -$279.11 | -$333.01 | -$417.66 |
| JUMP, hold to end [No] | 1927 | 1542 | -$20.85 | 1413 | -$0.87 | +$1.73 | -$23.63 | -$91.65 |
| JUMP, hold to end [Both] | 3344 | 2675 | -$100.28 | 2510 | -$68.18 | -$259.89 | -$322.21 | -$465.73 |
| JUMP any second, sell when bid beats model [Up] | 3577 | 1947 | -$160.59 | 3562 | -$162.16 | -$191.44 | -$321.51 | -$537.38 |
| JUMP any second, sell when bid beats model [No] | 3541 | 1633 | -$130.12 | 3518 | -$124.28 | -$160.03 | -$252.64 | -$327.57 |
| JUMP any second, sell when bid beats model [Both] | 5157 | 2822 | -$179.94 | 5138 | -$173.83 | -$201.21 | -$437.02 | -$592.18 |
| stream copy: lock at 92%+ | 4606 | 4265 | -$30.70 | 4580 | -$22.28 |  | -$138.90 | -$150.00 |
| stream copy: 92%+ or call at 1:00 | 5440 | 4850 | -$61.28 | 5392 | -$33.35 |  | -$210.27 | -$283.16 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 986 | 925 | +$1.54 | 794 | +$5.66 |  | -$0.06 | +$6.23 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 980 | 694 | -$4.23 | 790 | -$0.78 |  | -$14.39 | -$17.19 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 980 | 803 | -$1.00 | 790 | +$0.60 |  | -$5.19 | -$7.81 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 980 | 913 | -$0.56 | 790 | +$3.84 |  | -$16.36 | -$5.83 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 980 | 826 | +$4.23 | 790 | +$4.31 |  | +$12.71 | +$17.78 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 980 | 882 | +$1.82 | 790 | +$1.43 |  | +$2.33 | +$7.04 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 980 | 918 | +$0.90 | 790 | +$4.88 |  | -$4.56 | +$2.97 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 980 | 694 | -$4.26 | 790 | -$0.78 |  | -$14.54 | -$17.35 |
| SL 5m, 3 min left, fav 90-97c, no stop | 826 | 777 | +$6.16 | 720 | +$10.33 |  | +$29.53 | +$28.67 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 820 | 571 | -$0.09 | 717 | +$4.32 |  | +$1.09 | -$0.45 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 820 | 676 | +$4.20 | 717 | +$6.57 |  | +$14.82 | +$25.53 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 820 | 763 | +$3.44 | 717 | +$8.26 |  | +$20.92 | +$15.23 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 820 | 664 | +$3.58 | 717 | +$7.40 |  | +$19.96 | +$27.16 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 820 | 724 | +$2.84 | 717 | +$6.72 |  | +$14.17 | +$18.84 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 820 | 768 | +$4.43 | 717 | +$8.55 |  | +$24.34 | +$19.85 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 820 | 571 | -$0.09 | 717 | +$4.32 |  | +$1.09 | -$0.45 |
| SL 15m, 3 min left, fav 90-97c, no stop | 309 | 286 | -$3.27 | 265 | -$2.70 |  | -$22.41 | -$17.88 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 307 | 204 | -$4.21 | 264 | -$1.22 |  | -$11.85 | -$17.25 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 307 | 239 | -$4.73 | 264 | -$2.90 |  | -$15.60 | -$25.49 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 307 | 281 | -$1.59 | 264 | -$0.73 |  | -$14.15 | -$9.78 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 307 | 236 | -$6.73 | 264 | -$5.36 |  | -$28.42 | -$35.41 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 307 | 263 | -$3.95 | 264 | -$2.41 |  | -$18.03 | -$22.03 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 307 | 283 | -$2.08 | 264 | -$1.75 |  | -$17.27 | -$12.05 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 307 | 204 | -$4.21 | 264 | -$1.22 |  | -$11.85 | -$17.25 |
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
| rest: at best bid | 10660 | 5196 | -$944.53 |
| rest: favorite 70-90c | 5737 | 4072 | -$306.46 |
| rest: 3c under model | 10430 | 4965 | -$998.21 |
| rest: 15m at best bid | 3649 | 1823 | -$194.69 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 44648 | $216361.10 | -$16951.10 | 185640 | 102c |
| pair bot: bid and 2c under | 74253 | $367813.80 | -$28393.80 | 321310 | 103c |
| pair bot: tight balance | 36759 | $185522.20 | -$13502.20 | 163140 | 104c |
| pair bot: all window, no balancing | 233644 | $1007808.10 | -$95808.10 | 883820 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 19 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 15m fade, 1 min left | +$11.57 | 50 | -$28.85 | 40 | +$40.42 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, no stop | +$10.33 | 356 | +$11.22 | 364 | -$0.89 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$10.08 | 260 | +$9.83 | 239 | +$0.25 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$8.68 | 155 | +$3.06 | 147 | +$5.62 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$8.55 | 354 | +$10.71 | 363 | -$2.17 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$8.26 | 354 | +$11.12 | 363 | -$2.85 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$7.40 | 354 | +$5.38 | 363 | +$2.02 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.27 | 154 | +$2.41 | 146 | +$4.86 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$6.86 | 154 | +$1.94 | 146 | +$4.91 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$6.78 | 154 | +$2.49 | 146 | +$4.30 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$6.72 | 354 | +$8.22 | 363 | -$1.50 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$6.57 | 354 | +$4.56 | 363 | +$2.02 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$5.66 | 422 | +$0.17 | 372 | +$5.48 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.88 | 420 | +$0.43 | 370 | +$4.45 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.56 | 154 | +$1.59 | 146 | +$2.97 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$4.32 | 354 | +$2.14 | 363 | +$2.18 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$4.32 | 354 | +$2.14 | 363 | +$2.18 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.31 | 420 | +$2.64 | 370 | +$1.67 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$4.11 | 44 | +$3.13 | 58 | +$0.98 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$3.84 | 420 | -$0.78 | 370 | +$4.62 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.14 | 154 | +$1.54 | 146 | +$0.60 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$1.80 | 154 | +$0.56 | 146 | +$1.23 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$1.80 | 154 | +$0.56 | 146 | +$1.23 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$1.43 | 420 | +$1.02 | 370 | +$0.41 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.60 | 420 | +$0.42 | 370 | +$0.18 | holding up |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| 15m, 3 min left, 90-95c, BTC $30+ | -$0.49 | 75 | +$0.76 | 75 | -$1.26 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.73 | 128 | -$0.34 | 136 | -$0.39 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$0.78 | 420 | +$1.94 | 370 | -$2.71 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$0.78 | 420 | +$1.94 | 370 | -$2.71 | losing |
| JUMP, hold to end [No] | -$0.87 | 700 | +$0.37 | 713 | -$1.24 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.92 | 38 | +$1.81 | 40 | -$2.73 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.17 | 54 | -$1.08 | 39 | -$0.09 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$1.22 | 128 | -$0.10 | 136 | -$1.12 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$1.22 | 128 | -$0.10 | 136 | -$1.12 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.75 | 128 | -$1.61 | 136 | -$0.14 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.41 | 128 | -$2.62 | 136 | +$0.21 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.70 | 128 | -$2.60 | 137 | -$0.10 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.90 | 128 | -$1.33 | 136 | -$1.56 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.53 | 122 | -$8.11 | 103 | +$3.58 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.36 | 128 | -$1.79 | 136 | -$3.57 | losing |
| JUMP, sell +50% / -50% [No] | -$10.41 | 697 | -$4.93 | 710 | -$5.49 | losing |
| near close underdog 5m | -$10.66 | 7 | -$7.46 | 3 | -$3.19 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$13.51 | 697 | -$11.19 | 710 | -$2.32 | losing |
| 15m momentum, 11 min left | -$21.14 | 573 | -$4.04 | 561 | -$17.11 | losing |
| stream copy: lock at 92%+ | -$22.28 | 2280 | -$17.97 | 2300 | -$4.31 | losing |
| 5m underdog, 2 min left, 25-40c | -$30.17 | 138 | -$5.38 | 131 | -$24.79 | losing |
| stream copy: 92%+ or call at 1:00 | -$33.35 | 2662 | -$28.49 | 2730 | -$4.87 | losing |
| JUMP, sell when bid beats model [Up] | -$40.91 | 648 | -$29.12 | 718 | -$11.79 | losing |
| JUMP, sell when bid beats model [Both] | -$41.30 | 1206 | -$29.71 | 1291 | -$11.59 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$41.73 | 112 | -$30.19 | 102 | -$11.54 | losing |
| JUMP, sell +50% / -50% [Both] | -$49.24 | 1206 | -$24.97 | 1291 | -$24.27 | losing |
| JUMP, sell +50% / -50% [Up] | -$56.16 | 648 | -$29.61 | 718 | -$26.55 | losing |
| JUMP, hold to end [Both] | -$68.18 | 1213 | -$31.99 | 1297 | -$36.19 | losing |
| JUMP, hold to end [Up] | -$72.11 | 653 | -$42.14 | 722 | -$29.97 | losing |
| JUMP any second, sell when bid beats model [No] | -$124.28 | 1764 | -$60.99 | 1754 | -$63.29 | losing |
| JUMP any second, sell when bid beats model [Up] | -$162.16 | 1776 | -$75.23 | 1786 | -$86.93 | losing |
| JUMP any second, sell when bid beats model [Both] | -$173.83 | 2543 | -$90.48 | 2595 | -$83.35 | losing |
| 5m buy the 15c dip, sell +10% | -$841.99 | 2099 | -$369.72 | 2174 | -$472.27 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 1004 | 649 | -$7.99 | -$37.60 | -$7.99 |
| COMBO: 5m underdog, else early exit | realistic | 748 | 487 | -$17.89 | -$41.98 | -$20.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 990 | 644 | -$8.43 | -$39.22 | -$9.45 |
| COMBO + pause underdog 1h after 6 losses | realistic | 739 | 487 | -$10.85 | -$41.49 | -$13.33 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 927 | 635 | +$20.48 | -$18.83 | -$2.73 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 695 | 480 | +$11.99 | -$23.32 | -$1.62 |

## Live vs paper, same dates only

Dec 29 17:17 UTC (first real bet) to Jan 02 03:14 UTC. About $1 a bet, full fee everywhere. Paper also covers windows live skipped (calm markets, rule B after Dec 30, downtime).

| Rule | Real bets | Real $ | Paper, same bets $ | Orders missed | Paper $ on missed | Paper, all windows | Paper $, all windows |
|---|---|---|---|---|---|---|---|
| A | 42 | +$0.61 | +$0.61 | 10 | +$0.38 | 107 | -$2.14 |
| B | 22 | -$1.22 | -$1.40 | 1 | +$0.05 | 146 | -$6.39 |

Real total: -$0.62.

## Rule A buy limit test: 1c vs 2c over the price seen (paper only)

Realistic fills. 'Extra' = trades only the 2c limit caught.

| Period | 1c trades | 1c $ | 2c trades | 2c $ | Extra trades | Extra wins | Extra $ |
|---|---|---|---|---|---|---|---|
| All data | 499 | +$10.08 | 562 | +$11.97 | 63 | 58 | +$1.89 |
| Since live | 88 | -$1.58 | 96 | -$1.82 | 8 | 7 | -$0.24 |
