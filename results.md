# Paper results

Updated 2026-12-14 18:58 UTC. 305 windows traded. No real money.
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
| 5m underdog, 2 min left, 25-40c | 15 | 8 | +$12.89 | 8 | +$10.25 |  | +$15.59 | +$32.19 |
| 5m volatility gap 3 sigma, 4 min left | 6 | 5 | -$0.47 | 5 | -$0.57 |  | +$0.44 | +$0.44 |
| 15m momentum, 11 min left | 59 | 35 | -$4.93 | 46 | -$6.42 |  | -$20.93 | -$31.37 |
| 15m fade, 1 min left | 4 | 1 | +$2.60 | 3 | -$3.17 |  | +$1.58 | +$1.58 |
| 15m BTC-only model, 2 min left, 12c edge | 7 | 2 | +$2.42 | 4 | +$2.91 |  | +$6.51 | +$5.49 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 32 | 29 | +$1.81 | 23 | +$0.95 |  | +$7.21 | +$9.25 |
| 5m buy the 15c dip, sell +10% | 196 | 145 | -$22.67 | 168 | -$22.48 |  | -$73.04 | -$97.67 |
| JUMP, sell when bid beats model [Up] | 72 | 46 | -$5.90 | 45 | -$1.54 | -$14.98 | -$10.06 | -$16.10 |
| JUMP, sell when bid beats model [No] | 75 | 51 | +$4.37 | 50 | +$0.99 | +$14.34 | +$4.78 | +$14.54 |
| JUMP, sell when bid beats model [Both] | 122 | 82 | -$0.96 | 84 | +$1.05 | +$1.98 | -$10.70 | -$6.82 |
| JUMP, sell +50% / -50% [Up] | 72 | 50 | -$3.84 | 45 | -$1.43 | -$10.67 | -$6.18 | -$10.24 |
| JUMP, sell +50% / -50% [No] | 75 | 58 | +$3.10 | 50 | +$0.81 | +$12.76 | +$7.95 | +$10.18 |
| JUMP, sell +50% / -50% [Both] | 122 | 92 | +$1.21 | 84 | +$1.60 | +$5.22 | +$0.55 | +$6.35 |
| JUMP, hold to end [Up] | 72 | 52 | -$9.59 | 45 | -$3.78 | -$30.11 | -$20.64 | -$32.18 |
| JUMP, hold to end [No] | 75 | 61 | +$0.59 | 50 | -$2.99 | +$12.00 | +$2.97 | -$1.54 |
| JUMP, hold to end [Both] | 122 | 95 | -$8.12 | 84 | -$3.19 | -$19.18 | -$30.65 | -$40.42 |
| JUMP any second, sell when bid beats model [Up] | 142 | 75 | -$6.95 | 140 | -$7.23 | -$8.81 | -$16.12 | -$37.68 |
| JUMP any second, sell when bid beats model [No] | 142 | 74 | +$2.45 | 142 | -$0.79 | +$5.62 | -$2.58 | -$8.25 |
| JUMP any second, sell when bid beats model [Both] | 206 | 120 | +$0.97 | 205 | -$1.59 | +$6.29 | +$0.71 | +$1.23 |
| stream copy: lock at 92%+ | 196 | 181 | -$0.60 | 201 | -$0.59 |  | -$2.20 | -$3.03 |
| stream copy: 92%+ or call at 1:00 | 219 | 198 | -$0.42 | 222 | -$0.74 |  | +$1.02 | +$1.36 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 39 | 36 | -$0.71 | 30 | -$1.27 |  | -$3.82 | -$4.38 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 39 | 30 | +$0.56 | 30 | -$0.50 |  | +$1.13 | +$1.80 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 39 | 33 | +$0.44 | 30 | -$0.48 |  | +$2.41 | +$1.62 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 39 | 36 | -$0.30 | 30 | -$0.81 |  | -$2.07 | -$2.34 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 39 | 33 | -$0.65 | 30 | -$0.64 |  | -$0.62 | -$3.50 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 39 | 36 | +$0.73 | 30 | -$0.14 |  | +$2.40 | +$2.82 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 39 | 36 | -$0.28 | 30 | -$0.93 |  | -$2.07 | -$2.26 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 39 | 30 | +$0.56 | 30 | -$0.50 |  | +$1.13 | +$1.80 |
| SL 5m, 3 min left, fav 90-97c, no stop | 44 | 42 | +$1.18 | 37 | +$1.68 |  | +$4.17 | +$5.30 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 43 | 32 | +$0.75 | 37 | +$0.47 |  | +$1.50 | +$2.65 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 43 | 36 | +$0.89 | 37 | +$0.47 |  | +$0.71 | +$3.52 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 43 | 39 | -$0.22 | 37 | +$0.47 |  | -$0.16 | -$1.10 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 43 | 36 | +$0.49 | 37 | +$0.36 |  | -$1.10 | +$1.53 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 43 | 36 | -$0.16 | 37 | +$0.00 |  | -$3.94 | -$1.63 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 43 | 40 | +$0.39 | 37 | +$0.91 |  | -$0.50 | +$1.27 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 43 | 32 | +$0.75 | 37 | +$0.47 |  | +$1.50 | +$2.65 |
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
| rest: at best bid | 434 | 209 | -$42.95 |
| rest: favorite 70-90c | 241 | 174 | -$5.88 |
| rest: 3c under model | 424 | 199 | -$42.96 |
| rest: 15m at best bid | 153 | 76 | -$13.28 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 1828 | $8734.10 | -$614.10 | 7580 | 101c |
| pair bot: bid and 2c under | 3042 | $14879.80 | -$1119.80 | 13160 | 102c |
| pair bot: tight balance | 1497 | $7519.20 | -$539.20 | 6590 | 104c |
| pair bot: all window, no balancing | 9553 | $41257.90 | -$3317.90 | 36690 | 94c |
