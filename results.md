# Paper results

Updated 2026-12-14 06:55 UTC. 112 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 2 | 2 | +$0.21 | 2 | +$0.20 |  | +$0.32 | +$0.32 |
| 15m, 3 min left, 90-95c, BTC $50+ | 1 | 1 | +$0.10 | 1 | +$0.09 |  | +$0.10 | +$0.10 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 13 | 12 | +$5.50 | 10 | +$4.21 |  | +$21.95 | +$21.95 |
| 5m underdog, 2 min left, 25-40c | 4 | 1 | -$0.73 | 2 | +$1.02 |  | -$1.74 | -$1.74 |
| 5m volatility gap 3 sigma, 4 min left | 1 | 0 | -$1.00 | 1 | -$1.01 |  | -$1.00 | -$1.00 |
| 15m momentum, 11 min left | 20 | 12 | -$2.22 | 12 | -$1.50 |  | -$5.83 | -$10.15 |
| 15m fade, 1 min left | 2 | 1 | +$4.64 | 1 | -$1.05 |  | +$4.64 | +$4.64 |
| 15m BTC-only model, 2 min left, 12c edge | 3 | 2 | +$6.47 | 2 | +$5.02 |  | +$10.56 | +$10.56 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 9 | 7 | -$0.37 | 8 | -$0.30 |  | -$2.32 | -$1.50 |
| 5m buy the 15c dip, sell +10% | 66 | 49 | -$7.30 | 59 | -$6.63 |  | -$16.45 | -$28.40 |
| JUMP, sell when bid beats model [Up] | 24 | 12 | -$4.85 | 11 | -$0.32 | -$11.84 | -$9.46 | -$14.91 |
| JUMP, sell when bid beats model [No] | 22 | 16 | +$1.69 | 14 | +$0.74 | +$4.43 | +$3.70 | +$6.05 |
| JUMP, sell when bid beats model [Both] | 39 | 25 | -$2.42 | 22 | +$0.87 | -$4.27 | -$4.13 | -$8.78 |
| JUMP, sell +50% / -50% [Up] | 24 | 15 | -$1.93 | 11 | +$0.52 | -$5.75 | -$2.12 | -$5.38 |
| JUMP, sell +50% / -50% [No] | 22 | 18 | +$1.60 | 14 | +$1.86 | +$4.22 | +$4.19 | +$5.90 |
| JUMP, sell +50% / -50% [Both] | 39 | 30 | +$1.26 | 22 | +$2.81 | +$2.56 | +$8.31 | +$8.91 |
| JUMP, hold to end [Up] | 24 | 14 | -$7.54 | 11 | -$1.49 | -$19.54 | -$15.45 | -$25.27 |
| JUMP, hold to end [No] | 22 | 20 | +$2.35 | 14 | +$1.50 | +$7.94 | +$8.20 | +$9.75 |
| JUMP, hold to end [Both] | 39 | 30 | -$3.08 | 22 | +$0.85 | -$8.95 | -$2.55 | -$13.39 |
| JUMP any second, sell when bid beats model [Up] | 49 | 26 | -$3.04 | 48 | -$4.69 | -$4.68 | -$5.83 | -$15.89 |
| JUMP any second, sell when bid beats model [No] | 45 | 25 | +$1.34 | 45 | -$0.11 | +$0.20 | -$1.89 | -$1.95 |
| JUMP any second, sell when bid beats model [Both] | 71 | 47 | +$4.46 | 70 | +$2.35 | +$6.26 | +$8.85 | +$15.38 |
| stream copy: lock at 92%+ | 61 | 58 | +$1.56 | 66 | +$1.80 |  | +$7.60 | +$6.78 |
| stream copy: 92%+ or call at 1:00 | 74 | 68 | +$2.79 | 79 | +$3.32 |  | +$18.15 | +$16.80 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 157 | 76 | -$15.27 |
| rest: favorite 70-90c | 86 | 66 | +$3.60 |
| rest: 3c under model | 156 | 75 | -$9.43 |
| rest: 15m at best bid | 57 | 28 | -$7.38 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 642 | $3096.50 | -$196.50 | 2670 | 101c |
| pair bot: bid and 2c under | 1067 | $5170.70 | -$390.70 | 4600 | 102c |
| pair bot: tight balance | 539 | $2702.00 | -$162.00 | 2360 | 103c |
| pair bot: all window, no balancing | 3410 | $14610.20 | -$1540.20 | 12840 | 94c |
