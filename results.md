# Paper results

Updated 2026-12-14 20:58 UTC. 337 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 7 | 7 | +$0.56 | 6 | +$0.50 |  | +$1.84 | +$1.84 |
| 15m, 3 min left, 90-95c, BTC $50+ | 4 | 4 | +$0.32 | 3 | +$0.24 |  | +$0.73 | +$0.73 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 7 | 7 | +$0.96 | 4 | +$0.57 |  | +$3.52 | +$3.52 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 18 | 16 | +$6.36 | 12 | +$5.22 |  | +$21.44 | +$25.84 |
| 5m underdog, 2 min left, 25-40c | 21 | 11 | +$17.33 | 9 | +$13.04 |  | +$27.09 | +$38.61 |
| 5m volatility gap 3 sigma, 4 min left | 6 | 5 | -$0.47 | 5 | -$0.57 |  | +$0.44 | +$0.44 |
| 15m momentum, 11 min left | 66 | 40 | -$3.02 | 52 | -$5.74 |  | -$18.83 | -$23.38 |
| 15m fade, 1 min left | 5 | 2 | +$2.70 | 3 | -$3.17 |  | +$1.68 | +$1.68 |
| 15m BTC-only model, 2 min left, 12c edge | 9 | 2 | +$0.39 | 6 | +$0.79 |  | +$4.47 | +$3.46 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 35 | 31 | +$1.37 | 26 | +$0.67 |  | +$4.38 | +$6.91 |
| 5m buy the 15c dip, sell +10% | 218 | 166 | -$18.30 | 188 | -$19.59 |  | -$53.90 | -$75.99 |
| JUMP, sell when bid beats model [Up] | 79 | 51 | -$5.97 | 51 | -$2.02 | -$15.63 | -$10.98 | -$16.99 |
| JUMP, sell when bid beats model [No] | 85 | 58 | +$4.99 | 55 | +$0.50 | +$16.67 | +$5.32 | +$17.28 |
| JUMP, sell when bid beats model [Both] | 137 | 92 | -$1.30 | 95 | +$0.08 | +$1.89 | -$14.32 | -$8.76 |
| JUMP, sell +50% / -50% [Up] | 79 | 55 | -$3.97 | 51 | -$2.06 | -$11.43 | -$7.39 | -$11.42 |
| JUMP, sell +50% / -50% [No] | 85 | 66 | +$3.11 | 55 | -$0.61 | +$14.97 | +$5.89 | +$9.99 |
| JUMP, sell +50% / -50% [Both] | 137 | 103 | +$0.27 | 95 | -$0.45 | +$5.06 | -$3.84 | +$1.87 |
| JUMP, hold to end [Up] | 79 | 57 | -$10.67 | 51 | -$5.16 | -$33.72 | -$25.21 | -$38.14 |
| JUMP, hold to end [No] | 85 | 69 | +$0.09 | 55 | -$4.77 | +$13.80 | -$1.68 | -$4.25 |
| JUMP, hold to end [Both] | 137 | 106 | -$10.60 | 95 | -$6.35 | -$22.78 | -$39.95 | -$52.13 |
| JUMP any second, sell when bid beats model [Up] | 158 | 82 | -$9.81 | 155 | -$9.51 | -$12.58 | -$21.71 | -$50.50 |
| JUMP any second, sell when bid beats model [No] | 161 | 81 | +$3.01 | 161 | -$1.21 | +$6.77 | -$0.75 | -$6.52 |
| JUMP any second, sell when bid beats model [Both] | 230 | 130 | -$0.66 | 229 | -$3.15 | +$5.02 | -$3.86 | -$4.81 |
| stream copy: lock at 92%+ | 216 | 198 | -$2.26 | 221 | -$2.34 |  | -$11.66 | -$11.62 |
| stream copy: 92%+ or call at 1:00 | 243 | 216 | -$4.81 | 246 | -$5.56 |  | -$12.83 | -$20.11 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 43 | 40 | -$0.42 | 33 | -$1.11 |  | -$2.39 | -$2.95 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 43 | 33 | +$0.63 | 33 | -$0.49 |  | +$1.04 | +$2.03 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 43 | 37 | +$0.72 | 33 | -$0.32 |  | +$3.83 | +$3.04 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 43 | 40 | -$0.01 | 33 | -$0.65 |  | -$0.64 | -$0.91 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 43 | 37 | -$0.36 | 33 | -$0.48 |  | +$0.80 | -$2.08 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 43 | 40 | +$1.02 | 33 | +$0.02 |  | +$3.82 | +$4.24 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 43 | 40 | +$0.00 | 33 | -$0.77 |  | -$0.65 | -$0.84 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 43 | 33 | +$0.63 | 33 | -$0.49 |  | +$1.04 | +$2.03 |
| SL 5m, 3 min left, fav 90-97c, no stop | 49 | 47 | +$1.51 | 42 | +$2.03 |  | +$5.74 | +$6.93 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 48 | 35 | +$0.72 | 42 | +$0.47 |  | +$1.05 | +$2.35 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 48 | 39 | +$0.62 | 42 | +$0.23 |  | -$0.61 | +$2.04 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 48 | 44 | +$0.11 | 42 | +$0.81 |  | +$1.41 | +$0.53 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 48 | 39 | +$0.26 | 42 | +$0.14 |  | -$2.25 | +$0.22 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 48 | 41 | +$0.16 | 42 | +$0.35 |  | -$2.37 | +$0.00 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 48 | 45 | +$0.72 | 42 | +$1.26 |  | +$1.07 | +$2.90 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 48 | 35 | +$0.72 | 42 | +$0.47 |  | +$1.05 | +$2.35 |
| SL 15m, 3 min left, fav 90-97c, no stop | 10 | 10 | +$0.70 | 9 | +$0.65 |  | +$2.79 | +$2.79 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 10 | 8 | +$0.33 | 9 | +$0.22 |  | +$0.26 | +$0.78 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 10 | 10 | +$0.70 | 9 | +$0.65 |  | +$2.79 | +$2.79 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 10 | 10 | +$0.70 | 9 | +$0.65 |  | +$2.79 | +$2.79 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 10 | 8 | +$0.31 | 9 | +$0.29 |  | +$0.17 | +$0.69 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 10 | 10 | +$0.70 | 9 | +$0.65 |  | +$2.79 | +$2.79 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 10 | 10 | +$0.70 | 9 | +$0.65 |  | +$2.79 | +$2.79 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 10 | 8 | +$0.33 | 9 | +$0.22 |  | +$0.26 | +$0.78 |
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
| rest: at best bid | 482 | 233 | -$42.94 |
| rest: favorite 70-90c | 265 | 188 | -$11.13 |
| rest: 3c under model | 472 | 223 | -$44.14 |
| rest: 15m at best bid | 169 | 84 | -$14.59 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 2025 | $9676.60 | -$686.60 | 8400 | 101c |
| pair bot: bid and 2c under | 3406 | $16679.30 | -$1239.30 | 14760 | 102c |
| pair bot: tight balance | 1663 | $8341.90 | -$571.90 | 7320 | 104c |
| pair bot: all window, no balancing | 10620 | $45953.30 | -$3863.30 | 40770 | 94c |
