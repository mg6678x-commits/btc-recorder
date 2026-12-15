# Paper results

Updated 2026-12-15 00:59 UTC. 401 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 1 | 0 | -$1.02 | 1 | -$1.06 |  | -$1.02 | -$1.02 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 11 | 11 | +$0.87 | 9 | +$0.71 |  | +$3.38 | +$3.38 |
| 15m, 3 min left, 90-95c, BTC $50+ | 8 | 8 | +$0.63 | 6 | +$0.46 |  | +$2.27 | +$2.27 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 7 | 7 | +$0.96 | 4 | +$0.57 |  | +$3.52 | +$3.52 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 18 | 16 | +$6.36 | 12 | +$5.22 |  | +$21.44 | +$25.84 |
| 5m underdog, 2 min left, 25-40c | 25 | 12 | +$15.78 | 12 | +$9.89 |  | +$21.48 | +$31.92 |
| 5m volatility gap 3 sigma, 4 min left | 8 | 7 | -$0.24 | 7 | -$0.31 |  | +$1.60 | +$1.60 |
| 15m momentum, 11 min left | 75 | 46 | -$4.92 | 59 | -$6.78 |  | -$23.77 | -$31.59 |
| 15m fade, 1 min left | 9 | 5 | +$2.82 | 6 | -$3.27 |  | +$0.33 | +$1.03 |
| 15m BTC-only model, 2 min left, 12c edge | 14 | 4 | -$1.28 | 10 | -$1.74 |  | +$3.25 | +$2.23 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 43 | 39 | +$2.45 | 34 | +$1.71 |  | +$8.93 | +$12.28 |
| 5m buy the 15c dip, sell +10% | 261 | 195 | -$27.54 | 224 | -$23.62 |  | -$83.37 | -$116.04 |
| JUMP, sell when bid beats model [Up] | 101 | 63 | -$7.19 | 66 | -$5.12 | -$16.55 | -$14.13 | -$21.70 |
| JUMP, sell when bid beats model [No] | 106 | 73 | +$5.36 | 70 | +$0.48 | +$15.26 | +$9.46 | +$20.65 |
| JUMP, sell when bid beats model [Both] | 171 | 116 | -$0.26 | 121 | -$1.64 | +$4.46 | -$11.90 | -$4.20 |
| JUMP, sell +50% / -50% [Up] | 101 | 67 | -$6.17 | 66 | -$6.07 | -$14.08 | -$12.36 | -$19.56 |
| JUMP, sell +50% / -50% [No] | 106 | 85 | +$6.09 | 70 | +$1.88 | +$21.70 | +$15.98 | +$24.16 |
| JUMP, sell +50% / -50% [Both] | 171 | 129 | +$2.00 | 121 | -$1.37 | +$9.45 | +$1.99 | +$9.01 |
| JUMP, hold to end [Up] | 101 | 73 | -$12.00 | 66 | -$7.48 | -$30.28 | -$24.12 | -$41.31 |
| JUMP, hold to end [No] | 106 | 86 | -$0.89 | 70 | -$4.32 | +$6.38 | -$3.19 | -$8.58 |
| JUMP, hold to end [Both] | 171 | 136 | -$7.23 | 121 | -$5.15 | -$11.52 | -$26.86 | -$36.42 |
| JUMP any second, sell when bid beats model [Up] | 189 | 97 | -$11.53 | 186 | -$12.04 | -$16.25 | -$24.56 | -$54.26 |
| JUMP any second, sell when bid beats model [No] | 193 | 98 | +$3.85 | 193 | -$1.58 | +$8.95 | +$3.62 | -$3.34 |
| JUMP any second, sell when bid beats model [Both] | 273 | 155 | -$1.52 | 272 | -$4.61 | +$2.54 | -$4.53 | -$7.22 |
| stream copy: lock at 92%+ | 258 | 238 | -$1.22 | 262 | -$1.57 |  | -$3.05 | -$5.60 |
| stream copy: 92%+ or call at 1:00 | 291 | 259 | -$5.06 | 292 | -$6.50 |  | -$16.77 | -$20.83 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 49 | 45 | -$0.97 | 38 | -$1.69 |  | -$5.16 | -$5.72 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 49 | 38 | +$0.94 | 38 | -$0.36 |  | +$2.33 | +$3.62 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 49 | 42 | +$0.89 | 38 | -$0.19 |  | +$4.67 | +$3.88 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 49 | 45 | -$0.39 | 38 | -$1.13 |  | -$2.53 | -$2.80 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 49 | 42 | -$0.36 | 38 | -$0.52 |  | +$0.80 | -$2.08 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 49 | 45 | +$1.03 | 38 | -$0.02 |  | +$3.87 | +$4.29 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 49 | 45 | -$0.52 | 38 | -$1.34 |  | -$3.26 | -$3.45 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 49 | 38 | +$0.94 | 38 | -$0.36 |  | +$2.33 | +$3.62 |
| SL 5m, 3 min left, fav 90-97c, no stop | 56 | 54 | +$2.03 | 48 | +$2.48 |  | +$8.33 | +$9.52 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 55 | 40 | +$0.85 | 48 | +$0.53 |  | +$1.24 | +$2.91 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 55 | 46 | +$1.14 | 48 | +$0.68 |  | +$1.45 | +$4.64 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 55 | 51 | +$0.63 | 48 | +$1.27 |  | +$4.00 | +$3.12 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 55 | 46 | +$0.78 | 48 | +$0.60 |  | -$0.20 | +$2.81 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 55 | 48 | +$0.68 | 48 | +$0.80 |  | +$0.22 | +$2.60 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 55 | 52 | +$1.24 | 48 | +$1.71 |  | +$3.66 | +$5.50 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 55 | 40 | +$0.85 | 48 | +$0.53 |  | +$1.24 | +$2.91 |
| SL 15m, 3 min left, fav 90-97c, no stop | 15 | 14 | +$0.01 | 13 | -$0.14 |  | -$1.44 | -$0.75 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 15 | 10 | -$0.05 | 13 | +$0.07 |  | -$0.57 | -$1.08 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 15 | 12 | +$0.07 | 13 | +$0.34 |  | +$1.11 | -$0.19 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 15 | 14 | +$0.12 | 13 | -$0.03 |  | -$0.88 | -$0.19 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 15 | 10 | -$0.42 | 13 | +$0.06 |  | -$1.36 | -$2.84 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 15 | 12 | -$0.43 | 13 | -$0.01 |  | -$0.08 | -$2.57 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 15 | 14 | +$0.08 | 13 | -$0.10 |  | -$1.09 | -$0.39 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 15 | 10 | -$0.05 | 13 | +$0.07 |  | -$0.57 | -$1.08 |
| SL 15m, 5 min left, fav 90-97c, no stop | 17 | 16 | +$0.14 | 17 | +$0.13 |  | -$0.87 | -$0.14 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 17 | 10 | -$0.23 | 17 | -$0.36 |  | -$0.90 | -$1.68 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 17 | 10 | -$0.94 | 17 | -$0.78 |  | -$2.41 | -$4.72 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 17 | 15 | -$0.27 | 17 | -$0.29 |  | -$3.07 | -$2.26 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 17 | 10 | -$0.51 | 17 | -$0.92 |  | -$1.50 | -$3.03 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 17 | 14 | -$0.13 | 17 | -$0.14 |  | -$0.77 | -$1.67 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 17 | 15 | -$0.12 | 17 | -$0.30 |  | -$2.40 | -$1.51 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 17 | 10 | -$0.23 | 17 | -$0.36 |  | -$0.90 | -$1.68 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 576 | 279 | -$52.31 |
| rest: favorite 70-90c | 316 | 227 | -$9.74 |
| rest: 3c under model | 564 | 267 | -$53.11 |
| rest: 15m at best bid | 201 | 100 | -$12.60 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 2393 | $11457.10 | -$787.10 | 9960 | 101c |
| pair bot: bid and 2c under | 4050 | $19843.60 | -$1483.60 | 17540 | 102c |
| pair bot: tight balance | 1955 | $9813.60 | -$673.60 | 8610 | 104c |
| pair bot: all window, no balancing | 12660 | $54805.30 | -$4685.30 | 48650 | 94c |
