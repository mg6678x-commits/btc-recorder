# Paper results

Updated 2027-01-01 17:35 UTC. 7102 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 13 | 0 | -$13.30 | 10 | -$10.66 |  | -$13.30 | -$13.30 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 177 | 163 | -$0.21 | 147 | -$0.75 |  | +$0.42 | -$1.37 |
| 15m, 3 min left, 90-95c, BTC $50+ | 114 | 105 | -$0.36 | 92 | -$1.26 |  | +$0.93 | -$2.29 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 105 | 95 | +$2.22 | 78 | -$0.92 |  | +$5.76 | +$8.63 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 330 | 224 | +$0.12 | 221 | -$6.46 |  | +$10.46 | +$5.07 |
| 5m underdog, 2 min left, 25-40c | 399 | 119 | -$10.62 | 259 | -$33.27 |  | -$31.08 | -$8.01 |
| 5m volatility gap 3 sigma, 4 min left | 126 | 118 | +$7.10 | 100 | +$5.06 |  | +$32.61 | +$37.31 |
| 15m momentum, 11 min left | 1311 | 808 | +$3.78 | 1113 | -$14.56 |  | -$6.28 | -$31.83 |
| 15m fade, 1 min left | 120 | 50 | +$3.87 | 88 | +$12.61 |  | -$38.13 | -$72.43 |
| 15m BTC-only model, 2 min left, 12c edge | 286 | 76 | -$4.91 | 206 | -$33.24 |  | +$7.90 | +$1.28 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 611 | 539 | +$18.35 | 490 | +$11.75 |  | +$74.54 | +$89.57 |
| 5m buy the 15c dip, sell +10% | 4844 | 3516 | -$522.35 | 4160 | -$830.82 |  | -$1518.74 | -$2277.60 |
| JUMP, sell when bid beats model [Up] | 1870 | 1286 | -$33.57 | 1340 | -$37.65 | -$117.20 | -$113.09 | -$142.11 |
| JUMP, sell when bid beats model [No] | 1860 | 1180 | +$6.07 | 1376 | -$11.52 | +$42.51 | +$19.69 | +$50.91 |
| JUMP, sell when bid beats model [Both] | 3239 | 2175 | -$23.48 | 2445 | -$37.71 | -$52.02 | -$65.81 | -$91.56 |
| JUMP, sell +50% / -50% [Up] | 1870 | 1340 | -$34.08 | 1340 | -$52.92 | -$119.74 | -$71.34 | -$131.12 |
| JUMP, sell +50% / -50% [No] | 1860 | 1361 | -$7.65 | 1376 | -$10.65 | +$18.17 | -$4.17 | -$10.02 |
| JUMP, sell +50% / -50% [Both] | 3239 | 2383 | -$26.36 | 2445 | -$49.28 | -$61.29 | -$27.65 | -$103.92 |
| JUMP, hold to end [Up] | 1881 | 1470 | -$67.34 | 1349 | -$66.83 | -$209.86 | -$257.72 | -$301.25 |
| JUMP, hold to end [No] | 1874 | 1503 | +$2.51 | 1382 | +$0.48 | +$60.30 | +$49.94 | +$12.84 |
| JUMP, hold to end [Both] | 3259 | 2616 | -$57.03 | 2458 | -$65.45 | -$145.65 | -$184.69 | -$270.18 |
| JUMP any second, sell when bid beats model [Up] | 3489 | 1916 | -$71.08 | 3473 | -$148.80 | -$74.10 | -$147.47 | -$249.77 |
| JUMP any second, sell when bid beats model [No] | 3442 | 1603 | -$41.06 | 3420 | -$117.94 | -$37.11 | -$86.24 | -$85.92 |
| JUMP any second, sell when bid beats model [Both] | 5024 | 2765 | -$66.42 | 5004 | -$156.83 | -$49.55 | -$207.53 | -$227.60 |
| stream copy: lock at 92%+ | 4494 | 4169 | -$6.48 | 4468 | -$13.55 |  | -$43.15 | -$30.11 |
| stream copy: 92%+ or call at 1:00 | 5296 | 4732 | -$28.23 | 5249 | -$24.94 |  | -$86.52 | -$122.12 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 962 | 906 | +$8.23 | 777 | +$7.47 |  | +$24.85 | +$38.08 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 957 | 679 | +$1.25 | 773 | -$0.74 |  | +$0.78 | +$6.85 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 957 | 787 | +$4.68 | 773 | +$0.80 |  | +$14.65 | +$19.45 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 957 | 895 | +$5.41 | 773 | +$5.17 |  | +$8.34 | +$23.30 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 957 | 810 | +$9.80 | 773 | +$4.89 |  | +$33.35 | +$44.73 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 957 | 866 | +$9.14 | 773 | +$3.70 |  | +$28.52 | +$42.04 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 957 | 900 | +$7.69 | 773 | +$6.70 |  | +$20.82 | +$35.36 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 957 | 679 | +$1.22 | 773 | -$0.74 |  | +$0.61 | +$6.69 |
| SL 5m, 3 min left, fav 90-97c, no stop | 796 | 754 | +$14.22 | 700 | +$13.27 |  | +$58.00 | +$67.32 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 790 | 556 | +$5.67 | 697 | +$5.64 |  | +$15.58 | +$22.38 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 790 | 659 | +$11.84 | 697 | +$8.90 |  | +$35.73 | +$54.07 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 790 | 742 | +$12.14 | 697 | +$12.59 |  | +$48.35 | +$57.12 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 790 | 649 | +$12.38 | 697 | +$10.27 |  | +$42.33 | +$57.28 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 790 | 706 | +$11.37 | 697 | +$9.92 |  | +$37.89 | +$53.27 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 790 | 746 | +$13.56 | 697 | +$12.49 |  | +$53.25 | +$63.91 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 790 | 556 | +$5.67 | 697 | +$5.64 |  | +$15.58 | +$22.38 |
| SL 15m, 3 min left, fav 90-97c, no stop | 303 | 280 | -$2.84 | 261 | -$3.09 |  | -$21.03 | -$15.83 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 301 | 199 | -$2.49 | 260 | -$1.25 |  | -$7.13 | -$10.26 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 301 | 234 | -$3.13 | 260 | -$2.92 |  | -$10.11 | -$17.97 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 301 | 275 | -$1.02 | 260 | -$1.11 |  | -$12.26 | -$7.06 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 301 | 230 | -$5.59 | 260 | -$5.74 |  | -$25.92 | -$30.39 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 301 | 257 | -$3.02 | 260 | -$2.79 |  | -$15.33 | -$17.62 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 301 | 277 | -$1.58 | 260 | -$2.14 |  | -$15.62 | -$9.65 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 301 | 199 | -$2.49 | 260 | -$1.25 |  | -$7.13 | -$10.26 |
| SL 15m, 5 min left, fav 90-97c, no stop | 323 | 311 | +$9.71 | 297 | +$9.40 |  | +$38.91 | +$46.93 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 321 | 228 | +$3.83 | 295 | +$2.33 |  | +$9.39 | +$15.42 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 321 | 270 | +$5.27 | 295 | +$4.95 |  | +$16.96 | +$25.98 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 321 | 304 | +$8.41 | 295 | +$7.75 |  | +$29.33 | +$39.98 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 321 | 254 | +$2.86 | 295 | +$2.34 |  | +$4.81 | +$11.72 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 321 | 291 | +$7.80 | 295 | +$7.05 |  | +$25.43 | +$36.38 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 321 | 304 | +$8.59 | 295 | +$7.40 |  | +$30.13 | +$40.87 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 321 | 228 | +$3.83 | 295 | +$2.33 |  | +$9.39 | +$15.42 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 10375 | 5056 | -$923.35 |
| rest: favorite 70-90c | 5585 | 3968 | -$292.81 |
| rest: 3c under model | 10150 | 4830 | -$971.50 |
| rest: 15m at best bid | 3553 | 1775 | -$191.71 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 43475 | $210692.00 | -$16652.00 | 180800 | 102c |
| pair bot: bid and 2c under | 72362 | $358445.00 | -$27745.00 | 313140 | 103c |
| pair bot: tight balance | 35812 | $180771.40 | -$13221.40 | 158930 | 104c |
| pair bot: all window, no balancing | 227595 | $981732.10 | -$93582.10 | 861030 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 23 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$13.27 | 341 | +$11.13 | 359 | +$2.14 | holding up |
| 15m fade, 1 min left | +$12.61 | 49 | -$29.17 | 39 | +$41.78 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$12.59 | 339 | +$10.93 | 358 | +$1.66 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$12.49 | 339 | +$10.61 | 358 | +$1.87 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$11.75 | 257 | +$9.32 | 233 | +$2.42 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$10.27 | 339 | +$5.00 | 358 | +$5.27 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$9.92 | 339 | +$7.49 | 358 | +$2.43 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$9.40 | 151 | +$2.78 | 146 | +$6.62 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$8.90 | 339 | +$4.30 | 358 | +$4.60 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.75 | 150 | +$2.81 | 145 | +$4.95 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$7.47 | 411 | +$1.59 | 366 | +$5.88 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.40 | 150 | +$2.31 | 145 | +$5.09 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$7.05 | 150 | +$3.25 | 145 | +$3.80 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$6.70 | 409 | +$1.85 | 364 | +$4.84 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$5.64 | 339 | +$1.86 | 358 | +$3.78 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$5.64 | 339 | +$1.86 | 358 | +$3.78 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$5.17 | 409 | +$0.55 | 364 | +$4.61 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$5.06 | 44 | +$3.13 | 56 | +$1.93 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.95 | 150 | +$2.14 | 145 | +$2.80 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.89 | 409 | +$3.45 | 364 | +$1.45 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.70 | 409 | +$2.14 | 364 | +$1.56 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.34 | 150 | +$2.30 | 145 | +$0.04 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.33 | 150 | +$0.94 | 145 | +$1.40 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.33 | 150 | +$0.94 | 145 | +$1.40 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.80 | 409 | +$1.37 | 364 | -$0.58 | watch: only one half is positive |
| JUMP, hold to end [No] | +$0.48 | 684 | +$2.23 | 698 | -$1.75 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$0.74 | 409 | +$2.42 | 364 | -$3.16 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$0.74 | 409 | +$2.42 | 364 | -$3.16 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$0.75 | 71 | +$0.42 | 76 | -$1.17 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.92 | 35 | +$1.31 | 43 | -$2.22 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$1.11 | 122 | -$0.77 | 138 | -$0.34 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$1.25 | 122 | -$0.09 | 138 | -$1.16 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$1.25 | 122 | -$0.09 | 138 | -$1.16 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.26 | 53 | -$1.15 | 39 | -$0.10 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.14 | 122 | -$2.05 | 138 | -$0.08 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.79 | 122 | -$1.91 | 138 | -$0.89 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.92 | 122 | -$1.14 | 138 | -$1.79 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.09 | 122 | -$3.04 | 139 | -$0.05 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.74 | 122 | -$1.65 | 138 | -$4.09 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$6.46 | 120 | -$6.06 | 101 | -$0.40 | losing |
| JUMP, sell +50% / -50% [No] | -$10.65 | 681 | -$2.50 | 695 | -$8.15 | losing |
| near close underdog 5m | -$10.66 | 7 | -$7.46 | 3 | -$3.19 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$11.52 | 681 | -$8.40 | 695 | -$3.12 | losing |
| stream copy: lock at 92%+ | -$13.55 | 2221 | -$16.92 | 2247 | +$3.37 | losing |
| 15m momentum, 11 min left | -$14.56 | 561 | -$3.25 | 552 | -$11.30 | losing |
| stream copy: 92%+ or call at 1:00 | -$24.94 | 2595 | -$27.11 | 2654 | +$2.16 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$33.24 | 109 | -$28.78 | 97 | -$4.46 | losing |
| 5m underdog, 2 min left, 25-40c | -$33.27 | 135 | -$2.24 | 124 | -$31.03 | losing |
| JUMP, sell when bid beats model [Up] | -$37.65 | 636 | -$29.48 | 704 | -$8.16 | losing |
| JUMP, sell when bid beats model [Both] | -$37.71 | 1181 | -$27.61 | 1264 | -$10.11 | losing |
| JUMP, sell +50% / -50% [Both] | -$49.28 | 1181 | -$22.50 | 1264 | -$26.78 | losing |
| JUMP, sell +50% / -50% [Up] | -$52.92 | 636 | -$29.96 | 704 | -$22.96 | losing |
| JUMP, hold to end [Both] | -$65.45 | 1187 | -$28.73 | 1271 | -$36.72 | losing |
| JUMP, hold to end [Up] | -$66.83 | 640 | -$43.89 | 709 | -$22.94 | losing |
| JUMP any second, sell when bid beats model [No] | -$117.94 | 1725 | -$57.12 | 1695 | -$60.82 | losing |
| JUMP any second, sell when bid beats model [Up] | -$148.80 | 1733 | -$79.96 | 1740 | -$68.84 | losing |
| JUMP any second, sell when bid beats model [Both] | -$156.83 | 2483 | -$90.62 | 2521 | -$66.21 | losing |
| 5m buy the 15c dip, sell +10% | -$830.82 | 2045 | -$371.67 | 2115 | -$459.15 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 978 | 636 | +$11.45 | -$26.68 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 729 | 477 | -$19.32 | -$41.28 | -$19.66 |
| COMBO + pause underdog 1h after 6 losses | simple | 965 | 631 | +$9.50 | -$28.58 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 720 | 477 | -$12.28 | -$40.78 | -$12.63 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 901 | 622 | +$37.15 | -$15.56 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 676 | 470 | +$10.56 | -$22.62 | -$1.62 |
