# Paper results

Updated 2026-12-14 12:56 UTC. 209 windows traded. No real money.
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
| 5m, 4 min left, 85-95c, 08-12 UTC | 7 | 7 | +$0.96 | 4 | +$0.57 |  | +$3.52 | +$3.52 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 18 | 16 | +$6.36 | 12 | +$5.22 |  | +$21.44 | +$25.84 |
| 5m underdog, 2 min left, 25-40c | 8 | 4 | +$4.06 | 3 | +$4.14 |  | +$2.64 | +$4.26 |
| 5m volatility gap 3 sigma, 4 min left | 3 | 2 | -$0.72 | 2 | -$0.84 |  | -$0.60 | -$0.60 |
| 15m momentum, 11 min left | 41 | 25 | -$0.64 | 31 | -$3.66 |  | -$10.07 | -$8.54 |
| 15m fade, 1 min left | 3 | 1 | +$3.62 | 2 | -$2.12 |  | +$2.60 | +$2.60 |
| 15m BTC-only model, 2 min left, 12c edge | 5 | 2 | +$4.44 | 4 | +$2.91 |  | +$8.53 | +$7.51 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 22 | 19 | +$0.49 | 16 | -$0.02 |  | +$1.28 | +$2.65 |
| 5m buy the 15c dip, sell +10% | 134 | 103 | -$12.11 | 117 | -$15.98 |  | -$39.18 | -$54.47 |
| JUMP, sell when bid beats model [Up] | 50 | 30 | -$6.18 | 30 | -$2.15 | -$16.79 | -$10.89 | -$16.93 |
| JUMP, sell when bid beats model [No] | 46 | 32 | +$3.56 | 30 | +$1.73 | +$11.20 | +$7.12 | +$13.52 |
| JUMP, sell when bid beats model [Both] | 82 | 56 | -$1.40 | 55 | +$1.39 | -$1.64 | -$6.60 | -$5.84 |
| JUMP, sell +50% / -50% [Up] | 50 | 33 | -$3.85 | 30 | -$1.54 | -$12.04 | -$5.37 | -$9.92 |
| JUMP, sell +50% / -50% [No] | 46 | 37 | +$3.03 | 30 | +$1.46 | +$9.74 | +$11.96 | +$11.75 |
| JUMP, sell +50% / -50% [Both] | 82 | 63 | +$1.37 | 55 | +$1.77 | +$2.00 | +$4.15 | +$8.95 |
| JUMP, hold to end [Up] | 50 | 34 | -$8.76 | 30 | -$4.55 | -$28.68 | -$15.74 | -$27.77 |
| JUMP, hold to end [No] | 46 | 40 | +$3.51 | 30 | +$1.05 | +$15.22 | +$16.74 | +$14.50 |
| JUMP, hold to end [Both] | 82 | 65 | -$4.52 | 55 | -$0.60 | -$14.66 | -$16.69 | -$22.30 |
| JUMP any second, sell when bid beats model [Up] | 94 | 49 | -$6.31 | 92 | -$5.94 | -$8.53 | -$10.81 | -$28.07 |
| JUMP any second, sell when bid beats model [No] | 94 | 48 | +$1.41 | 94 | -$0.88 | +$1.71 | -$1.84 | -$5.68 |
| JUMP any second, sell when bid beats model [Both] | 138 | 85 | +$4.37 | 137 | +$2.78 | +$8.34 | +$12.27 | +$17.69 |
| stream copy: lock at 92%+ | 126 | 117 | +$0.20 | 131 | +$0.36 |  | +$0.49 | +$0.49 |
| stream copy: 92%+ or call at 1:00 | 147 | 132 | -$0.24 | 152 | +$0.21 |  | +$2.07 | +$1.80 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 26 | 25 | +$0.61 | 18 | +$0.17 |  | +$1.97 | +$2.38 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 26 | 21 | +$0.75 | 18 | +$0.38 |  | +$2.23 | +$2.92 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 26 | 23 | +$0.54 | 18 | +$0.34 |  | +$2.02 | +$2.12 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 26 | 25 | +$0.73 | 18 | +$0.29 |  | +$2.56 | +$2.96 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 26 | 23 | +$0.29 | 18 | +$0.22 |  | +$0.99 | +$0.89 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 26 | 25 | +$1.08 | 18 | +$0.70 |  | +$4.28 | +$4.68 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 26 | 25 | +$0.67 | 18 | +$0.21 |  | +$2.24 | +$2.64 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 26 | 21 | +$0.75 | 18 | +$0.38 |  | +$2.23 | +$2.92 |
| SL 5m, 3 min left, fav 90-97c, no stop | 31 | 30 | +$1.20 | 27 | +$0.92 |  | +$4.70 | +$5.44 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 30 | 24 | +$0.94 | 27 | +$0.54 |  | +$2.00 | +$3.71 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 30 | 25 | +$0.52 | 27 | +$0.13 |  | -$0.05 | +$1.84 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 30 | 27 | -$0.20 | 27 | -$0.30 |  | +$0.37 | -$0.96 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 30 | 25 | +$0.57 | 27 | +$0.17 |  | +$0.14 | +$2.07 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 30 | 25 | -$0.18 | 27 | -$0.19 |  | -$3.05 | -$1.54 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 30 | 28 | +$0.41 | 27 | +$0.15 |  | +$0.03 | +$1.41 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 30 | 24 | +$0.94 | 27 | +$0.54 |  | +$2.00 | +$3.71 |
| SL 15m, 3 min left, fav 90-97c, no stop | 7 | 7 | +$0.51 | 7 | +$0.53 |  | +$1.85 | +$1.85 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 7 | 6 | +$0.33 | 7 | +$0.33 |  | +$0.49 | +$0.82 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 7 | 7 | +$0.51 | 7 | +$0.53 |  | +$1.85 | +$1.85 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 7 | 7 | +$0.51 | 7 | +$0.53 |  | +$1.85 | +$1.85 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 7 | 6 | +$0.32 | 7 | +$0.34 |  | +$0.46 | +$0.79 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 7 | 7 | +$0.51 | 7 | +$0.53 |  | +$1.85 | +$1.85 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 7 | 7 | +$0.51 | 7 | +$0.53 |  | +$1.85 | +$1.85 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 7 | 6 | +$0.33 | 7 | +$0.33 |  | +$0.49 | +$0.82 |
| SL 15m, 5 min left, fav 90-97c, no stop | 10 | 9 | -$0.45 | 10 | -$0.50 |  | -$3.27 | -$3.08 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 10 | 8 | +$0.21 | 10 | +$0.22 |  | -$0.05 | +$0.35 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 10 | 8 | +$0.05 | 10 | -$0.14 |  | -$0.72 | -$0.31 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 10 | 9 | -$0.17 | 10 | -$0.17 |  | -$1.83 | -$1.64 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 10 | 8 | +$0.20 | 10 | -$0.11 |  | -$0.20 | +$0.20 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 10 | 9 | +$0.15 | 10 | +$0.04 |  | -$0.26 | -$0.07 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 10 | 9 | -$0.10 | 10 | -$0.16 |  | -$1.49 | -$1.31 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 10 | 8 | +$0.21 | 10 | +$0.22 |  | -$0.05 | +$0.35 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 296 | 143 | -$24.82 |
| rest: favorite 70-90c | 168 | 121 | -$4.66 |
| rest: 3c under model | 289 | 136 | -$23.48 |
| rest: 15m at best bid | 105 | 52 | -$11.43 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 1264 | $6107.20 | -$367.20 | 5320 | 101c |
| pair bot: bid and 2c under | 2114 | $10394.90 | -$714.90 | 9220 | 102c |
| pair bot: tight balance | 1039 | $5262.80 | -$362.80 | 4590 | 104c |
| pair bot: all window, no balancing | 6622 | $28862.40 | -$2742.40 | 25420 | 95c |
