# Paper results

Updated 2026-12-15 05:00 UTC. 464 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 12 | 12 | +$0.98 | 10 | +$0.82 |  | +$3.93 | +$3.93 |
| 15m, 3 min left, 90-95c, BTC $50+ | 9 | 9 | +$0.74 | 7 | +$0.56 |  | +$2.82 | +$2.82 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 7 | 7 | +$0.96 | 4 | +$0.57 |  | +$3.52 | +$3.52 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 23 | 17 | +$2.73 | 16 | +$2.55 |  | +$17.81 | +$16.17 |
| 5m underdog, 2 min left, 25-40c | 26 | 12 | +$14.76 | 13 | +$8.84 |  | +$20.46 | +$29.89 |
| 5m volatility gap 3 sigma, 4 min left | 8 | 7 | -$0.24 | 7 | -$0.31 |  | +$1.60 | +$1.60 |
| 15m momentum, 11 min left | 90 | 53 | -$9.21 | 70 | -$7.25 |  | -$27.63 | -$48.12 |
| 15m fade, 1 min left | 10 | 6 | +$3.48 | 7 | -$2.63 |  | +$2.30 | +$3.66 |
| 15m BTC-only model, 2 min left, 12c edge | 16 | 4 | -$3.32 | 12 | -$3.86 |  | -$0.82 | -$2.85 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 48 | 44 | +$3.20 | 38 | +$2.30 |  | +$12.68 | +$16.04 |
| 5m buy the 15c dip, sell +10% | 303 | 218 | -$41.60 | 261 | -$40.47 |  | -$115.75 | -$173.34 |
| JUMP, sell when bid beats model [Up] | 115 | 72 | -$8.62 | 75 | -$5.64 | -$19.78 | -$19.04 | -$29.50 |
| JUMP, sell when bid beats model [No] | 121 | 85 | +$7.18 | 81 | +$1.21 | +$19.33 | +$14.73 | +$27.53 |
| JUMP, sell when bid beats model [Both] | 196 | 134 | -$0.92 | 139 | -$1.81 | +$2.95 | -$15.22 | -$7.84 |
| JUMP, sell +50% / -50% [Up] | 115 | 75 | -$8.62 | 75 | -$7.84 | -$21.80 | -$18.22 | -$30.60 |
| JUMP, sell +50% / -50% [No] | 121 | 97 | +$6.90 | 81 | +$1.81 | +$23.58 | +$17.00 | +$27.99 |
| JUMP, sell +50% / -50% [Both] | 196 | 147 | +$0.42 | 139 | -$2.76 | +$5.52 | -$4.22 | +$0.47 |
| JUMP, hold to end [Up] | 115 | 84 | -$13.10 | 75 | -$8.24 | -$33.88 | -$29.67 | -$47.27 |
| JUMP, hold to end [No] | 121 | 98 | -$1.00 | 81 | -$5.07 | +$6.02 | -$5.55 | -$9.44 |
| JUMP, hold to end [Both] | 196 | 156 | -$9.02 | 139 | -$7.03 | -$16.89 | -$32.36 | -$45.43 |
| JUMP any second, sell when bid beats model [Up] | 219 | 115 | -$11.69 | 216 | -$13.02 | -$15.83 | -$30.49 | -$60.51 |
| JUMP any second, sell when bid beats model [No] | 222 | 116 | +$8.56 | 221 | +$1.28 | +$14.73 | +$7.34 | +$14.90 |
| JUMP any second, sell when bid beats model [Both] | 316 | 180 | -$1.23 | 314 | -$5.85 | +$4.29 | -$8.84 | -$10.76 |
| stream copy: lock at 92%+ | 298 | 276 | -$0.41 | 302 | -$0.83 |  | +$1.62 | -$1.79 |
| stream copy: 92%+ or call at 1:00 | 338 | 304 | -$2.05 | 338 | -$3.78 |  | -$1.03 | -$5.97 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 57 | 53 | -$0.36 | 44 | -$1.30 |  | -$3.02 | -$2.74 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 57 | 45 | +$1.34 | 44 | -$0.19 |  | +$3.93 | +$5.42 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 57 | 50 | +$1.51 | 44 | +$0.20 |  | +$6.81 | +$6.86 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 57 | 53 | +$0.23 | 44 | -$0.73 |  | -$0.39 | +$0.18 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 57 | 50 | +$0.25 | 44 | -$0.13 |  | +$2.94 | +$0.90 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 57 | 53 | +$1.65 | 44 | +$0.38 |  | +$6.02 | +$7.27 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 57 | 53 | +$0.10 | 44 | -$0.95 |  | -$1.12 | -$0.47 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 57 | 45 | +$1.34 | 44 | -$0.19 |  | +$3.93 | +$5.42 |
| SL 5m, 3 min left, fav 90-97c, no stop | 67 | 65 | +$2.79 | 57 | +$3.12 |  | +$12.14 | +$13.33 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 66 | 50 | +$1.37 | 57 | +$0.92 |  | +$3.37 | +$5.37 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 66 | 56 | +$1.56 | 57 | +$0.97 |  | +$2.77 | +$6.65 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 66 | 62 | +$1.39 | 57 | +$1.91 |  | +$7.81 | +$6.93 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 66 | 56 | +$1.27 | 57 | +$1.01 |  | +$1.46 | +$5.15 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 66 | 59 | +$1.44 | 57 | +$1.44 |  | +$4.03 | +$6.41 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 66 | 63 | +$2.00 | 57 | +$2.35 |  | +$7.48 | +$9.31 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 66 | 50 | +$1.37 | 57 | +$0.92 |  | +$3.37 | +$5.37 |
| SL 15m, 3 min left, fav 90-97c, no stop | 17 | 16 | +$0.17 | 15 | +$0.01 |  | -$0.75 | +$0.05 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 17 | 11 | -$0.11 | 15 | -$0.01 |  | -$0.63 | -$1.33 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 17 | 13 | -$0.14 | 15 | -$0.15 |  | +$0.89 | -$0.88 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 17 | 16 | +$0.28 | 15 | +$0.12 |  | -$0.19 | +$0.62 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 17 | 11 | -$0.53 | 15 | -$0.06 |  | -$1.47 | -$3.22 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 17 | 14 | -$0.27 | 15 | +$0.14 |  | +$0.13 | -$2.04 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 17 | 16 | +$0.24 | 15 | +$0.05 |  | -$0.39 | +$0.41 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 17 | 11 | -$0.11 | 15 | -$0.01 |  | -$0.63 | -$1.33 |
| SL 15m, 5 min left, fav 90-97c, no stop | 21 | 19 | -$0.62 | 21 | -$0.64 |  | -$5.25 | -$4.00 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 20 | 11 | -$0.46 | 20 | -$0.62 |  | -$1.13 | -$2.03 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 20 | 11 | -$1.47 | 20 | -$1.60 |  | -$2.94 | -$5.54 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 20 | 17 | -$0.57 | 20 | -$0.62 |  | -$4.98 | -$3.87 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 20 | 11 | -$0.73 | 20 | -$1.17 |  | -$1.72 | -$3.39 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 20 | 16 | -$0.46 | 20 | -$0.49 |  | -$2.78 | -$3.39 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 20 | 17 | -$0.47 | 20 | -$0.67 |  | -$4.53 | -$3.34 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 20 | 11 | -$0.46 | 20 | -$0.62 |  | -$1.13 | -$2.03 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 668 | 324 | -$62.98 |
| rest: favorite 70-90c | 365 | 263 | -$10.78 |
| rest: 3c under model | 652 | 308 | -$68.48 |
| rest: 15m at best bid | 233 | 116 | -$13.45 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 2744 | $13136.30 | -$986.30 | 11370 | 101c |
| pair bot: bid and 2c under | 4636 | $22719.60 | -$1789.60 | 20030 | 102c |
| pair bot: tight balance | 2262 | $11357.80 | -$797.80 | 9960 | 104c |
| pair bot: all window, no balancing | 14489 | $62608.70 | -$5958.70 | 55110 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 9 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$8.84 | 4 | +$6.21 | 9 | +$2.63 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, no stop | +$3.12 | 30 | +$1.13 | 27 | +$1.99 | holding up |
| 5m, 4 min left, 60-75c, 04-08 UTC | +$2.55 | 12 | +$5.22 | 4 | -$2.67 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.35 | 30 | +$0.36 | 27 | +$1.99 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$2.30 | 19 | +$0.41 | 19 | +$1.89 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.91 | 30 | -$0.08 | 27 | +$1.99 | watch: only one half is positive |
| JUMP, sell +50% / -50% [No] | +$1.81 | 33 | +$1.48 | 48 | +$0.32 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$1.44 | 30 | +$0.03 | 27 | +$1.41 | holding up |
| JUMP any second, sell when bid beats model [No] | +$1.28 | 104 | -$0.75 | 117 | +$2.03 | watch: only one half is positive |
| JUMP, sell when bid beats model [No] | +$1.21 | 33 | +$1.54 | 48 | -$0.33 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$1.01 | 30 | +$0.39 | 27 | +$0.62 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$0.97 | 30 | +$0.35 | 27 | +$0.62 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.92 | 30 | +$0.58 | 27 | +$0.34 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.92 | 30 | +$0.58 | 27 | +$0.34 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.82 | 4 | +$0.38 | 6 | +$0.43 | unproven: under 30 trades |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.57 | 4 | +$0.57 | 0 | +$0.00 | unproven: under 30 trades |
| 15m, 3 min left, 90-95c, BTC $50+ | +$0.56 | 2 | +$0.19 | 5 | +$0.38 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$0.38 | 21 | -$0.06 | 23 | +$0.44 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.20 | 21 | -$0.34 | 23 | +$0.54 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | +$0.14 | 7 | +$0.53 | 8 | -$0.39 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.12 | 7 | +$0.53 | 8 | -$0.41 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.05 | 7 | +$0.53 | 8 | -$0.48 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, no stop | +$0.01 | 7 | +$0.53 | 8 | -$0.52 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.01 | 7 | +$0.33 | 8 | -$0.34 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.01 | 7 | +$0.33 | 8 | -$0.34 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.06 | 7 | +$0.34 | 8 | -$0.40 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | -$0.13 | 21 | -$0.43 | 23 | +$0.29 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.15 | 7 | +$0.53 | 8 | -$0.68 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$0.19 | 21 | -$0.31 | 23 | +$0.12 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$0.19 | 21 | -$0.31 | 23 | +$0.12 | losing |
| 5m volatility gap 3 sigma, 4 min left | -$0.31 | 4 | -$0.68 | 3 | +$0.36 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | -$0.49 | 12 | -$0.20 | 8 | -$0.29 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.62 | 12 | +$0.02 | 8 | -$0.64 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.62 | 12 | +$0.22 | 8 | -$0.84 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.62 | 12 | +$0.22 | 8 | -$0.84 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.64 | 12 | -$0.30 | 9 | -$0.34 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.67 | 12 | +$0.04 | 8 | -$0.71 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$0.73 | 21 | -$0.22 | 23 | -$0.51 | losing |
| stream copy: lock at 92%+ | -$0.83 | 147 | -$0.70 | 155 | -$0.14 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.95 | 21 | -$0.34 | 23 | -$0.61 | losing |
| near close underdog 5m | -$1.06 | 1 | -$1.06 | 0 | +$0.00 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$1.17 | 12 | -$0.34 | 8 | -$0.83 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, no stop | -$1.30 | 21 | -$0.68 | 23 | -$0.62 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$1.60 | 12 | -$0.30 | 8 | -$1.30 | unproven: under 30 trades |
| JUMP, sell when bid beats model [Both] | -$1.81 | 59 | +$1.38 | 80 | -$3.19 | losing |
| 15m fade, 1 min left | -$2.63 | 2 | -$2.12 | 5 | -$0.51 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [Both] | -$2.76 | 59 | +$2.61 | 80 | -$5.37 | losing |
| stream copy: 92%+ or call at 1:00 | -$3.78 | 168 | -$0.84 | 170 | -$2.94 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$3.86 | 4 | +$2.91 | 8 | -$6.77 | unproven: under 30 trades |
| JUMP, hold to end [No] | -$5.07 | 33 | -$0.94 | 48 | -$4.13 | losing |
| JUMP, sell when bid beats model [Up] | -$5.64 | 33 | -$2.08 | 42 | -$3.56 | losing |
| JUMP any second, sell when bid beats model [Both] | -$5.85 | 153 | +$1.46 | 161 | -$7.31 | losing |
| JUMP, hold to end [Both] | -$7.03 | 59 | -$1.19 | 80 | -$5.84 | losing |
| 15m momentum, 11 min left | -$7.25 | 35 | -$6.40 | 35 | -$0.85 | losing |
| JUMP, sell +50% / -50% [Up] | -$7.84 | 33 | -$1.13 | 42 | -$6.72 | losing |
| JUMP, hold to end [Up] | -$8.24 | 33 | -$4.14 | 42 | -$4.10 | losing |
| JUMP any second, sell when bid beats model [Up] | -$13.02 | 104 | -$7.91 | 112 | -$5.11 | losing |
| 5m buy the 15c dip, sell +10% | -$40.47 | 129 | -$16.55 | 132 | -$23.92 | losing |
