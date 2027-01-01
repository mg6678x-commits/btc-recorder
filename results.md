# Paper results

Updated 2027-01-01 23:38 UTC. 7198 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 178 | 164 | -$0.82 | 148 | -$0.69 |  | -$2.09 | -$4.31 |
| 15m, 3 min left, 90-95c, BTC $50+ | 114 | 105 | -$0.79 | 92 | -$1.26 |  | -$0.91 | -$4.38 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 105 | 95 | +$1.67 | 78 | -$0.92 |  | +$3.59 | +$6.00 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 330 | 224 | -$5.02 | 221 | -$6.46 |  | -$3.49 | -$15.94 |
| 5m underdog, 2 min left, 25-40c | 409 | 124 | -$19.56 | 266 | -$27.02 |  | -$47.93 | -$27.96 |
| 5m volatility gap 3 sigma, 4 min left | 126 | 118 | +$6.45 | 100 | +$5.06 |  | +$29.84 | +$34.17 |
| 15m momentum, 11 min left | 1322 | 814 | -$23.93 | 1122 | -$17.19 |  | -$73.55 | -$141.47 |
| 15m fade, 1 min left | 122 | 51 | -$0.52 | 90 | +$11.57 |  | -$44.71 | -$83.28 |
| 15m BTC-only model, 2 min left, 12c edge | 290 | 76 | -$19.09 | 210 | -$37.49 |  | -$9.71 | -$18.20 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.20 | 1 | +$0.32 |  | -$0.38 | -$0.38 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 618 | 544 | +$13.36 | 495 | +$10.64 |  | +$55.22 | +$65.67 |
| 5m buy the 15c dip, sell +10% | 4905 | 3395 | -$849.59 | 4216 | -$826.98 |  | -$2289.40 | -$3604.94 |
| JUMP, sell when bid beats model [Up] | 1895 | 1299 | -$63.80 | 1352 | -$39.03 | -$189.37 | -$184.97 | -$261.41 |
| JUMP, sell when bid beats model [No] | 1886 | 1190 | -$25.10 | 1389 | -$11.41 | -$29.63 | -$54.88 | -$64.78 |
| JUMP, sell when bid beats model [Both] | 3282 | 2195 | -$74.87 | 2468 | -$38.41 | -$167.86 | -$197.72 | -$305.57 |
| JUMP, sell +50% / -50% [Up] | 1895 | 1354 | -$64.09 | 1352 | -$53.18 | -$192.41 | -$152.97 | -$259.71 |
| JUMP, sell +50% / -50% [No] | 1886 | 1380 | -$33.73 | 1389 | -$11.01 | -$40.32 | -$83.60 | -$126.50 |
| JUMP, sell +50% / -50% [Both] | 3282 | 2410 | -$73.89 | 2468 | -$48.90 | -$169.60 | -$169.30 | -$311.59 |
| JUMP, hold to end [Up] | 1906 | 1486 | -$88.25 | 1361 | -$67.32 | -$261.54 | -$320.12 | -$395.17 |
| JUMP, hold to end [No] | 1900 | 1522 | -$18.89 | 1395 | -$0.40 | +$13.42 | -$21.22 | -$85.83 |
| JUMP, hold to end [Both] | 3302 | 2645 | -$94.75 | 2481 | -$66.03 | -$232.47 | -$304.79 | -$439.77 |
| JUMP any second, sell when bid beats model [Up] | 3532 | 1926 | -$154.79 | 3516 | -$155.63 | -$185.90 | -$316.07 | -$520.24 |
| JUMP any second, sell when bid beats model [No] | 3497 | 1612 | -$128.51 | 3474 | -$121.36 | -$155.39 | -$245.62 | -$319.19 |
| JUMP any second, sell when bid beats model [Both] | 5092 | 2788 | -$174.06 | 5072 | -$166.90 | -$192.54 | -$426.94 | -$574.55 |
| stream copy: lock at 92%+ | 4546 | 4211 | -$28.85 | 4520 | -$20.33 |  | -$130.70 | -$140.33 |
| stream copy: 92%+ or call at 1:00 | 5368 | 4787 | -$60.78 | 5320 | -$31.83 |  | -$206.67 | -$280.02 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 972 | 912 | +$1.62 | 783 | +$5.86 |  | +$1.50 | +$6.78 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 967 | 685 | -$4.24 | 779 | -$0.72 |  | -$14.65 | -$17.26 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 967 | 793 | -$0.83 | 779 | +$0.78 |  | -$4.30 | -$6.86 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 967 | 901 | -$0.39 | 779 | +$4.04 |  | -$14.40 | -$4.86 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 967 | 816 | +$4.38 | 779 | +$4.59 |  | +$14.01 | +$18.75 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 967 | 872 | +$3.03 | 779 | +$2.93 |  | +$5.51 | +$12.55 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 967 | 906 | +$1.06 | 779 | +$5.09 |  | -$2.59 | +$3.94 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 967 | 685 | -$4.27 | 779 | -$0.72 |  | -$14.81 | -$17.42 |
| SL 5m, 3 min left, fav 90-97c, no stop | 811 | 764 | +$7.21 | 708 | +$10.55 |  | +$33.11 | +$34.07 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 805 | 562 | +$0.18 | 705 | +$4.42 |  | +$2.03 | +$0.13 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 805 | 666 | +$5.64 | 705 | +$7.00 |  | +$17.43 | +$28.75 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 805 | 751 | +$4.86 | 705 | +$8.85 |  | +$25.04 | +$22.51 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 805 | 655 | +$5.32 | 705 | +$8.03 |  | +$23.85 | +$31.50 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 805 | 714 | +$4.70 | 705 | +$7.33 |  | +$17.55 | +$23.67 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 805 | 755 | +$5.48 | 705 | +$8.77 |  | +$27.92 | +$25.25 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 805 | 562 | +$0.18 | 705 | +$4.42 |  | +$2.03 | +$0.13 |
| SL 15m, 3 min left, fav 90-97c, no stop | 305 | 282 | -$3.71 | 262 | -$3.03 |  | -$24.61 | -$20.09 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 303 | 200 | -$4.65 | 261 | -$1.55 |  | -$13.58 | -$19.46 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 303 | 235 | -$5.17 | 261 | -$3.22 |  | -$17.33 | -$27.69 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 303 | 277 | -$2.03 | 261 | -$1.06 |  | -$16.36 | -$11.99 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 303 | 232 | -$7.17 | 261 | -$5.68 |  | -$30.62 | -$37.61 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 303 | 259 | -$4.39 | 261 | -$2.73 |  | -$20.24 | -$24.23 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 303 | 279 | -$2.52 | 261 | -$2.08 |  | -$19.48 | -$14.25 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 303 | 200 | -$4.65 | 261 | -$1.55 |  | -$13.58 | -$19.46 |
| SL 15m, 5 min left, fav 90-97c, no stop | 326 | 314 | +$8.91 | 300 | +$9.61 |  | +$35.30 | +$42.99 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 324 | 230 | +$2.16 | 298 | +$2.10 |  | +$4.66 | +$8.02 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 324 | 272 | +$3.39 | 298 | +$4.72 |  | +$9.60 | +$17.09 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 324 | 307 | +$7.49 | 298 | +$7.97 |  | +$25.31 | +$35.46 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 324 | 256 | +$1.24 | 298 | +$2.30 |  | -$0.67 | +$4.16 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 324 | 294 | +$6.66 | 298 | +$7.26 |  | +$20.88 | +$30.83 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 324 | 307 | +$7.66 | 298 | +$7.61 |  | +$26.10 | +$36.34 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 324 | 230 | +$2.16 | 298 | +$2.10 |  | +$4.66 | +$8.02 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 10517 | 5126 | -$928.31 |
| rest: favorite 70-90c | 5662 | 4016 | -$305.84 |
| rest: 3c under model | 10289 | 4897 | -$977.71 |
| rest: 15m at best bid | 3601 | 1799 | -$193.01 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 44037 | $213409.60 | -$16759.60 | 183100 | 102c |
| pair bot: bid and 2c under | 73296 | $363072.10 | -$28032.10 | 317180 | 103c |
| pair bot: tight balance | 36248 | $182950.70 | -$13360.70 | 160860 | 104c |
| pair bot: all window, no balancing | 230662 | $995154.70 | -$94474.70 | 872770 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 17 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 15m fade, 1 min left | +$11.57 | 49 | -$29.17 | 41 | +$40.73 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$10.64 | 259 | +$9.65 | 236 | +$0.99 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$10.55 | 349 | +$10.74 | 359 | -$0.18 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$9.61 | 153 | +$2.89 | 147 | +$6.73 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$8.85 | 347 | +$10.63 | 358 | -$1.78 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$8.77 | 347 | +$10.22 | 358 | -$1.46 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$8.03 | 347 | +$4.89 | 358 | +$3.14 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.97 | 152 | +$2.91 | 146 | +$5.05 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.61 | 152 | +$2.42 | 146 | +$5.19 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$7.33 | 347 | +$7.74 | 358 | -$0.40 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$7.26 | 152 | +$3.36 | 146 | +$3.90 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$7.00 | 347 | +$4.19 | 358 | +$2.81 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$5.86 | 415 | -$0.30 | 368 | +$6.16 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.09 | 413 | -$0.03 | 366 | +$5.12 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$5.06 | 44 | +$3.13 | 56 | +$1.93 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.72 | 152 | +$2.25 | 146 | +$2.46 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.59 | 413 | +$2.48 | 366 | +$2.11 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$4.42 | 347 | +$2.17 | 358 | +$2.25 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$4.42 | 347 | +$2.17 | 358 | +$2.25 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$4.04 | 413 | -$1.25 | 366 | +$5.29 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.93 | 413 | +$1.20 | 366 | +$1.73 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.30 | 152 | +$2.20 | 146 | +$0.10 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.10 | 152 | +$0.82 | 146 | +$1.29 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.10 | 152 | +$0.82 | 146 | +$1.29 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.78 | 413 | +$0.36 | 366 | +$0.42 | holding up |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| JUMP, hold to end [No] | -$0.40 | 692 | +$2.10 | 703 | -$2.50 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$0.69 | 72 | +$0.48 | 76 | -$1.17 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$0.72 | 413 | +$1.75 | 366 | -$2.47 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$0.72 | 413 | +$1.75 | 366 | -$2.47 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.92 | 37 | +$1.63 | 41 | -$2.55 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$1.06 | 124 | -$0.66 | 137 | -$0.40 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.26 | 53 | -$1.15 | 39 | -$0.10 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$1.55 | 124 | +$0.03 | 137 | -$1.58 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$1.55 | 124 | +$0.03 | 137 | -$1.58 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.08 | 124 | -$1.93 | 137 | -$0.14 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.73 | 124 | -$1.79 | 137 | -$0.95 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.03 | 124 | -$2.92 | 138 | -$0.11 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$3.22 | 124 | -$1.02 | 137 | -$2.20 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.68 | 124 | -$1.53 | 137 | -$4.15 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$6.46 | 122 | -$8.11 | 99 | +$1.65 | losing |
| near close underdog 5m | -$10.66 | 7 | -$7.46 | 3 | -$3.19 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$11.01 | 689 | -$3.57 | 700 | -$7.44 | losing |
| JUMP, sell when bid beats model [No] | -$11.41 | 689 | -$9.32 | 700 | -$2.09 | losing |
| 15m momentum, 11 min left | -$17.19 | 568 | -$4.01 | 554 | -$13.18 | losing |
| stream copy: lock at 92%+ | -$20.33 | 2250 | -$19.43 | 2270 | -$0.89 | losing |
| 5m underdog, 2 min left, 25-40c | -$27.02 | 136 | -$3.29 | 130 | -$23.73 | losing |
| stream copy: 92%+ or call at 1:00 | -$31.83 | 2628 | -$30.91 | 2692 | -$0.92 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$37.49 | 110 | -$29.85 | 100 | -$7.64 | losing |
| JUMP, sell when bid beats model [Both] | -$38.41 | 1195 | -$28.05 | 1273 | -$10.36 | losing |
| JUMP, sell when bid beats model [Up] | -$39.03 | 644 | -$29.74 | 708 | -$9.29 | losing |
| JUMP, sell +50% / -50% [Both] | -$48.90 | 1195 | -$23.83 | 1273 | -$25.08 | losing |
| JUMP, sell +50% / -50% [Up] | -$53.18 | 644 | -$30.23 | 708 | -$22.95 | losing |
| JUMP, hold to end [Both] | -$66.03 | 1202 | -$30.47 | 1279 | -$35.57 | losing |
| JUMP, hold to end [Up] | -$67.32 | 649 | -$42.76 | 712 | -$24.56 | losing |
| JUMP any second, sell when bid beats model [No] | -$121.36 | 1748 | -$58.86 | 1726 | -$62.50 | losing |
| JUMP any second, sell when bid beats model [Up] | -$155.63 | 1755 | -$78.44 | 1761 | -$77.19 | losing |
| JUMP any second, sell when bid beats model [Both] | -$166.90 | 2512 | -$91.71 | 2560 | -$75.19 | losing |
| 5m buy the 15c dip, sell +10% | -$826.98 | 2071 | -$366.06 | 2145 | -$460.92 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 995 | 646 | -$2.17 | -$37.56 | -$7.96 |
| COMBO: 5m underdog, else early exit | realistic | 741 | 484 | -$14.17 | -$41.98 | -$20.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 982 | 641 | -$3.66 | -$39.22 | -$9.45 |
| COMBO + pause underdog 1h after 6 losses | realistic | 732 | 484 | -$7.14 | -$41.49 | -$13.33 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 918 | 632 | +$26.30 | -$18.80 | -$2.73 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 688 | 477 | +$15.70 | -$23.32 | -$1.62 |

## Live vs paper, same dates only

Dec 29 17:17 UTC (first real bet) to Jan 01 21:23 UTC. About $1 a bet, full fee everywhere. Paper also covers windows live skipped (calm markets, rule B after Dec 30, downtime).

| Rule | Real bets | Real $ | Paper, same bets $ | Orders missed | Paper $ on missed | Paper, all windows | Paper $, all windows |
|---|---|---|---|---|---|---|---|
| A | 42 | +$0.61 | +$0.61 | 10 | +$0.38 | 99 | -$0.30 |
| B | 22 | -$1.22 | -$1.40 | 1 | +$0.05 | 130 | -$2.34 |

Real total: -$0.62.

## Rule A buy limit test: 1c vs 2c over the price seen (paper only)

Realistic fills. 'Extra' = trades only the 2c limit caught.

| Period | 1c trades | 1c $ | 2c trades | 2c $ | Extra trades | Extra wins | Extra $ |
|---|---|---|---|---|---|---|---|
| All data | 495 | +$10.64 | 558 | +$12.53 | 63 | 58 | +$1.89 |
| Since live | 84 | -$1.02 | 92 | -$1.26 | 8 | 7 | -$0.24 |
