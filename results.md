# Paper results

Updated 2026-12-23 05:59 UTC. 3491 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 86 | 80 | +$0.72 | 70 | +$0.33 |  | +$3.77 | +$3.11 |
| 15m, 3 min left, 90-95c, BTC $50+ | 68 | 62 | -$0.84 | 53 | -$1.15 |  | +$0.81 | -$4.55 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 49 | 46 | +$2.79 | 35 | +$1.31 |  | +$11.78 | +$12.39 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 167 | 111 | -$2.85 | 110 | -$5.00 |  | -$16.81 | -$16.31 |
| 5m underdog, 2 min left, 25-40c | 213 | 66 | +$10.84 | 134 | -$1.20 |  | +$9.79 | +$39.45 |
| 5m volatility gap 3 sigma, 4 min left | 57 | 54 | +$3.30 | 44 | +$3.13 |  | +$16.53 | +$19.00 |
| 15m momentum, 11 min left | 662 | 409 | +$14.57 | 558 | -$2.39 |  | +$22.55 | +$39.65 |
| 15m fade, 1 min left | 68 | 29 | -$27.22 | 49 | -$29.17 |  | -$51.90 | -$77.49 |
| 15m BTC-only model, 2 min left, 12c edge | 146 | 39 | -$22.57 | 107 | -$28.26 |  | -$42.03 | -$58.40 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 324 | 290 | +$13.93 | 255 | +$9.11 |  | +$49.76 | +$68.27 |
| 5m buy the 15c dip, sell +10% | 2381 | 1732 | -$269.33 | 2028 | -$370.21 |  | -$770.29 | -$1156.95 |
| JUMP, sell when bid beats model [Up] | 896 | 596 | -$28.17 | 632 | -$28.29 | -$82.20 | -$90.02 | -$122.69 |
| JUMP, sell when bid beats model [No] | 940 | 599 | +$6.53 | 677 | -$7.38 | +$25.53 | +$25.62 | +$37.71 |
| JUMP, sell when bid beats model [Both] | 1583 | 1043 | -$22.18 | 1174 | -$25.28 | -$56.31 | -$82.40 | -$92.43 |
| JUMP, sell +50% / -50% [Up] | 896 | 629 | -$18.07 | 632 | -$28.77 | -$72.38 | -$31.99 | -$65.46 |
| JUMP, sell +50% / -50% [No] | 940 | 699 | +$8.95 | 677 | -$1.71 | +$27.14 | +$48.16 | +$48.59 |
| JUMP, sell +50% / -50% [Both] | 1583 | 1160 | -$5.55 | 1174 | -$20.40 | -$41.74 | +$26.81 | -$13.74 |
| JUMP, hold to end [Up] | 901 | 689 | -$46.06 | 636 | -$43.55 | -$143.28 | -$177.78 | -$213.95 |
| JUMP, hold to end [No] | 946 | 767 | +$7.56 | 680 | +$4.02 | +$48.98 | +$65.19 | +$33.75 |
| JUMP, hold to end [Both] | 1591 | 1277 | -$22.52 | 1180 | -$26.48 | -$67.16 | -$50.48 | -$98.78 |
| JUMP any second, sell when bid beats model [Up] | 1726 | 929 | -$45.59 | 1717 | -$82.68 | -$73.57 | -$104.51 | -$150.43 |
| JUMP any second, sell when bid beats model [No] | 1720 | 799 | -$10.49 | 1710 | -$53.37 | +$5.36 | -$43.52 | -$37.67 |
| JUMP any second, sell when bid beats model [Both] | 2474 | 1343 | -$45.01 | 2463 | -$89.63 | -$43.49 | -$136.20 | -$164.44 |
| stream copy: lock at 92%+ | 2217 | 2046 | -$13.57 | 2205 | -$17.13 |  | -$39.08 | -$62.65 |
| stream copy: 92%+ or call at 1:00 | 2597 | 2316 | -$25.38 | 2576 | -$27.50 |  | -$56.30 | -$106.41 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 507 | 475 | +$1.34 | 410 | +$1.54 |  | -$6.51 | +$4.43 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 505 | 364 | +$2.28 | 408 | +$2.37 |  | -$1.99 | +$7.45 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 505 | 419 | +$2.95 | 408 | +$1.32 |  | +$7.20 | +$12.14 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 505 | 470 | +$0.58 | 408 | +$0.50 |  | -$11.46 | +$0.16 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 505 | 436 | +$6.08 | 408 | +$3.40 |  | +$18.08 | +$27.27 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 505 | 456 | +$3.42 | 408 | +$2.09 |  | +$5.98 | +$15.18 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 505 | 473 | +$1.73 | 408 | +$1.81 |  | -$4.97 | +$6.35 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 505 | 364 | +$2.25 | 408 | +$2.37 |  | -$2.15 | +$7.28 |
| SL 5m, 3 min left, fav 90-97c, no stop | 393 | 376 | +$11.34 | 340 | +$11.03 |  | +$50.71 | +$54.96 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 389 | 274 | +$2.29 | 338 | +$2.09 |  | +$5.41 | +$9.49 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 389 | 323 | +$5.42 | 338 | +$4.57 |  | +$12.19 | +$23.93 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 389 | 369 | +$9.99 | 338 | +$10.84 |  | +$45.88 | +$48.69 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 389 | 314 | +$5.63 | 338 | +$5.24 |  | +$17.38 | +$25.10 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 389 | 348 | +$6.50 | 338 | +$7.39 |  | +$17.29 | +$29.16 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 389 | 371 | +$10.90 | 338 | +$10.52 |  | +$47.68 | +$52.66 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 389 | 274 | +$2.29 | 338 | +$2.09 |  | +$5.41 | +$9.49 |
| SL 15m, 3 min left, fav 90-97c, no stop | 144 | 132 | -$2.59 | 121 | -$3.13 |  | -$16.56 | -$13.61 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 144 | 100 | +$0.74 | 121 | -$0.18 |  | +$0.25 | +$1.08 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 144 | 116 | -$0.05 | 121 | -$1.23 |  | +$0.10 | -$1.49 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 144 | 132 | -$0.21 | 121 | -$0.87 |  | -$4.98 | -$1.80 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 144 | 113 | -$0.83 | 121 | -$1.74 |  | -$7.11 | -$6.53 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 144 | 124 | -$1.35 | 121 | -$2.00 |  | -$5.76 | -$7.44 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 144 | 132 | -$1.50 | 121 | -$2.15 |  | -$11.13 | -$8.18 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 144 | 100 | +$0.74 | 121 | -$0.18 |  | +$0.25 | +$1.08 |
| SL 15m, 5 min left, fav 90-97c, no stop | 163 | 155 | +$2.90 | 149 | +$2.66 |  | +$7.60 | +$13.15 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 162 | 114 | +$1.88 | 148 | +$0.82 |  | +$5.10 | +$7.70 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 162 | 135 | +$2.36 | 148 | +$2.02 |  | +$5.71 | +$12.06 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 162 | 152 | +$2.99 | 148 | +$2.69 |  | +$7.35 | +$13.42 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 162 | 130 | +$2.46 | 148 | +$2.19 |  | +$4.86 | +$10.78 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 162 | 147 | +$3.82 | 148 | +$3.13 |  | +$11.55 | +$17.22 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 162 | 152 | +$2.87 | 148 | +$2.19 |  | +$6.67 | +$12.83 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 162 | 114 | +$1.88 | 148 | +$0.82 |  | +$5.10 | +$7.70 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 5087 | 2475 | -$460.55 |
| rest: favorite 70-90c | 2806 | 1972 | -$172.85 |
| rest: 3c under model | 4978 | 2365 | -$454.39 |
| rest: 15m at best bid | 1746 | 872 | -$79.23 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 21571 | $104582.70 | -$8202.70 | 90100 | 101c |
| pair bot: bid and 2c under | 35911 | $177846.50 | -$13946.50 | 155580 | 103c |
| pair bot: tight balance | 17698 | $89387.80 | -$6567.80 | 78640 | 104c |
| pair bot: all window, no balancing | 113045 | $488517.40 | -$43747.40 | 431190 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 17 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$11.03 | 193 | +$2.63 | 147 | +$8.41 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$10.84 | 192 | +$2.26 | 146 | +$8.58 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$10.52 | 192 | +$2.06 | 146 | +$8.46 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$9.11 | 145 | +$5.30 | 110 | +$3.81 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$7.39 | 192 | +$0.79 | 146 | +$6.60 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$5.24 | 192 | +$1.32 | 146 | +$3.92 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$4.57 | 192 | +$0.96 | 146 | +$3.61 | holding up |
| JUMP, hold to end [No] | +$4.02 | 327 | -$3.18 | 353 | +$7.20 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.40 | 186 | +$2.72 | 222 | +$0.68 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$3.13 | 71 | +$0.42 | 77 | +$2.71 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.13 | 22 | +$1.60 | 22 | +$1.52 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$2.69 | 71 | -$0.71 | 77 | +$3.40 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$2.66 | 72 | -$0.25 | 77 | +$2.91 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$2.37 | 186 | +$1.24 | 222 | +$1.14 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$2.37 | 186 | +$1.24 | 222 | +$1.14 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.19 | 71 | -$0.84 | 77 | +$3.03 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.19 | 71 | +$0.23 | 77 | +$1.95 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.09 | 186 | +$1.93 | 222 | +$0.16 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$2.09 | 192 | +$0.98 | 146 | +$1.11 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$2.09 | 192 | +$0.98 | 146 | +$1.11 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$2.02 | 71 | -$0.18 | 77 | +$2.21 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.81 | 186 | -$0.78 | 222 | +$2.59 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$1.54 | 186 | -$1.14 | 224 | +$2.68 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.32 | 186 | +$0.29 | 222 | +$1.04 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.31 | 23 | -$0.29 | 12 | +$1.60 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.82 | 71 | -$0.00 | 77 | +$0.82 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.82 | 71 | -$0.00 | 77 | +$0.82 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$0.50 | 186 | -$0.51 | 222 | +$1.01 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.33 | 35 | +$2.92 | 35 | -$2.59 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.18 | 51 | +$0.75 | 70 | -$0.93 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.18 | 51 | +$0.75 | 70 | -$0.93 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.87 | 51 | +$1.89 | 70 | -$2.76 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.15 | 29 | +$2.34 | 24 | -$3.50 | losing |
| 5m underdog, 2 min left, 25-40c | -$1.20 | 71 | +$5.15 | 63 | -$6.35 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$1.23 | 51 | +$0.01 | 70 | -$1.24 | losing |
| JUMP, sell +50% / -50% [No] | -$1.71 | 326 | -$9.16 | 351 | +$7.45 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.74 | 51 | +$0.12 | 70 | -$1.87 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.00 | 51 | +$0.30 | 70 | -$2.30 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.15 | 51 | +$1.76 | 70 | -$3.91 | losing |
| 15m momentum, 11 min left | -$2.39 | 276 | -$1.79 | 282 | -$0.60 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.13 | 51 | +$1.71 | 70 | -$4.84 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$5.00 | 57 | -$3.74 | 53 | -$1.26 | losing |
| JUMP, sell when bid beats model [No] | -$7.38 | 326 | -$4.55 | 351 | -$2.83 | losing |
| near close underdog 5m | -$7.46 | 4 | -$4.27 | 3 | -$3.20 | unproven: under 30 trades |
| stream copy: lock at 92%+ | -$17.13 | 1119 | -$16.68 | 1086 | -$0.45 | losing |
| JUMP, sell +50% / -50% [Both] | -$20.40 | 573 | -$26.94 | 601 | +$6.54 | losing |
| JUMP, sell when bid beats model [Both] | -$25.28 | 573 | -$21.41 | 601 | -$3.87 | losing |
| JUMP, hold to end [Both] | -$26.48 | 574 | -$22.18 | 606 | -$4.30 | losing |
| stream copy: 92%+ or call at 1:00 | -$27.50 | 1292 | -$18.41 | 1284 | -$9.10 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$28.26 | 49 | -$20.17 | 58 | -$8.09 | losing |
| JUMP, sell when bid beats model [Up] | -$28.29 | 320 | -$24.81 | 312 | -$3.48 | losing |
| JUMP, sell +50% / -50% [Up] | -$28.77 | 320 | -$24.33 | 312 | -$4.45 | losing |
| 15m fade, 1 min left | -$29.17 | 21 | -$14.10 | 28 | -$15.07 | losing |
| JUMP, hold to end [Up] | -$43.55 | 320 | -$26.14 | 316 | -$17.41 | losing |
| JUMP any second, sell when bid beats model [No] | -$53.37 | 867 | -$23.43 | 843 | -$29.94 | losing |
| JUMP any second, sell when bid beats model [Up] | -$82.68 | 860 | -$48.17 | 857 | -$34.51 | losing |
| JUMP any second, sell when bid beats model [Both] | -$89.63 | 1229 | -$49.11 | 1234 | -$40.53 | losing |
| 5m buy the 15c dip, sell +10% | -$370.21 | 1011 | -$199.41 | 1017 | -$170.80 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 519 | 345 | +$27.92 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 381 | 256 | +$9.21 | -$18.76 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 510 | 342 | +$26.58 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 374 | 256 | +$14.15 | -$17.71 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 474 | 337 | +$42.82 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 350 | 251 | +$24.22 | -$12.52 | -$1.62 |
