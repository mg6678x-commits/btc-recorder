# Paper results

Updated 2026-12-15 09:01 UTC. 531 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 12 | 12 | +$0.98 | 10 | +$0.82 |  | +$3.93 | +$3.93 |
| 15m, 3 min left, 90-95c, BTC $50+ | 9 | 9 | +$0.74 | 7 | +$0.56 |  | +$2.82 | +$2.82 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 11 | 10 | +$0.21 | 5 | -$0.45 |  | -$0.92 | -$0.28 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 34 | 23 | +$0.44 | 22 | +$0.93 |  | +$10.62 | +$7.79 |
| 5m underdog, 2 min left, 25-40c | 29 | 12 | +$11.72 | 15 | +$6.74 |  | +$17.42 | +$26.85 |
| 5m volatility gap 3 sigma, 4 min left | 8 | 7 | -$0.24 | 7 | -$0.31 |  | +$1.60 | +$1.60 |
| 15m momentum, 11 min left | 103 | 64 | -$6.16 | 80 | -$4.03 |  | -$14.16 | -$33.53 |
| 15m fade, 1 min left | 10 | 6 | +$3.48 | 7 | -$2.63 |  | +$2.30 | +$3.66 |
| 15m BTC-only model, 2 min left, 12c edge | 17 | 4 | -$4.33 | 12 | -$3.86 |  | -$1.84 | -$3.87 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 56 | 51 | +$3.14 | 42 | +$1.97 |  | +$11.66 | +$15.66 |
| 5m buy the 15c dip, sell +10% | 349 | 249 | -$52.38 | 302 | -$54.10 |  | -$144.09 | -$219.45 |
| JUMP, sell when bid beats model [Up] | 129 | 81 | -$9.00 | 84 | -$6.30 | -$21.75 | -$20.46 | -$30.94 |
| JUMP, sell when bid beats model [No] | 141 | 99 | +$8.87 | 94 | +$3.19 | +$24.34 | +$19.64 | +$32.91 |
| JUMP, sell when bid beats model [Both] | 226 | 155 | +$0.60 | 159 | -$1.34 | +$6.31 | -$13.15 | +$0.00 |
| JUMP, sell +50% / -50% [Up] | 129 | 84 | -$9.54 | 84 | -$8.57 | -$24.25 | -$21.71 | -$36.23 |
| JUMP, sell +50% / -50% [No] | 141 | 114 | +$8.92 | 94 | +$3.74 | +$29.57 | +$22.23 | +$37.41 |
| JUMP, sell +50% / -50% [Both] | 226 | 171 | +$1.90 | 159 | -$2.28 | +$9.16 | -$1.02 | +$7.29 |
| JUMP, hold to end [Up] | 129 | 94 | -$14.64 | 84 | -$8.70 | -$40.24 | -$36.75 | -$54.79 |
| JUMP, hold to end [No] | 141 | 117 | +$3.03 | 94 | -$1.41 | +$15.43 | +$15.73 | +$10.50 |
| JUMP, hold to end [Both] | 226 | 183 | -$5.36 | 159 | -$4.68 | -$11.46 | -$20.10 | -$27.75 |
| JUMP any second, sell when bid beats model [Up] | 249 | 130 | -$14.14 | 246 | -$15.97 | -$19.88 | -$38.07 | -$70.32 |
| JUMP any second, sell when bid beats model [No] | 257 | 135 | +$10.83 | 256 | +$2.29 | +$17.11 | +$12.77 | +$24.64 |
| JUMP any second, sell when bid beats model [Both] | 365 | 207 | -$2.25 | 363 | -$7.37 | +$2.39 | -$12.84 | -$15.36 |
| stream copy: lock at 92%+ | 342 | 316 | -$1.17 | 346 | -$1.77 |  | -$5.02 | -$5.80 |
| stream copy: 92%+ or call at 1:00 | 387 | 348 | -$2.32 | 386 | -$4.33 |  | -$8.58 | -$7.65 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 65 | 60 | -$0.80 | 50 | -$1.93 |  | -$6.22 | -$5.06 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 65 | 51 | +$1.62 | 50 | +$0.02 |  | +$4.83 | +$6.67 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 65 | 57 | +$1.83 | 50 | -$0.36 |  | +$7.47 | +$8.40 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 65 | 60 | -$0.22 | 50 | -$1.36 |  | -$3.59 | -$2.14 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 65 | 57 | -$0.17 | 50 | -$0.74 |  | -$0.16 | -$1.32 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 65 | 60 | +$1.58 | 50 | -$0.18 |  | +$4.70 | +$6.84 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 65 | 60 | -$0.35 | 50 | -$1.58 |  | -$4.32 | -$2.79 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 65 | 51 | +$1.62 | 50 | +$0.02 |  | +$4.83 | +$6.67 |
| SL 5m, 3 min left, fav 90-97c, no stop | 71 | 69 | +$3.09 | 61 | +$3.42 |  | +$13.63 | +$14.82 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 70 | 54 | +$1.66 | 61 | +$1.21 |  | +$4.86 | +$6.85 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 70 | 60 | +$1.86 | 61 | +$1.27 |  | +$4.26 | +$8.13 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 70 | 66 | +$1.69 | 61 | +$2.20 |  | +$9.30 | +$8.42 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 70 | 60 | +$1.56 | 61 | +$1.30 |  | +$2.94 | +$6.63 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 70 | 63 | +$1.74 | 61 | +$1.74 |  | +$5.52 | +$7.90 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 70 | 67 | +$2.30 | 61 | +$2.65 |  | +$8.96 | +$10.80 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 70 | 54 | +$1.66 | 61 | +$1.21 |  | +$4.86 | +$6.85 |
| SL 15m, 3 min left, fav 90-97c, no stop | 18 | 17 | +$0.20 | 16 | +$0.04 |  | -$0.60 | +$0.21 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 18 | 12 | -$0.08 | 16 | +$0.02 |  | -$0.57 | -$1.24 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 18 | 14 | -$0.11 | 16 | -$0.12 |  | +$0.95 | -$0.79 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 18 | 17 | +$0.31 | 16 | +$0.15 |  | -$0.04 | +$0.77 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 18 | 12 | -$0.50 | 16 | -$0.03 |  | -$1.41 | -$3.13 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 18 | 15 | -$0.24 | 16 | +$0.17 |  | +$0.22 | -$1.89 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 18 | 17 | +$0.27 | 16 | +$0.08 |  | -$0.24 | +$0.56 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 18 | 12 | -$0.08 | 16 | +$0.02 |  | -$0.57 | -$1.24 |
| SL 15m, 5 min left, fav 90-97c, no stop | 26 | 24 | -$0.21 | 26 | -$0.24 |  | -$3.36 | -$1.93 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 25 | 16 | -$0.05 | 25 | -$0.23 |  | +$0.60 | -$0.30 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 25 | 16 | -$1.05 | 25 | -$1.20 |  | -$1.21 | -$3.81 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 25 | 22 | -$0.16 | 25 | -$0.22 |  | -$3.25 | -$1.81 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 25 | 16 | -$0.31 | 25 | -$0.78 |  | +$0.01 | -$1.66 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 25 | 21 | -$0.04 | 25 | -$0.09 |  | -$1.05 | -$1.33 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 25 | 22 | -$0.06 | 25 | -$0.27 |  | -$2.80 | -$1.28 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 25 | 16 | -$0.05 | 25 | -$0.23 |  | +$0.60 | -$0.30 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 764 | 370 | -$74.99 |
| rest: favorite 70-90c | 421 | 305 | -$10.52 |
| rest: 3c under model | 746 | 352 | -$80.67 |
| rest: 15m at best bid | 266 | 132 | -$19.26 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 3154 | $15092.00 | -$1092.00 | 13110 | 101c |
| pair bot: bid and 2c under | 5318 | $26032.40 | -$1972.40 | 23050 | 102c |
| pair bot: tight balance | 2594 | $13005.20 | -$915.20 | 11420 | 103c |
| pair bot: all window, no balancing | 16564 | $71574.10 | -$6964.10 | 62950 | 95c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 10 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$6.74 | 5 | +$8.87 | 10 | -$2.12 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | +$3.74 | 40 | +$1.43 | 54 | +$2.31 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$3.42 | 34 | +$1.49 | 27 | +$1.93 | holding up |
| JUMP, sell when bid beats model [No] | +$3.19 | 40 | +$1.41 | 54 | +$1.78 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.65 | 34 | +$0.72 | 27 | +$1.93 | holding up |
| JUMP any second, sell when bid beats model [No] | +$2.29 | 121 | -$0.56 | 135 | +$2.85 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$2.20 | 34 | +$0.28 | 27 | +$1.93 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$1.97 | 22 | +$0.83 | 20 | +$1.13 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$1.74 | 34 | -$0.19 | 27 | +$1.93 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$1.30 | 34 | +$0.17 | 27 | +$1.13 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$1.27 | 34 | +$0.28 | 27 | +$0.99 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.21 | 34 | +$0.51 | 27 | +$0.70 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.21 | 34 | +$0.51 | 27 | +$0.70 | holding up |
| 5m, 4 min left, 60-75c, 04-08 UTC | +$0.93 | 12 | +$5.22 | 10 | -$4.28 | unproven: under 30 trades |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.82 | 5 | +$0.44 | 5 | +$0.38 | unproven: under 30 trades |
| 15m, 3 min left, 90-95c, BTC $50+ | +$0.56 | 3 | +$0.24 | 4 | +$0.32 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | +$0.17 | 8 | +$0.59 | 8 | -$0.42 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.15 | 8 | +$0.59 | 8 | -$0.44 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.08 | 8 | +$0.59 | 8 | -$0.51 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, no stop | +$0.04 | 8 | +$0.59 | 8 | -$0.55 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.02 | 8 | +$0.39 | 8 | -$0.37 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.02 | 8 | +$0.39 | 8 | -$0.37 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.02 | 24 | -$0.57 | 26 | +$0.58 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.02 | 24 | -$0.57 | 26 | +$0.58 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.03 | 8 | +$0.40 | 8 | -$0.43 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | -$0.09 | 14 | -$0.43 | 11 | +$0.33 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.12 | 8 | +$0.59 | 8 | -$0.71 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | -$0.18 | 24 | -$0.45 | 26 | +$0.27 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.22 | 14 | -$0.58 | 11 | +$0.36 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.23 | 14 | +$0.22 | 11 | -$0.45 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.23 | 14 | +$0.22 | 11 | -$0.45 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.24 | 14 | -$0.16 | 12 | -$0.09 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.27 | 14 | -$0.59 | 11 | +$0.31 | unproven: under 30 trades |
| 5m volatility gap 3 sigma, 4 min left | -$0.31 | 5 | -$0.57 | 2 | +$0.26 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.36 | 24 | -$0.79 | 26 | +$0.43 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.45 | 4 | +$0.57 | 1 | -$1.01 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | -$0.74 | 24 | -$0.95 | 26 | +$0.21 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.78 | 14 | -$0.41 | 11 | -$0.37 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$1.20 | 14 | -$0.44 | 11 | -$0.77 | unproven: under 30 trades |
| JUMP, sell when bid beats model [Both] | -$1.34 | 71 | +$0.74 | 88 | -$2.08 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$1.36 | 24 | -$1.12 | 26 | -$0.25 | losing |
| JUMP, hold to end [No] | -$1.41 | 40 | -$1.62 | 54 | +$0.21 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.58 | 24 | -$1.23 | 26 | -$0.34 | losing |
| stream copy: lock at 92%+ | -$1.77 | 172 | -$0.97 | 174 | -$0.80 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$1.93 | 24 | -$1.58 | 26 | -$0.35 | losing |
| near close underdog 5m | -$2.13 | 1 | -$1.06 | 1 | -$1.07 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [Both] | -$2.28 | 71 | +$1.50 | 88 | -$3.78 | losing |
| 15m fade, 1 min left | -$2.63 | 3 | -$3.17 | 4 | +$0.54 | unproven: under 30 trades |
| 15m BTC-only model, 2 min left, 12c edge | -$3.86 | 4 | +$2.91 | 8 | -$6.77 | unproven: under 30 trades |
| 15m momentum, 11 min left | -$4.03 | 41 | -$6.73 | 39 | +$2.70 | losing |
| stream copy: 92%+ or call at 1:00 | -$4.33 | 193 | -$1.12 | 193 | -$3.22 | losing |
| JUMP, hold to end [Both] | -$4.68 | 71 | -$2.54 | 88 | -$2.13 | losing |
| JUMP, sell when bid beats model [Up] | -$6.30 | 40 | -$3.34 | 44 | -$2.97 | losing |
| JUMP any second, sell when bid beats model [Both] | -$7.37 | 177 | -$0.61 | 186 | -$6.76 | losing |
| JUMP, sell +50% / -50% [Up] | -$8.57 | 40 | -$2.80 | 44 | -$5.77 | losing |
| JUMP, hold to end [Up] | -$8.70 | 40 | -$5.58 | 44 | -$3.13 | losing |
| JUMP any second, sell when bid beats model [Up] | -$15.97 | 122 | -$8.77 | 124 | -$7.20 | losing |
| 5m buy the 15c dip, sell +10% | -$54.10 | 144 | -$17.90 | 158 | -$36.20 | losing |
