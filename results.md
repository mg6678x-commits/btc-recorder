# Paper results

Updated 2026-12-14 22:59 UTC. 369 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 8 | 8 | +$0.62 | 7 | +$0.57 |  | +$2.10 | +$2.10 |
| 15m, 3 min left, 90-95c, BTC $50+ | 5 | 5 | +$0.37 | 4 | +$0.32 |  | +$0.99 | +$0.99 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 7 | 7 | +$0.96 | 4 | +$0.57 |  | +$3.52 | +$3.52 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 18 | 16 | +$6.36 | 12 | +$5.22 |  | +$21.44 | +$25.84 |
| 5m underdog, 2 min left, 25-40c | 23 | 12 | +$17.80 | 10 | +$11.99 |  | +$24.52 | +$39.02 |
| 5m volatility gap 3 sigma, 4 min left | 8 | 7 | -$0.24 | 7 | -$0.31 |  | +$1.60 | +$1.60 |
| 15m momentum, 11 min left | 70 | 42 | -$4.89 | 55 | -$7.74 |  | -$21.71 | -$31.00 |
| 15m fade, 1 min left | 7 | 3 | +$2.12 | 4 | -$4.24 |  | -$0.49 | -$0.49 |
| 15m BTC-only model, 2 min left, 12c edge | 10 | 2 | -$0.63 | 7 | -$0.28 |  | +$3.45 | +$2.44 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 40 | 36 | +$2.02 | 31 | +$1.30 |  | +$6.79 | +$10.14 |
| 5m buy the 15c dip, sell +10% | 238 | 180 | -$22.42 | 205 | -$23.36 |  | -$68.61 | -$95.41 |
| JUMP, sell when bid beats model [Up] | 89 | 55 | -$7.54 | 57 | -$3.84 | -$17.04 | -$12.01 | -$19.30 |
| JUMP, sell when bid beats model [No] | 99 | 71 | +$6.51 | 65 | +$1.52 | +$19.21 | +$11.09 | +$24.72 |
| JUMP, sell when bid beats model [Both] | 156 | 106 | -$0.66 | 109 | -$0.22 | +$4.81 | -$11.09 | -$5.93 |
| JUMP, sell +50% / -50% [Up] | 89 | 59 | -$6.03 | 57 | -$4.47 | -$13.36 | -$9.39 | -$15.84 |
| JUMP, sell +50% / -50% [No] | 99 | 79 | +$4.63 | 65 | +$0.40 | +$17.51 | +$11.66 | +$17.43 |
| JUMP, sell +50% / -50% [Both] | 156 | 117 | +$0.67 | 109 | -$1.35 | +$7.69 | -$1.63 | +$3.45 |
| JUMP, hold to end [Up] | 89 | 62 | -$14.11 | 57 | -$7.93 | -$37.88 | -$31.48 | -$49.93 |
| JUMP, hold to end [No] | 99 | 82 | +$1.26 | 65 | -$4.25 | +$14.58 | +$2.34 | +$1.43 |
| JUMP, hold to end [Both] | 156 | 121 | -$11.23 | 109 | -$7.60 | -$22.01 | -$43.85 | -$56.32 |
| JUMP any second, sell when bid beats model [Up] | 170 | 86 | -$11.11 | 167 | -$11.51 | -$15.34 | -$24.64 | -$53.81 |
| JUMP any second, sell when bid beats model [No] | 180 | 93 | +$5.05 | 180 | +$0.07 | +$10.02 | +$5.86 | +$0.60 |
| JUMP any second, sell when bid beats model [Both] | 250 | 140 | -$2.52 | 249 | -$5.34 | +$1.85 | -$8.11 | -$11.58 |
| stream copy: lock at 92%+ | 235 | 217 | -$0.83 | 239 | -$1.01 |  | -$4.77 | -$4.48 |
| stream copy: 92%+ or call at 1:00 | 267 | 238 | -$3.66 | 268 | -$4.91 |  | -$12.66 | -$14.59 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 46 | 43 | -$0.26 | 35 | -$1.00 |  | -$1.56 | -$2.12 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 46 | 36 | +$0.79 | 35 | -$0.38 |  | +$1.57 | +$2.87 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 46 | 40 | +$0.89 | 35 | -$0.21 |  | +$4.66 | +$3.87 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 46 | 43 | +$0.15 | 35 | -$0.54 |  | +$0.19 | -$0.08 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 46 | 40 | -$0.20 | 35 | -$0.37 |  | +$1.63 | -$1.25 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 46 | 43 | +$1.18 | 35 | +$0.13 |  | +$4.66 | +$5.08 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 46 | 43 | +$0.17 | 35 | -$0.66 |  | +$0.18 | -$0.01 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 46 | 36 | +$0.79 | 35 | -$0.38 |  | +$1.57 | +$2.87 |
| SL 5m, 3 min left, fav 90-97c, no stop | 53 | 51 | +$1.81 | 45 | +$2.26 |  | +$7.22 | +$8.41 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 52 | 39 | +$1.02 | 45 | +$0.71 |  | +$2.00 | +$3.84 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 52 | 43 | +$0.92 | 45 | +$0.46 |  | +$0.34 | +$3.53 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 52 | 48 | +$0.41 | 45 | +$1.05 |  | +$2.89 | +$2.01 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 52 | 43 | +$0.56 | 45 | +$0.38 |  | -$1.30 | +$1.70 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 52 | 45 | +$0.46 | 45 | +$0.58 |  | -$0.89 | +$1.49 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 52 | 49 | +$1.02 | 45 | +$1.49 |  | +$2.56 | +$4.39 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 52 | 39 | +$1.02 | 45 | +$0.71 |  | +$2.00 | +$3.84 |
| SL 15m, 3 min left, fav 90-97c, no stop | 12 | 11 | -$0.25 | 11 | -$0.28 |  | -$1.96 | -$1.96 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 12 | 9 | +$0.28 | 11 | +$0.16 |  | +$0.04 | +$0.50 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 12 | 11 | +$0.50 | 11 | +$0.51 |  | +$1.82 | +$1.82 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 12 | 11 | -$0.14 | 11 | -$0.18 |  | -$1.40 | -$1.40 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 12 | 9 | +$0.17 | 11 | +$0.17 |  | -$0.30 | -$0.01 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 12 | 11 | +$0.40 | 11 | +$0.28 |  | +$1.30 | +$1.30 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 12 | 11 | -$0.18 | 11 | -$0.24 |  | -$1.60 | -$1.60 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 12 | 9 | +$0.28 | 11 | +$0.16 |  | +$0.04 | +$0.50 |
| SL 15m, 5 min left, fav 90-97c, no stop | 16 | 15 | +$0.04 | 16 | +$0.03 |  | -$1.36 | -$0.62 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 16 | 10 | -$0.11 | 16 | -$0.15 |  | -$0.78 | -$1.33 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 16 | 10 | -$0.69 | 16 | -$0.54 |  | -$2.16 | -$3.97 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 16 | 14 | -$0.37 | 16 | -$0.39 |  | -$3.46 | -$2.74 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 16 | 10 | -$0.31 | 16 | -$0.66 |  | -$1.31 | -$2.45 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 16 | 13 | -$0.23 | 16 | -$0.24 |  | -$1.15 | -$2.15 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 16 | 14 | -$0.22 | 16 | -$0.40 |  | -$2.79 | -$1.99 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 16 | 10 | -$0.11 | 16 | -$0.15 |  | -$0.78 | -$1.33 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 529 | 256 | -$46.32 |
| rest: favorite 70-90c | 292 | 206 | -$14.19 |
| rest: 3c under model | 518 | 245 | -$47.96 |
| rest: 15m at best bid | 185 | 92 | -$13.10 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 2209 | $10553.40 | -$743.40 | 9160 | 101c |
| pair bot: bid and 2c under | 3727 | $18231.30 | -$1391.30 | 16110 | 102c |
| pair bot: tight balance | 1811 | $9071.60 | -$631.60 | 7970 | 104c |
| pair bot: all window, no balancing | 11629 | $50328.50 | -$4288.50 | 44660 | 94c |
