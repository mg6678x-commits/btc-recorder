# Paper results

Updated 2026-12-15 03:00 UTC. 432 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 12 | 12 | +$0.98 | 10 | +$0.82 |  | +$3.93 | +$3.93 |
| 15m, 3 min left, 90-95c, BTC $50+ | 9 | 9 | +$0.74 | 7 | +$0.56 |  | +$2.82 | +$2.82 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 7 | 7 | +$0.96 | 4 | +$0.57 |  | +$3.52 | +$3.52 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 18 | 16 | +$6.36 | 12 | +$5.22 |  | +$21.44 | +$25.84 |
| 5m underdog, 2 min left, 25-40c | 26 | 12 | +$14.76 | 13 | +$8.84 |  | +$20.46 | +$29.89 |
| 5m volatility gap 3 sigma, 4 min left | 8 | 7 | -$0.24 | 7 | -$0.31 |  | +$1.60 | +$1.60 |
| 15m momentum, 11 min left | 83 | 48 | -$10.30 | 64 | -$9.22 |  | -$32.18 | -$49.63 |
| 15m fade, 1 min left | 10 | 6 | +$3.48 | 7 | -$2.63 |  | +$2.30 | +$3.66 |
| 15m BTC-only model, 2 min left, 12c edge | 14 | 4 | -$1.28 | 10 | -$1.74 |  | +$3.25 | +$2.23 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 46 | 42 | +$2.91 | 36 | +$2.05 |  | +$11.26 | +$14.62 |
| 5m buy the 15c dip, sell +10% | 283 | 207 | -$34.64 | 243 | -$29.47 |  | -$100.63 | -$144.20 |
| JUMP, sell when bid beats model [Up] | 109 | 69 | -$7.27 | 71 | -$5.58 | -$16.14 | -$15.24 | -$22.12 |
| JUMP, sell when bid beats model [No] | 113 | 78 | +$5.79 | 76 | +$0.55 | +$14.86 | +$9.58 | +$20.99 |
| JUMP, sell when bid beats model [Both] | 184 | 126 | -$0.29 | 131 | -$2.06 | +$4.64 | -$13.41 | -$4.51 |
| JUMP, sell +50% / -50% [Up] | 109 | 73 | -$6.55 | 71 | -$6.83 | -$14.10 | -$14.48 | -$21.28 |
| JUMP, sell +50% / -50% [No] | 113 | 90 | +$5.81 | 76 | +$1.54 | +$19.42 | +$13.39 | +$22.57 |
| JUMP, sell +50% / -50% [Both] | 184 | 139 | +$1.28 | 131 | -$2.48 | +$7.62 | -$1.86 | +$5.11 |
| JUMP, hold to end [Up] | 109 | 80 | -$11.79 | 71 | -$7.62 | -$30.19 | -$23.93 | -$40.34 |
| JUMP, hold to end [No] | 113 | 91 | -$1.60 | 76 | -$4.93 | +$2.35 | -$6.70 | -$12.40 |
| JUMP, hold to end [Both] | 184 | 147 | -$7.64 | 131 | -$5.92 | -$14.36 | -$28.68 | -$38.68 |
| JUMP any second, sell when bid beats model [Up] | 204 | 107 | -$10.07 | 201 | -$11.06 | -$14.30 | -$23.34 | -$50.62 |
| JUMP any second, sell when bid beats model [No] | 208 | 107 | +$5.52 | 208 | -$0.44 | +$10.97 | +$4.98 | +$2.69 |
| JUMP any second, sell when bid beats model [Both] | 296 | 169 | +$0.02 | 295 | -$3.69 | +$4.95 | -$3.14 | -$3.44 |
| stream copy: lock at 92%+ | 278 | 258 | +$0.31 | 282 | -$0.10 |  | +$4.20 | +$2.00 |
| stream copy: 92%+ or call at 1:00 | 314 | 282 | -$3.37 | 315 | -$4.88 |  | -$8.70 | -$12.44 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 54 | 50 | -$0.56 | 42 | -$1.39 |  | -$4.03 | -$3.75 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 54 | 42 | +$1.13 | 42 | -$0.28 |  | +$2.93 | +$4.41 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 54 | 47 | +$1.31 | 42 | +$0.11 |  | +$5.81 | +$5.86 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 54 | 50 | +$0.03 | 42 | -$0.82 |  | -$1.40 | -$0.83 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 54 | 47 | +$0.05 | 42 | -$0.22 |  | +$1.93 | -$0.11 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 54 | 50 | +$1.44 | 42 | +$0.29 |  | +$5.01 | +$6.27 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 54 | 50 | -$0.10 | 42 | -$1.04 |  | -$2.13 | -$1.48 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 54 | 42 | +$1.13 | 42 | -$0.28 |  | +$2.93 | +$4.41 |
| SL 5m, 3 min left, fav 90-97c, no stop | 62 | 60 | +$2.45 | 53 | +$2.85 |  | +$10.45 | +$11.64 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 61 | 45 | +$1.03 | 53 | +$0.64 |  | +$1.68 | +$3.68 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 61 | 51 | +$1.23 | 53 | +$0.70 |  | +$1.08 | +$4.96 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 61 | 57 | +$1.05 | 53 | +$1.63 |  | +$6.12 | +$5.24 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 61 | 51 | +$0.93 | 53 | +$0.73 |  | -$0.23 | +$3.46 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 61 | 54 | +$1.10 | 53 | +$1.17 |  | +$2.34 | +$4.72 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 61 | 58 | +$1.66 | 53 | +$2.08 |  | +$5.79 | +$7.62 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 61 | 45 | +$1.03 | 53 | +$0.64 |  | +$1.68 | +$3.68 |
| SL 15m, 3 min left, fav 90-97c, no stop | 17 | 16 | +$0.17 | 15 | +$0.01 |  | -$0.75 | +$0.05 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 17 | 11 | -$0.11 | 15 | -$0.01 |  | -$0.63 | -$1.33 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 17 | 13 | -$0.14 | 15 | -$0.15 |  | +$0.89 | -$0.88 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 17 | 16 | +$0.28 | 15 | +$0.12 |  | -$0.19 | +$0.62 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 17 | 11 | -$0.53 | 15 | -$0.06 |  | -$1.47 | -$3.22 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 17 | 14 | -$0.27 | 15 | +$0.14 |  | +$0.13 | -$2.04 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 17 | 16 | +$0.24 | 15 | +$0.05 |  | -$0.39 | +$0.41 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 17 | 11 | -$0.11 | 15 | -$0.01 |  | -$0.63 | -$1.33 |
| SL 15m, 5 min left, fav 90-97c, no stop | 19 | 17 | -$0.79 | 19 | -$0.80 |  | -$5.51 | -$4.78 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 19 | 10 | -$0.56 | 19 | -$0.72 |  | -$1.23 | -$2.13 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 19 | 10 | -$1.56 | 19 | -$1.69 |  | -$3.03 | -$5.63 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 19 | 16 | -$0.67 | 19 | -$0.71 |  | -$5.07 | -$4.26 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 19 | 10 | -$0.82 | 19 | -$1.26 |  | -$1.82 | -$3.49 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 19 | 15 | -$0.55 | 19 | -$0.58 |  | -$2.88 | -$3.78 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 19 | 16 | -$0.56 | 19 | -$0.76 |  | -$4.63 | -$3.73 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 19 | 10 | -$0.56 | 19 | -$0.72 |  | -$1.23 | -$2.13 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 622 | 302 | -$55.70 |
| rest: favorite 70-90c | 339 | 244 | -$9.86 |
| rest: 3c under model | 608 | 288 | -$61.04 |
| rest: 15m at best bid | 217 | 108 | -$12.92 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 2572 | $12327.10 | -$917.10 | 10680 | 101c |
| pair bot: bid and 2c under | 4335 | $21280.80 | -$1690.80 | 18760 | 102c |
| pair bot: tight balance | 2112 | $10621.90 | -$761.90 | 9310 | 104c |
| pair bot: all window, no balancing | 13569 | $58635.80 | -$5495.80 | 51670 | 94c |
