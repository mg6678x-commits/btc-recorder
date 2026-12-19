# Paper results

Updated 2026-12-19 23:33 UTC. 2267 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 55 | 53 | +$2.52 | 44 | +$1.46 |  | +$11.96 | +$11.55 |
| 15m, 3 min left, 90-95c, BTC $50+ | 47 | 45 | +$1.80 | 36 | +$0.74 |  | +$10.84 | +$8.06 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 43 | 40 | +$1.93 | 30 | +$0.54 |  | +$7.48 | +$8.08 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 99 | 66 | -$0.17 | 65 | -$2.24 |  | -$4.55 | -$1.84 |
| 5m underdog, 2 min left, 25-40c | 139 | 46 | +$19.25 | 82 | +$10.03 |  | +$23.56 | +$50.65 |
| 5m volatility gap 3 sigma, 4 min left | 38 | 37 | +$2.99 | 29 | +$2.11 |  | +$17.79 | +$17.79 |
| 15m momentum, 11 min left | 439 | 265 | +$7.08 | 363 | -$7.35 |  | +$30.08 | +$24.93 |
| 15m fade, 1 min left | 41 | 16 | -$15.79 | 32 | -$21.88 |  | -$27.76 | -$40.20 |
| 15m BTC-only model, 2 min left, 12c edge | 94 | 25 | -$10.60 | 65 | -$21.50 |  | -$21.91 | -$33.21 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 235 | 212 | +$11.02 | 182 | +$6.36 |  | +$43.05 | +$55.15 |
| 5m buy the 15c dip, sell +10% | 1533 | 1106 | -$195.02 | 1311 | -$242.30 |  | -$556.50 | -$822.20 |
| JUMP, sell when bid beats model [Up] | 587 | 373 | -$33.62 | 420 | -$28.20 | -$95.17 | -$86.22 | -$134.75 |
| JUMP, sell when bid beats model [No] | 607 | 382 | +$4.83 | 426 | -$6.57 | +$12.37 | +$19.55 | +$33.50 |
| JUMP, sell when bid beats model [Both] | 1014 | 652 | -$24.16 | 751 | -$26.84 | -$73.00 | -$84.93 | -$94.05 |
| JUMP, sell +50% / -50% [Up] | 587 | 397 | -$23.91 | 420 | -$26.00 | -$78.57 | -$46.97 | -$89.62 |
| JUMP, sell +50% / -50% [No] | 607 | 443 | -$2.09 | 426 | -$6.98 | -$5.02 | +$10.74 | -$7.21 |
| JUMP, sell +50% / -50% [Both] | 1014 | 725 | -$20.25 | 751 | -$25.41 | -$78.39 | -$30.09 | -$80.53 |
| JUMP, hold to end [Up] | 589 | 438 | -$45.03 | 421 | -$35.83 | -$130.92 | -$140.12 | -$196.43 |
| JUMP, hold to end [No] | 609 | 489 | -$3.13 | 427 | -$4.05 | +$20.27 | +$18.56 | -$19.08 |
| JUMP, hold to end [Both] | 1017 | 807 | -$27.34 | 753 | -$27.88 | -$76.45 | -$70.66 | -$118.84 |
| JUMP any second, sell when bid beats model [Up] | 1134 | 604 | -$41.67 | 1127 | -$63.34 | -$72.97 | -$109.44 | -$160.58 |
| JUMP any second, sell when bid beats model [No] | 1108 | 519 | +$2.25 | 1102 | -$27.45 | +$14.16 | -$5.57 | +$7.08 |
| JUMP any second, sell when bid beats model [Both] | 1598 | 873 | -$31.11 | 1591 | -$59.34 | -$38.19 | -$118.99 | -$126.32 |
| stream copy: lock at 92%+ | 1450 | 1334 | -$12.55 | 1443 | -$15.06 |  | -$46.50 | -$60.53 |
| stream copy: 92%+ or call at 1:00 | 1683 | 1501 | -$14.17 | 1667 | -$16.94 |  | -$41.53 | -$61.97 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 313 | 296 | +$3.80 | 251 | +$2.40 |  | +$15.17 | +$17.84 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 312 | 224 | +$1.57 | 250 | +$1.60 |  | -$1.76 | +$4.31 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 312 | 261 | +$2.93 | 250 | +$1.30 |  | +$11.19 | +$13.16 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 312 | 294 | +$3.55 | 250 | +$2.68 |  | +$12.27 | +$16.32 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 312 | 274 | +$6.34 | 250 | +$4.24 |  | +$24.50 | +$30.12 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 312 | 288 | +$5.85 | 250 | +$3.35 |  | +$21.32 | +$27.46 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 312 | 295 | +$4.22 | 250 | +$2.72 |  | +$16.87 | +$19.91 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 312 | 224 | +$1.54 | 250 | +$1.60 |  | -$1.92 | +$4.15 |
| SL 5m, 3 min left, fav 90-97c, no stop | 285 | 271 | +$6.31 | 250 | +$7.28 |  | +$28.14 | +$30.04 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 282 | 188 | -$0.23 | 249 | +$0.76 |  | -$2.58 | -$1.76 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 282 | 227 | +$1.94 | 249 | +$2.29 |  | -$1.87 | +$7.20 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 282 | 265 | +$4.67 | 249 | +$6.91 |  | +$21.87 | +$22.33 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 282 | 220 | +$1.71 | 249 | +$2.28 |  | +$3.18 | +$6.59 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 282 | 247 | +$1.56 | 249 | +$3.43 |  | -$3.45 | +$4.92 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 282 | 267 | +$5.80 | 249 | +$6.72 |  | +$24.80 | +$27.42 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 282 | 188 | -$0.23 | 249 | +$0.76 |  | -$2.58 | -$1.76 |
| SL 15m, 3 min left, fav 90-97c, no stop | 86 | 80 | -$0.14 | 74 | -$1.24 |  | -$4.19 | -$1.87 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 86 | 64 | +$1.52 | 74 | +$0.78 |  | +$3.43 | +$5.80 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 86 | 71 | +$0.92 | 74 | -$0.36 |  | +$3.34 | +$3.86 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 86 | 80 | +$0.37 | 74 | -$0.68 |  | -$1.64 | +$0.68 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 86 | 68 | +$0.43 | 74 | -$0.82 |  | +$0.35 | +$0.72 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 86 | 74 | -$0.12 | 74 | -$0.85 |  | +$1.22 | -$1.14 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 86 | 80 | +$0.22 | 74 | -$0.99 |  | -$2.37 | -$0.05 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 86 | 64 | +$1.52 | 74 | +$0.78 |  | +$3.43 | +$5.80 |
| SL 15m, 5 min left, fav 90-97c, no stop | 106 | 100 | +$1.37 | 98 | +$0.57 |  | +$1.17 | +$5.58 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 105 | 70 | +$0.80 | 97 | +$0.36 |  | +$3.19 | +$2.90 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 105 | 83 | +$0.90 | 97 | +$0.73 |  | +$1.92 | +$5.14 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 105 | 97 | +$0.98 | 97 | +$0.11 |  | -$1.47 | +$3.47 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 105 | 79 | +$1.74 | 97 | +$0.82 |  | +$5.39 | +$7.64 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 105 | 93 | +$2.18 | 97 | +$1.43 |  | +$5.21 | +$9.18 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 105 | 97 | +$0.93 | 97 | -$0.02 |  | -$1.81 | +$3.21 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 105 | 70 | +$0.80 | 97 | +$0.36 |  | +$3.19 | +$2.90 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 3288 | 1592 | -$349.03 |
| rest: favorite 70-90c | 1817 | 1288 | -$98.24 |
| rest: 3c under model | 3219 | 1523 | -$355.58 |
| rest: 15m at best bid | 1134 | 566 | -$51.50 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 13896 | $67296.70 | -$5246.70 | 57970 | 101c |
| pair bot: bid and 2c under | 23093 | $114203.10 | -$8853.10 | 99900 | 103c |
| pair bot: tight balance | 11354 | $57272.80 | -$4072.80 | 50340 | 104c |
| pair bot: all window, no balancing | 72812 | $314810.00 | -$26910.00 | 278380 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 12 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$10.03 | 49 | +$7.69 | 33 | +$2.34 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$7.28 | 120 | -$0.59 | 130 | +$7.87 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$6.91 | 120 | -$1.31 | 129 | +$8.22 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$6.72 | 120 | -$1.11 | 129 | +$7.83 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$6.36 | 86 | +$4.05 | 96 | +$2.31 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.24 | 113 | +$0.24 | 137 | +$4.01 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$3.43 | 120 | -$0.72 | 129 | +$4.15 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.35 | 113 | +$0.70 | 137 | +$2.65 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.72 | 113 | -$2.21 | 137 | +$4.93 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$2.68 | 113 | -$1.94 | 137 | +$4.62 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$2.40 | 113 | -$2.57 | 138 | +$4.97 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$2.29 | 120 | +$0.60 | 129 | +$1.69 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$2.28 | 120 | +$0.59 | 129 | +$1.69 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$2.11 | 11 | +$0.22 | 18 | +$1.89 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.60 | 113 | +$0.64 | 137 | +$0.96 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.60 | 113 | +$0.64 | 137 | +$0.96 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.46 | 26 | +$2.22 | 18 | -$0.76 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$1.43 | 49 | +$0.20 | 48 | +$1.24 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.30 | 113 | +$0.51 | 137 | +$0.79 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$0.82 | 49 | -$0.23 | 48 | +$1.05 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.78 | 35 | +$0.59 | 39 | +$0.19 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.78 | 35 | +$0.59 | 39 | +$0.19 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.76 | 120 | +$1.34 | 129 | -$0.57 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.76 | 120 | +$1.34 | 129 | -$0.57 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $50+ | +$0.74 | 21 | +$1.74 | 15 | -$1.01 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$0.73 | 49 | -$0.63 | 48 | +$1.37 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$0.57 | 50 | -$0.62 | 48 | +$1.19 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.54 | 11 | +$0.60 | 19 | -$0.06 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.36 | 49 | -$0.24 | 48 | +$0.60 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.36 | 49 | -$0.24 | 48 | +$0.60 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$0.11 | 49 | -$0.45 | 48 | +$0.56 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.02 | 49 | -$0.45 | 48 | +$0.44 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.36 | 35 | +$0.24 | 39 | -$0.61 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.68 | 35 | +$1.79 | 39 | -$2.47 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.82 | 35 | +$0.48 | 39 | -$1.30 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.85 | 35 | +$0.86 | 39 | -$1.71 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.99 | 35 | +$1.72 | 39 | -$2.71 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.24 | 35 | +$1.68 | 39 | -$2.92 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$2.24 | 36 | -$2.51 | 29 | +$0.26 | losing |
| JUMP, hold to end [No] | -$4.05 | 207 | -$3.31 | 220 | -$0.74 | losing |
| near close underdog 5m | -$4.27 | 4 | -$4.27 | 0 | +$0.00 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$6.57 | 206 | -$3.56 | 220 | -$3.01 | losing |
| JUMP, sell +50% / -50% [No] | -$6.98 | 206 | -$3.19 | 220 | -$3.79 | losing |
| 15m momentum, 11 min left | -$7.35 | 176 | +$3.33 | 187 | -$10.68 | losing |
| stream copy: lock at 92%+ | -$15.06 | 726 | -$14.59 | 717 | -$0.46 | losing |
| stream copy: 92%+ or call at 1:00 | -$16.94 | 827 | -$17.93 | 840 | +$0.99 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$21.50 | 31 | -$14.92 | 34 | -$6.58 | losing |
| 15m fade, 1 min left | -$21.88 | 11 | -$5.79 | 21 | -$16.10 | losing |
| JUMP, sell +50% / -50% [Both] | -$25.41 | 357 | -$12.26 | 394 | -$13.15 | losing |
| JUMP, sell +50% / -50% [Up] | -$26.00 | 196 | -$13.71 | 224 | -$12.29 | losing |
| JUMP, sell when bid beats model [Both] | -$26.84 | 357 | -$9.42 | 394 | -$17.42 | losing |
| JUMP any second, sell when bid beats model [No] | -$27.45 | 566 | -$11.15 | 536 | -$16.30 | losing |
| JUMP, hold to end [Both] | -$27.88 | 358 | -$9.35 | 395 | -$18.54 | losing |
| JUMP, sell when bid beats model [Up] | -$28.20 | 196 | -$11.32 | 224 | -$16.88 | losing |
| JUMP, hold to end [Up] | -$35.83 | 196 | -$13.27 | 225 | -$22.56 | losing |
| JUMP any second, sell when bid beats model [Both] | -$59.34 | 789 | -$27.44 | 802 | -$31.89 | losing |
| JUMP any second, sell when bid beats model [Up] | -$63.34 | 547 | -$31.89 | 580 | -$31.45 | losing |
| 5m buy the 15c dip, sell +10% | -$242.30 | 649 | -$137.01 | 662 | -$105.29 | losing |
