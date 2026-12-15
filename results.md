# Paper results

Updated 2026-12-15 23:05 UTC. 756 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 2 | 0 | -$2.04 | 2 | -$2.13 |  | -$2.04 | -$2.04 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 19 | 19 | +$1.60 | 15 | +$1.26 |  | +$7.04 | +$7.04 |
| 15m, 3 min left, 90-95c, BTC $50+ | 15 | 15 | +$1.26 | 11 | +$0.91 |  | +$5.44 | +$5.44 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 14 | 13 | +$0.75 | 8 | +$0.05 |  | +$1.55 | +$2.39 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 34 | 23 | +$0.44 | 22 | +$0.93 |  | +$10.62 | +$7.79 |
| 5m underdog, 2 min left, 25-40c | 51 | 20 | +$14.91 | 27 | +$7.52 |  | +$19.11 | +$30.23 |
| 5m volatility gap 3 sigma, 4 min left | 12 | 11 | +$0.19 | 10 | +$0.10 |  | +$3.75 | +$3.75 |
| 15m momentum, 11 min left | 146 | 92 | -$5.32 | 116 | -$2.24 |  | -$9.03 | -$29.12 |
| 15m fade, 1 min left | 12 | 7 | +$2.91 | 8 | -$3.68 |  | -$1.01 | +$0.79 |
| 15m BTC-only model, 2 min left, 12c edge | 26 | 4 | -$13.50 | 19 | -$11.31 |  | -$11.00 | -$13.04 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 82 | 72 | +$2.55 | 65 | +$0.95 |  | +$10.41 | +$13.72 |
| 5m buy the 15c dip, sell +10% | 502 | 360 | -$71.05 | 430 | -$83.86 |  | -$196.61 | -$300.16 |
| JUMP, sell when bid beats model [Up] | 189 | 118 | -$11.43 | 125 | -$5.31 | -$40.98 | -$24.40 | -$44.40 |
| JUMP, sell when bid beats model [No] | 200 | 135 | +$9.94 | 137 | +$4.06 | +$29.27 | +$21.37 | +$34.18 |
| JUMP, sell when bid beats model [Both] | 334 | 222 | -$0.02 | 239 | +$0.81 | -$5.97 | -$19.20 | -$9.58 |
| JUMP, sell +50% / -50% [Up] | 189 | 125 | -$9.44 | 125 | -$8.43 | -$39.96 | -$19.18 | -$36.09 |
| JUMP, sell +50% / -50% [No] | 200 | 156 | +$8.53 | 137 | +$3.69 | +$28.07 | +$25.49 | +$34.47 |
| JUMP, sell +50% / -50% [Both] | 334 | 248 | +$3.39 | 239 | -$1.46 | -$2.68 | +$9.98 | +$12.79 |
| JUMP, hold to end [Up] | 189 | 139 | -$14.49 | 125 | -$5.80 | -$56.80 | -$42.57 | -$56.24 |
| JUMP, hold to end [No] | 200 | 166 | +$6.03 | 137 | +$1.72 | +$18.99 | +$25.89 | +$24.77 |
| JUMP, hold to end [Both] | 334 | 270 | +$0.19 | 239 | +$2.52 | -$18.51 | -$5.92 | -$4.63 |
| JUMP any second, sell when bid beats model [Up] | 363 | 185 | -$20.40 | 360 | -$23.37 | -$40.75 | -$53.33 | -$97.31 |
| JUMP any second, sell when bid beats model [No] | 370 | 182 | +$7.79 | 368 | -$3.35 | +$15.21 | +$4.13 | +$13.24 |
| JUMP any second, sell when bid beats model [Both] | 525 | 289 | -$7.61 | 523 | -$12.81 | -$5.46 | -$32.98 | -$47.85 |
| stream copy: lock at 92%+ | 482 | 441 | -$6.14 | 485 | -$7.05 |  | -$32.25 | -$31.87 |
| stream copy: 92%+ or call at 1:00 | 553 | 488 | -$12.34 | 550 | -$15.30 |  | -$55.02 | -$59.50 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 92 | 84 | -$2.00 | 72 | -$3.41 |  | -$9.93 | -$10.65 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 92 | 67 | +$1.39 | 72 | -$0.28 |  | +$5.18 | +$5.72 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 92 | 79 | +$2.02 | 72 | -$0.44 |  | +$8.91 | +$9.42 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 92 | 84 | -$1.39 | 72 | -$2.80 |  | -$7.15 | -$7.58 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 92 | 80 | +$0.49 | 72 | -$0.65 |  | +$3.88 | +$2.08 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 92 | 84 | +$1.35 | 72 | -$0.53 |  | +$4.00 | +$5.64 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 92 | 84 | -$1.55 | 72 | -$3.05 |  | -$8.03 | -$8.38 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 92 | 67 | +$1.39 | 72 | -$0.28 |  | +$5.18 | +$5.72 |
| SL 5m, 3 min left, fav 90-97c, no stop | 99 | 93 | +$0.76 | 86 | +$0.95 |  | +$2.78 | +$2.89 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 98 | 70 | +$1.12 | 86 | +$1.16 |  | +$3.00 | +$3.96 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 98 | 80 | +$0.95 | 86 | +$1.02 |  | -$0.01 | +$3.54 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 98 | 90 | -$0.48 | 86 | -$0.05 |  | -$0.73 | -$2.69 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 98 | 79 | +$1.12 | 86 | +$0.60 |  | +$0.69 | +$4.19 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 98 | 85 | +$0.05 | 86 | +$0.23 |  | -$2.65 | -$0.96 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 98 | 91 | +$0.09 | 86 | +$0.25 |  | -$1.28 | -$0.53 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 98 | 70 | +$1.12 | 86 | +$1.16 |  | +$3.00 | +$3.96 |
| SL 15m, 3 min left, fav 90-97c, no stop | 25 | 24 | +$0.82 | 21 | +$0.48 |  | +$2.51 | +$3.32 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 25 | 17 | -$0.12 | 21 | -$0.13 |  | -$1.50 | -$1.68 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 25 | 19 | -$0.26 | 21 | -$0.37 |  | -$0.20 | -$1.79 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 25 | 24 | +$0.93 | 21 | +$0.59 |  | +$3.07 | +$3.88 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 25 | 17 | -$0.41 | 21 | -$0.15 |  | -$1.76 | -$2.97 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 25 | 20 | -$0.52 | 21 | -$0.34 |  | -$1.63 | -$3.45 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 25 | 24 | +$0.89 | 21 | +$0.52 |  | +$2.87 | +$3.67 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 25 | 17 | -$0.12 | 21 | -$0.13 |  | -$1.50 | -$1.68 |
| SL 15m, 5 min left, fav 90-97c, no stop | 37 | 34 | -$0.53 | 36 | -$0.63 |  | -$5.92 | -$3.67 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 36 | 23 | -$0.08 | 35 | -$0.39 |  | -$0.34 | -$0.76 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 36 | 25 | -$0.86 | 35 | -$1.03 |  | -$1.51 | -$2.98 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 36 | 32 | -$0.29 | 35 | -$0.46 |  | -$4.83 | -$2.57 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 36 | 24 | -$0.17 | 35 | -$0.72 |  | +$0.06 | -$1.17 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 36 | 30 | +$0.01 | 35 | -$0.16 |  | -$2.10 | -$1.24 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 36 | 32 | -$0.17 | 35 | -$0.46 |  | -$4.34 | -$1.99 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 36 | 23 | -$0.08 | 35 | -$0.39 |  | -$0.34 | -$0.76 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 1091 | 528 | -$91.02 |
| rest: favorite 70-90c | 604 | 428 | -$28.36 |
| rest: 3c under model | 1071 | 508 | -$95.14 |
| rest: 15m at best bid | 378 | 188 | -$19.99 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 4584 | $22079.40 | -$1599.40 | 19180 | 101c |
| pair bot: bid and 2c under | 7785 | $38241.20 | -$2701.20 | 33830 | 102c |
| pair bot: tight balance | 3777 | $18965.00 | -$1275.00 | 16700 | 103c |
| pair bot: all window, no balancing | 24073 | $104667.50 | -$9427.50 | 92310 | 95c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 7 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$7.52 | 11 | +$10.95 | 16 | -$3.42 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | +$4.06 | 67 | +$1.46 | 70 | +$2.61 | holding up |
| JUMP, sell +50% / -50% [No] | +$3.69 | 67 | +$1.01 | 70 | +$2.69 | holding up |
| JUMP, hold to end [Both] | +$2.52 | 114 | -$6.52 | 125 | +$9.04 | watch: only one half is positive |
| JUMP, hold to end [No] | +$1.72 | 67 | -$3.60 | 70 | +$5.32 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.26 | 8 | +$0.64 | 7 | +$0.62 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.16 | 46 | +$0.61 | 40 | +$0.55 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.16 | 46 | +$0.61 | 40 | +$0.55 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$1.02 | 46 | +$0.54 | 40 | +$0.48 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$0.95 | 33 | +$1.58 | 32 | -$0.63 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, no stop | +$0.95 | 46 | +$2.34 | 40 | -$1.39 | watch: only one half is positive |
| 5m, 4 min left, 60-75c, 04-08 UTC | +$0.93 | 12 | +$5.22 | 10 | -$4.28 | unproven: under 30 trades |
| 15m, 3 min left, 90-95c, BTC $50+ | +$0.91 | 5 | +$0.39 | 6 | +$0.52 | unproven: under 30 trades |
| JUMP, sell when bid beats model [Both] | +$0.81 | 114 | +$0.14 | 125 | +$0.67 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.60 | 46 | +$0.46 | 40 | +$0.15 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.59 | 12 | -$0.11 | 9 | +$0.69 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.52 | 12 | -$0.17 | 9 | +$0.69 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, no stop | +$0.48 | 12 | -$0.21 | 9 | +$0.69 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.25 | 46 | +$1.57 | 40 | -$1.32 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$0.23 | 46 | +$0.66 | 40 | -$0.43 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$0.10 | 7 | -$0.31 | 3 | +$0.42 | unproven: under 30 trades |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.05 | 4 | +$0.57 | 4 | -$0.51 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.05 | 46 | +$1.13 | 40 | -$1.18 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.13 | 12 | +$0.23 | 9 | -$0.36 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.13 | 12 | +$0.23 | 9 | -$0.36 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.15 | 12 | +$0.24 | 9 | -$0.39 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | -$0.16 | 16 | -$0.24 | 19 | +$0.08 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$0.28 | 36 | -$0.26 | 36 | -$0.02 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$0.28 | 36 | -$0.26 | 36 | -$0.02 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.34 | 12 | +$0.35 | 9 | -$0.70 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.37 | 12 | +$0.58 | 9 | -$0.95 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.39 | 16 | -$0.15 | 19 | -$0.24 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.39 | 16 | -$0.15 | 19 | -$0.24 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.44 | 36 | -$0.09 | 36 | -$0.35 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.46 | 16 | -$0.39 | 19 | -$0.07 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.46 | 16 | -$0.40 | 19 | -$0.06 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | -$0.53 | 36 | +$0.24 | 36 | -$0.78 | losing |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.63 | 16 | +$0.03 | 20 | -$0.66 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | -$0.65 | 36 | -$0.25 | 36 | -$0.40 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.72 | 16 | -$0.66 | 19 | -$0.06 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$1.03 | 16 | -$0.54 | 19 | -$0.49 | losing |
| JUMP, sell +50% / -50% [Both] | -$1.46 | 114 | -$0.32 | 125 | -$1.15 | losing |
| near close underdog 5m | -$2.13 | 1 | -$1.06 | 1 | -$1.07 | unproven: under 30 trades |
| 15m momentum, 11 min left | -$2.24 | 57 | -$7.30 | 59 | +$5.06 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$2.80 | 36 | -$0.43 | 36 | -$2.37 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$3.05 | 36 | -$0.54 | 36 | -$2.51 | losing |
| JUMP any second, sell when bid beats model [No] | -$3.35 | 182 | +$0.01 | 186 | -$3.36 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$3.41 | 36 | -$0.88 | 36 | -$2.52 | losing |
| 15m fade, 1 min left | -$3.68 | 4 | -$4.24 | 4 | +$0.56 | unproven: under 30 trades |
| JUMP, sell when bid beats model [Up] | -$5.31 | 61 | -$3.71 | 64 | -$1.60 | losing |
| JUMP, hold to end [Up] | -$5.80 | 61 | -$8.54 | 64 | +$2.75 | losing |
| stream copy: lock at 92%+ | -$7.05 | 249 | -$0.30 | 236 | -$6.76 | losing |
| JUMP, sell +50% / -50% [Up] | -$8.43 | 61 | -$4.71 | 64 | -$3.72 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$11.31 | 9 | -$2.41 | 10 | -$8.90 | unproven: under 30 trades |
| JUMP any second, sell when bid beats model [Both] | -$12.81 | 258 | -$3.25 | 265 | -$9.56 | losing |
| stream copy: 92%+ or call at 1:00 | -$15.30 | 278 | -$4.20 | 272 | -$11.10 | losing |
| JUMP any second, sell when bid beats model [Up] | -$23.37 | 176 | -$10.70 | 184 | -$12.66 | losing |
| 5m buy the 15c dip, sell +10% | -$83.86 | 214 | -$22.16 | 216 | -$61.70 | losing |
