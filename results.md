# Paper results

Updated 2026-12-18 21:24 UTC. 1848 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 6 | 0 | -$6.12 | 4 | -$4.27 |  | -$6.12 | -$6.12 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 49 | 49 | +$4.22 | 38 | +$3.18 |  | +$20.11 | +$20.11 |
| 15m, 3 min left, 90-95c, BTC $50+ | 43 | 43 | +$3.64 | 32 | +$2.60 |  | +$17.35 | +$17.35 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 35 | 32 | +$1.03 | 23 | -$0.29 |  | +$3.30 | +$3.57 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 88 | 57 | -$2.95 | 57 | -$3.74 |  | -$13.03 | -$15.38 |
| 5m underdog, 2 min left, 25-40c | 124 | 41 | +$17.14 | 73 | +$6.89 |  | +$24.98 | +$50.35 |
| 5m volatility gap 3 sigma, 4 min left | 31 | 30 | +$2.49 | 22 | +$1.60 |  | +$15.24 | +$15.24 |
| 15m momentum, 11 min left | 359 | 215 | +$1.84 | 293 | -$4.13 |  | +$14.54 | -$13.66 |
| 15m fade, 1 min left | 29 | 13 | -$7.39 | 22 | -$15.16 |  | -$17.33 | -$29.76 |
| 15m BTC-only model, 2 min left, 12c edge | 73 | 20 | -$11.34 | 51 | -$22.28 |  | -$19.01 | -$29.29 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 190 | 172 | +$9.58 | 148 | +$5.25 |  | +$38.10 | +$47.89 |
| 5m buy the 15c dip, sell +10% | 1247 | 889 | -$176.39 | 1062 | -$208.30 |  | -$471.95 | -$728.18 |
| JUMP, sell when bid beats model [Up] | 466 | 295 | -$28.54 | 327 | -$24.23 | -$87.94 | -$70.19 | -$110.62 |
| JUMP, sell when bid beats model [No] | 484 | 307 | +$7.60 | 339 | -$3.81 | +$17.42 | +$18.31 | +$33.68 |
| JUMP, sell when bid beats model [Both] | 808 | 520 | -$17.25 | 592 | -$20.24 | -$61.33 | -$64.91 | -$64.19 |
| JUMP, sell +50% / -50% [Up] | 466 | 315 | -$18.15 | 327 | -$23.95 | -$68.88 | -$35.75 | -$64.13 |
| JUMP, sell +50% / -50% [No] | 484 | 352 | -$2.63 | 339 | -$7.91 | -$3.84 | -$2.32 | -$10.37 |
| JUMP, sell +50% / -50% [Both] | 808 | 576 | -$17.56 | 592 | -$25.45 | -$71.55 | -$50.34 | -$79.89 |
| JUMP, hold to end [Up] | 466 | 346 | -$35.03 | 327 | -$26.11 | -$112.74 | -$113.32 | -$150.74 |
| JUMP, hold to end [No] | 485 | 391 | +$0.86 | 340 | -$1.14 | +$14.38 | +$20.40 | -$4.97 |
| JUMP, hold to end [Both] | 809 | 641 | -$21.41 | 593 | -$20.28 | -$78.45 | -$61.20 | -$98.31 |
| JUMP any second, sell when bid beats model [Up] | 911 | 479 | -$33.17 | 905 | -$48.79 | -$58.11 | -$82.79 | -$127.57 |
| JUMP any second, sell when bid beats model [No] | 908 | 430 | +$2.01 | 905 | -$23.02 | +$11.29 | -$4.98 | +$2.98 |
| JUMP any second, sell when bid beats model [Both] | 1297 | 705 | -$26.51 | 1292 | -$46.89 | -$29.18 | -$94.11 | -$98.35 |
| stream copy: lock at 92%+ | 1184 | 1088 | -$11.29 | 1181 | -$13.18 |  | -$41.69 | -$55.57 |
| stream copy: 92%+ or call at 1:00 | 1369 | 1219 | -$15.35 | 1357 | -$15.05 |  | -$37.46 | -$68.14 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 247 | 232 | +$1.31 | 198 | -$0.31 |  | +$4.45 | +$5.58 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 247 | 177 | +$2.33 | 198 | +$1.52 |  | +$2.73 | +$8.42 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 247 | 208 | +$3.30 | 198 | +$1.12 |  | +$12.93 | +$14.75 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 247 | 232 | +$1.95 | 198 | +$0.32 |  | +$7.33 | +$8.76 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 247 | 217 | +$5.17 | 198 | +$3.31 |  | +$21.74 | +$24.68 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 247 | 229 | +$5.29 | 198 | +$2.76 |  | +$19.08 | +$24.86 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 247 | 232 | +$1.77 | 198 | +$0.05 |  | +$6.35 | +$7.85 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 247 | 177 | +$2.33 | 198 | +$1.52 |  | +$2.73 | +$8.42 |
| SL 5m, 3 min left, fav 90-97c, no stop | 232 | 218 | +$2.09 | 201 | +$3.15 |  | +$7.04 | +$8.94 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 230 | 153 | -$0.23 | 200 | +$0.61 |  | -$1.31 | -$0.72 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 230 | 185 | +$1.43 | 200 | +$1.35 |  | -$1.36 | +$5.21 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 230 | 213 | +$0.53 | 200 | +$2.78 |  | +$1.85 | +$1.74 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 230 | 179 | +$1.03 | 200 | +$1.61 |  | +$2.34 | +$3.93 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 230 | 200 | -$0.11 | 200 | +$1.32 |  | -$7.42 | -$2.97 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 230 | 215 | +$1.67 | 200 | +$2.59 |  | +$4.12 | +$6.75 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 230 | 153 | -$0.23 | 200 | +$0.61 |  | -$1.31 | -$0.72 |
| SL 15m, 3 min left, fav 90-97c, no stop | 69 | 65 | +$1.02 | 57 | -$0.00 |  | +$2.74 | +$4.14 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 69 | 51 | +$1.33 | 57 | +$0.75 |  | +$3.12 | +$5.00 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 69 | 56 | +$0.73 | 57 | -$0.42 |  | +$3.48 | +$3.07 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 69 | 65 | +$1.45 | 57 | +$0.42 |  | +$4.85 | +$6.25 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 69 | 53 | +$0.34 | 57 | -$0.88 |  | +$1.01 | +$0.46 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 69 | 59 | +$0.07 | 57 | -$0.57 |  | +$3.24 | -$0.04 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 69 | 65 | +$1.31 | 57 | +$0.18 |  | +$4.18 | +$5.58 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 69 | 51 | +$1.33 | 57 | +$0.75 |  | +$3.12 | +$5.00 |
| SL 15m, 5 min left, fav 90-97c, no stop | 81 | 76 | +$0.50 | 76 | +$0.04 |  | -$2.39 | +$1.33 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 80 | 52 | +$0.28 | 75 | +$0.13 |  | +$1.78 | +$0.62 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 80 | 62 | +$0.20 | 75 | -$0.21 |  | +$0.82 | +$1.97 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 80 | 73 | +$0.11 | 75 | -$0.42 |  | -$5.03 | -$0.79 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 80 | 59 | +$0.99 | 75 | +$0.14 |  | +$3.33 | +$4.21 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 80 | 69 | +$1.01 | 75 | +$0.71 |  | +$0.15 | +$3.42 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 80 | 73 | +$0.05 | 75 | -$0.55 |  | -$5.37 | -$1.05 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 80 | 52 | +$0.28 | 75 | +$0.13 |  | +$1.78 | +$0.62 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 2679 | 1297 | -$284.08 |
| rest: favorite 70-90c | 1492 | 1063 | -$70.66 |
| rest: 3c under model | 2626 | 1244 | -$287.25 |
| rest: 15m at best bid | 924 | 461 | -$43.15 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 11351 | $54889.60 | -$4219.60 | 47360 | 101c |
| pair bot: bid and 2c under | 18957 | $93480.80 | -$6930.80 | 82130 | 102c |
| pair bot: tight balance | 9297 | $46779.50 | -$3169.50 | 41230 | 103c |
| pair bot: all window, no balancing | 59465 | $257592.60 | -$21562.60 | 228480 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 16 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$6.89 | 34 | +$13.00 | 39 | -$6.10 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$5.25 | 79 | +$2.83 | 69 | +$2.41 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.31 | 96 | +$0.63 | 102 | +$2.68 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$3.18 | 21 | +$1.83 | 17 | +$1.35 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$3.15 | 106 | +$1.52 | 95 | +$1.63 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$2.78 | 106 | +$0.73 | 94 | +$2.05 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.76 | 96 | +$0.62 | 102 | +$2.14 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$2.60 | 16 | +$1.35 | 16 | +$1.24 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.59 | 106 | +$0.97 | 94 | +$1.62 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$1.61 | 106 | +$0.99 | 94 | +$0.61 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$1.60 | 11 | +$0.22 | 11 | +$1.38 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.52 | 96 | +$1.01 | 102 | +$0.51 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.52 | 96 | +$1.01 | 102 | +$0.51 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$1.35 | 106 | +$1.15 | 94 | +$0.20 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$1.32 | 106 | +$0.78 | 94 | +$0.54 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.12 | 96 | +$0.80 | 102 | +$0.32 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.75 | 28 | +$0.40 | 29 | +$0.35 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.75 | 28 | +$0.40 | 29 | +$0.35 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$0.71 | 45 | -$0.09 | 30 | +$0.80 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.61 | 106 | +$1.28 | 94 | -$0.67 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.61 | 106 | +$1.28 | 94 | -$0.67 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.42 | 28 | +$1.30 | 29 | -$0.88 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$0.32 | 96 | -$0.96 | 102 | +$1.28 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.18 | 28 | +$1.23 | 29 | -$1.05 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$0.14 | 45 | -$0.51 | 30 | +$0.66 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.13 | 45 | -$0.52 | 30 | +$0.65 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.13 | 45 | -$0.52 | 30 | +$0.65 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.05 | 96 | -$1.22 | 102 | +$1.26 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$0.04 | 46 | -$0.90 | 30 | +$0.95 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.00 | 28 | +$1.20 | 29 | -$1.20 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$0.21 | 45 | -$0.92 | 30 | +$0.71 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.29 | 11 | +$0.60 | 12 | -$0.89 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, no stop | -$0.31 | 96 | -$1.57 | 102 | +$1.26 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.42 | 28 | +$0.09 | 29 | -$0.50 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.42 | 45 | -$0.73 | 30 | +$0.31 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.55 | 45 | -$0.74 | 30 | +$0.19 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.57 | 28 | +$0.37 | 29 | -$0.94 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.88 | 28 | +$0.31 | 29 | -$1.19 | losing |
| JUMP, hold to end [No] | -$1.14 | 164 | +$4.08 | 176 | -$5.22 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$3.74 | 36 | -$2.51 | 21 | -$1.23 | losing |
| JUMP, sell when bid beats model [No] | -$3.81 | 164 | +$3.39 | 175 | -$7.20 | losing |
| 15m momentum, 11 min left | -$4.13 | 142 | -$1.31 | 151 | -$2.82 | losing |
| near close underdog 5m | -$4.27 | 2 | -$2.13 | 2 | -$2.14 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$7.91 | 164 | +$3.97 | 175 | -$11.88 | losing |
| stream copy: lock at 92%+ | -$13.18 | 604 | -$8.28 | 577 | -$4.90 | losing |
| stream copy: 92%+ or call at 1:00 | -$15.05 | 683 | -$13.73 | 674 | -$1.32 | losing |
| 15m fade, 1 min left | -$15.16 | 10 | -$4.72 | 12 | -$10.44 | unproven: under 30 trades |
| JUMP, sell when bid beats model [Both] | -$20.24 | 295 | +$0.70 | 297 | -$20.94 | losing |
| JUMP, hold to end [Both] | -$20.28 | 295 | +$2.42 | 298 | -$22.69 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$22.28 | 26 | -$12.87 | 25 | -$9.40 | losing |
| JUMP any second, sell when bid beats model [No] | -$23.02 | 458 | -$3.59 | 447 | -$19.43 | losing |
| JUMP, sell +50% / -50% [Up] | -$23.95 | 161 | -$9.83 | 166 | -$14.12 | losing |
| JUMP, sell when bid beats model [Up] | -$24.23 | 161 | -$5.32 | 166 | -$18.91 | losing |
| JUMP, sell +50% / -50% [Both] | -$25.45 | 295 | -$2.66 | 297 | -$22.80 | losing |
| JUMP, hold to end [Up] | -$26.11 | 161 | -$6.05 | 166 | -$20.06 | losing |
| JUMP any second, sell when bid beats model [Both] | -$46.89 | 652 | -$10.62 | 640 | -$36.27 | losing |
| JUMP any second, sell when bid beats model [Up] | -$48.79 | 440 | -$22.04 | 465 | -$26.75 | losing |
| 5m buy the 15c dip, sell +10% | -$208.30 | 540 | -$118.73 | 522 | -$89.57 | losing |
