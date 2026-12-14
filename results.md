# Paper results

Updated 2026-12-14 08:55 UTC. 145 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 3 | 3 | +$0.30 | 3 | +$0.29 |  | +$0.61 | +$0.61 |
| 15m, 3 min left, 90-95c, BTC $50+ | 2 | 2 | +$0.19 | 2 | +$0.19 |  | +$0.29 | +$0.29 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 3 | 3 | +$0.34 | 1 | +$0.09 |  | +$0.61 | +$0.61 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 18 | 16 | +$6.36 | 12 | +$5.22 |  | +$21.44 | +$25.84 |
| 5m underdog, 2 min left, 25-40c | 5 | 2 | +$1.83 | 3 | +$4.14 |  | +$0.82 | +$0.82 |
| 5m volatility gap 3 sigma, 4 min left | 3 | 2 | -$0.72 | 2 | -$0.84 |  | -$0.60 | -$0.60 |
| 15m momentum, 11 min left | 26 | 16 | -$2.25 | 18 | -$1.70 |  | -$6.92 | -$11.85 |
| 15m fade, 1 min left | 2 | 1 | +$4.64 | 1 | -$1.05 |  | +$4.64 | +$4.64 |
| 15m BTC-only model, 2 min left, 12c edge | 3 | 2 | +$6.47 | 2 | +$5.02 |  | +$10.56 | +$10.56 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 17 | 15 | +$0.58 | 12 | +$0.19 |  | +$2.28 | +$3.25 |
| 5m buy the 15c dip, sell +10% | 90 | 68 | -$9.25 | 79 | -$11.97 |  | -$22.15 | -$38.33 |
| JUMP, sell when bid beats model [Up] | 33 | 18 | -$6.00 | 19 | -$1.81 | -$16.84 | -$12.27 | -$17.13 |
| JUMP, sell when bid beats model [No] | 31 | 22 | +$1.68 | 19 | +$0.68 | +$3.65 | +$2.55 | +$5.55 |
| JUMP, sell when bid beats model [Both] | 55 | 37 | -$2.69 | 34 | +$0.04 | -$7.49 | -$7.39 | -$11.43 |
| JUMP, sell +50% / -50% [Up] | 33 | 21 | -$3.15 | 19 | -$0.93 | -$10.47 | -$4.87 | -$7.54 |
| JUMP, sell +50% / -50% [No] | 31 | 26 | +$2.34 | 19 | +$2.09 | +$5.36 | +$8.15 | +$9.46 |
| JUMP, sell +50% / -50% [Both] | 55 | 43 | +$1.15 | 34 | +$2.38 | -$0.93 | +$6.01 | +$8.58 |
| JUMP, hold to end [Up] | 33 | 20 | -$9.83 | 19 | -$3.92 | -$28.62 | -$20.26 | -$32.79 |
| JUMP, hold to end [No] | 31 | 29 | +$3.82 | 19 | +$2.23 | +$11.99 | +$14.58 | +$17.04 |
| JUMP, hold to end [Both] | 55 | 44 | -$3.22 | 34 | +$0.19 | -$13.28 | -$6.21 | -$14.65 |
| JUMP any second, sell when bid beats model [Up] | 63 | 33 | -$4.72 | 62 | -$5.81 | -$6.05 | -$8.56 | -$20.94 |
| JUMP any second, sell when bid beats model [No] | 62 | 34 | +$0.53 | 62 | -$0.70 | -$0.88 | -$3.58 | -$4.71 |
| JUMP any second, sell when bid beats model [Both] | 94 | 61 | +$3.57 | 93 | +$2.20 | +$5.85 | +$8.15 | +$13.66 |
| stream copy: lock at 92%+ | 84 | 79 | +$1.24 | 89 | +$1.48 |  | +$4.37 | +$5.01 |
| stream copy: 92%+ or call at 1:00 | 99 | 90 | +$1.79 | 104 | +$2.32 |  | +$12.69 | +$11.48 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 20 | 20 | +$1.30 | 12 | +$0.84 |  | +$5.87 | +$5.87 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 20 | 17 | +$0.73 | 12 | +$0.36 |  | +$1.96 | +$2.79 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 20 | 19 | +$1.05 | 12 | +$0.84 |  | +$3.99 | +$4.55 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 20 | 20 | +$1.30 | 12 | +$0.84 |  | +$5.87 | +$5.87 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 20 | 19 | +$1.02 | 12 | +$0.84 |  | +$3.83 | +$4.40 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 20 | 20 | +$1.30 | 12 | +$0.84 |  | +$5.87 | +$5.87 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 20 | 20 | +$1.30 | 12 | +$0.84 |  | +$5.87 | +$5.87 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 20 | 17 | +$0.73 | 12 | +$0.36 |  | +$1.96 | +$2.79 |
| SL 5m, 3 min left, fav 90-97c, no stop | 19 | 19 | +$1.38 | 16 | +$1.18 |  | +$6.47 | +$6.47 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 18 | 15 | +$0.71 | 16 | +$0.52 |  | +$1.93 | +$2.78 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 18 | 16 | +$0.63 | 16 | +$0.38 |  | +$1.09 | +$2.48 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 18 | 18 | +$1.31 | 16 | +$1.18 |  | +$6.11 | +$6.11 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 18 | 16 | +$0.74 | 16 | +$0.58 |  | +$1.66 | +$3.05 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 18 | 16 | +$0.27 | 16 | +$0.19 |  | -$0.68 | +$0.71 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 18 | 18 | +$1.31 | 16 | +$1.18 |  | +$6.11 | +$6.11 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 18 | 15 | +$0.71 | 16 | +$0.52 |  | +$1.93 | +$2.78 |
| SL 15m, 3 min left, fav 90-97c, no stop | 5 | 5 | +$0.38 | 5 | +$0.38 |  | +$1.22 | +$1.22 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 5 | 4 | +$0.20 | 5 | +$0.18 |  | +$0.06 | +$0.27 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 5 | 5 | +$0.38 | 5 | +$0.38 |  | +$1.22 | +$1.22 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 5 | 5 | +$0.38 | 5 | +$0.38 |  | +$1.22 | +$1.22 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 5 | 4 | +$0.19 | 5 | +$0.19 |  | +$0.03 | +$0.24 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 5 | 5 | +$0.38 | 5 | +$0.38 |  | +$1.22 | +$1.22 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 5 | 5 | +$0.38 | 5 | +$0.38 |  | +$1.22 | +$1.22 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 5 | 4 | +$0.20 | 5 | +$0.18 |  | +$0.06 | +$0.27 |
| SL 15m, 5 min left, fav 90-97c, no stop | 6 | 6 | +$0.37 | 6 | +$0.35 |  | +$1.11 | +$1.11 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 6 | 5 | +$0.16 | 6 | +$0.19 |  | +$0.02 | +$0.18 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 6 | 5 | +$0.11 | 6 | +$0.12 |  | -$0.14 | +$0.02 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 6 | 6 | +$0.37 | 6 | +$0.35 |  | +$1.11 | +$1.11 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 6 | 5 | +$0.22 | 6 | +$0.12 |  | +$0.21 | +$0.37 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 6 | 6 | +$0.37 | 6 | +$0.35 |  | +$1.11 | +$1.11 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 6 | 6 | +$0.37 | 6 | +$0.35 |  | +$1.11 | +$1.11 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 6 | 5 | +$0.16 | 6 | +$0.19 |  | +$0.02 | +$0.18 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 202 | 97 | -$23.83 |
| rest: favorite 70-90c | 112 | 85 | +$2.62 |
| rest: 3c under model | 198 | 93 | -$17.66 |
| rest: 15m at best bid | 73 | 36 | -$7.62 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 819 | $3925.80 | -$245.80 | 3400 | 101c |
| pair bot: bid and 2c under | 1341 | $6482.30 | -$502.30 | 5750 | 102c |
| pair bot: tight balance | 684 | $3433.80 | -$233.80 | 3000 | 104c |
| pair bot: all window, no balancing | 4349 | $18542.40 | -$1932.40 | 16290 | 94c |
