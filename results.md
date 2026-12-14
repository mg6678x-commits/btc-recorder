# Paper results

Updated 2026-12-14 02:54 UTC. 47 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 1 | 1 | +$0.10 | 1 | +$0.09 |  | +$0.10 | +$0.10 |
| 15m, 3 min left, 90-95c, BTC $50+ | 1 | 1 | +$0.10 | 1 | +$0.09 |  | +$0.10 | +$0.10 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m underdog, 2 min left, 25-40c | 2 | 0 | -$2.03 | 1 | -$1.05 |  | -$2.03 | -$2.03 |
| 5m volatility gap 3 sigma, 4 min left | 1 | 0 | -$1.00 | 1 | -$1.01 |  | -$1.00 | -$1.00 |
| 15m momentum, 11 min left | 8 | 5 | -$0.92 | 5 | -$0.41 |  | -$2.27 | -$2.27 |
| 15m fade, 1 min left | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m BTC-only model, 2 min left, 12c edge | 1 | 1 | +$1.37 | 0 | +$0.00 |  | +$1.37 | +$1.37 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 2 | 1 | -$0.61 | 2 | -$0.56 |  | -$1.36 | -$1.36 |
| 5m buy the 15c dip, sell +10% | 24 | 15 | -$5.43 | 24 | -$2.19 |  | -$10.55 | -$19.38 |
| JUMP, sell when bid beats model [Up] | 7 | 3 | -$1.81 | 3 | -$0.91 | -$4.22 | -$3.67 | -$4.08 |
| JUMP, sell when bid beats model [No] | 6 | 6 | +$0.99 | 4 | +$0.30 | +$2.85 | +$3.04 | +$3.04 |
| JUMP, sell when bid beats model [Both] | 11 | 7 | -$1.05 | 5 | -$0.81 | -$2.22 | -$3.16 | -$5.09 |
| JUMP, sell +50% / -50% [Up] | 7 | 4 | -$0.94 | 3 | -$0.49 | -$3.09 | -$3.10 | -$3.16 |
| JUMP, sell +50% / -50% [No] | 6 | 6 | +$0.98 | 4 | +$0.30 | +$2.82 | +$3.01 | +$3.01 |
| JUMP, sell +50% / -50% [Both] | 11 | 8 | -$0.19 | 5 | -$0.39 | -$1.12 | -$2.02 | -$1.17 |
| JUMP, hold to end [Up] | 7 | 3 | -$3.65 | 3 | -$1.99 | -$7.30 | -$6.47 | -$7.49 |
| JUMP, hold to end [No] | 6 | 6 | +$0.99 | 4 | +$0.30 | +$2.85 | +$3.04 | +$3.04 |
| JUMP, hold to end [Both] | 11 | 7 | -$2.89 | 5 | -$1.89 | -$5.30 | -$7.26 | -$12.83 |
| JUMP any second, sell when bid beats model [Up] | 17 | 10 | +$1.06 | 16 | -$0.86 | +$0.59 | +$2.16 | +$1.98 |
| JUMP any second, sell when bid beats model [No] | 15 | 10 | +$0.49 | 15 | -$0.03 | -$0.76 | -$0.22 | +$0.53 |
| JUMP any second, sell when bid beats model [Both] | 26 | 19 | +$3.18 | 25 | +$1.31 | +$3.82 | +$5.73 | +$12.29 |
| stream copy: lock at 92%+ | 20 | 19 | +$0.44 | 25 | +$0.79 |  | +$0.70 | +$1.32 |
| stream copy: 92%+ or call at 1:00 | 25 | 22 | +$0.09 | 30 | +$0.87 |  | +$4.45 | +$3.52 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 60 | 29 | -$3.32 |
| rest: favorite 70-90c | 29 | 22 | +$0.86 |
| rest: 3c under model | 60 | 29 | -$2.07 |
| rest: 15m at best bid | 25 | 12 | -$2.77 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 228 | $1106.50 | -$96.50 | 950 | 102c |
| pair bot: bid and 2c under | 372 | $1813.90 | -$143.90 | 1600 | 102c |
| pair bot: tight balance | 201 | $1010.60 | -$70.60 | 870 | 103c |
| pair bot: all window, no balancing | 1219 | $5129.80 | -$549.80 | 4570 | 93c |
