# Paper results

Updated 2026-12-20 05:35 UTC. 2361 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 7 | 0 | -$7.14 | 5 | -$5.33 |  | -$7.14 | -$7.14 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 57 | 55 | +$2.73 | 45 | +$1.61 |  | +$12.23 | +$12.45 |
| 15m, 3 min left, 90-95c, BTC $50+ | 47 | 45 | +$1.80 | 36 | +$0.74 |  | +$10.84 | +$8.06 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 43 | 40 | +$1.93 | 30 | +$0.54 |  | +$7.48 | +$8.08 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 102 | 69 | +$1.14 | 68 | -$1.00 |  | -$1.97 | +$4.23 |
| 5m underdog, 2 min left, 25-40c | 143 | 48 | +$22.60 | 85 | +$14.42 |  | +$29.59 | +$56.68 |
| 5m volatility gap 3 sigma, 4 min left | 42 | 40 | +$2.46 | 31 | +$2.50 |  | +$14.24 | +$14.89 |
| 15m momentum, 11 min left | 459 | 276 | +$2.51 | 380 | -$11.81 |  | +$14.67 | +$3.97 |
| 15m fade, 1 min left | 43 | 17 | -$16.79 | 34 | -$22.92 |  | -$30.77 | -$43.20 |
| 15m BTC-only model, 2 min left, 12c edge | 97 | 26 | -$11.98 | 68 | -$22.87 |  | -$23.29 | -$34.59 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 245 | 219 | +$9.93 | 189 | +$5.74 |  | +$37.62 | +$49.43 |
| 5m buy the 15c dip, sell +10% | 1602 | 1154 | -$200.56 | 1370 | -$247.81 |  | -$574.42 | -$848.98 |
| JUMP, sell when bid beats model [Up] | 606 | 387 | -$34.05 | 434 | -$29.98 | -$93.53 | -$87.58 | -$138.52 |
| JUMP, sell when bid beats model [No] | 638 | 406 | +$7.52 | 447 | -$3.24 | +$20.35 | +$24.92 | +$44.38 |
| JUMP, sell when bid beats model [Both] | 1059 | 686 | -$21.81 | 783 | -$25.23 | -$62.77 | -$80.53 | -$85.60 |
| JUMP, sell +50% / -50% [Up] | 606 | 411 | -$24.32 | 434 | -$27.82 | -$76.62 | -$47.80 | -$93.29 |
| JUMP, sell +50% / -50% [No] | 638 | 469 | +$0.60 | 447 | -$4.34 | +$4.02 | +$16.87 | +$5.48 |
| JUMP, sell +50% / -50% [Both] | 1059 | 761 | -$18.04 | 783 | -$24.71 | -$67.43 | -$23.96 | -$72.20 |
| JUMP, hold to end [Up] | 609 | 454 | -$45.94 | 436 | -$37.86 | -$129.04 | -$146.06 | -$202.28 |
| JUMP, hold to end [No] | 640 | 516 | +$0.17 | 448 | -$0.57 | +$31.67 | +$31.28 | -$2.64 |
| JUMP, hold to end [Both] | 1063 | 846 | -$24.55 | 786 | -$26.00 | -$61.34 | -$56.47 | -$107.12 |
| JUMP any second, sell when bid beats model [Up] | 1176 | 624 | -$44.97 | 1169 | -$67.79 | -$77.25 | -$116.86 | -$168.87 |
| JUMP any second, sell when bid beats model [No] | 1158 | 546 | +$5.97 | 1151 | -$24.51 | +$22.06 | -$1.90 | +$13.72 |
| JUMP any second, sell when bid beats model [Both] | 1665 | 908 | -$33.81 | 1657 | -$62.99 | -$41.20 | -$125.16 | -$140.37 |
| stream copy: lock at 92%+ | 1510 | 1389 | -$13.32 | 1503 | -$16.09 |  | -$47.90 | -$63.84 |
| stream copy: 92%+ or call at 1:00 | 1754 | 1563 | -$17.28 | 1738 | -$20.20 |  | -$47.45 | -$75.66 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 329 | 311 | +$3.88 | 263 | +$2.22 |  | +$14.84 | +$18.19 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 328 | 236 | +$1.30 | 262 | +$1.27 |  | -$3.92 | +$2.88 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 328 | 276 | +$3.29 | 262 | +$1.20 |  | +$11.71 | +$14.82 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 328 | 309 | +$3.66 | 262 | +$2.52 |  | +$12.09 | +$16.82 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 328 | 289 | +$6.45 | 262 | +$4.09 |  | +$23.77 | +$30.53 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 328 | 303 | +$6.21 | 262 | +$3.25 |  | +$21.84 | +$29.13 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 328 | 310 | +$4.32 | 262 | +$2.55 |  | +$16.64 | +$20.36 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 328 | 236 | +$1.26 | 262 | +$1.27 |  | -$4.08 | +$2.72 |
| SL 5m, 3 min left, fav 90-97c, no stop | 295 | 280 | +$5.94 | 259 | +$6.86 |  | +$26.26 | +$28.16 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 291 | 196 | -$0.36 | 257 | +$0.48 |  | -$3.50 | -$2.39 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 291 | 235 | +$1.81 | 257 | +$2.01 |  | -$2.80 | +$6.57 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 291 | 273 | +$4.42 | 257 | +$6.58 |  | +$20.64 | +$21.10 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 291 | 228 | +$1.41 | 257 | +$1.93 |  | +$1.37 | +$5.09 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 291 | 255 | +$1.44 | 257 | +$3.15 |  | -$4.08 | +$4.29 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 291 | 275 | +$5.49 | 257 | +$6.35 |  | +$23.24 | +$25.86 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 291 | 196 | -$0.36 | 257 | +$0.48 |  | -$3.50 | -$2.39 |
| SL 15m, 3 min left, fav 90-97c, no stop | 89 | 83 | +$0.12 | 76 | -$1.04 |  | -$3.49 | -$0.57 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 89 | 66 | +$1.60 | 76 | +$0.98 |  | +$3.40 | +$6.18 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 89 | 74 | +$1.18 | 76 | -$0.16 |  | +$4.04 | +$5.16 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 89 | 83 | +$0.63 | 76 | -$0.47 |  | -$0.94 | +$1.99 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 89 | 71 | +$0.69 | 76 | -$0.62 |  | +$1.05 | +$2.02 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 89 | 77 | +$0.14 | 76 | -$0.64 |  | +$1.91 | +$0.16 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 89 | 83 | +$0.48 | 76 | -$0.79 |  | -$1.67 | +$1.26 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 89 | 66 | +$1.60 | 76 | +$0.98 |  | +$3.40 | +$6.18 |
| SL 15m, 5 min left, fav 90-97c, no stop | 111 | 105 | +$1.72 | 103 | +$0.97 |  | +$2.90 | +$7.32 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 110 | 73 | +$0.74 | 102 | +$0.53 |  | +$2.98 | +$2.56 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 110 | 88 | +$1.25 | 102 | +$1.13 |  | +$3.66 | +$6.88 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 110 | 102 | +$1.33 | 102 | +$0.51 |  | +$0.27 | +$5.20 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 110 | 83 | +$1.86 | 102 | +$1.11 |  | +$5.48 | +$8.19 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 110 | 98 | +$2.53 | 102 | +$1.83 |  | +$6.95 | +$10.92 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 110 | 102 | +$1.27 | 102 | +$0.38 |  | -$0.08 | +$4.94 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 110 | 73 | +$0.74 | 102 | +$0.53 |  | +$2.98 | +$2.56 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 3428 | 1661 | -$359.84 |
| rest: favorite 70-90c | 1897 | 1341 | -$108.00 |
| rest: 3c under model | 3351 | 1584 | -$360.98 |
| rest: 15m at best bid | 1180 | 589 | -$55.90 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 14428 | $69918.20 | -$5638.20 | 60140 | 101c |
| pair bot: bid and 2c under | 23943 | $118470.50 | -$9400.50 | 103490 | 103c |
| pair bot: tight balance | 11782 | $59481.10 | -$4361.10 | 52190 | 104c |
| pair bot: all window, no balancing | 75734 | $327139.70 | -$28669.70 | 288640 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 12 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$14.42 | 52 | +$4.53 | 33 | +$9.89 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$6.86 | 125 | -$0.22 | 134 | +$7.08 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$6.58 | 125 | -$0.95 | 132 | +$7.52 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$6.35 | 125 | -$0.75 | 132 | +$7.10 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$5.74 | 90 | +$4.49 | 99 | +$1.25 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.09 | 122 | +$0.91 | 140 | +$3.18 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.25 | 122 | +$1.37 | 140 | +$1.88 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$3.15 | 125 | -$0.35 | 132 | +$3.50 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.55 | 122 | -$1.55 | 140 | +$4.09 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$2.52 | 122 | -$1.27 | 140 | +$3.79 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$2.50 | 13 | +$0.47 | 18 | +$2.03 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$2.22 | 122 | -$1.90 | 141 | +$4.11 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$2.01 | 125 | +$0.64 | 132 | +$1.37 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$1.93 | 125 | +$0.42 | 132 | +$1.51 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$1.83 | 51 | -$0.21 | 51 | +$2.04 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.61 | 26 | +$2.22 | 19 | -$0.61 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.27 | 122 | +$0.78 | 140 | +$0.49 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.27 | 122 | +$0.78 | 140 | +$0.49 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.20 | 122 | +$0.89 | 140 | +$0.31 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.13 | 51 | -$0.80 | 51 | +$1.93 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.11 | 51 | -$0.62 | 51 | +$1.74 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.98 | 35 | +$0.59 | 41 | +$0.39 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.98 | 35 | +$0.59 | 41 | +$0.39 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$0.97 | 52 | -$0.45 | 51 | +$1.43 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $50+ | +$0.74 | 21 | +$1.74 | 15 | -$1.01 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.54 | 11 | +$0.60 | 19 | -$0.06 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.53 | 51 | -$0.49 | 51 | +$1.02 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.53 | 51 | -$0.49 | 51 | +$1.02 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$0.51 | 51 | -$0.92 | 51 | +$1.43 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.48 | 125 | +$0.67 | 132 | -$0.19 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.48 | 125 | +$0.67 | 132 | -$0.19 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.38 | 51 | -$1.04 | 51 | +$1.43 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.16 | 35 | +$0.24 | 41 | -$0.40 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.47 | 35 | +$1.79 | 41 | -$2.26 | losing |
| JUMP, hold to end [No] | -$0.57 | 215 | -$1.31 | 233 | +$0.74 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.62 | 35 | +$0.48 | 41 | -$1.10 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.64 | 35 | +$0.86 | 41 | -$1.50 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.79 | 35 | +$1.72 | 41 | -$2.51 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$1.00 | 36 | -$2.51 | 32 | +$1.51 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.04 | 35 | +$1.68 | 41 | -$2.72 | losing |
| JUMP, sell when bid beats model [No] | -$3.24 | 214 | -$2.71 | 233 | -$0.53 | losing |
| JUMP, sell +50% / -50% [No] | -$4.34 | 214 | -$2.48 | 233 | -$1.86 | losing |
| near close underdog 5m | -$5.33 | 4 | -$4.27 | 1 | -$1.07 | unproven: under 30 trades |
| 15m momentum, 11 min left | -$11.81 | 183 | +$3.63 | 197 | -$15.44 | losing |
| stream copy: lock at 92%+ | -$16.09 | 754 | -$13.84 | 749 | -$2.25 | losing |
| stream copy: 92%+ or call at 1:00 | -$20.20 | 860 | -$15.70 | 878 | -$4.50 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$22.87 | 33 | -$14.89 | 35 | -$7.98 | losing |
| 15m fade, 1 min left | -$22.92 | 11 | -$5.79 | 23 | -$17.13 | losing |
| JUMP any second, sell when bid beats model [No] | -$24.51 | 584 | -$9.08 | 567 | -$15.44 | losing |
| JUMP, sell +50% / -50% [Both] | -$24.71 | 371 | -$10.97 | 412 | -$13.74 | losing |
| JUMP, sell when bid beats model [Both] | -$25.23 | 371 | -$8.23 | 412 | -$17.00 | losing |
| JUMP, hold to end [Both] | -$26.00 | 372 | -$7.15 | 414 | -$18.85 | losing |
| JUMP, sell +50% / -50% [Up] | -$27.82 | 203 | -$13.03 | 231 | -$14.79 | losing |
| JUMP, sell when bid beats model [Up] | -$29.98 | 203 | -$10.88 | 231 | -$19.10 | losing |
| JUMP, hold to end [Up] | -$37.86 | 203 | -$12.97 | 233 | -$24.90 | losing |
| JUMP any second, sell when bid beats model [Both] | -$62.99 | 818 | -$26.53 | 839 | -$36.46 | losing |
| JUMP any second, sell when bid beats model [Up] | -$67.79 | 566 | -$32.85 | 603 | -$34.94 | losing |
| 5m buy the 15c dip, sell +10% | -$247.81 | 675 | -$142.90 | 695 | -$104.91 | losing |
