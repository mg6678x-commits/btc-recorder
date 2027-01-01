# Paper results

Updated 2027-01-01 21:37 UTC. 7166 windows traded. No real money.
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
| 5m underdog, 2 min left, 25-40c | 405 | 122 | -$21.81 | 263 | -$30.32 |  | -$50.26 | -$31.49 |
| 5m volatility gap 3 sigma, 4 min left | 126 | 118 | +$6.45 | 100 | +$5.06 |  | +$29.84 | +$34.17 |
| 15m momentum, 11 min left | 1318 | 813 | -$20.88 | 1119 | -$15.18 |  | -$68.42 | -$130.26 |
| 15m fade, 1 min left | 122 | 51 | -$0.52 | 90 | +$11.57 |  | -$44.71 | -$83.28 |
| 15m BTC-only model, 2 min left, 12c edge | 288 | 76 | -$16.96 | 208 | -$35.35 |  | -$7.58 | -$16.07 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.20 | 1 | +$0.32 |  | -$0.38 | -$0.38 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 613 | 541 | +$14.47 | 491 | +$11.86 |  | +$59.18 | +$70.89 |
| 5m buy the 15c dip, sell +10% | 4885 | 3383 | -$845.51 | 4200 | -$826.79 |  | -$2281.34 | -$3590.18 |
| JUMP, sell when bid beats model [Up] | 1890 | 1294 | -$65.14 | 1352 | -$39.03 | -$194.46 | -$190.05 | -$266.49 |
| JUMP, sell when bid beats model [No] | 1876 | 1186 | -$22.76 | 1385 | -$11.43 | -$24.29 | -$50.73 | -$55.75 |
| JUMP, sell when bid beats model [Both] | 3269 | 2188 | -$72.88 | 2464 | -$38.43 | -$163.38 | -$192.92 | -$295.83 |
| JUMP, sell +50% / -50% [Up] | 1890 | 1350 | -$64.38 | 1352 | -$53.18 | -$194.88 | -$153.31 | -$260.05 |
| JUMP, sell +50% / -50% [No] | 1876 | 1373 | -$33.78 | 1385 | -$10.80 | -$40.97 | -$80.09 | -$125.95 |
| JUMP, sell +50% / -50% [Both] | 3269 | 2401 | -$73.49 | 2464 | -$48.70 | -$169.52 | -$165.22 | -$309.16 |
| JUMP, hold to end [Up] | 1901 | 1481 | -$89.60 | 1361 | -$67.32 | -$266.63 | -$325.20 | -$400.25 |
| JUMP, hold to end [No] | 1890 | 1517 | -$14.31 | 1391 | +$0.24 | +$24.99 | -$8.93 | -$65.35 |
| JUMP, hold to end [Both] | 3289 | 2637 | -$90.53 | 2477 | -$65.40 | -$221.75 | -$292.80 | -$420.34 |
| JUMP any second, sell when bid beats model [Up] | 3521 | 1920 | -$156.83 | 3505 | -$158.36 | -$188.63 | -$318.60 | -$521.90 |
| JUMP any second, sell when bid beats model [No] | 3479 | 1604 | -$127.35 | 3457 | -$121.00 | -$154.57 | -$242.39 | -$314.72 |
| JUMP any second, sell when bid beats model [Both] | 5069 | 2776 | -$173.14 | 5049 | -$165.90 | -$191.95 | -$424.96 | -$570.85 |
| stream copy: lock at 92%+ | 4526 | 4196 | -$24.93 | 4500 | -$16.38 |  | -$117.40 | -$121.28 |
| stream copy: 92%+ or call at 1:00 | 5344 | 4770 | -$56.04 | 5296 | -$28.60 |  | -$187.15 | -$255.59 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 966 | 908 | +$3.31 | 780 | +$5.55 |  | +$6.06 | +$14.71 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 961 | 681 | -$4.31 | 776 | -$1.03 |  | -$14.47 | -$17.25 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 961 | 789 | -$0.67 | 776 | +$0.47 |  | -$3.48 | -$5.75 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 961 | 897 | +$0.92 | 776 | +$3.74 |  | -$10.20 | +$1.59 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 961 | 812 | +$4.70 | 776 | +$4.28 |  | +$15.03 | +$20.52 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 961 | 868 | +$3.93 | 776 | +$2.62 |  | +$8.37 | +$17.03 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 961 | 902 | +$2.75 | 776 | +$4.78 |  | +$1.97 | +$11.87 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 961 | 681 | -$4.34 | 776 | -$1.03 |  | -$14.62 | -$17.40 |
| SL 5m, 3 min left, fav 90-97c, no stop | 804 | 759 | +$8.88 | 705 | +$11.41 |  | +$38.39 | +$41.67 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 798 | 560 | +$0.72 | 702 | +$5.30 |  | +$2.82 | +$1.04 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 798 | 663 | +$6.80 | 702 | +$8.06 |  | +$19.19 | +$30.91 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 798 | 747 | +$7.22 | 702 | +$10.73 |  | +$29.95 | +$33.61 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 798 | 653 | +$7.83 | 702 | +$9.81 |  | +$27.75 | +$36.38 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 798 | 711 | +$6.45 | 702 | +$9.03 |  | +$20.28 | +$29.73 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 798 | 751 | +$8.16 | 702 | +$10.62 |  | +$33.44 | +$38.00 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 798 | 560 | +$0.72 | 702 | +$5.30 |  | +$2.82 | +$1.04 |
| SL 15m, 3 min left, fav 90-97c, no stop | 305 | 282 | -$3.71 | 262 | -$3.03 |  | -$24.61 | -$20.09 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 303 | 200 | -$4.65 | 261 | -$1.55 |  | -$13.58 | -$19.46 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 303 | 235 | -$5.17 | 261 | -$3.22 |  | -$17.33 | -$27.69 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 303 | 277 | -$2.03 | 261 | -$1.06 |  | -$16.36 | -$11.99 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 303 | 232 | -$7.17 | 261 | -$5.68 |  | -$30.62 | -$37.61 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 303 | 259 | -$4.39 | 261 | -$2.73 |  | -$20.24 | -$24.23 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 303 | 279 | -$2.52 | 261 | -$2.08 |  | -$19.48 | -$14.25 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 303 | 200 | -$4.65 | 261 | -$1.55 |  | -$13.58 | -$19.46 |
| SL 15m, 5 min left, fav 90-97c, no stop | 325 | 313 | +$8.85 | 299 | +$9.55 |  | +$35.00 | +$42.69 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 323 | 230 | +$2.28 | 297 | +$2.49 |  | +$5.26 | +$8.62 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 323 | 272 | +$3.89 | 297 | +$5.10 |  | +$12.11 | +$19.60 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 323 | 306 | +$7.43 | 297 | +$7.91 |  | +$25.01 | +$35.16 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 323 | 256 | +$1.41 | 297 | +$2.50 |  | +$0.21 | +$5.04 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 323 | 293 | +$6.60 | 297 | +$7.20 |  | +$20.59 | +$30.53 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 323 | 306 | +$7.60 | 297 | +$7.55 |  | +$25.80 | +$36.04 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 323 | 230 | +$2.28 | 297 | +$2.49 |  | +$5.26 | +$8.62 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 10470 | 5103 | -$928.37 |
| rest: favorite 70-90c | 5640 | 4003 | -$300.95 |
| rest: 3c under model | 10244 | 4876 | -$975.08 |
| rest: 15m at best bid | 3585 | 1791 | -$192.14 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 43859 | $212544.70 | -$16734.70 | 182390 | 102c |
| pair bot: bid and 2c under | 73011 | $361644.10 | -$27964.10 | 315960 | 103c |
| pair bot: tight balance | 36116 | $182290.50 | -$13330.50 | 160280 | 104c |
| pair bot: all window, no balancing | 229658 | $990813.10 | -$94003.10 | 868960 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 21 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m early exit, 4 min left, 85-95c, stop 30c | +$11.86 | 259 | +$9.65 | 232 | +$2.22 | holding up |
| 15m fade, 1 min left | +$11.57 | 49 | -$29.17 | 41 | +$40.73 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, no stop | +$11.41 | 347 | +$10.55 | 358 | +$0.86 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$10.73 | 345 | +$10.44 | 357 | +$0.29 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$10.62 | 345 | +$10.04 | 357 | +$0.59 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$9.81 | 345 | +$4.71 | 357 | +$5.10 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$9.55 | 152 | +$2.85 | 147 | +$6.70 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$9.03 | 345 | +$7.55 | 357 | +$1.48 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$8.06 | 345 | +$4.00 | 357 | +$4.05 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.91 | 151 | +$2.88 | 146 | +$5.03 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.55 | 151 | +$2.38 | 146 | +$5.17 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$7.20 | 151 | +$3.32 | 146 | +$3.88 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$5.55 | 415 | -$0.30 | 365 | +$5.85 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$5.30 | 345 | +$1.99 | 357 | +$3.31 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$5.30 | 345 | +$1.99 | 357 | +$3.31 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$5.10 | 151 | +$2.21 | 146 | +$2.89 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$5.06 | 44 | +$3.13 | 56 | +$1.93 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.78 | 413 | -$0.03 | 363 | +$4.81 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.28 | 413 | +$2.48 | 363 | +$1.81 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$3.74 | 413 | -$1.25 | 363 | +$4.98 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.62 | 413 | +$1.20 | 363 | +$1.42 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.50 | 151 | +$2.16 | 146 | +$0.34 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.49 | 151 | +$0.78 | 146 | +$1.71 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.49 | 151 | +$0.78 | 146 | +$1.71 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.47 | 413 | +$0.36 | 363 | +$0.11 | holding up |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| JUMP, hold to end [No] | +$0.24 | 689 | +$1.42 | 702 | -$1.18 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | -$0.69 | 72 | +$0.48 | 76 | -$1.17 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.92 | 37 | +$1.63 | 41 | -$2.55 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$1.03 | 413 | +$1.75 | 363 | -$2.78 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$1.03 | 413 | +$1.75 | 363 | -$2.78 | losing |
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
| JUMP, sell +50% / -50% [No] | -$10.80 | 686 | -$2.99 | 699 | -$7.82 | losing |
| JUMP, sell when bid beats model [No] | -$11.43 | 686 | -$9.11 | 699 | -$2.33 | losing |
| 15m momentum, 11 min left | -$15.18 | 565 | -$3.76 | 554 | -$11.41 | losing |
| stream copy: lock at 92%+ | -$16.38 | 2239 | -$19.01 | 2261 | +$2.63 | losing |
| stream copy: 92%+ or call at 1:00 | -$28.60 | 2616 | -$29.47 | 2680 | +$0.87 | losing |
| 5m underdog, 2 min left, 25-40c | -$30.32 | 135 | -$2.24 | 128 | -$28.08 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$35.35 | 110 | -$29.85 | 98 | -$5.50 | losing |
| JUMP, sell when bid beats model [Both] | -$38.43 | 1191 | -$27.94 | 1273 | -$10.49 | losing |
| JUMP, sell when bid beats model [Up] | -$39.03 | 643 | -$29.84 | 709 | -$9.19 | losing |
| JUMP, sell +50% / -50% [Both] | -$48.70 | 1191 | -$23.35 | 1273 | -$25.35 | losing |
| JUMP, sell +50% / -50% [Up] | -$53.18 | 643 | -$30.33 | 709 | -$22.84 | losing |
| JUMP, hold to end [Both] | -$65.40 | 1198 | -$31.26 | 1279 | -$34.14 | losing |
| JUMP, hold to end [Up] | -$67.32 | 648 | -$42.87 | 713 | -$24.46 | losing |
| JUMP any second, sell when bid beats model [No] | -$121.00 | 1740 | -$58.04 | 1717 | -$62.97 | losing |
| JUMP any second, sell when bid beats model [Up] | -$158.36 | 1747 | -$78.53 | 1758 | -$79.83 | losing |
| JUMP any second, sell when bid beats model [Both] | -$165.90 | 2501 | -$91.10 | 2548 | -$74.80 | losing |
| 5m buy the 15c dip, sell +10% | -$826.79 | 2063 | -$367.18 | 2137 | -$459.61 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 986 | 641 | -$3.32 | -$37.56 | -$7.96 |
| COMBO: 5m underdog, else early exit | realistic | 734 | 480 | -$16.25 | -$41.98 | -$20.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 973 | 636 | -$4.80 | -$39.22 | -$9.45 |
| COMBO + pause underdog 1h after 6 losses | realistic | 725 | 480 | -$9.21 | -$41.49 | -$13.33 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 909 | 627 | +$25.15 | -$18.80 | -$2.73 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 681 | 473 | +$13.63 | -$23.32 | -$1.62 |

## Live vs paper, same dates only

Dec 29 17:17 UTC (first real bet) to Jan 01 19:25 UTC. About $1 a bet, full fee everywhere. Paper also covers windows live skipped (calm markets, rule B after Dec 30, downtime).

| Rule | Real bets | Real $ | Paper, same bets $ | Orders missed | Paper $ on missed | Paper, all windows | Paper $, all windows |
|---|---|---|---|---|---|---|---|
| A | 42 | +$0.61 | +$0.61 | 10 | +$0.38 | 98 | -$0.41 |
| B | 22 | -$1.22 | -$1.40 | 1 | +$0.05 | 123 | -$0.92 |

Real total: -$0.62.

## Rule A buy limit test: 1c vs 2c over the price seen (paper only)

Realistic fills. 'Extra' = trades only the 2c limit caught.

| Period | 1c trades | 1c $ | 2c trades | 2c $ | Extra trades | Extra wins | Extra $ |
|---|---|---|---|---|---|---|---|
| All data | 491 | +$11.86 | 554 | +$13.75 | 63 | 58 | +$1.89 |
| Since live | 80 | +$0.20 | 88 | -$0.03 | 8 | 7 | -$0.24 |
