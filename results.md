# Paper results

Updated 2026-12-20 09:36 UTC. 2428 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 60 | 58 | +$2.98 | 48 | +$1.85 |  | +$13.25 | +$13.68 |
| 15m, 3 min left, 90-95c, BTC $50+ | 47 | 45 | +$1.80 | 36 | +$0.74 |  | +$10.84 | +$8.06 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 43 | 40 | +$1.93 | 30 | +$0.54 |  | +$7.48 | +$8.08 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 112 | 76 | +$1.36 | 76 | -$0.28 |  | -$4.59 | +$4.44 |
| 5m underdog, 2 min left, 25-40c | 144 | 48 | +$21.58 | 86 | +$13.38 |  | +$26.56 | +$53.64 |
| 5m volatility gap 3 sigma, 4 min left | 43 | 41 | +$2.53 | 32 | +$2.57 |  | +$14.39 | +$15.26 |
| 15m momentum, 11 min left | 471 | 284 | +$3.82 | 390 | -$11.77 |  | +$13.72 | +$5.36 |
| 15m fade, 1 min left | 46 | 17 | -$19.85 | 36 | -$25.05 |  | -$33.82 | -$47.28 |
| 15m BTC-only model, 2 min left, 12c edge | 100 | 26 | -$15.03 | 71 | -$26.03 |  | -$27.36 | -$38.66 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 247 | 221 | +$10.18 | 191 | +$5.97 |  | +$37.94 | +$50.49 |
| 5m buy the 15c dip, sell +10% | 1649 | 1189 | -$205.74 | 1414 | -$252.81 |  | -$585.11 | -$869.75 |
| JUMP, sell when bid beats model [Up] | 623 | 400 | -$32.84 | 445 | -$27.80 | -$90.57 | -$86.80 | -$133.75 |
| JUMP, sell when bid beats model [No] | 660 | 421 | +$7.71 | 464 | -$3.35 | +$25.21 | +$23.45 | +$44.37 |
| JUMP, sell when bid beats model [Both] | 1093 | 711 | -$20.95 | 808 | -$22.38 | -$56.74 | -$79.78 | -$81.62 |
| JUMP, sell +50% / -50% [Up] | 623 | 426 | -$21.56 | 445 | -$24.89 | -$70.84 | -$38.37 | -$80.14 |
| JUMP, sell +50% / -50% [No] | 660 | 486 | +$0.99 | 464 | -$3.21 | +$9.27 | +$18.05 | +$6.85 |
| JUMP, sell +50% / -50% [Both] | 1093 | 790 | -$14.64 | 808 | -$19.79 | -$56.77 | -$13.45 | -$55.88 |
| JUMP, hold to end [Up] | 626 | 469 | -$43.67 | 447 | -$34.35 | -$125.44 | -$137.72 | -$191.57 |
| JUMP, hold to end [No] | 662 | 532 | -$2.84 | 465 | -$2.28 | +$31.34 | +$16.82 | -$18.35 |
| JUMP, hold to end [Both] | 1097 | 874 | -$24.28 | 811 | -$22.50 | -$57.46 | -$61.84 | -$106.47 |
| JUMP any second, sell when bid beats model [Up] | 1207 | 641 | -$46.93 | 1200 | -$70.70 | -$79.06 | -$120.32 | -$172.46 |
| JUMP any second, sell when bid beats model [No] | 1192 | 560 | +$4.77 | 1185 | -$28.64 | +$21.15 | -$7.24 | +$7.66 |
| JUMP any second, sell when bid beats model [Both] | 1711 | 930 | -$38.21 | 1703 | -$69.45 | -$45.67 | -$133.44 | -$155.51 |
| stream copy: lock at 92%+ | 1552 | 1429 | -$12.39 | 1544 | -$15.36 |  | -$40.01 | -$58.43 |
| stream copy: 92%+ or call at 1:00 | 1804 | 1610 | -$14.09 | 1787 | -$18.28 |  | -$24.14 | -$57.10 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 337 | 318 | +$3.35 | 270 | +$1.69 |  | +$12.16 | +$15.51 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 336 | 242 | +$1.36 | 269 | +$1.17 |  | -$3.31 | +$3.14 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 336 | 282 | +$3.18 | 269 | +$1.10 |  | +$11.66 | +$14.20 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 336 | 316 | +$3.12 | 269 | +$1.99 |  | +$9.41 | +$14.14 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 336 | 295 | +$6.25 | 269 | +$3.77 |  | +$23.51 | +$29.47 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 336 | 310 | +$6.04 | 269 | +$3.03 |  | +$20.97 | +$28.25 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 336 | 317 | +$3.78 | 269 | +$2.02 |  | +$13.96 | +$17.68 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 336 | 242 | +$1.33 | 269 | +$1.17 |  | -$3.48 | +$2.98 |
| SL 5m, 3 min left, fav 90-97c, no stop | 299 | 284 | +$6.29 | 262 | +$7.12 |  | +$27.22 | +$29.85 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 295 | 198 | -$0.46 | 260 | +$0.51 |  | -$3.74 | -$2.96 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 295 | 238 | +$1.83 | 260 | +$1.93 |  | -$3.20 | +$6.47 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 295 | 277 | +$4.77 | 260 | +$6.83 |  | +$21.60 | +$22.79 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 295 | 231 | +$1.44 | 260 | +$1.84 |  | +$1.00 | +$5.04 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 295 | 259 | +$1.79 | 260 | +$3.41 |  | -$3.11 | +$5.99 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 295 | 279 | +$5.85 | 260 | +$6.61 |  | +$24.20 | +$27.55 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 295 | 198 | -$0.46 | 260 | +$0.51 |  | -$3.74 | -$2.96 |
| SL 15m, 3 min left, fav 90-97c, no stop | 95 | 89 | +$0.56 | 82 | -$0.61 |  | -$1.26 | +$1.67 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 95 | 70 | +$1.53 | 82 | +$0.93 |  | +$2.88 | +$5.61 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 95 | 80 | +$1.63 | 82 | +$0.27 |  | +$6.27 | +$7.39 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 95 | 89 | +$1.07 | 82 | -$0.05 |  | +$1.29 | +$4.22 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 95 | 76 | +$0.96 | 82 | -$0.35 |  | +$1.55 | +$3.28 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 95 | 83 | +$0.59 | 82 | -$0.22 |  | +$4.15 | +$2.40 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 95 | 89 | +$0.93 | 82 | -$0.36 |  | +$0.57 | +$3.49 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 95 | 70 | +$1.53 | 82 | +$0.93 |  | +$2.88 | +$5.61 |
| SL 15m, 5 min left, fav 90-97c, no stop | 115 | 109 | +$1.95 | 107 | +$1.19 |  | +$4.05 | +$8.47 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 114 | 76 | +$0.77 | 106 | +$0.54 |  | +$2.93 | +$2.66 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 114 | 92 | +$1.48 | 106 | +$1.35 |  | +$4.81 | +$8.02 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 114 | 106 | +$1.55 | 106 | +$0.73 |  | +$1.41 | +$6.35 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 114 | 87 | +$2.09 | 106 | +$1.33 |  | +$6.55 | +$9.34 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 114 | 102 | +$2.76 | 106 | +$2.05 |  | +$8.09 | +$12.06 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 114 | 106 | +$1.50 | 106 | +$0.60 |  | +$1.07 | +$6.09 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 114 | 76 | +$0.77 | 106 | +$0.54 |  | +$2.93 | +$2.66 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 3524 | 1707 | -$366.87 |
| rest: favorite 70-90c | 1943 | 1374 | -$109.50 |
| rest: 3c under model | 3446 | 1629 | -$362.19 |
| rest: 15m at best bid | 1214 | 606 | -$53.86 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 14830 | $71837.20 | -$5727.20 | 61810 | 101c |
| pair bot: bid and 2c under | 24629 | $121838.30 | -$9598.30 | 106460 | 103c |
| pair bot: tight balance | 12114 | $61157.90 | -$4487.90 | 53690 | 104c |
| pair bot: all window, no balancing | 77775 | $336040.90 | -$29470.90 | 296690 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 12 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$13.38 | 54 | +$12.25 | 32 | +$1.13 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$7.12 | 132 | -$0.81 | 130 | +$7.93 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$6.83 | 132 | -$1.54 | 128 | +$8.37 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$6.61 | 132 | -$1.34 | 128 | +$7.95 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$5.97 | 91 | +$4.65 | 100 | +$1.31 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.77 | 126 | +$0.97 | 143 | +$2.80 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$3.41 | 132 | -$0.86 | 128 | +$4.27 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.03 | 126 | +$0.76 | 143 | +$2.27 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$2.57 | 13 | +$0.47 | 19 | +$2.10 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.05 | 54 | -$0.03 | 52 | +$2.08 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.02 | 126 | -$2.24 | 143 | +$4.26 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$1.99 | 126 | -$1.96 | 143 | +$3.96 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$1.93 | 132 | +$0.51 | 128 | +$1.43 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.85 | 27 | +$2.29 | 21 | -$0.44 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$1.84 | 132 | +$0.59 | 128 | +$1.25 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$1.69 | 126 | -$2.59 | 144 | +$4.28 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.35 | 54 | -$0.62 | 52 | +$1.97 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.33 | 54 | -$0.44 | 52 | +$1.78 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$1.19 | 55 | -$0.27 | 52 | +$1.46 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.17 | 126 | +$0.58 | 143 | +$0.59 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.17 | 126 | +$0.58 | 143 | +$0.59 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.10 | 126 | +$0.65 | 143 | +$0.46 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.93 | 36 | +$0.66 | 46 | +$0.26 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.93 | 36 | +$0.66 | 46 | +$0.26 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$0.74 | 22 | +$1.81 | 14 | -$1.08 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$0.73 | 54 | -$0.74 | 52 | +$1.46 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.60 | 54 | -$0.86 | 52 | +$1.46 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.54 | 54 | -$0.68 | 52 | +$1.22 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.54 | 54 | -$0.68 | 52 | +$1.22 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.54 | 11 | +$0.60 | 19 | -$0.06 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.51 | 132 | +$0.74 | 128 | -$0.23 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.51 | 132 | +$0.74 | 128 | -$0.23 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | +$0.27 | 36 | +$0.32 | 46 | -$0.05 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.05 | 36 | +$1.86 | 46 | -$1.91 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.22 | 36 | +$0.93 | 46 | -$1.15 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$0.28 | 36 | -$2.51 | 40 | +$2.22 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.35 | 36 | +$0.55 | 46 | -$0.90 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.36 | 36 | +$1.79 | 46 | -$2.15 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.61 | 36 | +$1.75 | 46 | -$2.37 | losing |
| JUMP, hold to end [No] | -$2.28 | 221 | +$0.49 | 244 | -$2.77 | losing |
| JUMP, sell +50% / -50% [No] | -$3.21 | 220 | -$2.83 | 244 | -$0.38 | losing |
| JUMP, sell when bid beats model [No] | -$3.35 | 220 | -$2.09 | 244 | -$1.25 | losing |
| near close underdog 5m | -$5.33 | 4 | -$4.27 | 1 | -$1.07 | unproven: under 30 trades |
| 15m momentum, 11 min left | -$11.77 | 188 | +$4.09 | 202 | -$15.85 | losing |
| stream copy: lock at 92%+ | -$15.36 | 775 | -$14.67 | 769 | -$0.69 | losing |
| stream copy: 92%+ or call at 1:00 | -$18.28 | 885 | -$16.71 | 902 | -$1.57 | losing |
| JUMP, sell +50% / -50% [Both] | -$19.79 | 383 | -$13.42 | 425 | -$6.36 | losing |
| JUMP, sell when bid beats model [Both] | -$22.38 | 383 | -$10.26 | 425 | -$12.13 | losing |
| JUMP, hold to end [Both] | -$22.50 | 384 | -$10.00 | 427 | -$12.50 | losing |
| JUMP, sell +50% / -50% [Up] | -$24.89 | 213 | -$16.23 | 232 | -$8.67 | losing |
| 15m fade, 1 min left | -$25.05 | 11 | -$5.79 | 25 | -$19.27 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$26.03 | 35 | -$17.00 | 36 | -$9.03 | losing |
| JUMP, sell when bid beats model [Up] | -$27.80 | 213 | -$13.94 | 232 | -$13.86 | losing |
| JUMP any second, sell when bid beats model [No] | -$28.64 | 599 | -$9.96 | 586 | -$18.68 | losing |
| JUMP, hold to end [Up] | -$34.35 | 213 | -$16.85 | 234 | -$17.50 | losing |
| JUMP any second, sell when bid beats model [Both] | -$69.45 | 842 | -$30.05 | 861 | -$39.39 | losing |
| JUMP any second, sell when bid beats model [Up] | -$70.70 | 585 | -$35.13 | 615 | -$35.57 | losing |
| 5m buy the 15c dip, sell +10% | -$252.81 | 698 | -$145.96 | 716 | -$106.85 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 374 | 259 | +$35.08 | -$16.54 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 270 | 190 | +$20.80 | -$12.33 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 369 | 258 | +$35.04 | -$13.18 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 265 | 191 | +$27.34 | -$9.20 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 348 | 255 | +$42.58 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 254 | 188 | +$29.15 | -$12.23 | -$1.62 |
