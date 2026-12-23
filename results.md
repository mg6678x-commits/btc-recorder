# Paper results

Updated 2026-12-23 10:00 UTC. 3555 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 88 | 82 | +$0.87 | 72 | +$0.48 |  | +$4.51 | +$3.85 |
| 15m, 3 min left, 90-95c, BTC $50+ | 68 | 62 | -$0.84 | 53 | -$1.15 |  | +$0.81 | -$4.55 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 51 | 48 | +$3.09 | 37 | +$1.63 |  | +$13.25 | +$13.86 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 182 | 120 | -$4.31 | 122 | -$8.11 |  | -$22.83 | -$24.25 |
| 5m underdog, 2 min left, 25-40c | 215 | 66 | +$8.81 | 136 | -$3.29 |  | +$7.76 | +$36.41 |
| 5m volatility gap 3 sigma, 4 min left | 57 | 54 | +$3.30 | 44 | +$3.13 |  | +$16.53 | +$19.00 |
| 15m momentum, 11 min left | 673 | 416 | +$13.40 | 565 | -$3.76 |  | +$19.03 | +$32.75 |
| 15m fade, 1 min left | 68 | 29 | -$27.22 | 49 | -$29.17 |  | -$51.90 | -$77.49 |
| 15m BTC-only model, 2 min left, 12c edge | 149 | 40 | -$24.19 | 110 | -$29.85 |  | -$44.66 | -$61.03 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 328 | 294 | +$14.44 | 259 | +$9.65 |  | +$52.27 | +$70.78 |
| 5m buy the 15c dip, sell +10% | 2425 | 1771 | -$259.27 | 2068 | -$363.97 |  | -$737.57 | -$1108.46 |
| JUMP, sell when bid beats model [Up] | 918 | 612 | -$28.60 | 643 | -$29.84 | -$79.47 | -$88.34 | -$124.13 |
| JUMP, sell when bid beats model [No] | 955 | 605 | +$4.64 | 689 | -$9.32 | +$21.17 | +$21.21 | +$29.73 |
| JUMP, sell when bid beats model [Both] | 1613 | 1061 | -$24.53 | 1194 | -$28.15 | -$59.28 | -$88.92 | -$104.58 |
| JUMP, sell +50% / -50% [Up] | 918 | 645 | -$18.23 | 643 | -$30.33 | -$68.73 | -$30.09 | -$66.05 |
| JUMP, sell +50% / -50% [No] | 955 | 707 | +$7.05 | 689 | -$3.57 | +$20.97 | +$43.20 | +$40.18 |
| JUMP, sell +50% / -50% [Both] | 1613 | 1179 | -$8.35 | 1194 | -$23.93 | -$46.79 | +$18.87 | -$27.33 |
| JUMP, hold to end [Up] | 924 | 708 | -$45.49 | 648 | -$42.87 | -$135.86 | -$177.49 | -$211.92 |
| JUMP, hold to end [No] | 961 | 777 | +$6.96 | 692 | +$2.10 | +$44.11 | +$63.52 | +$31.16 |
| JUMP, hold to end [Both] | 1622 | 1300 | -$25.51 | 1201 | -$30.57 | -$73.90 | -$59.96 | -$113.68 |
| JUMP any second, sell when bid beats model [Up] | 1759 | 950 | -$40.98 | 1750 | -$79.71 | -$66.67 | -$88.24 | -$133.69 |
| JUMP any second, sell when bid beats model [No] | 1753 | 808 | -$14.57 | 1743 | -$58.43 | -$0.29 | -$49.06 | -$43.20 |
| JUMP any second, sell when bid beats model [Both] | 2516 | 1360 | -$46.30 | 2505 | -$91.97 | -$45.53 | -$141.14 | -$171.60 |
| stream copy: lock at 92%+ | 2255 | 2080 | -$14.94 | 2243 | -$18.82 |  | -$48.84 | -$69.80 |
| stream copy: 92%+ or call at 1:00 | 2644 | 2356 | -$27.19 | 2621 | -$30.30 |  | -$65.27 | -$116.01 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 517 | 483 | -$0.21 | 415 | -$0.30 |  | -$12.95 | -$3.44 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 515 | 369 | +$1.61 | 413 | +$1.75 |  | -$4.10 | +$4.06 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 515 | 426 | +$2.42 | 413 | +$0.36 |  | +$5.79 | +$9.58 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 515 | 478 | -$0.86 | 413 | -$1.25 |  | -$17.56 | -$7.14 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 515 | 443 | +$5.51 | 413 | +$2.48 |  | +$16.92 | +$24.58 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 515 | 464 | +$2.88 | 413 | +$1.20 |  | +$3.28 | +$12.36 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 515 | 481 | +$0.17 | 413 | -$0.03 |  | -$11.40 | -$1.52 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 515 | 369 | +$1.58 | 413 | +$1.75 |  | -$4.26 | +$3.89 |
| SL 5m, 3 min left, fav 90-97c, no stop | 401 | 383 | +$10.97 | 348 | +$10.63 |  | +$47.98 | +$52.95 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 397 | 279 | +$2.35 | 346 | +$2.07 |  | +$4.97 | +$9.49 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 397 | 328 | +$5.12 | 346 | +$4.09 |  | +$10.77 | +$22.28 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 397 | 376 | +$9.72 | 346 | +$10.53 |  | +$43.72 | +$47.24 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 397 | 319 | +$5.21 | 346 | +$4.79 |  | +$15.80 | +$22.96 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 397 | 355 | +$6.77 | 346 | +$7.63 |  | +$17.76 | +$30.35 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 397 | 378 | +$10.52 | 346 | +$10.12 |  | +$44.95 | +$50.65 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 397 | 279 | +$2.35 | 346 | +$2.07 |  | +$4.97 | +$9.49 |
| SL 15m, 3 min left, fav 90-97c, no stop | 147 | 135 | -$2.37 | 124 | -$2.92 |  | -$15.45 | -$12.50 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 147 | 102 | +$0.80 | 124 | +$0.03 |  | +$0.17 | +$1.32 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 147 | 119 | +$0.17 | 124 | -$1.02 |  | +$1.21 | -$0.38 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 147 | 135 | +$0.01 | 124 | -$0.66 |  | -$3.87 | -$0.69 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 147 | 116 | -$0.61 | 124 | -$1.53 |  | -$6.00 | -$5.42 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 147 | 127 | -$1.13 | 124 | -$1.79 |  | -$4.65 | -$6.33 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 147 | 135 | -$1.28 | 124 | -$1.93 |  | -$10.02 | -$7.07 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 147 | 102 | +$0.80 | 124 | +$0.03 |  | +$0.17 | +$1.32 |
| SL 15m, 5 min left, fav 90-97c, no stop | 167 | 159 | +$3.15 | 152 | +$2.85 |  | +$8.85 | +$14.40 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 166 | 117 | +$1.95 | 151 | +$0.78 |  | +$5.36 | +$8.03 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 166 | 139 | +$2.61 | 151 | +$2.21 |  | +$6.90 | +$13.31 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 166 | 156 | +$3.24 | 151 | +$2.88 |  | +$8.60 | +$14.67 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 166 | 133 | +$2.47 | 151 | +$2.16 |  | +$4.85 | +$10.83 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 166 | 151 | +$4.07 | 151 | +$3.32 |  | +$12.80 | +$18.47 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 166 | 156 | +$3.12 | 151 | +$2.38 |  | +$7.92 | +$14.08 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 166 | 117 | +$1.95 | 151 | +$0.78 |  | +$5.36 | +$8.03 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 5182 | 2522 | -$463.19 |
| rest: favorite 70-90c | 2861 | 2009 | -$177.57 |
| rest: 3c under model | 5073 | 2412 | -$458.61 |
| rest: 15m at best bid | 1778 | 888 | -$80.98 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 21987 | $106612.90 | -$8322.90 | 91850 | 101c |
| pair bot: bid and 2c under | 36586 | $181232.70 | -$14152.70 | 158550 | 103c |
| pair bot: tight balance | 18017 | $91006.80 | -$6706.80 | 80050 | 104c |
| pair bot: all window, no balancing | 115269 | $498493.50 | -$44203.50 | 440450 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 14 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$10.63 | 197 | +$2.91 | 151 | +$7.72 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$10.53 | 196 | +$2.54 | 150 | +$7.98 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$10.12 | 196 | +$2.35 | 150 | +$7.77 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$9.65 | 147 | +$5.09 | 112 | +$4.55 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$7.63 | 196 | +$1.08 | 150 | +$6.56 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$4.79 | 196 | +$1.60 | 150 | +$3.19 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$4.09 | 196 | +$1.11 | 150 | +$2.98 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$3.32 | 73 | +$0.57 | 78 | +$2.75 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.13 | 22 | +$1.60 | 22 | +$1.52 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$2.88 | 73 | -$0.56 | 78 | +$3.44 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$2.85 | 74 | -$0.10 | 78 | +$2.94 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$2.48 | 190 | +$3.04 | 223 | -$0.57 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.38 | 73 | -$0.69 | 78 | +$3.07 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$2.21 | 73 | -$0.35 | 78 | +$2.56 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.16 | 73 | +$0.00 | 78 | +$2.16 | holding up |
| JUMP, hold to end [No] | +$2.10 | 329 | -$2.62 | 363 | +$4.72 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$2.07 | 196 | +$0.74 | 150 | +$1.33 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$2.07 | 196 | +$0.74 | 150 | +$1.33 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.75 | 190 | +$1.25 | 223 | +$0.50 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.75 | 190 | +$1.25 | 223 | +$0.50 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.63 | 23 | -$0.29 | 14 | +$1.93 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$1.20 | 190 | +$2.26 | 223 | -$1.06 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.78 | 73 | -$0.01 | 78 | +$0.79 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.78 | 73 | -$0.01 | 78 | +$0.79 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.48 | 36 | +$2.99 | 36 | -$2.51 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.36 | 190 | +$0.61 | 223 | -$0.25 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.03 | 54 | +$0.75 | 70 | -$0.72 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.03 | 54 | +$0.75 | 70 | -$0.72 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.03 | 190 | -$0.46 | 223 | +$0.42 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$0.30 | 190 | -$0.81 | 225 | +$0.51 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.66 | 54 | +$1.24 | 70 | -$1.90 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$1.02 | 54 | -$0.25 | 70 | -$0.76 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.15 | 30 | +$2.41 | 23 | -$3.57 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$1.25 | 190 | -$0.18 | 223 | -$1.06 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.53 | 54 | -$0.19 | 70 | -$1.34 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.79 | 54 | -$0.02 | 70 | -$1.77 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.93 | 54 | +$1.01 | 70 | -$2.94 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.92 | 54 | +$0.82 | 70 | -$3.73 | losing |
| 5m underdog, 2 min left, 25-40c | -$3.29 | 72 | +$4.10 | 64 | -$7.38 | losing |
| JUMP, sell +50% / -50% [No] | -$3.57 | 328 | -$8.60 | 361 | +$5.03 | losing |
| 15m momentum, 11 min left | -$3.76 | 284 | -$4.70 | 281 | +$0.93 | losing |
| near close underdog 5m | -$7.46 | 4 | -$4.27 | 3 | -$3.20 | unproven: under 30 trades |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$8.11 | 57 | -$3.74 | 65 | -$4.37 | losing |
| JUMP, sell when bid beats model [No] | -$9.32 | 328 | -$3.99 | 361 | -$5.32 | losing |
| stream copy: lock at 92%+ | -$18.82 | 1146 | -$14.53 | 1097 | -$4.30 | losing |
| JUMP, sell +50% / -50% [Both] | -$23.93 | 579 | -$26.58 | 615 | +$2.65 | losing |
| JUMP, sell when bid beats model [Both] | -$28.15 | 579 | -$20.86 | 615 | -$7.30 | losing |
| 15m fade, 1 min left | -$29.17 | 21 | -$14.10 | 28 | -$15.07 | losing |
| JUMP, sell when bid beats model [Up] | -$29.84 | 325 | -$24.67 | 318 | -$5.18 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$29.85 | 50 | -$21.22 | 60 | -$8.63 | losing |
| stream copy: 92%+ or call at 1:00 | -$30.30 | 1319 | -$16.25 | 1302 | -$14.04 | losing |
| JUMP, sell +50% / -50% [Up] | -$30.33 | 325 | -$24.38 | 318 | -$5.96 | losing |
| JUMP, hold to end [Both] | -$30.57 | 580 | -$22.18 | 621 | -$8.39 | losing |
| JUMP, hold to end [Up] | -$42.87 | 325 | -$26.54 | 323 | -$16.32 | losing |
| JUMP any second, sell when bid beats model [No] | -$58.43 | 880 | -$24.74 | 863 | -$33.70 | losing |
| JUMP any second, sell when bid beats model [Up] | -$79.71 | 879 | -$48.02 | 871 | -$31.69 | losing |
| JUMP any second, sell when bid beats model [Both] | -$91.97 | 1254 | -$48.60 | 1251 | -$43.37 | losing |
| 5m buy the 15c dip, sell +10% | -$363.97 | 1030 | -$198.62 | 1038 | -$165.34 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 525 | 349 | +$26.40 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 387 | 260 | +$7.66 | -$18.76 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 516 | 346 | +$25.05 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 380 | 260 | +$12.59 | -$17.71 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 478 | 341 | +$43.33 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 354 | 255 | +$24.76 | -$12.52 | -$1.62 |
