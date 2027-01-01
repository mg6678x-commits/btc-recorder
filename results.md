# Paper results

Updated 2027-01-01 15:34 UTC. 7069 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 175 | 161 | -$0.36 | 145 | -$0.90 |  | -$0.34 | -$2.13 |
| 15m, 3 min left, 90-95c, BTC $50+ | 114 | 105 | -$0.36 | 92 | -$1.26 |  | +$0.93 | -$2.29 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 105 | 95 | +$2.22 | 78 | -$0.92 |  | +$5.76 | +$8.63 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 330 | 224 | +$0.12 | 221 | -$6.46 |  | +$10.46 | +$5.07 |
| 5m underdog, 2 min left, 25-40c | 398 | 118 | -$12.52 | 259 | -$33.27 |  | -$32.98 | -$9.90 |
| 5m volatility gap 3 sigma, 4 min left | 125 | 117 | +$6.98 | 100 | +$5.06 |  | +$32.03 | +$36.74 |
| 15m momentum, 11 min left | 1306 | 807 | +$7.50 | 1109 | -$11.90 |  | -$1.51 | -$20.26 |
| 15m fade, 1 min left | 120 | 50 | +$3.87 | 88 | +$12.61 |  | -$38.13 | -$72.43 |
| 15m BTC-only model, 2 min left, 12c edge | 286 | 76 | -$4.91 | 206 | -$33.24 |  | +$7.90 | +$1.28 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 609 | 537 | +$18.09 | 489 | +$11.58 |  | +$73.92 | +$88.29 |
| 5m buy the 15c dip, sell +10% | 4823 | 3501 | -$518.87 | 4142 | -$825.15 |  | -$1508.08 | -$2261.79 |
| JUMP, sell when bid beats model [Up] | 1864 | 1281 | -$33.93 | 1337 | -$38.29 | -$118.66 | -$113.95 | -$142.97 |
| JUMP, sell when bid beats model [No] | 1856 | 1176 | +$5.03 | 1374 | -$11.82 | +$40.52 | +$14.48 | +$45.71 |
| JUMP, sell when bid beats model [Both] | 3229 | 2166 | -$24.88 | 2440 | -$38.65 | -$55.47 | -$72.79 | -$98.54 |
| JUMP, sell +50% / -50% [Up] | 1864 | 1335 | -$34.37 | 1337 | -$53.56 | -$121.06 | -$71.85 | -$131.63 |
| JUMP, sell +50% / -50% [No] | 1856 | 1357 | -$8.51 | 1374 | -$10.95 | +$16.54 | -$8.49 | -$14.34 |
| JUMP, sell +50% / -50% [Both] | 3229 | 2374 | -$27.50 | 2440 | -$50.22 | -$64.25 | -$33.39 | -$109.66 |
| JUMP, hold to end [Up] | 1874 | 1465 | -$66.16 | 1346 | -$67.47 | -$208.27 | -$253.36 | -$295.13 |
| JUMP, hold to end [No] | 1870 | 1499 | +$1.47 | 1380 | +$0.18 | +$58.31 | +$44.74 | +$7.64 |
| JUMP, hold to end [Both] | 3248 | 2607 | -$56.90 | 2453 | -$66.39 | -$146.04 | -$182.75 | -$269.43 |
| JUMP any second, sell when bid beats model [Up] | 3477 | 1906 | -$74.15 | 3461 | -$151.64 | -$77.58 | -$164.74 | -$265.49 |
| JUMP any second, sell when bid beats model [No] | 3429 | 1596 | -$42.05 | 3407 | -$118.87 | -$39.85 | -$88.73 | -$87.59 |
| JUMP any second, sell when bid beats model [Both] | 5004 | 2753 | -$67.13 | 4984 | -$157.70 | -$52.43 | -$209.81 | -$232.06 |
| stream copy: lock at 92%+ | 4470 | 4146 | -$7.15 | 4444 | -$14.31 |  | -$45.46 | -$33.39 |
| stream copy: 92%+ or call at 1:00 | 5271 | 4708 | -$29.02 | 5224 | -$25.81 |  | -$89.40 | -$125.98 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 955 | 899 | +$7.76 | 772 | +$7.12 |  | +$22.50 | +$35.73 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 950 | 673 | +$1.08 | 768 | -$0.81 |  | -$0.06 | +$5.97 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 950 | 780 | +$4.21 | 768 | +$0.44 |  | +$12.35 | +$17.10 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 950 | 888 | +$4.94 | 768 | +$4.81 |  | +$5.99 | +$20.95 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 950 | 803 | +$9.33 | 768 | +$4.54 |  | +$31.05 | +$42.38 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 950 | 859 | +$8.67 | 768 | +$3.35 |  | +$26.17 | +$39.69 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 950 | 893 | +$7.22 | 768 | +$6.34 |  | +$18.47 | +$33.01 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 950 | 673 | +$1.04 | 768 | -$0.81 |  | -$0.22 | +$5.81 |
| SL 5m, 3 min left, fav 90-97c, no stop | 788 | 747 | +$14.75 | 692 | +$13.78 |  | +$61.05 | +$70.00 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 782 | 549 | +$5.31 | 689 | +$5.24 |  | +$14.63 | +$20.62 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 782 | 652 | +$11.69 | 689 | +$8.75 |  | +$35.80 | +$53.34 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 782 | 735 | +$12.66 | 689 | +$13.10 |  | +$51.35 | +$59.75 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 782 | 642 | +$12.25 | 689 | +$10.17 |  | +$42.51 | +$56.66 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 782 | 699 | +$11.28 | 689 | +$9.81 |  | +$37.84 | +$52.85 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 782 | 739 | +$14.09 | 689 | +$13.00 |  | +$56.30 | +$66.58 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 782 | 549 | +$5.31 | 689 | +$5.24 |  | +$14.63 | +$20.62 |
| SL 15m, 3 min left, fav 90-97c, no stop | 300 | 277 | -$3.02 | 259 | -$3.24 |  | -$21.93 | -$16.73 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 298 | 196 | -$2.67 | 258 | -$1.40 |  | -$8.04 | -$11.16 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 298 | 231 | -$3.31 | 258 | -$3.08 |  | -$11.01 | -$18.88 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 298 | 272 | -$1.20 | 258 | -$1.27 |  | -$13.16 | -$7.97 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 298 | 227 | -$5.77 | 258 | -$5.89 |  | -$26.82 | -$31.29 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 298 | 254 | -$3.20 | 258 | -$2.95 |  | -$16.24 | -$18.52 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 298 | 274 | -$1.76 | 258 | -$2.29 |  | -$16.52 | -$10.55 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 298 | 196 | -$2.67 | 258 | -$1.40 |  | -$8.04 | -$11.16 |
| SL 15m, 5 min left, fav 90-97c, no stop | 322 | 310 | +$9.64 | 296 | +$9.34 |  | +$38.55 | +$46.58 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 320 | 227 | +$3.76 | 294 | +$2.28 |  | +$9.18 | +$15.07 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 320 | 269 | +$5.19 | 294 | +$4.89 |  | +$16.75 | +$25.63 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 320 | 303 | +$8.34 | 294 | +$7.69 |  | +$28.98 | +$39.63 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 320 | 253 | +$2.79 | 294 | +$2.28 |  | +$4.60 | +$11.37 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 320 | 290 | +$7.73 | 294 | +$6.99 |  | +$25.08 | +$36.03 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 320 | 303 | +$8.52 | 294 | +$7.34 |  | +$29.78 | +$40.52 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 320 | 227 | +$3.76 | 294 | +$2.28 |  | +$9.18 | +$15.07 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 10328 | 5034 | -$915.43 |
| rest: favorite 70-90c | 5561 | 3951 | -$291.25 |
| rest: 3c under model | 10103 | 4808 | -$962.79 |
| rest: 15m at best bid | 3537 | 1767 | -$191.20 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 43303 | $209885.90 | -$16585.90 | 180090 | 102c |
| pair bot: bid and 2c under | 72074 | $357042.90 | -$27642.90 | 311900 | 103c |
| pair bot: tight balance | 35668 | $180048.00 | -$13188.00 | 158320 | 104c |
| pair bot: all window, no balancing | 226685 | $977916.60 | -$93296.60 | 857630 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 22 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$13.78 | 340 | +$11.03 | 352 | +$2.75 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$13.10 | 338 | +$10.84 | 351 | +$2.26 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$13.00 | 338 | +$10.52 | 351 | +$2.48 | holding up |
| 15m fade, 1 min left | +$12.61 | 49 | -$29.17 | 39 | +$41.78 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$11.58 | 256 | +$9.18 | 233 | +$2.40 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$10.17 | 338 | +$5.24 | 351 | +$4.93 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$9.81 | 338 | +$7.39 | 351 | +$2.41 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$9.34 | 151 | +$2.78 | 145 | +$6.56 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$8.75 | 338 | +$4.57 | 351 | +$4.18 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.69 | 150 | +$2.81 | 144 | +$4.89 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.34 | 150 | +$2.31 | 144 | +$5.03 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$7.12 | 411 | +$1.59 | 361 | +$5.53 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$6.99 | 150 | +$3.25 | 144 | +$3.74 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$6.34 | 409 | +$1.85 | 359 | +$4.49 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$5.24 | 338 | +$2.09 | 351 | +$3.15 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$5.24 | 338 | +$2.09 | 351 | +$3.15 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$5.06 | 44 | +$3.13 | 56 | +$1.93 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.89 | 150 | +$2.14 | 144 | +$2.74 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$4.81 | 409 | +$0.55 | 359 | +$4.26 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.54 | 409 | +$3.45 | 359 | +$1.09 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.35 | 409 | +$2.14 | 359 | +$1.21 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.28 | 150 | +$2.30 | 144 | -$0.02 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.28 | 150 | +$0.94 | 144 | +$1.34 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.28 | 150 | +$0.94 | 144 | +$1.34 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.44 | 409 | +$1.37 | 359 | -$0.93 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| JUMP, hold to end [No] | +$0.18 | 682 | +$1.97 | 698 | -$1.79 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$0.81 | 409 | +$2.42 | 359 | -$3.23 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$0.81 | 409 | +$2.42 | 359 | -$3.23 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$0.90 | 70 | +$0.33 | 75 | -$1.23 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.92 | 35 | +$1.31 | 43 | -$2.22 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.26 | 53 | -$1.15 | 39 | -$0.10 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$1.27 | 121 | -$0.87 | 137 | -$0.40 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$1.40 | 121 | -$0.18 | 137 | -$1.22 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$1.40 | 121 | -$0.18 | 137 | -$1.22 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.29 | 121 | -$2.15 | 137 | -$0.14 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.95 | 121 | -$2.00 | 137 | -$0.95 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$3.08 | 121 | -$1.23 | 137 | -$1.85 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.24 | 121 | -$3.13 | 138 | -$0.11 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.89 | 121 | -$1.74 | 137 | -$4.15 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$6.46 | 115 | -$6.78 | 106 | +$0.32 | losing |
| near close underdog 5m | -$10.66 | 7 | -$7.46 | 3 | -$3.19 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$10.95 | 679 | -$2.76 | 695 | -$8.19 | losing |
| JUMP, sell when bid beats model [No] | -$11.82 | 679 | -$8.66 | 695 | -$3.16 | losing |
| 15m momentum, 11 min left | -$11.90 | 560 | -$3.38 | 549 | -$8.52 | losing |
| stream copy: lock at 92%+ | -$14.31 | 2211 | -$17.70 | 2233 | +$3.39 | losing |
| stream copy: 92%+ or call at 1:00 | -$25.81 | 2583 | -$27.21 | 2641 | +$1.40 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$33.24 | 108 | -$29.32 | 98 | -$3.92 | losing |
| 5m underdog, 2 min left, 25-40c | -$33.27 | 134 | -$1.20 | 125 | -$32.07 | losing |
| JUMP, sell when bid beats model [Up] | -$38.29 | 634 | -$28.00 | 703 | -$10.28 | losing |
| JUMP, sell when bid beats model [Both] | -$38.65 | 1178 | -$26.27 | 1262 | -$12.38 | losing |
| JUMP, sell +50% / -50% [Both] | -$50.22 | 1178 | -$21.16 | 1262 | -$29.06 | losing |
| JUMP, sell +50% / -50% [Up] | -$53.56 | 634 | -$28.48 | 703 | -$25.08 | losing |
| JUMP, hold to end [Both] | -$66.39 | 1184 | -$28.23 | 1269 | -$38.16 | losing |
| JUMP, hold to end [Up] | -$67.47 | 638 | -$43.25 | 708 | -$24.21 | losing |
| JUMP any second, sell when bid beats model [No] | -$118.87 | 1717 | -$55.27 | 1690 | -$63.59 | losing |
| JUMP any second, sell when bid beats model [Up] | -$151.64 | 1726 | -$80.78 | 1735 | -$70.86 | losing |
| JUMP any second, sell when bid beats model [Both] | -$157.70 | 2473 | -$90.10 | 2511 | -$67.60 | losing |
| 5m buy the 15c dip, sell +10% | -$825.15 | 2036 | -$370.11 | 2106 | -$455.04 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 975 | 633 | +$9.30 | -$26.68 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 728 | 476 | -$19.48 | -$41.28 | -$19.66 |
| COMBO + pause underdog 1h after 6 losses | simple | 962 | 628 | +$7.35 | -$28.58 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 719 | 476 | -$12.45 | -$40.78 | -$12.63 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 898 | 619 | +$35.00 | -$15.56 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 675 | 469 | +$10.39 | -$22.62 | -$1.62 |
