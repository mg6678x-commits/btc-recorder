# Paper results

Updated 2026-12-14 16:57 UTC. 273 windows traded. No real money.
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
| 5m underdog, 2 min left, 25-40c | 13 | 7 | +$10.75 | 6 | +$7.81 |  | +$13.46 | +$26.81 |
| 5m volatility gap 3 sigma, 4 min left | 6 | 5 | -$0.47 | 5 | -$0.57 |  | +$0.44 | +$0.44 |
| 15m momentum, 11 min left | 54 | 32 | -$3.87 | 42 | -$6.32 |  | -$20.26 | -$26.58 |
| 15m fade, 1 min left | 4 | 1 | +$2.60 | 3 | -$3.17 |  | +$1.58 | +$1.58 |
| 15m BTC-only model, 2 min left, 12c edge | 7 | 2 | +$2.42 | 4 | +$2.91 |  | +$6.51 | +$5.49 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 31 | 28 | +$1.67 | 22 | +$0.83 |  | +$6.54 | +$8.58 |
| 5m buy the 15c dip, sell +10% | 176 | 132 | -$17.57 | 149 | -$15.78 |  | -$57.21 | -$76.27 |
| JUMP, sell when bid beats model [Up] | 65 | 40 | -$7.44 | 40 | -$3.34 | -$18.80 | -$17.12 | -$23.76 |
| JUMP, sell when bid beats model [No] | 65 | 45 | +$4.10 | 42 | +$1.25 | +$13.58 | +$5.53 | +$14.34 |
| JUMP, sell when bid beats model [Both] | 109 | 74 | -$1.59 | 73 | +$0.58 | +$0.64 | -$10.73 | -$8.48 |
| JUMP, sell +50% / -50% [Up] | 65 | 44 | -$4.86 | 40 | -$2.80 | -$13.43 | -$11.02 | -$15.25 |
| JUMP, sell +50% / -50% [No] | 65 | 51 | +$3.31 | 42 | +$1.93 | +$12.04 | +$10.83 | +$11.83 |
| JUMP, sell +50% / -50% [Both] | 109 | 83 | +$1.27 | 73 | +$2.00 | +$4.35 | +$3.83 | +$7.50 |
| JUMP, hold to end [Up] | 65 | 46 | -$10.44 | 40 | -$5.58 | -$32.54 | -$25.63 | -$36.38 |
| JUMP, hold to end [No] | 65 | 54 | +$1.92 | 42 | -$1.12 | +$13.75 | +$9.59 | +$5.24 |
| JUMP, hold to end [Both] | 109 | 86 | -$6.45 | 73 | -$2.04 | -$16.62 | -$21.66 | -$31.71 |
| JUMP any second, sell when bid beats model [Up] | 126 | 65 | -$8.43 | 124 | -$9.63 | -$10.56 | -$19.85 | -$41.32 |
| JUMP any second, sell when bid beats model [No] | 126 | 66 | +$2.09 | 126 | -$0.82 | +$4.22 | -$2.82 | -$7.63 |
| JUMP any second, sell when bid beats model [Both] | 183 | 108 | +$1.56 | 182 | -$0.87 | +$5.57 | +$3.27 | +$4.19 |
| stream copy: lock at 92%+ | 172 | 159 | -$0.52 | 177 | -$0.46 |  | -$1.45 | -$2.53 |
| stream copy: 92%+ or call at 1:00 | 195 | 176 | -$0.35 | 198 | -$0.61 |  | +$1.77 | +$1.87 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 33 | 30 | -$1.11 | 25 | -$1.55 |  | -$5.57 | -$6.38 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 33 | 25 | +$0.42 | 25 | -$0.54 |  | +$1.07 | +$1.11 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 33 | 27 | +$0.04 | 25 | -$0.76 |  | +$0.65 | -$0.39 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 33 | 30 | -$0.70 | 25 | -$1.09 |  | -$3.82 | -$4.34 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 33 | 27 | -$1.05 | 25 | -$0.92 |  | -$2.38 | -$5.50 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 33 | 30 | +$0.33 | 25 | -$0.42 |  | +$0.64 | +$0.82 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 33 | 30 | -$0.68 | 25 | -$1.20 |  | -$3.83 | -$4.26 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 33 | 25 | +$0.42 | 25 | -$0.54 |  | +$1.07 | +$1.11 |
| SL 5m, 3 min left, fav 90-97c, no stop | 40 | 39 | +$2.04 | 35 | +$1.58 |  | +$8.91 | +$9.65 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 39 | 29 | +$0.86 | 35 | +$0.37 |  | +$1.49 | +$3.10 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 39 | 33 | +$1.00 | 35 | +$0.37 |  | +$1.45 | +$4.12 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 39 | 36 | +$0.64 | 35 | +$0.37 |  | +$4.59 | +$3.25 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 39 | 33 | +$0.81 | 35 | +$0.26 |  | +$0.49 | +$3.19 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 39 | 33 | +$0.07 | 35 | -$0.09 |  | -$2.71 | -$0.41 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 39 | 37 | +$1.25 | 35 | +$0.81 |  | +$4.25 | +$5.63 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 39 | 29 | +$0.86 | 35 | +$0.37 |  | +$1.49 | +$3.10 |
| SL 15m, 3 min left, fav 90-97c, no stop | 8 | 8 | +$0.57 | 8 | +$0.59 |  | +$2.16 | +$2.16 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 8 | 7 | +$0.39 | 8 | +$0.39 |  | +$0.80 | +$1.14 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 8 | 8 | +$0.57 | 8 | +$0.59 |  | +$2.16 | +$2.16 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 8 | 8 | +$0.57 | 8 | +$0.59 |  | +$2.16 | +$2.16 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 8 | 7 | +$0.38 | 8 | +$0.40 |  | +$0.77 | +$1.10 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 8 | 8 | +$0.57 | 8 | +$0.59 |  | +$2.16 | +$2.16 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 8 | 8 | +$0.57 | 8 | +$0.59 |  | +$2.16 | +$2.16 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 8 | 7 | +$0.39 | 8 | +$0.39 |  | +$0.80 | +$1.14 |
| SL 15m, 5 min left, fav 90-97c, no stop | 14 | 13 | -$0.11 | 14 | -$0.16 |  | -$2.10 | -$1.36 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 14 | 10 | +$0.18 | 14 | +$0.22 |  | -$0.31 | +$0.01 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 14 | 10 | -$0.20 | 14 | -$0.44 |  | -$1.44 | -$1.80 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 14 | 12 | -$0.51 | 14 | -$0.58 |  | -$3.82 | -$3.48 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 14 | 10 | -$0.07 | 14 | -$0.41 |  | -$0.95 | -$1.35 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 14 | 11 | -$0.37 | 14 | -$0.43 |  | -$1.51 | -$2.89 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 14 | 12 | -$0.36 | 14 | -$0.59 |  | -$3.15 | -$2.73 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 14 | 10 | +$0.18 | 14 | +$0.22 |  | -$0.31 | +$0.01 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 386 | 185 | -$38.93 |
| rest: favorite 70-90c | 215 | 154 | -$7.49 |
| rest: 3c under model | 377 | 176 | -$38.37 |
| rest: 15m at best bid | 137 | 68 | -$13.54 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 1643 | $7867.50 | -$507.50 | 6850 | 101c |
| pair bot: bid and 2c under | 2743 | $13446.20 | -$986.20 | 11910 | 102c |
| pair bot: tight balance | 1345 | $6784.00 | -$484.00 | 5930 | 104c |
| pair bot: all window, no balancing | 8570 | $37131.60 | -$3001.60 | 33020 | 94c |
