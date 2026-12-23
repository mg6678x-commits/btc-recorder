# Paper results

Updated 2026-12-23 07:59 UTC. 3523 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 87 | 81 | +$0.82 | 71 | +$0.42 |  | +$4.25 | +$3.59 |
| 15m, 3 min left, 90-95c, BTC $50+ | 68 | 62 | -$0.84 | 53 | -$1.15 |  | +$0.81 | -$4.55 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 49 | 46 | +$2.79 | 35 | +$1.31 |  | +$11.78 | +$12.39 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 182 | 120 | -$4.31 | 122 | -$8.11 |  | -$22.83 | -$24.25 |
| 5m underdog, 2 min left, 25-40c | 214 | 66 | +$9.82 | 135 | -$2.24 |  | +$8.78 | +$37.42 |
| 5m volatility gap 3 sigma, 4 min left | 57 | 54 | +$3.30 | 44 | +$3.13 |  | +$16.53 | +$19.00 |
| 15m momentum, 11 min left | 668 | 414 | +$14.94 | 561 | -$3.25 |  | +$23.74 | +$41.01 |
| 15m fade, 1 min left | 68 | 29 | -$27.22 | 49 | -$29.17 |  | -$51.90 | -$77.49 |
| 15m BTC-only model, 2 min left, 12c edge | 148 | 40 | -$23.17 | 109 | -$28.78 |  | -$42.62 | -$59.00 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 326 | 292 | +$14.14 | 257 | +$9.32 |  | +$50.79 | +$69.31 |
| 5m buy the 15c dip, sell +10% | 2403 | 1752 | -$262.41 | 2048 | -$365.45 |  | -$745.72 | -$1123.22 |
| JUMP, sell when bid beats model [Up] | 907 | 604 | -$28.72 | 638 | -$30.10 | -$79.16 | -$90.73 | -$125.06 |
| JUMP, sell when bid beats model [No] | 945 | 601 | +$5.87 | 682 | -$8.44 | +$24.61 | +$23.11 | +$34.39 |
| JUMP, sell when bid beats model [Both] | 1596 | 1051 | -$24.06 | 1183 | -$28.23 | -$57.76 | -$87.13 | -$101.02 |
| JUMP, sell +50% / -50% [Up] | 907 | 637 | -$18.54 | 638 | -$30.54 | -$69.29 | -$32.55 | -$67.54 |
| JUMP, sell +50% / -50% [No] | 945 | 702 | +$8.54 | 682 | -$1.81 | +$25.98 | +$46.80 | +$46.81 |
| JUMP, sell +50% / -50% [Both] | 1596 | 1168 | -$7.64 | 1183 | -$23.08 | -$43.79 | +$22.02 | -$22.80 |
| JUMP, hold to end [Up] | 912 | 698 | -$46.29 | 642 | -$44.81 | -$140.27 | -$178.70 | -$215.31 |
| JUMP, hold to end [No] | 951 | 770 | +$7.84 | 685 | +$4.21 | +$47.84 | +$65.60 | +$35.74 |
| JUMP, hold to end [Both] | 1604 | 1286 | -$25.21 | 1189 | -$29.65 | -$70.94 | -$57.45 | -$111.69 |
| JUMP any second, sell when bid beats model [Up] | 1744 | 942 | -$42.60 | 1735 | -$80.12 | -$68.62 | -$96.63 | -$140.09 |
| JUMP any second, sell when bid beats model [No] | 1737 | 802 | -$14.38 | 1727 | -$57.86 | +$0.75 | -$48.06 | -$42.48 |
| JUMP any second, sell when bid beats model [Both] | 2496 | 1353 | -$45.23 | 2485 | -$90.47 | -$42.35 | -$139.32 | -$168.62 |
| stream copy: lock at 92%+ | 2235 | 2062 | -$14.19 | 2223 | -$17.84 |  | -$42.93 | -$65.80 |
| stream copy: 92%+ or call at 1:00 | 2620 | 2336 | -$25.35 | 2598 | -$27.88 |  | -$57.15 | -$106.52 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 513 | 480 | +$0.60 | 412 | +$0.59 |  | -$10.22 | +$0.73 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 511 | 367 | +$1.81 | 410 | +$2.00 |  | -$3.78 | +$5.00 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 511 | 424 | +$2.79 | 410 | +$0.95 |  | +$6.39 | +$11.33 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 511 | 475 | -$0.16 | 410 | -$0.45 |  | -$15.17 | -$3.55 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 511 | 441 | +$6.01 | 410 | +$3.08 |  | +$17.70 | +$26.89 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 511 | 461 | +$3.04 | 410 | +$1.44 |  | +$4.05 | +$13.25 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 511 | 478 | +$0.98 | 410 | +$0.85 |  | -$8.67 | +$2.64 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 511 | 367 | +$1.78 | 410 | +$2.00 |  | -$3.94 | +$4.83 |
| SL 5m, 3 min left, fav 90-97c, no stop | 395 | 378 | +$11.54 | 342 | +$11.21 |  | +$51.68 | +$55.93 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 391 | 275 | +$2.24 | 340 | +$1.94 |  | +$4.80 | +$9.14 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 391 | 324 | +$5.27 | 340 | +$4.38 |  | +$11.07 | +$23.07 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 391 | 371 | +$10.18 | 340 | +$11.01 |  | +$46.85 | +$49.66 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 391 | 315 | +$5.48 | 340 | +$5.08 |  | +$16.27 | +$24.23 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 391 | 350 | +$6.70 | 340 | +$7.57 |  | +$18.26 | +$30.13 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 391 | 373 | +$11.09 | 340 | +$10.69 |  | +$48.65 | +$53.63 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 391 | 275 | +$2.24 | 340 | +$1.94 |  | +$4.80 | +$9.14 |
| SL 15m, 3 min left, fav 90-97c, no stop | 145 | 133 | -$2.49 | 122 | -$3.04 |  | -$16.08 | -$13.12 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 145 | 101 | +$0.83 | 122 | -$0.09 |  | +$0.64 | +$1.57 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 145 | 117 | +$0.05 | 122 | -$1.14 |  | +$0.58 | -$1.01 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 145 | 133 | -$0.12 | 122 | -$0.77 |  | -$4.49 | -$1.31 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 145 | 114 | -$0.73 | 122 | -$1.65 |  | -$6.63 | -$6.04 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 145 | 125 | -$1.26 | 122 | -$1.91 |  | -$5.28 | -$6.96 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 145 | 133 | -$1.41 | 122 | -$2.05 |  | -$10.65 | -$7.69 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 145 | 101 | +$0.83 | 122 | -$0.09 |  | +$0.64 | +$1.57 |
| SL 15m, 5 min left, fav 90-97c, no stop | 165 | 157 | +$3.03 | 151 | +$2.78 |  | +$8.22 | +$13.78 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 164 | 116 | +$2.01 | 150 | +$0.94 |  | +$5.66 | +$8.33 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 164 | 137 | +$2.49 | 150 | +$2.14 |  | +$6.27 | +$12.68 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 164 | 154 | +$3.11 | 150 | +$2.81 |  | +$7.97 | +$14.05 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 164 | 132 | +$2.58 | 150 | +$2.30 |  | +$5.42 | +$11.41 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 164 | 149 | +$3.94 | 150 | +$3.25 |  | +$12.17 | +$17.84 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 164 | 154 | +$2.99 | 150 | +$2.31 |  | +$7.29 | +$13.45 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 164 | 116 | +$2.01 | 150 | +$0.94 |  | +$5.66 | +$8.33 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 5134 | 2498 | -$461.95 |
| rest: favorite 70-90c | 2833 | 1991 | -$173.75 |
| rest: 3c under model | 5025 | 2388 | -$456.54 |
| rest: 15m at best bid | 1762 | 880 | -$80.31 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 21789 | $105643.60 | -$8233.60 | 91040 | 101c |
| pair bot: bid and 2c under | 36262 | $179592.90 | -$14022.90 | 157140 | 103c |
| pair bot: tight balance | 17861 | $90213.60 | -$6633.60 | 79370 | 104c |
| pair bot: all window, no balancing | 114153 | $493464.20 | -$43994.20 | 435860 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 15 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$11.21 | 194 | +$2.73 | 148 | +$8.48 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$11.01 | 193 | +$2.36 | 147 | +$8.65 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$10.69 | 193 | +$2.17 | 147 | +$8.53 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$9.32 | 145 | +$5.30 | 112 | +$4.02 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$7.57 | 193 | +$0.90 | 147 | +$6.67 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$5.08 | 193 | +$1.42 | 147 | +$3.66 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$4.38 | 193 | +$1.07 | 147 | +$3.32 | holding up |
| JUMP, hold to end [No] | +$4.21 | 328 | -$3.02 | 357 | +$7.24 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$3.25 | 72 | +$0.47 | 78 | +$2.78 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.13 | 22 | +$1.60 | 22 | +$1.52 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.08 | 187 | +$2.81 | 223 | +$0.27 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$2.81 | 72 | -$0.67 | 78 | +$3.47 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$2.78 | 73 | -$0.20 | 78 | +$2.98 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.31 | 72 | -$0.79 | 78 | +$3.10 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.30 | 72 | -$0.10 | 78 | +$2.41 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$2.14 | 72 | -$0.45 | 78 | +$2.60 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$2.00 | 187 | +$1.33 | 223 | +$0.67 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$2.00 | 187 | +$1.33 | 223 | +$0.67 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.94 | 193 | +$0.87 | 147 | +$1.08 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.94 | 193 | +$0.87 | 147 | +$1.08 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$1.44 | 187 | +$2.02 | 223 | -$0.58 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.31 | 23 | -$0.29 | 12 | +$1.60 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.95 | 187 | +$0.38 | 223 | +$0.57 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.94 | 72 | -$0.11 | 78 | +$1.05 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.94 | 72 | -$0.11 | 78 | +$1.05 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.85 | 187 | -$0.69 | 223 | +$1.54 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$0.59 | 187 | -$1.04 | 225 | +$1.63 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.42 | 35 | +$2.92 | 36 | -$2.50 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.09 | 53 | +$0.68 | 69 | -$0.77 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.09 | 53 | +$0.68 | 69 | -$0.77 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$0.45 | 187 | -$0.42 | 223 | -$0.04 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.77 | 53 | +$1.17 | 69 | -$1.95 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$1.14 | 53 | -$0.32 | 69 | -$0.81 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.15 | 29 | +$2.34 | 24 | -$3.50 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.65 | 53 | -$0.26 | 69 | -$1.38 | losing |
| JUMP, sell +50% / -50% [No] | -$1.81 | 327 | -$9.01 | 355 | +$7.20 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.91 | 53 | -$0.09 | 69 | -$1.82 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.05 | 53 | +$0.93 | 69 | -$2.99 | losing |
| 5m underdog, 2 min left, 25-40c | -$2.24 | 72 | +$4.10 | 63 | -$6.34 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.04 | 53 | +$0.75 | 69 | -$3.78 | losing |
| 15m momentum, 11 min left | -$3.25 | 280 | -$3.39 | 281 | +$0.14 | losing |
| near close underdog 5m | -$7.46 | 4 | -$4.27 | 3 | -$3.20 | unproven: under 30 trades |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$8.11 | 57 | -$3.74 | 65 | -$4.37 | losing |
| JUMP, sell when bid beats model [No] | -$8.44 | 327 | -$4.40 | 355 | -$4.04 | losing |
| stream copy: lock at 92%+ | -$17.84 | 1133 | -$15.65 | 1090 | -$2.19 | losing |
| JUMP, sell +50% / -50% [Both] | -$23.08 | 576 | -$27.37 | 607 | +$4.29 | losing |
| stream copy: 92%+ or call at 1:00 | -$27.88 | 1306 | -$17.38 | 1292 | -$10.50 | losing |
| JUMP, sell when bid beats model [Both] | -$28.23 | 576 | -$21.65 | 607 | -$6.58 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$28.78 | 50 | -$21.22 | 59 | -$7.57 | losing |
| 15m fade, 1 min left | -$29.17 | 21 | -$14.10 | 28 | -$15.07 | losing |
| JUMP, hold to end [Both] | -$29.65 | 577 | -$22.98 | 612 | -$6.68 | losing |
| JUMP, sell when bid beats model [Up] | -$30.10 | 323 | -$25.05 | 315 | -$5.05 | losing |
| JUMP, sell +50% / -50% [Up] | -$30.54 | 323 | -$24.76 | 315 | -$5.78 | losing |
| JUMP, hold to end [Up] | -$44.81 | 323 | -$26.93 | 319 | -$17.88 | losing |
| JUMP any second, sell when bid beats model [No] | -$57.86 | 873 | -$24.07 | 854 | -$33.79 | losing |
| JUMP any second, sell when bid beats model [Up] | -$80.12 | 871 | -$48.46 | 864 | -$31.66 | losing |
| JUMP any second, sell when bid beats model [Both] | -$90.47 | 1242 | -$49.28 | 1243 | -$41.19 | losing |
| 5m buy the 15c dip, sell +10% | -$365.45 | 1020 | -$199.14 | 1028 | -$166.31 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 522 | 347 | +$27.12 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 384 | 258 | +$8.38 | -$18.76 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 513 | 344 | +$25.77 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 377 | 258 | +$13.31 | -$17.71 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 476 | 339 | +$43.03 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 352 | 253 | +$24.43 | -$12.52 | -$1.62 |
