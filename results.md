# Paper results

Updated 2026-12-14 14:57 UTC. 241 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 5 | 5 | +$0.44 | 5 | +$0.44 |  | +$1.21 | +$1.21 |
| 15m, 3 min left, 90-95c, BTC $50+ | 3 | 3 | +$0.26 | 3 | +$0.24 |  | +$0.48 | +$0.48 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 7 | 7 | +$0.96 | 4 | +$0.57 |  | +$3.52 | +$3.52 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 18 | 16 | +$6.36 | 12 | +$5.22 |  | +$21.44 | +$25.84 |
| 5m underdog, 2 min left, 25-40c | 9 | 5 | +$6.27 | 4 | +$6.21 |  | +$7.06 | +$10.89 |
| 5m volatility gap 3 sigma, 4 min left | 6 | 5 | -$0.47 | 5 | -$0.57 |  | +$0.44 | +$0.44 |
| 15m momentum, 11 min left | 47 | 28 | -$2.13 | 36 | -$5.58 |  | -$13.82 | -$16.91 |
| 15m fade, 1 min left | 4 | 1 | +$2.60 | 3 | -$3.17 |  | +$1.58 | +$1.58 |
| 15m BTC-only model, 2 min left, 12c edge | 7 | 2 | +$2.42 | 4 | +$2.91 |  | +$6.51 | +$5.49 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 27 | 24 | +$1.18 | 20 | +$0.51 |  | +$4.04 | +$6.08 |
| 5m buy the 15c dip, sell +10% | 153 | 118 | -$12.72 | 134 | -$16.24 |  | -$45.21 | -$58.28 |
| JUMP, sell when bid beats model [Up] | 58 | 35 | -$6.83 | 35 | -$2.55 | -$16.84 | -$14.79 | -$20.57 |
| JUMP, sell when bid beats model [No] | 55 | 37 | +$3.01 | 37 | +$0.68 | +$8.57 | +$5.01 | +$9.51 |
| JUMP, sell when bid beats model [Both] | 94 | 63 | -$1.86 | 64 | +$1.05 | -$1.34 | -$10.93 | -$9.21 |
| JUMP, sell +50% / -50% [Up] | 58 | 39 | -$4.25 | 35 | -$1.81 | -$11.46 | -$8.69 | -$12.06 |
| JUMP, sell +50% / -50% [No] | 55 | 42 | +$1.83 | 37 | +$0.70 | +$6.94 | +$7.69 | +$4.83 |
| JUMP, sell +50% / -50% [Both] | 94 | 71 | +$0.61 | 64 | +$2.01 | +$2.26 | +$0.41 | +$4.61 |
| JUMP, hold to end [Up] | 58 | 41 | -$8.89 | 35 | -$3.84 | -$27.83 | -$17.51 | -$28.49 |
| JUMP, hold to end [No] | 55 | 45 | +$0.74 | 37 | -$2.35 | +$9.21 | +$8.02 | -$0.23 |
| JUMP, hold to end [Both] | 94 | 74 | -$5.87 | 64 | -$1.28 | -$15.40 | -$22.11 | -$28.84 |
| JUMP any second, sell when bid beats model [Up] | 110 | 58 | -$6.66 | 108 | -$7.15 | -$8.90 | -$14.76 | -$30.91 |
| JUMP any second, sell when bid beats model [No] | 109 | 56 | +$0.98 | 109 | -$1.70 | +$2.38 | -$3.34 | -$9.31 |
| JUMP any second, sell when bid beats model [Both] | 160 | 98 | +$4.25 | 159 | +$2.28 | +$8.43 | +$8.61 | +$15.10 |
| stream copy: lock at 92%+ | 149 | 138 | -$0.21 | 154 | -$0.20 |  | +$1.64 | -$0.79 |
| stream copy: 92%+ or call at 1:00 | 171 | 154 | -$0.54 | 175 | -$0.35 |  | +$3.58 | +$1.07 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 30 | 28 | -$0.19 | 22 | -$0.63 |  | -$1.68 | -$1.73 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 30 | 23 | +$0.45 | 22 | -$0.51 |  | +$1.08 | +$1.30 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 30 | 25 | +$0.22 | 22 | -$0.64 |  | +$0.80 | +$0.40 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 30 | 28 | +$0.22 | 22 | -$0.18 |  | +$0.07 | +$0.31 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 30 | 25 | -$0.62 | 22 | -$0.53 |  | -$1.99 | -$3.76 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 30 | 28 | +$0.76 | 22 | -$0.01 |  | +$2.56 | +$2.99 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 30 | 28 | +$0.24 | 22 | -$0.29 |  | +$0.06 | +$0.38 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 30 | 23 | +$0.45 | 22 | -$0.51 |  | +$1.08 | +$1.30 |
| SL 5m, 3 min left, fav 90-97c, no stop | 36 | 35 | +$1.64 | 31 | +$1.24 |  | +$6.91 | +$7.64 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 35 | 27 | +$0.95 | 31 | +$0.69 |  | +$1.79 | +$3.70 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 35 | 30 | +$0.96 | 31 | +$0.45 |  | +$2.16 | +$4.05 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 35 | 32 | +$0.24 | 31 | +$0.02 |  | +$2.58 | +$1.24 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 35 | 30 | +$1.01 | 31 | +$0.49 |  | +$2.35 | +$4.27 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 35 | 30 | +$0.26 | 31 | +$0.13 |  | -$0.84 | +$0.67 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 35 | 33 | +$0.85 | 31 | +$0.46 |  | +$2.24 | +$3.62 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 35 | 27 | +$0.95 | 31 | +$0.69 |  | +$1.79 | +$3.70 |
| SL 15m, 3 min left, fav 90-97c, no stop | 8 | 8 | +$0.57 | 8 | +$0.59 |  | +$2.16 | +$2.16 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 8 | 7 | +$0.39 | 8 | +$0.39 |  | +$0.80 | +$1.14 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 8 | 8 | +$0.57 | 8 | +$0.59 |  | +$2.16 | +$2.16 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 8 | 8 | +$0.57 | 8 | +$0.59 |  | +$2.16 | +$2.16 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 8 | 7 | +$0.38 | 8 | +$0.40 |  | +$0.77 | +$1.10 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 8 | 8 | +$0.57 | 8 | +$0.59 |  | +$2.16 | +$2.16 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 8 | 8 | +$0.57 | 8 | +$0.59 |  | +$2.16 | +$2.16 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 8 | 7 | +$0.39 | 8 | +$0.39 |  | +$0.80 | +$1.14 |
| SL 15m, 5 min left, fav 90-97c, no stop | 12 | 11 | -$0.25 | 12 | -$0.30 |  | -$2.75 | -$2.05 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 12 | 9 | +$0.20 | 12 | +$0.22 |  | -$0.17 | +$0.21 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 12 | 9 | -$0.09 | 12 | -$0.30 |  | -$1.11 | -$1.12 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 12 | 11 | +$0.04 | 12 | +$0.02 |  | -$1.31 | -$0.61 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 12 | 9 | -$0.01 | 12 | -$0.34 |  | -$0.75 | -$0.99 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 12 | 10 | -$0.07 | 12 | -$0.20 |  | -$0.81 | -$1.27 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 12 | 11 | +$0.11 | 12 | +$0.04 |  | -$0.97 | -$0.28 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 12 | 9 | +$0.20 | 12 | +$0.22 |  | -$0.17 | +$0.21 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 343 | 166 | -$32.43 |
| rest: favorite 70-90c | 192 | 140 | -$3.52 |
| rest: 3c under model | 334 | 157 | -$31.07 |
| rest: 15m at best bid | 121 | 60 | -$12.19 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 1458 | $7016.90 | -$436.90 | 6110 | 101c |
| pair bot: bid and 2c under | 2432 | $11937.30 | -$817.30 | 10600 | 102c |
| pair bot: tight balance | 1195 | $6048.40 | -$428.40 | 5270 | 104c |
| pair bot: all window, no balancing | 7592 | $33013.90 | -$2943.90 | 29250 | 95c |
