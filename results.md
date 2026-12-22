# Paper results

Updated 2026-12-22 09:52 UTC. 3200 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 8 | 0 | -$8.16 | 6 | -$6.40 |  | -$8.16 | -$8.16 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 84 | 78 | +$0.52 | 68 | +$0.13 |  | +$2.73 | +$2.07 |
| 15m, 3 min left, 90-95c, BTC $50+ | 66 | 60 | -$1.05 | 51 | -$1.35 |  | -$0.22 | -$5.58 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 48 | 45 | +$2.67 | 34 | +$1.19 |  | +$11.17 | +$11.78 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 160 | 106 | -$3.09 | 106 | -$3.65 |  | -$20.17 | -$17.57 |
| 5m underdog, 2 min left, 25-40c | 191 | 58 | +$8.73 | 122 | +$4.39 |  | +$12.37 | +$43.64 |
| 5m volatility gap 3 sigma, 4 min left | 52 | 50 | +$3.81 | 40 | +$3.76 |  | +$20.35 | +$21.66 |
| 15m momentum, 11 min left | 607 | 372 | +$6.47 | 512 | -$8.61 |  | +$10.96 | +$6.51 |
| 15m fade, 1 min left | 62 | 27 | -$23.96 | 44 | -$27.05 |  | -$43.57 | -$61.41 |
| 15m BTC-only model, 2 min left, 12c edge | 137 | 36 | -$22.82 | 98 | -$28.23 |  | -$39.53 | -$54.89 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 303 | 271 | +$12.94 | 238 | +$8.54 |  | +$47.19 | +$63.56 |
| 5m buy the 15c dip, sell +10% | 2188 | 1593 | -$251.91 | 1870 | -$343.75 |  | -$705.58 | -$1067.73 |
| JUMP, sell when bid beats model [Up] | 823 | 539 | -$31.02 | 586 | -$29.75 | -$92.75 | -$92.05 | -$133.63 |
| JUMP, sell when bid beats model [No] | 873 | 558 | +$9.12 | 624 | -$4.07 | +$32.32 | +$30.26 | +$49.63 |
| JUMP, sell when bid beats model [Both] | 1458 | 956 | -$21.60 | 1081 | -$23.34 | -$57.09 | -$79.01 | -$85.09 |
| JUMP, sell +50% / -50% [Up] | 823 | 570 | -$21.33 | 586 | -$30.32 | -$82.47 | -$32.38 | -$79.15 |
| JUMP, sell +50% / -50% [No] | 873 | 650 | +$7.93 | 624 | -$1.82 | +$23.42 | +$38.41 | +$38.74 |
| JUMP, sell +50% / -50% [Both] | 1458 | 1065 | -$7.77 | 1081 | -$21.17 | -$48.14 | +$17.43 | -$24.23 |
| JUMP, hold to end [Up] | 828 | 629 | -$45.23 | 590 | -$41.93 | -$144.49 | -$159.91 | -$207.32 |
| JUMP, hold to end [No] | 877 | 709 | +$3.96 | 626 | +$0.51 | +$36.87 | +$42.06 | +$13.38 |
| JUMP, hold to end [Both] | 1464 | 1172 | -$24.36 | 1086 | -$26.93 | -$74.08 | -$49.19 | -$105.47 |
| JUMP any second, sell when bid beats model [Up] | 1585 | 843 | -$53.05 | 1576 | -$86.44 | -$86.75 | -$110.33 | -$174.24 |
| JUMP any second, sell when bid beats model [No] | 1579 | 735 | -$4.80 | 1572 | -$45.64 | +$11.52 | -$34.70 | -$24.48 |
| JUMP any second, sell when bid beats model [Both] | 2267 | 1227 | -$42.89 | 2258 | -$84.47 | -$42.91 | -$126.69 | -$149.55 |
| stream copy: lock at 92%+ | 2030 | 1870 | -$16.97 | 2018 | -$20.03 |  | -$55.96 | -$80.59 |
| stream copy: 92%+ or call at 1:00 | 2380 | 2115 | -$30.29 | 2361 | -$32.47 |  | -$80.29 | -$131.51 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 468 | 439 | +$1.56 | 376 | +$0.91 |  | -$3.32 | +$5.70 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 467 | 335 | +$1.55 | 375 | +$1.83 |  | -$5.12 | +$3.66 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 467 | 389 | +$3.10 | 375 | +$1.30 |  | +$7.27 | +$12.58 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 467 | 435 | +$0.81 | 375 | -$0.06 |  | -$8.17 | +$1.53 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 467 | 405 | +$6.73 | 375 | +$3.80 |  | +$20.73 | +$30.43 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 467 | 425 | +$4.62 | 375 | +$1.91 |  | +$10.33 | +$19.87 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 467 | 438 | +$1.99 | 375 | +$1.24 |  | -$1.52 | +$7.87 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 467 | 335 | +$1.52 | 375 | +$1.83 |  | -$5.28 | +$3.50 |
| SL 5m, 3 min left, fav 90-97c, no stop | 360 | 343 | +$8.93 | 314 | +$8.94 |  | +$38.62 | +$42.87 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 356 | 246 | +$0.88 | 312 | +$0.87 |  | +$0.43 | +$2.82 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 356 | 290 | +$3.00 | 312 | +$2.48 |  | +$0.17 | +$11.85 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 356 | 336 | +$7.57 | 312 | +$8.74 |  | +$33.80 | +$36.61 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 356 | 282 | +$3.44 | 312 | +$3.33 |  | +$7.39 | +$14.23 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 356 | 315 | +$4.09 | 312 | +$5.30 |  | +$5.26 | +$17.07 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 356 | 338 | +$8.48 | 312 | +$8.42 |  | +$35.60 | +$40.57 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 356 | 246 | +$0.88 | 312 | +$0.87 |  | +$0.43 | +$2.82 |
| SL 15m, 3 min left, fav 90-97c, no stop | 136 | 125 | -$2.02 | 115 | -$2.53 |  | -$12.97 | -$10.66 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 136 | 95 | +$0.76 | 115 | -$0.27 |  | +$0.43 | +$1.48 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 136 | 109 | -$0.15 | 115 | -$1.27 |  | +$0.33 | -$1.90 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 136 | 125 | +$0.24 | 115 | -$0.34 |  | -$1.94 | +$0.59 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 136 | 106 | -$0.86 | 115 | -$1.68 |  | -$6.51 | -$6.57 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 136 | 117 | -$1.29 | 115 | -$1.96 |  | -$4.69 | -$7.01 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 136 | 125 | -$0.94 | 115 | -$1.55 |  | -$7.54 | -$5.23 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 136 | 95 | +$0.76 | 115 | -$0.27 |  | +$0.43 | +$1.48 |
| SL 15m, 5 min left, fav 90-97c, no stop | 147 | 140 | +$2.76 | 135 | +$2.76 |  | +$7.56 | +$12.51 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 146 | 101 | +$1.31 | 134 | +$0.42 |  | +$4.53 | +$5.10 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 146 | 122 | +$2.15 | 134 | +$2.09 |  | +$6.98 | +$11.29 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 146 | 137 | +$2.37 | 134 | +$2.30 |  | +$4.92 | +$10.39 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 146 | 117 | +$2.22 | 134 | +$2.26 |  | +$6.02 | +$9.91 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 146 | 132 | +$3.23 | 134 | +$2.79 |  | +$9.23 | +$14.30 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 146 | 137 | +$2.32 | 134 | +$2.17 |  | +$4.58 | +$10.13 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 146 | 101 | +$1.31 | 134 | +$0.42 |  | +$4.53 | +$5.10 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 4659 | 2264 | -$436.27 |
| rest: favorite 70-90c | 2559 | 1798 | -$156.88 |
| rest: 3c under model | 4561 | 2165 | -$432.50 |
| rest: 15m at best bid | 1600 | 799 | -$78.39 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 19738 | $95734.40 | -$7444.40 | 82450 | 101c |
| pair bot: bid and 2c under | 32828 | $162599.80 | -$12649.80 | 142010 | 103c |
| pair bot: tight balance | 16189 | $81749.40 | -$5989.40 | 71900 | 104c |
| pair bot: all window, no balancing | 103544 | $447622.70 | -$39732.70 | 395340 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 16 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$8.94 | 176 | +$2.48 | 138 | +$6.46 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$8.74 | 175 | +$1.68 | 137 | +$7.06 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$8.54 | 130 | +$5.97 | 108 | +$2.57 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$8.42 | 175 | +$1.88 | 137 | +$6.54 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$5.30 | 175 | -$0.15 | 137 | +$5.45 | watch: only one half is positive |
| 5m underdog, 2 min left, 25-40c | +$4.39 | 64 | +$8.92 | 58 | -$4.53 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.80 | 173 | +$2.20 | 202 | +$1.60 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.76 | 17 | +$0.99 | 23 | +$2.77 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$3.33 | 175 | +$1.25 | 137 | +$2.08 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.79 | 68 | +$0.24 | 66 | +$2.55 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$2.76 | 69 | -$0.43 | 66 | +$3.19 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$2.48 | 175 | +$0.84 | 137 | +$1.64 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$2.30 | 68 | -$0.89 | 66 | +$3.19 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.26 | 68 | +$0.05 | 66 | +$2.20 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.17 | 68 | -$1.02 | 66 | +$3.19 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$2.09 | 68 | -$0.36 | 66 | +$2.45 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$1.91 | 173 | +$0.95 | 202 | +$0.96 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.83 | 173 | +$0.80 | 202 | +$1.04 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.83 | 173 | +$0.80 | 202 | +$1.04 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.30 | 173 | +$0.44 | 202 | +$0.86 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.24 | 173 | -$2.12 | 202 | +$3.37 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.19 | 18 | +$1.36 | 16 | -$0.17 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$0.91 | 173 | -$2.48 | 203 | +$3.39 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.87 | 175 | +$0.77 | 137 | +$0.11 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.87 | 175 | +$0.77 | 137 | +$0.11 | holding up |
| JUMP, hold to end [No] | +$0.51 | 299 | -$0.91 | 327 | +$1.42 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.42 | 68 | -$0.18 | 66 | +$0.60 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.42 | 68 | -$0.18 | 66 | +$0.60 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.13 | 32 | +$2.70 | 36 | -$2.57 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$0.06 | 173 | -$1.85 | 202 | +$1.79 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.27 | 46 | +$0.99 | 69 | -$1.25 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.27 | 46 | +$0.99 | 69 | -$1.25 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.34 | 46 | +$1.57 | 69 | -$1.90 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$1.27 | 46 | +$0.33 | 69 | -$1.60 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.35 | 27 | +$2.22 | 24 | -$3.58 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.55 | 46 | +$1.44 | 69 | -$2.98 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.68 | 46 | +$0.36 | 69 | -$2.05 | losing |
| JUMP, sell +50% / -50% [No] | -$1.82 | 298 | -$6.77 | 326 | +$4.95 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.96 | 46 | +$0.95 | 69 | -$2.91 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.53 | 46 | +$1.39 | 69 | -$3.92 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$3.65 | 56 | -$4.30 | 50 | +$0.64 | losing |
| JUMP, sell when bid beats model [No] | -$4.07 | 298 | -$4.81 | 326 | +$0.74 | losing |
| near close underdog 5m | -$6.40 | 4 | -$4.27 | 2 | -$2.13 | unproven: under 30 trades |
| 15m momentum, 11 min left | -$8.61 | 259 | +$4.56 | 253 | -$13.17 | losing |
| stream copy: lock at 92%+ | -$20.03 | 1034 | -$20.40 | 984 | +$0.37 | losing |
| JUMP, sell +50% / -50% [Both] | -$21.17 | 523 | -$21.82 | 558 | +$0.65 | losing |
| JUMP, sell when bid beats model [Both] | -$23.34 | 523 | -$19.18 | 558 | -$4.16 | losing |
| JUMP, hold to end [Both] | -$26.93 | 524 | -$18.05 | 562 | -$8.88 | losing |
| 15m fade, 1 min left | -$27.05 | 18 | -$10.90 | 26 | -$16.15 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$28.23 | 46 | -$22.81 | 52 | -$5.42 | losing |
| JUMP, sell when bid beats model [Up] | -$29.75 | 291 | -$20.52 | 295 | -$9.23 | losing |
| JUMP, sell +50% / -50% [Up] | -$30.32 | 291 | -$20.22 | 295 | -$10.10 | losing |
| stream copy: 92%+ or call at 1:00 | -$32.47 | 1188 | -$22.39 | 1173 | -$10.08 | losing |
| JUMP, hold to end [Up] | -$41.93 | 291 | -$23.07 | 299 | -$18.86 | losing |
| JUMP any second, sell when bid beats model [No] | -$45.64 | 795 | -$19.81 | 777 | -$25.83 | losing |
| JUMP any second, sell when bid beats model [Both] | -$84.47 | 1130 | -$44.80 | 1128 | -$39.67 | losing |
| JUMP any second, sell when bid beats model [Up] | -$86.44 | 791 | -$46.08 | 785 | -$40.36 | losing |
| 5m buy the 15c dip, sell +10% | -$343.75 | 935 | -$191.28 | 935 | -$152.47 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 476 | 318 | +$24.83 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 352 | 239 | +$14.23 | -$18.76 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 469 | 317 | +$26.81 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 345 | 239 | +$19.16 | -$17.71 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 436 | 310 | +$34.65 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 325 | 234 | +$25.03 | -$12.52 | -$1.62 |
