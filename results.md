# Paper results

Updated 2026-12-26 18:26 UTC. 4843 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 116 | 109 | +$2.31 | 97 | +$1.63 |  | +$10.80 | +$10.94 |
| 15m, 3 min left, 90-95c, BTC $50+ | 84 | 77 | -$0.51 | 66 | -$1.08 |  | +$1.61 | -$2.95 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 73 | 68 | +$3.77 | 52 | +$1.38 |  | +$14.89 | +$16.92 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 232 | 154 | -$4.66 | 155 | -$8.83 |  | -$24.74 | -$29.20 |
| 5m underdog, 2 min left, 25-40c | 291 | 89 | +$4.50 | 188 | -$8.27 |  | -$1.44 | +$27.27 |
| 5m volatility gap 3 sigma, 4 min left | 82 | 77 | +$3.85 | 62 | +$2.70 |  | +$21.26 | +$21.64 |
| 15m momentum, 11 min left | 915 | 557 | -$3.22 | 772 | -$22.76 |  | -$38.36 | -$65.96 |
| 15m fade, 1 min left | 84 | 34 | +$12.85 | 62 | +$12.31 |  | -$16.86 | -$47.75 |
| 15m BTC-only model, 2 min left, 12c edge | 201 | 52 | -$23.90 | 149 | -$55.88 |  | -$31.22 | -$49.62 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 431 | 381 | +$14.36 | 339 | +$9.11 |  | +$56.44 | +$70.74 |
| 5m buy the 15c dip, sell +10% | 3314 | 2407 | -$381.06 | 2830 | -$541.47 |  | -$1088.47 | -$1646.30 |
| JUMP, sell when bid beats model [Up] | 1279 | 876 | -$24.22 | 902 | -$25.25 | -$69.55 | -$82.95 | -$107.20 |
| JUMP, sell when bid beats model [No] | 1272 | 803 | +$1.64 | 932 | -$13.76 | +$15.50 | +$11.93 | +$33.41 |
| JUMP, sell when bid beats model [Both] | 2206 | 1475 | -$19.93 | 1654 | -$27.72 | -$41.50 | -$63.42 | -$78.97 |
| JUMP, sell +50% / -50% [Up] | 1279 | 915 | -$19.43 | 902 | -$33.30 | -$68.57 | -$35.16 | -$68.24 |
| JUMP, sell +50% / -50% [No] | 1272 | 937 | +$3.11 | 932 | -$4.64 | +$13.54 | +$38.16 | +$36.48 |
| JUMP, sell +50% / -50% [Both] | 2206 | 1625 | -$10.00 | 1654 | -$26.91 | -$41.46 | +$28.17 | -$33.26 |
| JUMP, hold to end [Up] | 1285 | 1000 | -$49.64 | 907 | -$48.42 | -$147.12 | -$194.05 | -$215.11 |
| JUMP, hold to end [No] | 1280 | 1032 | +$9.63 | 935 | +$9.62 | +$49.23 | +$76.85 | +$44.32 |
| JUMP, hold to end [Both] | 2217 | 1788 | -$24.10 | 1661 | -$33.03 | -$70.49 | -$42.15 | -$102.77 |
| JUMP any second, sell when bid beats model [Up] | 2395 | 1315 | -$36.05 | 2384 | -$86.13 | -$43.54 | -$99.07 | -$137.26 |
| JUMP any second, sell when bid beats model [No] | 2360 | 1087 | -$26.81 | 2346 | -$87.92 | -$21.29 | -$82.97 | -$68.82 |
| JUMP any second, sell when bid beats model [Both] | 3430 | 1876 | -$43.19 | 3417 | -$106.71 | -$29.47 | -$167.39 | -$177.81 |
| stream copy: lock at 92%+ | 3079 | 2849 | -$9.65 | 3060 | -$15.58 |  | -$28.98 | -$44.02 |
| stream copy: 92%+ or call at 1:00 | 3610 | 3232 | -$17.83 | 3575 | -$18.43 |  | -$29.19 | -$68.47 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 679 | 640 | +$6.22 | 540 | +$6.09 |  | +$14.93 | +$28.31 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 675 | 479 | +$1.87 | 536 | +$1.01 |  | -$3.06 | +$5.18 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 675 | 558 | +$4.34 | 536 | +$0.88 |  | +$9.94 | +$18.54 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 675 | 632 | +$4.38 | 536 | +$3.94 |  | +$3.92 | +$18.64 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 675 | 575 | +$7.92 | 536 | +$4.10 |  | +$24.74 | +$35.73 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 675 | 613 | +$7.61 | 536 | +$4.45 |  | +$22.44 | +$35.51 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 675 | 635 | +$5.51 | 536 | +$5.24 |  | +$10.52 | +$24.71 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 675 | 479 | +$1.84 | 536 | +$1.01 |  | -$3.22 | +$5.02 |
| SL 5m, 3 min left, fav 90-97c, no stop | 552 | 523 | +$10.33 | 486 | +$10.26 |  | +$45.24 | +$48.85 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 548 | 386 | +$3.47 | 484 | +$3.08 |  | +$9.80 | +$13.50 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 548 | 458 | +$8.80 | 484 | +$6.67 |  | +$26.57 | +$40.23 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 548 | 515 | +$9.03 | 484 | +$10.35 |  | +$40.96 | +$42.69 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 548 | 448 | +$8.71 | 484 | +$7.16 |  | +$29.10 | +$39.70 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 548 | 490 | +$8.78 | 484 | +$8.52 |  | +$26.39 | +$40.21 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 548 | 518 | +$10.08 | 484 | +$9.94 |  | +$43.20 | +$47.54 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 548 | 386 | +$3.47 | 484 | +$3.08 |  | +$9.80 | +$13.50 |
| SL 15m, 3 min left, fav 90-97c, no stop | 199 | 185 | -$0.62 | 172 | -$0.74 |  | -$8.71 | -$3.99 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 199 | 138 | +$0.95 | 172 | +$1.28 |  | -$0.55 | +$1.40 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 199 | 159 | -$0.05 | 172 | -$0.21 |  | -$0.84 | -$2.06 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 199 | 184 | +$1.40 | 172 | +$1.42 |  | +$1.06 | +$5.91 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 199 | 156 | -$0.89 | 172 | -$1.20 |  | -$8.04 | -$7.36 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 199 | 172 | -$0.92 | 172 | -$0.92 |  | -$4.52 | -$5.89 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 199 | 184 | +$0.33 | 172 | -$0.08 |  | -$4.29 | +$0.63 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 199 | 138 | +$0.95 | 172 | +$1.28 |  | -$0.55 | +$1.40 |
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
| rest: at best bid | 7070 | 3444 | -$596.58 |
| rest: favorite 70-90c | 3839 | 2727 | -$196.00 |
| rest: 3c under model | 6921 | 3294 | -$622.18 |
| rest: 15m at best bid | 2422 | 1210 | -$124.60 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 29984 | $145340.30 | -$10990.30 | 125300 | 101c |
| pair bot: bid and 2c under | 49949 | $247292.30 | -$18502.30 | 216740 | 102c |
| pair bot: tight balance | 24646 | $124400.80 | -$8850.80 | 109610 | 104c |
| pair bot: all window, no balancing | 156751 | $676907.90 | -$61657.90 | 596690 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 26 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 15m fade, 1 min left | +$12.31 | 36 | -$25.05 | 26 | +$37.36 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$10.35 | 261 | +$6.87 | 223 | +$3.48 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$10.26 | 263 | +$7.16 | 223 | +$3.10 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$9.94 | 261 | +$6.65 | 223 | +$3.29 | holding up |
| JUMP, hold to end [No] | +$9.62 | 469 | -$0.82 | 466 | +$10.43 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$9.11 | 192 | +$6.15 | 147 | +$2.96 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.52 | 261 | +$3.44 | 223 | +$5.07 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$7.16 | 261 | +$1.88 | 223 | +$5.28 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$6.67 | 261 | +$1.97 | 223 | +$4.70 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$6.09 | 271 | +$1.76 | 269 | +$4.33 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$5.45 | 107 | +$1.19 | 98 | +$4.26 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.24 | 270 | +$2.09 | 266 | +$3.14 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$4.45 | 270 | +$3.10 | 266 | +$1.35 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.10 | 270 | +$3.84 | 266 | +$0.26 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$4.07 | 106 | +$0.73 | 97 | +$3.35 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$3.94 | 270 | +$2.06 | 266 | +$1.87 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.72 | 106 | +$0.60 | 97 | +$3.12 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$3.52 | 106 | +$2.05 | 97 | +$1.48 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.08 | 261 | +$0.55 | 223 | +$2.53 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.08 | 261 | +$0.55 | 223 | +$2.53 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$2.70 | 32 | +$2.57 | 30 | +$0.13 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$2.66 | 106 | +$1.35 | 97 | +$1.31 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.90 | 106 | +$1.33 | 97 | +$0.57 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.63 | 48 | +$1.85 | 49 | -$0.22 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.42 | 83 | -$0.01 | 89 | +$1.43 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.38 | 31 | +$0.72 | 21 | +$0.66 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.28 | 83 | +$0.81 | 89 | +$0.47 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$1.28 | 83 | +$0.81 | 89 | +$0.47 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$1.10 | 106 | +$0.54 | 97 | +$0.55 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$1.10 | 106 | +$0.54 | 97 | +$0.55 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.01 | 270 | +$1.24 | 266 | -$0.23 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.01 | 270 | +$1.24 | 266 | -$0.23 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.88 | 270 | +$1.17 | 266 | -$0.29 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.08 | 83 | -$0.32 | 89 | +$0.24 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.21 | 83 | +$0.31 | 89 | -$0.52 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.74 | 83 | -$0.57 | 89 | -$0.16 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.92 | 83 | -$0.18 | 89 | -$0.74 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.08 | 36 | +$0.74 | 30 | -$1.82 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.20 | 83 | -$0.31 | 89 | -$0.89 | losing |
| JUMP, sell +50% / -50% [No] | -$4.64 | 468 | -$2.26 | 464 | -$2.38 | losing |
| 5m underdog, 2 min left, 25-40c | -$8.27 | 87 | +$12.32 | 101 | -$20.60 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$8.83 | 76 | -$0.28 | 79 | -$8.54 | losing |
| JUMP, sell when bid beats model [No] | -$13.76 | 468 | -$2.83 | 464 | -$10.93 | losing |
| stream copy: lock at 92%+ | -$15.58 | 1553 | -$14.79 | 1507 | -$0.79 | losing |
| stream copy: 92%+ or call at 1:00 | -$18.43 | 1797 | -$17.02 | 1778 | -$1.40 | losing |
| 15m momentum, 11 min left | -$22.76 | 393 | -$10.78 | 379 | -$11.98 | losing |
| JUMP, sell when bid beats model [Up] | -$25.25 | 445 | -$27.80 | 457 | +$2.54 | losing |
| JUMP, sell +50% / -50% [Both] | -$26.91 | 812 | -$18.83 | 842 | -$8.07 | losing |
| JUMP, sell when bid beats model [Both] | -$27.72 | 812 | -$21.87 | 842 | -$5.85 | losing |
| JUMP, hold to end [Both] | -$33.03 | 815 | -$21.04 | 846 | -$11.99 | losing |
| JUMP, sell +50% / -50% [Up] | -$33.30 | 445 | -$24.89 | 457 | -$8.41 | losing |
| JUMP, hold to end [Up] | -$48.42 | 447 | -$34.35 | 460 | -$14.07 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$55.88 | 71 | -$26.03 | 78 | -$29.85 | losing |
| JUMP any second, sell when bid beats model [Up] | -$86.13 | 1207 | -$71.63 | 1177 | -$14.51 | losing |
| JUMP any second, sell when bid beats model [No] | -$87.92 | 1192 | -$26.97 | 1154 | -$60.95 | losing |
| JUMP any second, sell when bid beats model [Both] | -$106.71 | 1713 | -$69.47 | 1704 | -$37.24 | losing |
| 5m buy the 15c dip, sell +10% | -$541.47 | 1424 | -$253.50 | 1406 | -$287.97 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 699 | 456 | +$22.96 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 515 | 338 | +$3.27 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 688 | 452 | +$21.36 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 507 | 338 | +$9.25 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 643 | 446 | +$41.84 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 477 | 333 | +$24.22 | -$14.90 | -$1.62 |
