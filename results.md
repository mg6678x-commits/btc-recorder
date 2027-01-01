# Paper results

Updated 2027-01-01 01:18 UTC. 6873 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 12 | 0 | -$12.23 | 9 | -$9.59 |  | -$12.23 | -$12.23 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 172 | 158 | -$0.57 | 143 | -$1.04 |  | -$1.40 | -$3.19 |
| 15m, 3 min left, 90-95c, BTC $50+ | 114 | 105 | -$0.36 | 92 | -$1.26 |  | +$0.93 | -$2.29 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 98 | 88 | +$1.27 | 72 | -$1.83 |  | +$1.02 | +$3.89 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 312 | 213 | +$2.51 | 205 | -$4.07 |  | +$18.86 | +$17.75 |
| 5m underdog, 2 min left, 25-40c | 393 | 118 | -$7.31 | 255 | -$29.07 |  | -$27.77 | -$4.69 |
| 5m volatility gap 3 sigma, 4 min left | 118 | 110 | +$5.77 | 94 | +$3.96 |  | +$25.96 | +$30.66 |
| 15m momentum, 11 min left | 1277 | 788 | +$6.70 | 1081 | -$13.09 |  | +$7.62 | -$21.18 |
| 15m fade, 1 min left | 116 | 49 | +$6.61 | 86 | +$14.74 |  | -$33.30 | -$60.05 |
| 15m BTC-only model, 2 min left, 12c edge | 280 | 76 | +$1.42 | 202 | -$29.01 |  | +$16.34 | +$13.95 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 591 | 522 | +$18.44 | 473 | +$11.42 |  | +$73.57 | +$90.31 |
| 5m buy the 15c dip, sell +10% | 4701 | 3413 | -$504.94 | 4037 | -$808.99 |  | -$1455.28 | -$2190.05 |
| JUMP, sell when bid beats model [Up] | 1818 | 1251 | -$31.09 | 1303 | -$36.77 | -$107.05 | -$108.44 | -$132.81 |
| JUMP, sell when bid beats model [No] | 1812 | 1149 | +$5.69 | 1341 | -$12.40 | +$43.00 | +$14.20 | +$47.90 |
| JUMP, sell when bid beats model [Both] | 3154 | 2117 | -$22.74 | 2383 | -$37.82 | -$47.61 | -$68.54 | -$86.53 |
| JUMP, sell +50% / -50% [Up] | 1818 | 1305 | -$29.50 | 1303 | -$51.18 | -$105.35 | -$61.16 | -$112.36 |
| JUMP, sell +50% / -50% [No] | 1812 | 1324 | -$8.13 | 1341 | -$11.50 | +$16.08 | -$6.03 | -$11.19 |
| JUMP, sell +50% / -50% [Both] | 3154 | 2319 | -$25.38 | 2383 | -$49.31 | -$58.15 | -$21.64 | -$97.85 |
| JUMP, hold to end [Up] | 1828 | 1432 | -$59.40 | 1312 | -$64.46 | -$190.15 | -$226.20 | -$261.21 |
| JUMP, hold to end [No] | 1825 | 1461 | -$0.08 | 1347 | -$1.44 | +$54.04 | +$38.30 | -$0.14 |
| JUMP, hold to end [Both] | 3172 | 2546 | -$53.19 | 2396 | -$64.97 | -$134.67 | -$162.76 | -$251.31 |
| JUMP any second, sell when bid beats model [Up] | 3381 | 1853 | -$66.85 | 3365 | -$143.97 | -$67.06 | -$152.36 | -$243.20 |
| JUMP any second, sell when bid beats model [No] | 3336 | 1557 | -$37.91 | 3314 | -$116.10 | -$36.71 | -$82.16 | -$72.09 |
| JUMP any second, sell when bid beats model [Both] | 4866 | 2677 | -$63.57 | 4846 | -$154.82 | -$48.81 | -$211.46 | -$224.98 |
| stream copy: lock at 92%+ | 4346 | 4028 | -$10.03 | 4320 | -$17.03 |  | -$56.01 | -$47.36 |
| stream copy: 92%+ or call at 1:00 | 5126 | 4575 | -$34.27 | 5079 | -$30.67 |  | -$104.49 | -$150.38 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 928 | 873 | +$7.11 | 747 | +$6.39 |  | +$19.83 | +$32.52 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 923 | 650 | +$0.61 | 743 | -$1.73 |  | -$1.05 | +$3.81 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 923 | 757 | +$4.23 | 743 | -$0.12 |  | +$13.33 | +$17.43 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 923 | 862 | +$4.28 | 743 | +$4.09 |  | +$3.32 | +$17.74 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 923 | 779 | +$8.74 | 743 | +$3.81 |  | +$28.66 | +$39.59 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 923 | 834 | +$8.17 | 743 | +$2.56 |  | +$22.67 | +$37.30 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 923 | 867 | +$6.57 | 743 | +$5.62 |  | +$15.80 | +$29.80 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 923 | 650 | +$0.57 | 743 | -$1.73 |  | -$1.21 | +$3.64 |
| SL 5m, 3 min left, fav 90-97c, no stop | 760 | 719 | +$12.60 | 666 | +$11.60 |  | +$50.33 | +$59.27 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 755 | 532 | +$5.54 | 663 | +$4.77 |  | +$16.19 | +$22.37 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 755 | 628 | +$10.71 | 663 | +$7.44 |  | +$33.41 | +$48.72 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 755 | 708 | +$10.60 | 663 | +$10.91 |  | +$41.05 | +$49.44 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 755 | 618 | +$11.13 | 663 | +$8.91 |  | +$39.01 | +$51.29 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 755 | 673 | +$9.75 | 663 | +$8.20 |  | +$31.57 | +$45.34 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 755 | 712 | +$12.03 | 663 | +$10.82 |  | +$46.00 | +$56.28 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 755 | 532 | +$5.54 | 663 | +$4.77 |  | +$16.19 | +$22.37 |
| SL 15m, 3 min left, fav 90-97c, no stop | 291 | 269 | -$2.57 | 251 | -$2.71 |  | -$18.97 | -$14.40 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 289 | 190 | -$2.20 | 250 | -$0.92 |  | -$8.10 | -$10.22 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 289 | 225 | -$2.49 | 250 | -$2.52 |  | -$9.84 | -$15.01 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 289 | 264 | -$0.93 | 250 | -$0.89 |  | -$11.02 | -$6.54 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 289 | 220 | -$5.33 | 250 | -$5.33 |  | -$25.37 | -$28.96 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 289 | 247 | -$2.73 | 250 | -$2.43 |  | -$14.31 | -$16.01 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 289 | 266 | -$1.41 | 250 | -$1.84 |  | -$14.06 | -$8.72 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 289 | 190 | -$2.20 | 250 | -$0.92 |  | -$8.10 | -$10.22 |
| SL 15m, 5 min left, fav 90-97c, no stop | 311 | 300 | +$10.03 | 285 | +$9.73 |  | +$41.72 | +$48.66 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 309 | 220 | +$3.89 | 283 | +$2.89 |  | +$9.71 | +$15.71 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 309 | 261 | +$5.77 | 283 | +$5.19 |  | +$18.55 | +$28.30 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 309 | 293 | +$8.54 | 283 | +$7.93 |  | +$31.24 | +$40.80 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 309 | 245 | +$3.16 | 283 | +$2.90 |  | +$5.14 | +$12.88 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 309 | 280 | +$7.67 | 283 | +$6.97 |  | +$26.05 | +$35.91 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 309 | 293 | +$8.80 | 283 | +$7.65 |  | +$32.44 | +$42.09 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 309 | 220 | +$3.89 | 283 | +$2.89 |  | +$9.71 | +$15.71 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 10041 | 4893 | -$880.10 |
| rest: favorite 70-90c | 5426 | 3846 | -$294.47 |
| rest: 3c under model | 9823 | 4674 | -$918.59 |
| rest: 15m at best bid | 3438 | 1718 | -$179.68 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 42160 | $204367.20 | -$16077.20 | 175350 | 102c |
| pair bot: bid and 2c under | 70182 | $347745.50 | -$26815.50 | 303820 | 103c |
| pair bot: tight balance | 34719 | $175291.60 | -$12801.60 | 154120 | 104c |
| pair bot: all window, no balancing | 220932 | $953328.50 | -$89898.50 | 836990 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 22 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 15m fade, 1 min left | +$14.74 | 48 | -$28.10 | 38 | +$42.84 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, no stop | +$11.60 | 329 | +$10.16 | 337 | +$1.43 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$11.42 | 252 | +$8.56 | 221 | +$2.86 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$10.91 | 327 | +$9.97 | 336 | +$0.94 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$10.82 | 327 | +$9.65 | 336 | +$1.16 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$9.73 | 146 | +$2.43 | 139 | +$7.30 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$8.91 | 327 | +$4.56 | 336 | +$4.35 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.20 | 327 | +$6.53 | 336 | +$1.68 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.93 | 145 | +$2.46 | 138 | +$5.47 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.65 | 145 | +$1.97 | 138 | +$5.68 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$7.44 | 327 | +$3.71 | 336 | +$3.73 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$6.97 | 145 | +$2.91 | 138 | +$4.06 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$6.39 | 399 | +$0.64 | 348 | +$5.75 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.62 | 397 | +$0.90 | 346 | +$4.72 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$5.19 | 145 | +$2.16 | 138 | +$3.03 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$4.77 | 327 | +$1.72 | 336 | +$3.05 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$4.77 | 327 | +$1.72 | 336 | +$3.05 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$4.09 | 397 | -$0.40 | 346 | +$4.49 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$3.96 | 43 | +$3.09 | 51 | +$0.87 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.81 | 397 | +$2.49 | 346 | +$1.32 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.90 | 145 | +$2.32 | 138 | +$0.58 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.89 | 145 | +$0.78 | 138 | +$2.11 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.89 | 145 | +$0.78 | 138 | +$2.11 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.56 | 397 | +$1.19 | 346 | +$1.38 | holding up |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.12 | 397 | +$0.42 | 346 | -$0.54 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.89 | 121 | -$0.87 | 129 | -$0.02 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.92 | 121 | -$0.18 | 129 | -$0.73 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.92 | 121 | -$0.18 | 129 | -$0.73 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$1.04 | 70 | +$0.33 | 73 | -$1.37 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.26 | 53 | -$1.15 | 39 | -$0.10 | losing |
| JUMP, hold to end [No] | -$1.44 | 667 | +$1.67 | 680 | -$3.11 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$1.73 | 397 | +$1.47 | 346 | -$3.20 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$1.73 | 397 | +$1.47 | 346 | -$3.20 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$1.83 | 35 | +$1.31 | 37 | -$3.14 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.84 | 121 | -$2.15 | 129 | +$0.31 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.43 | 121 | -$2.00 | 129 | -$0.43 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.52 | 121 | -$1.23 | 129 | -$1.29 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.71 | 121 | -$3.13 | 130 | +$0.42 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.07 | 106 | -$3.65 | 99 | -$0.41 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.33 | 121 | -$1.74 | 129 | -$3.59 | losing |
| near close underdog 5m | -$9.59 | 7 | -$7.46 | 2 | -$2.13 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$11.50 | 664 | -$3.40 | 677 | -$8.11 | losing |
| JUMP, sell when bid beats model [No] | -$12.40 | 664 | -$8.09 | 677 | -$4.30 | losing |
| 15m momentum, 11 min left | -$13.09 | 546 | -$4.74 | 535 | -$8.34 | losing |
| stream copy: lock at 92%+ | -$17.03 | 2158 | -$19.95 | 2162 | +$2.92 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$29.01 | 105 | -$26.15 | 97 | -$2.86 | losing |
| 5m underdog, 2 min left, 25-40c | -$29.07 | 132 | -$3.09 | 123 | -$25.98 | losing |
| stream copy: 92%+ or call at 1:00 | -$30.67 | 2520 | -$29.21 | 2559 | -$1.46 | losing |
| JUMP, sell when bid beats model [Up] | -$36.77 | 614 | -$28.34 | 689 | -$8.43 | losing |
| JUMP, sell when bid beats model [Both] | -$37.82 | 1146 | -$25.31 | 1237 | -$12.52 | losing |
| JUMP, sell +50% / -50% [Both] | -$49.31 | 1146 | -$21.84 | 1237 | -$27.47 | losing |
| JUMP, sell +50% / -50% [Up] | -$51.18 | 614 | -$29.27 | 689 | -$21.91 | losing |
| JUMP, hold to end [Up] | -$64.46 | 618 | -$42.63 | 694 | -$21.83 | losing |
| JUMP, hold to end [Both] | -$64.97 | 1152 | -$27.18 | 1244 | -$37.79 | losing |
| JUMP any second, sell when bid beats model [No] | -$116.10 | 1674 | -$51.40 | 1640 | -$64.70 | losing |
| JUMP any second, sell when bid beats model [Up] | -$143.97 | 1679 | -$85.33 | 1686 | -$58.65 | losing |
| JUMP any second, sell when bid beats model [Both] | -$154.82 | 2408 | -$89.88 | 2438 | -$64.94 | losing |
| 5m buy the 15c dip, sell +10% | -$808.99 | 1988 | -$358.97 | 2049 | -$450.02 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 953 | 619 | +$15.00 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 709 | 463 | -$15.32 | -$37.06 | -$15.44 |
| COMBO + pause underdog 1h after 6 losses | simple | 940 | 614 | +$13.05 | -$22.89 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 700 | 463 | -$8.28 | -$36.56 | -$8.41 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 878 | 605 | +$38.59 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 658 | 456 | +$12.46 | -$20.50 | -$1.62 |
