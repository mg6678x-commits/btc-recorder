# Paper results

Updated 2026-12-14 10:56 UTC. 177 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 4 | 4 | +$0.38 | 4 | +$0.38 |  | +$0.90 | +$0.90 |
| 15m, 3 min left, 90-95c, BTC $50+ | 2 | 2 | +$0.19 | 2 | +$0.19 |  | +$0.29 | +$0.29 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 5 | 5 | +$0.62 | 2 | +$0.23 |  | +$1.86 | +$1.86 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 18 | 16 | +$6.36 | 12 | +$5.22 |  | +$21.44 | +$25.84 |
| 5m underdog, 2 min left, 25-40c | 6 | 3 | +$3.45 | 3 | +$4.14 |  | +$4.05 | +$4.05 |
| 5m volatility gap 3 sigma, 4 min left | 3 | 2 | -$0.72 | 2 | -$0.84 |  | -$0.60 | -$0.60 |
| 15m momentum, 11 min left | 34 | 21 | +$0.97 | 24 | -$1.88 |  | -$5.93 | -$1.18 |
| 15m fade, 1 min left | 2 | 1 | +$4.64 | 1 | -$1.05 |  | +$4.64 | +$4.64 |
| 15m BTC-only model, 2 min left, 12c edge | 4 | 2 | +$5.46 | 3 | +$3.96 |  | +$9.54 | +$8.53 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 19 | 17 | +$0.86 | 13 | +$0.33 |  | +$3.69 | +$4.66 |
| 5m buy the 15c dip, sell +10% | 112 | 84 | -$12.65 | 98 | -$14.33 |  | -$37.26 | -$56.54 |
| JUMP, sell when bid beats model [Up] | 41 | 24 | -$5.49 | 23 | -$1.57 | -$17.91 | -$11.31 | -$14.74 |
| JUMP, sell when bid beats model [No] | 41 | 30 | +$4.08 | 25 | +$2.32 | +$11.39 | +$8.27 | +$16.56 |
| JUMP, sell when bid beats model [Both] | 70 | 48 | -$1.23 | 44 | +$1.91 | -$5.15 | -$6.64 | -$5.24 |
| JUMP, sell +50% / -50% [Up] | 41 | 27 | -$3.06 | 23 | -$0.86 | -$13.05 | -$5.27 | -$7.20 |
| JUMP, sell +50% / -50% [No] | 41 | 34 | +$3.40 | 25 | +$1.91 | +$9.95 | +$12.47 | +$14.10 |
| JUMP, sell +50% / -50% [Both] | 70 | 54 | +$1.40 | 44 | +$2.27 | -$1.65 | +$3.17 | +$9.03 |
| JUMP, hold to end [Up] | 41 | 26 | -$10.51 | 23 | -$4.30 | -$34.40 | -$23.39 | -$36.35 |
| JUMP, hold to end [No] | 41 | 37 | +$4.79 | 25 | +$2.27 | +$17.19 | +$18.60 | +$20.92 |
| JUMP, hold to end [Both] | 70 | 55 | -$4.37 | 44 | -$0.15 | -$18.19 | -$15.62 | -$21.55 |
| JUMP any second, sell when bid beats model [Up] | 78 | 39 | -$5.85 | 76 | -$5.78 | -$9.11 | -$8.78 | -$24.87 |
| JUMP any second, sell when bid beats model [No] | 79 | 41 | +$1.36 | 79 | +$0.13 | +$0.60 | -$1.11 | -$3.72 |
| JUMP any second, sell when bid beats model [Both] | 116 | 72 | +$4.51 | 115 | +$3.22 | +$6.89 | +$13.58 | +$20.87 |
| stream copy: lock at 92%+ | 104 | 98 | +$1.82 | 109 | +$2.11 |  | +$6.03 | +$7.87 |
| stream copy: 92%+ or call at 1:00 | 123 | 112 | +$1.95 | 128 | +$2.53 |  | +$11.25 | +$12.10 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 22 | 22 | +$1.46 | 14 | +$1.03 |  | +$6.67 | +$6.67 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 22 | 19 | +$0.89 | 14 | +$0.55 |  | +$2.75 | +$3.59 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 22 | 21 | +$1.21 | 14 | +$1.03 |  | +$4.78 | +$5.35 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 22 | 22 | +$1.46 | 14 | +$1.03 |  | +$6.67 | +$6.67 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 22 | 21 | +$1.18 | 14 | +$1.03 |  | +$4.63 | +$5.19 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 22 | 22 | +$1.46 | 14 | +$1.03 |  | +$6.67 | +$6.67 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 22 | 22 | +$1.46 | 14 | +$1.03 |  | +$6.67 | +$6.67 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 22 | 19 | +$0.89 | 14 | +$0.55 |  | +$2.75 | +$3.59 |
| SL 5m, 3 min left, fav 90-97c, no stop | 24 | 24 | +$1.74 | 21 | +$1.57 |  | +$8.26 | +$8.26 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 23 | 19 | +$0.85 | 21 | +$0.70 |  | +$1.91 | +$3.41 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 23 | 20 | +$0.67 | 21 | +$0.40 |  | +$0.58 | +$2.61 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 23 | 22 | +$1.11 | 21 | +$1.05 |  | +$4.41 | +$5.05 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 23 | 20 | +$0.74 | 21 | +$0.52 |  | +$0.93 | +$2.96 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 23 | 20 | +$0.28 | 21 | +$0.23 |  | -$1.35 | +$0.68 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 23 | 22 | +$0.91 | 21 | +$0.72 |  | +$3.39 | +$4.03 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 23 | 19 | +$0.85 | 21 | +$0.70 |  | +$1.91 | +$3.41 |
| SL 15m, 3 min left, fav 90-97c, no stop | 6 | 6 | +$0.46 | 6 | +$0.47 |  | +$1.59 | +$1.59 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 6 | 5 | +$0.28 | 6 | +$0.27 |  | +$0.29 | +$0.57 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 6 | 6 | +$0.46 | 6 | +$0.47 |  | +$1.59 | +$1.59 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 6 | 6 | +$0.46 | 6 | +$0.47 |  | +$1.59 | +$1.59 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 6 | 5 | +$0.27 | 6 | +$0.28 |  | +$0.25 | +$0.53 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 6 | 6 | +$0.46 | 6 | +$0.47 |  | +$1.59 | +$1.59 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 6 | 6 | +$0.46 | 6 | +$0.47 |  | +$1.59 | +$1.59 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 6 | 5 | +$0.28 | 6 | +$0.27 |  | +$0.29 | +$0.57 |
| SL 15m, 5 min left, fav 90-97c, no stop | 8 | 8 | +$0.49 | 8 | +$0.46 |  | +$1.68 | +$1.68 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 8 | 7 | +$0.27 | 8 | +$0.30 |  | +$0.53 | +$0.75 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 8 | 7 | +$0.22 | 8 | +$0.23 |  | +$0.38 | +$0.60 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 8 | 8 | +$0.49 | 8 | +$0.46 |  | +$1.68 | +$1.68 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 8 | 7 | +$0.34 | 8 | +$0.23 |  | +$0.72 | +$0.94 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 8 | 8 | +$0.49 | 8 | +$0.46 |  | +$1.68 | +$1.68 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 8 | 8 | +$0.49 | 8 | +$0.46 |  | +$1.68 | +$1.68 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 8 | 7 | +$0.27 | 8 | +$0.30 |  | +$0.53 | +$0.75 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 250 | 121 | -$18.91 |
| rest: favorite 70-90c | 143 | 103 | -$3.87 |
| rest: 3c under model | 244 | 115 | -$18.19 |
| rest: 15m at best bid | 89 | 44 | -$8.67 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 1050 | $5061.50 | -$321.50 | 4400 | 101c |
| pair bot: bid and 2c under | 1733 | $8463.70 | -$633.70 | 7510 | 102c |
| pair bot: tight balance | 862 | $4346.10 | -$306.10 | 3800 | 104c |
| pair bot: all window, no balancing | 5558 | $24204.10 | -$2514.10 | 21230 | 95c |
