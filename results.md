# Paper results

Updated 2026-12-18 19:24 UTC. 1816 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 47 | 47 | +$4.04 | 36 | +$2.99 |  | +$19.20 | +$19.20 |
| 15m, 3 min left, 90-95c, BTC $50+ | 41 | 41 | +$3.46 | 30 | +$2.41 |  | +$16.44 | +$16.44 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 35 | 32 | +$1.03 | 23 | -$0.29 |  | +$3.30 | +$3.57 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 88 | 57 | -$2.95 | 57 | -$3.74 |  | -$13.03 | -$15.38 |
| 5m underdog, 2 min left, 25-40c | 123 | 40 | +$14.70 | 72 | +$4.10 |  | +$22.55 | +$47.92 |
| 5m volatility gap 3 sigma, 4 min left | 31 | 30 | +$2.49 | 22 | +$1.60 |  | +$15.24 | +$15.24 |
| 15m momentum, 11 min left | 352 | 210 | +$0.34 | 287 | -$5.06 |  | +$12.36 | -$20.65 |
| 15m fade, 1 min left | 28 | 13 | -$6.37 | 21 | -$14.10 |  | -$16.31 | -$28.74 |
| 15m BTC-only model, 2 min left, 12c edge | 73 | 20 | -$11.34 | 51 | -$22.28 |  | -$19.01 | -$29.29 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 190 | 172 | +$9.58 | 148 | +$5.25 |  | +$38.10 | +$47.89 |
| 5m buy the 15c dip, sell +10% | 1227 | 876 | -$171.99 | 1045 | -$203.20 |  | -$460.72 | -$707.06 |
| JUMP, sell when bid beats model [Up] | 463 | 293 | -$28.50 | 326 | -$24.35 | -$88.47 | -$69.89 | -$110.20 |
| JUMP, sell when bid beats model [No] | 476 | 301 | +$7.13 | 333 | -$4.24 | +$16.42 | +$18.42 | +$31.79 |
| JUMP, sell when bid beats model [Both] | 799 | 513 | -$17.76 | 585 | -$20.79 | -$63.05 | -$64.66 | -$66.23 |
| JUMP, sell +50% / -50% [Up] | 463 | 312 | -$18.85 | 326 | -$24.06 | -$70.14 | -$37.17 | -$67.52 |
| JUMP, sell +50% / -50% [No] | 476 | 345 | -$3.57 | 333 | -$9.12 | -$5.80 | -$4.14 | -$14.66 |
| JUMP, sell +50% / -50% [Both] | 799 | 568 | -$18.50 | 585 | -$26.78 | -$73.38 | -$52.29 | -$84.20 |
| JUMP, hold to end [Up] | 463 | 343 | -$35.90 | 326 | -$26.23 | -$114.18 | -$115.08 | -$154.98 |
| JUMP, hold to end [No] | 477 | 385 | +$1.97 | 334 | -$0.86 | +$16.51 | +$26.06 | +$0.72 |
| JUMP, hold to end [Both] | 800 | 633 | -$22.10 | 586 | -$20.11 | -$79.61 | -$62.27 | -$101.58 |
| JUMP any second, sell when bid beats model [Up] | 898 | 471 | -$32.22 | 892 | -$48.12 | -$54.95 | -$82.08 | -$122.82 |
| JUMP any second, sell when bid beats model [No] | 892 | 423 | +$1.80 | 889 | -$23.10 | +$9.39 | -$6.27 | +$2.90 |
| JUMP any second, sell when bid beats model [Both] | 1275 | 692 | -$28.31 | 1270 | -$48.38 | -$33.05 | -$100.30 | -$105.14 |
| stream copy: lock at 92%+ | 1163 | 1067 | -$12.78 | 1161 | -$14.61 |  | -$48.37 | -$62.95 |
| stream copy: 92%+ or call at 1:00 | 1346 | 1197 | -$16.75 | 1335 | -$16.31 |  | -$47.70 | -$75.92 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 242 | 227 | +$0.92 | 194 | -$0.63 |  | +$2.48 | +$3.62 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 242 | 173 | +$2.16 | 194 | +$1.43 |  | +$2.74 | +$7.73 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 242 | 203 | +$2.90 | 194 | +$0.79 |  | +$10.97 | +$12.78 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 242 | 227 | +$1.56 | 194 | -$0.01 |  | +$5.37 | +$6.79 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 242 | 213 | +$5.04 | 194 | +$3.22 |  | +$21.31 | +$24.06 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 242 | 224 | +$4.90 | 194 | +$2.43 |  | +$17.12 | +$22.90 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 242 | 227 | +$1.38 | 194 | -$0.28 |  | +$4.38 | +$5.88 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 242 | 173 | +$2.16 | 194 | +$1.43 |  | +$2.74 | +$7.73 |
| SL 5m, 3 min left, fav 90-97c, no stop | 228 | 214 | +$1.77 | 198 | +$2.97 |  | +$5.44 | +$7.33 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 226 | 151 | -$0.16 | 197 | +$0.80 |  | -$1.11 | -$0.32 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 226 | 182 | +$1.44 | 197 | +$1.17 |  | -$1.30 | +$5.28 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 226 | 210 | +$0.95 | 197 | +$2.60 |  | +$3.95 | +$3.84 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 226 | 177 | +$1.29 | 197 | +$1.66 |  | +$3.63 | +$5.28 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 226 | 197 | +$0.17 | 197 | +$1.14 |  | -$6.04 | -$1.58 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 226 | 211 | +$1.35 | 197 | +$2.41 |  | +$2.52 | +$5.14 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 226 | 151 | -$0.16 | 197 | +$0.80 |  | -$1.11 | -$0.32 |
| SL 15m, 3 min left, fav 90-97c, no stop | 67 | 63 | +$0.84 | 55 | -$0.19 |  | +$2.46 | +$3.31 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 67 | 49 | +$1.15 | 55 | +$0.56 |  | +$2.84 | +$4.18 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 67 | 54 | +$0.55 | 55 | -$0.60 |  | +$3.20 | +$2.25 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 67 | 63 | +$1.27 | 55 | +$0.24 |  | +$4.57 | +$5.43 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 67 | 51 | +$0.16 | 55 | -$1.06 |  | +$0.73 | -$0.37 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 67 | 57 | -$0.11 | 55 | -$0.75 |  | +$2.96 | -$0.87 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 67 | 63 | +$1.13 | 55 | -$0.00 |  | +$3.90 | +$4.75 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 67 | 49 | +$1.15 | 55 | +$0.56 |  | +$2.84 | +$4.18 |
| SL 15m, 5 min left, fav 90-97c, no stop | 80 | 75 | +$0.41 | 75 | -$0.03 |  | -$2.81 | +$0.90 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 79 | 51 | +$0.20 | 74 | +$0.06 |  | +$1.44 | +$0.20 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 79 | 61 | +$0.11 | 74 | -$0.28 |  | +$0.48 | +$1.54 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 79 | 72 | +$0.02 | 74 | -$0.49 |  | -$5.45 | -$1.22 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 79 | 58 | +$0.90 | 74 | +$0.07 |  | +$2.99 | +$3.78 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 79 | 68 | +$0.92 | 74 | +$0.64 |  | -$0.27 | +$2.99 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 79 | 72 | -$0.03 | 74 | -$0.62 |  | -$5.80 | -$1.48 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 79 | 51 | +$0.20 | 74 | +$0.06 |  | +$1.44 | +$0.20 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 2632 | 1274 | -$282.03 |
| rest: favorite 70-90c | 1468 | 1047 | -$67.77 |
| rest: 3c under model | 2581 | 1223 | -$285.26 |
| rest: 15m at best bid | 908 | 453 | -$43.48 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 11131 | $53821.40 | -$4101.40 | 46430 | 101c |
| pair bot: bid and 2c under | 18600 | $91655.30 | -$6745.30 | 80600 | 102c |
| pair bot: tight balance | 9117 | $45861.00 | -$3091.00 | 40440 | 103c |
| pair bot: all window, no balancing | 58419 | $253171.90 | -$21001.90 | 224660 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 16 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m early exit, 4 min left, 85-95c, stop 30c | +$5.25 | 77 | +$2.53 | 71 | +$2.72 | holding up |
| 5m underdog, 2 min left, 25-40c | +$4.10 | 34 | +$13.00 | 38 | -$8.90 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.22 | 94 | +$0.45 | 100 | +$2.77 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.99 | 21 | +$1.83 | 15 | +$1.16 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$2.97 | 106 | +$1.52 | 92 | +$1.45 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$2.60 | 106 | +$0.73 | 91 | +$1.87 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.43 | 94 | +$0.44 | 100 | +$2.00 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$2.41 | 16 | +$1.35 | 14 | +$1.06 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.41 | 106 | +$0.97 | 91 | +$1.44 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$1.66 | 106 | +$0.99 | 91 | +$0.67 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$1.60 | 11 | +$0.22 | 11 | +$1.38 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.43 | 94 | +$0.82 | 100 | +$0.61 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.43 | 94 | +$0.82 | 100 | +$0.61 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$1.17 | 106 | +$1.15 | 91 | +$0.02 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$1.14 | 106 | +$0.78 | 91 | +$0.36 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.80 | 106 | +$1.28 | 91 | -$0.48 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.80 | 106 | +$1.28 | 91 | -$0.48 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.79 | 94 | +$0.61 | 100 | +$0.18 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$0.64 | 43 | -$0.21 | 31 | +$0.85 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.56 | 28 | +$0.40 | 27 | +$0.16 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.56 | 28 | +$0.40 | 27 | +$0.16 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.24 | 28 | +$1.30 | 27 | -$1.06 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$0.07 | 43 | -$0.64 | 31 | +$0.71 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.06 | 43 | -$0.53 | 31 | +$0.59 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.06 | 43 | -$0.53 | 31 | +$0.59 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.00 | 28 | +$1.23 | 27 | -$1.24 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$0.01 | 94 | -$1.15 | 100 | +$1.14 | losing |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.03 | 44 | -$1.02 | 31 | +$1.00 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.19 | 28 | +$1.20 | 27 | -$1.39 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$0.28 | 43 | -$1.04 | 31 | +$0.76 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.28 | 94 | -$1.40 | 100 | +$1.12 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.29 | 9 | +$0.29 | 14 | -$0.58 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.49 | 43 | -$0.85 | 31 | +$0.36 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.60 | 28 | +$0.09 | 27 | -$0.69 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.62 | 43 | -$0.86 | 31 | +$0.24 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$0.63 | 94 | -$1.76 | 100 | +$1.12 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.75 | 28 | +$0.37 | 27 | -$1.12 | losing |
| JUMP, hold to end [No] | -$0.86 | 163 | +$3.92 | 171 | -$4.78 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.06 | 28 | +$0.31 | 27 | -$1.38 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$3.74 | 36 | -$2.51 | 21 | -$1.23 | losing |
| JUMP, sell when bid beats model [No] | -$4.24 | 163 | +$3.24 | 170 | -$7.48 | losing |
| near close underdog 5m | -$4.27 | 2 | -$2.13 | 2 | -$2.14 | unproven: under 30 trades |
| 15m momentum, 11 min left | -$5.06 | 140 | -$0.44 | 147 | -$4.62 | losing |
| JUMP, sell +50% / -50% [No] | -$9.12 | 163 | +$3.82 | 170 | -$12.94 | losing |
| 15m fade, 1 min left | -$14.10 | 10 | -$4.72 | 11 | -$9.37 | unproven: under 30 trades |
| stream copy: lock at 92%+ | -$14.61 | 594 | -$7.88 | 567 | -$6.73 | losing |
| stream copy: 92%+ or call at 1:00 | -$16.31 | 671 | -$13.85 | 664 | -$2.47 | losing |
| JUMP, hold to end [Both] | -$20.11 | 291 | +$1.36 | 295 | -$21.46 | losing |
| JUMP, sell when bid beats model [Both] | -$20.79 | 291 | +$0.51 | 294 | -$21.30 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$22.28 | 25 | -$11.81 | 26 | -$10.47 | losing |
| JUMP any second, sell when bid beats model [No] | -$23.10 | 451 | -$2.61 | 438 | -$20.49 | losing |
| JUMP, sell +50% / -50% [Up] | -$24.06 | 158 | -$9.83 | 168 | -$14.23 | losing |
| JUMP, sell when bid beats model [Up] | -$24.35 | 158 | -$5.36 | 168 | -$18.99 | losing |
| JUMP, hold to end [Up] | -$26.23 | 158 | -$6.96 | 168 | -$19.27 | losing |
| JUMP, sell +50% / -50% [Both] | -$26.78 | 291 | -$2.81 | 294 | -$23.96 | losing |
| JUMP any second, sell when bid beats model [Up] | -$48.12 | 433 | -$24.85 | 459 | -$23.27 | losing |
| JUMP any second, sell when bid beats model [Both] | -$48.38 | 641 | -$11.09 | 629 | -$37.29 | losing |
| 5m buy the 15c dip, sell +10% | -$203.20 | 531 | -$116.73 | 514 | -$86.47 | losing |
