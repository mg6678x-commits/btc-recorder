# Paper results

Updated 2026-12-14 04:54 UTC. 80 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 1 | 1 | +$0.10 | 1 | +$0.09 |  | +$0.10 | +$0.10 |
| 15m, 3 min left, 90-95c, BTC $50+ | 1 | 1 | +$0.10 | 1 | +$0.09 |  | +$0.10 | +$0.10 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 3 | 3 | +$1.56 | 3 | +$1.51 |  | +$2.79 | +$2.79 |
| 5m underdog, 2 min left, 25-40c | 3 | 1 | +$0.29 | 2 | +$1.02 |  | +$0.29 | +$0.29 |
| 5m volatility gap 3 sigma, 4 min left | 1 | 0 | -$1.00 | 1 | -$1.01 |  | -$1.00 | -$1.00 |
| 15m momentum, 11 min left | 14 | 9 | -$1.01 | 8 | -$0.75 |  | -$3.97 | -$4.05 |
| 15m fade, 1 min left | 1 | 0 | -$1.01 | 1 | -$1.05 |  | -$1.01 | -$1.01 |
| 15m BTC-only model, 2 min left, 12c edge | 1 | 1 | +$1.37 | 0 | +$0.00 |  | +$1.37 | +$1.37 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 7 | 5 | -$0.69 | 6 | -$0.59 |  | -$3.15 | -$2.98 |
| 5m buy the 15c dip, sell +10% | 46 | 31 | -$8.63 | 43 | -$6.27 |  | -$20.28 | -$34.67 |
| JUMP, sell when bid beats model [Up] | 14 | 8 | -$1.91 | 7 | -$0.04 | -$4.20 | -$3.18 | -$3.60 |
| JUMP, sell when bid beats model [No] | 17 | 13 | +$1.75 | 11 | +$0.43 | +$6.22 | +$4.21 | +$6.54 |
| JUMP, sell when bid beats model [Both] | 27 | 19 | +$0.35 | 15 | +$0.83 | +$2.94 | +$3.01 | +$1.61 |
| JUMP, sell +50% / -50% [Up] | 14 | 10 | -$0.46 | 7 | +$0.39 | -$2.49 | -$1.26 | -$1.03 |
| JUMP, sell +50% / -50% [No] | 17 | 15 | +$2.15 | 11 | +$1.55 | +$6.61 | +$6.16 | +$8.86 |
| JUMP, sell +50% / -50% [Both] | 27 | 23 | +$2.56 | 15 | +$2.36 | +$5.39 | +$9.11 | +$12.35 |
| JUMP, hold to end [Up] | 14 | 9 | -$3.66 | 7 | -$1.12 | -$8.18 | -$5.63 | -$6.64 |
| JUMP, hold to end [No] | 17 | 16 | +$2.50 | 11 | +$1.19 | +$6.97 | +$10.56 | +$10.56 |
| JUMP, hold to end [Both] | 27 | 23 | +$0.62 | 15 | +$0.91 | +$1.97 | +$8.91 | +$4.32 |
| JUMP any second, sell when bid beats model [Up] | 33 | 18 | -$0.85 | 32 | -$2.54 | -$1.95 | -$0.93 | -$5.94 |
| JUMP any second, sell when bid beats model [No] | 32 | 18 | +$0.78 | 32 | -$0.53 | +$0.23 | -$0.85 | -$2.75 |
| JUMP any second, sell when bid beats model [Both] | 50 | 34 | +$4.55 | 49 | +$2.60 | +$6.33 | +$7.60 | +$15.25 |
| stream copy: lock at 92%+ | 42 | 41 | +$2.22 | 47 | +$2.52 |  | +$9.61 | +$10.23 |
| stream copy: 92%+ or call at 1:00 | 50 | 47 | +$3.34 | 55 | +$3.95 |  | +$20.70 | +$19.76 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 108 | 52 | -$5.59 |
| rest: favorite 70-90c | 57 | 43 | +$1.74 |
| rest: 3c under model | 107 | 51 | -$2.40 |
| rest: 15m at best bid | 41 | 20 | -$4.25 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 426 | $2032.60 | -$162.60 | 1750 | 100c |
| pair bot: bid and 2c under | 732 | $3507.90 | -$307.90 | 3120 | 102c |
| pair bot: tight balance | 363 | $1805.00 | -$125.00 | 1570 | 103c |
| pair bot: all window, no balancing | 2298 | $9667.30 | -$1247.30 | 8330 | 94c |
