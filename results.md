# Paper results

Updated 2026-12-19 09:28 UTC. 2041 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 50 | 50 | +$4.30 | 39 | +$3.26 |  | +$20.53 | +$20.53 |
| 15m, 3 min left, 90-95c, BTC $50+ | 44 | 44 | +$3.73 | 33 | +$2.68 |  | +$17.78 | +$17.78 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 39 | 36 | +$1.50 | 26 | +$0.10 |  | +$5.34 | +$5.95 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 99 | 66 | -$0.17 | 65 | -$2.24 |  | -$4.55 | -$1.84 |
| 5m underdog, 2 min left, 25-40c | 129 | 42 | +$14.84 | 76 | +$3.74 |  | +$21.67 | +$47.04 |
| 5m volatility gap 3 sigma, 4 min left | 35 | 34 | +$2.75 | 26 | +$1.85 |  | +$16.55 | +$16.55 |
| 15m momentum, 11 min left | 399 | 240 | +$6.05 | 326 | -$7.34 |  | +$22.08 | +$10.38 |
| 15m fade, 1 min left | 34 | 13 | -$12.49 | 27 | -$20.48 |  | -$22.42 | -$34.86 |
| 15m BTC-only model, 2 min left, 12c edge | 83 | 23 | -$8.48 | 59 | -$17.67 |  | -$17.77 | -$29.08 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 216 | 196 | +$11.22 | 168 | +$6.27 |  | +$43.71 | +$55.93 |
| 5m buy the 15c dip, sell +10% | 1379 | 992 | -$182.57 | 1174 | -$218.83 |  | -$504.62 | -$759.03 |
| JUMP, sell when bid beats model [Up] | 516 | 328 | -$30.43 | 364 | -$24.87 | -$90.97 | -$81.23 | -$121.17 |
| JUMP, sell when bid beats model [No] | 539 | 345 | +$8.93 | 380 | -$0.78 | +$25.60 | +$21.80 | +$40.98 |
| JUMP, sell when bid beats model [Both] | 896 | 581 | -$18.34 | 662 | -$19.35 | -$60.47 | -$76.15 | -$71.72 |
| JUMP, sell +50% / -50% [Up] | 516 | 348 | -$21.40 | 364 | -$25.49 | -$77.23 | -$47.26 | -$80.77 |
| JUMP, sell +50% / -50% [No] | 539 | 395 | -$1.33 | 380 | -$5.33 | +$6.59 | +$12.17 | -$0.46 |
| JUMP, sell +50% / -50% [Both] | 896 | 642 | -$17.41 | 662 | -$23.07 | -$66.34 | -$41.26 | -$77.09 |
| JUMP, hold to end [Up] | 517 | 383 | -$41.69 | 364 | -$31.31 | -$124.53 | -$134.79 | -$181.64 |
| JUMP, hold to end [No] | 540 | 436 | +$0.58 | 381 | -$0.08 | +$26.61 | +$32.93 | +$0.90 |
| JUMP, hold to end [Both] | 898 | 712 | -$25.62 | 663 | -$22.29 | -$75.69 | -$70.48 | -$121.32 |
| JUMP any second, sell when bid beats model [Up] | 1013 | 542 | -$33.90 | 1006 | -$51.40 | -$58.25 | -$94.27 | -$138.93 |
| JUMP any second, sell when bid beats model [No] | 997 | 479 | +$8.73 | 994 | -$19.10 | +$22.25 | +$8.46 | +$23.59 |
| JUMP any second, sell when bid beats model [Both] | 1436 | 791 | -$24.75 | 1430 | -$48.12 | -$28.37 | -$101.45 | -$98.75 |
| stream copy: lock at 92%+ | 1314 | 1210 | -$9.63 | 1310 | -$11.92 |  | -$32.37 | -$46.93 |
| stream copy: 92%+ or call at 1:00 | 1514 | 1355 | -$9.25 | 1502 | -$9.37 |  | -$9.08 | -$37.44 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 282 | 266 | +$2.56 | 226 | +$0.57 |  | +$9.82 | +$11.71 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 281 | 200 | +$1.86 | 225 | +$1.35 |  | +$2.16 | +$6.34 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 281 | 236 | +$3.50 | 225 | +$1.21 |  | +$15.97 | +$16.35 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 281 | 265 | +$3.17 | 225 | +$1.16 |  | +$12.56 | +$14.74 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 281 | 247 | +$6.07 | 225 | +$3.47 |  | +$24.85 | +$28.95 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 281 | 261 | +$6.32 | 225 | +$3.38 |  | +$24.47 | +$29.85 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 281 | 265 | +$2.97 | 225 | +$0.88 |  | +$11.52 | +$13.78 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 281 | 200 | +$1.86 | 225 | +$1.35 |  | +$2.16 | +$6.34 |
| SL 5m, 3 min left, fav 90-97c, no stop | 261 | 247 | +$4.55 | 228 | +$5.60 |  | +$19.35 | +$21.25 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 258 | 171 | -$0.52 | 227 | +$0.21 |  | -$2.73 | -$2.72 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 258 | 206 | +$1.11 | 227 | +$1.22 |  | -$4.44 | +$3.20 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 258 | 241 | +$2.91 | 227 | +$5.23 |  | +$13.08 | +$13.54 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 258 | 199 | +$0.70 | 227 | +$1.15 |  | -$0.29 | +$1.67 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 258 | 224 | +$0.32 | 227 | +$1.75 |  | -$8.94 | -$1.21 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 258 | 243 | +$4.04 | 227 | +$5.04 |  | +$16.01 | +$18.63 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 258 | 171 | -$0.52 | 227 | +$0.21 |  | -$2.73 | -$2.72 |
| SL 15m, 3 min left, fav 90-97c, no stop | 75 | 71 | +$1.31 | 63 | +$0.27 |  | +$4.02 | +$5.58 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 75 | 56 | +$1.47 | 63 | +$0.86 |  | +$3.43 | +$5.57 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 75 | 62 | +$1.02 | 63 | -$0.14 |  | +$4.76 | +$4.52 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 75 | 71 | +$1.74 | 63 | +$0.70 |  | +$6.14 | +$7.70 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 75 | 59 | +$0.63 | 63 | -$0.60 |  | +$2.29 | +$1.91 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 75 | 65 | +$0.36 | 63 | -$0.29 |  | +$4.52 | +$1.41 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 75 | 71 | +$1.60 | 63 | +$0.46 |  | +$5.46 | +$7.03 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 75 | 56 | +$1.47 | 63 | +$0.86 |  | +$3.43 | +$5.57 |
| SL 15m, 5 min left, fav 90-97c, no stop | 90 | 84 | +$0.11 | 84 | -$0.50 |  | -$5.12 | -$0.70 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 89 | 57 | +$0.14 | 83 | -$0.30 |  | +$1.64 | -$0.14 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 89 | 69 | +$0.26 | 83 | -$0.34 |  | +$0.08 | +$2.05 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 89 | 81 | -$0.28 | 83 | -$0.96 |  | -$7.76 | -$2.82 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 89 | 65 | +$0.91 | 83 | -$0.03 |  | +$2.70 | +$3.62 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 89 | 77 | +$0.92 | 83 | +$0.36 |  | -$1.08 | +$2.89 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 89 | 81 | -$0.33 | 83 | -$1.09 |  | -$8.10 | -$3.08 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 89 | 57 | +$0.14 | 83 | -$0.30 |  | +$1.64 | -$0.14 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 2960 | 1433 | -$323.83 |
| rest: favorite 70-90c | 1628 | 1162 | -$75.78 |
| rest: 3c under model | 2901 | 1374 | -$329.58 |
| rest: 15m at best bid | 1020 | 509 | -$44.86 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 12521 | $60581.50 | -$4681.50 | 52270 | 101c |
| pair bot: bid and 2c under | 20804 | $102694.30 | -$7804.30 | 90030 | 102c |
| pair bot: tight balance | 10229 | $51547.20 | -$3627.20 | 45360 | 104c |
| pair bot: all window, no balancing | 65477 | $283030.10 | -$24050.10 | 250580 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 17 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m early exit, 4 min left, 85-95c, stop 30c | +$6.27 | 81 | +$3.09 | 87 | +$3.18 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$5.60 | 113 | +$1.11 | 115 | +$4.49 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$5.23 | 113 | +$0.39 | 114 | +$4.84 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.04 | 113 | +$0.59 | 114 | +$4.45 | holding up |
| 5m underdog, 2 min left, 25-40c | +$3.74 | 41 | +$8.50 | 35 | -$4.76 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.47 | 106 | +$0.72 | 119 | +$2.75 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.38 | 106 | +$0.84 | 119 | +$2.53 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$3.26 | 25 | +$2.15 | 14 | +$1.11 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$2.68 | 20 | +$1.67 | 13 | +$1.01 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$1.85 | 11 | +$0.22 | 15 | +$1.63 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$1.75 | 113 | +$0.36 | 114 | +$1.39 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.35 | 106 | +$0.79 | 119 | +$0.56 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.35 | 106 | +$0.79 | 119 | +$0.56 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$1.22 | 113 | +$0.85 | 114 | +$0.37 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.21 | 106 | +$0.99 | 119 | +$0.22 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$1.16 | 106 | -$1.44 | 119 | +$2.60 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$1.15 | 113 | +$0.78 | 114 | +$0.37 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.88 | 106 | -$1.71 | 119 | +$2.60 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.86 | 33 | +$0.46 | 30 | +$0.40 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.86 | 33 | +$0.46 | 30 | +$0.40 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.70 | 33 | +$1.66 | 30 | -$0.96 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$0.57 | 106 | -$2.06 | 120 | +$2.64 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.46 | 33 | +$1.59 | 30 | -$1.13 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$0.36 | 48 | +$0.11 | 35 | +$0.25 | holding up |
| SL 15m, 3 min left, fav 90-97c, no stop | +$0.27 | 33 | +$1.55 | 30 | -$1.28 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.21 | 113 | +$1.27 | 114 | -$1.06 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.21 | 113 | +$1.27 | 114 | -$1.06 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.10 | 11 | +$0.60 | 15 | -$0.50 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.03 | 48 | -$0.31 | 35 | +$0.28 | losing |
| JUMP, hold to end [No] | -$0.08 | 185 | +$1.42 | 196 | -$1.50 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.14 | 33 | +$0.11 | 30 | -$0.25 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.29 | 33 | +$0.73 | 30 | -$1.02 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.30 | 48 | -$0.32 | 35 | +$0.01 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.30 | 48 | -$0.32 | 35 | +$0.01 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$0.34 | 48 | -$0.72 | 35 | +$0.38 | losing |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.50 | 49 | -$0.70 | 35 | +$0.20 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.60 | 33 | +$0.35 | 30 | -$0.96 | losing |
| JUMP, sell when bid beats model [No] | -$0.78 | 185 | +$0.66 | 195 | -$1.44 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.96 | 48 | -$0.53 | 35 | -$0.43 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.09 | 48 | -$0.54 | 35 | -$0.55 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$2.24 | 36 | -$2.51 | 29 | +$0.26 | losing |
| near close underdog 5m | -$4.27 | 4 | -$4.27 | 0 | +$0.00 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$5.33 | 185 | -$0.34 | 195 | -$4.99 | losing |
| 15m momentum, 11 min left | -$7.34 | 158 | +$9.62 | 168 | -$16.95 | losing |
| stream copy: 92%+ or call at 1:00 | -$9.37 | 745 | -$14.44 | 757 | +$5.08 | losing |
| stream copy: lock at 92%+ | -$11.92 | 658 | -$11.79 | 652 | -$0.14 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$17.67 | 27 | -$10.70 | 32 | -$6.97 | losing |
| JUMP any second, sell when bid beats model [No] | -$19.10 | 510 | -$6.06 | 484 | -$13.04 | losing |
| JUMP, sell when bid beats model [Both] | -$19.35 | 325 | -$2.31 | 337 | -$17.04 | losing |
| 15m fade, 1 min left | -$20.48 | 10 | -$4.72 | 17 | -$15.76 | unproven: under 30 trades |
| JUMP, hold to end [Both] | -$22.29 | 325 | -$2.77 | 338 | -$19.52 | losing |
| JUMP, sell +50% / -50% [Both] | -$23.07 | 325 | -$7.09 | 337 | -$15.98 | losing |
| JUMP, sell when bid beats model [Up] | -$24.87 | 177 | -$7.04 | 187 | -$17.83 | losing |
| JUMP, sell +50% / -50% [Up] | -$25.49 | 177 | -$11.59 | 187 | -$13.90 | losing |
| JUMP, hold to end [Up] | -$31.31 | 177 | -$8.40 | 187 | -$22.92 | losing |
| JUMP any second, sell when bid beats model [Both] | -$48.12 | 714 | -$19.08 | 716 | -$29.04 | losing |
| JUMP any second, sell when bid beats model [Up] | -$51.40 | 486 | -$29.76 | 520 | -$21.64 | losing |
| 5m buy the 15c dip, sell +10% | -$218.83 | 595 | -$122.39 | 579 | -$96.44 | losing |
