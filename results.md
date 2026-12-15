# Paper results

Updated 2026-12-15 19:04 UTC. 691 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 17 | 17 | +$1.41 | 13 | +$1.07 |  | +$6.07 | +$6.07 |
| 15m, 3 min left, 90-95c, BTC $50+ | 14 | 14 | +$1.16 | 10 | +$0.82 |  | +$4.96 | +$4.96 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 14 | 13 | +$0.75 | 8 | +$0.05 |  | +$1.55 | +$2.39 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 34 | 23 | +$0.44 | 22 | +$0.93 |  | +$10.62 | +$7.79 |
| 5m underdog, 2 min left, 25-40c | 46 | 18 | +$14.57 | 24 | +$7.90 |  | +$22.23 | +$31.66 |
| 5m volatility gap 3 sigma, 4 min left | 11 | 10 | +$0.04 | 9 | -$0.08 |  | +$3.01 | +$3.01 |
| 15m momentum, 11 min left | 132 | 82 | -$6.69 | 105 | -$3.47 |  | -$12.03 | -$31.90 |
| 15m fade, 1 min left | 12 | 7 | +$2.91 | 8 | -$3.68 |  | -$1.01 | +$0.79 |
| 15m BTC-only model, 2 min left, 12c edge | 25 | 4 | -$12.48 | 18 | -$10.25 |  | -$9.99 | -$12.02 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 75 | 68 | +$4.00 | 58 | +$2.60 |  | +$13.45 | +$19.73 |
| 5m buy the 15c dip, sell +10% | 455 | 325 | -$67.24 | 394 | -$74.70 |  | -$185.34 | -$285.48 |
| JUMP, sell when bid beats model [Up] | 177 | 109 | -$13.16 | 121 | -$5.76 | -$44.35 | -$27.15 | -$50.49 |
| JUMP, sell when bid beats model [No] | 178 | 122 | +$9.92 | 119 | +$5.00 | +$27.55 | +$22.03 | +$35.19 |
| JUMP, sell when bid beats model [Both] | 302 | 201 | -$2.04 | 217 | +$1.30 | -$10.46 | -$22.73 | -$15.53 |
| JUMP, sell +50% / -50% [Up] | 177 | 116 | -$10.51 | 121 | -$8.58 | -$42.18 | -$21.69 | -$40.26 |
| JUMP, sell +50% / -50% [No] | 178 | 140 | +$8.63 | 119 | +$4.89 | +$27.32 | +$24.73 | +$34.94 |
| JUMP, sell +50% / -50% [Both] | 302 | 224 | +$2.04 | 217 | -$0.41 | -$5.17 | +$5.94 | +$7.74 |
| JUMP, hold to end [Up] | 177 | 129 | -$16.00 | 121 | -$6.05 | -$60.90 | -$43.15 | -$62.81 |
| JUMP, hold to end [No] | 178 | 147 | +$3.25 | 119 | +$0.09 | +$13.11 | +$21.28 | +$11.58 |
| JUMP, hold to end [Both] | 302 | 242 | -$4.89 | 217 | +$0.63 | -$28.41 | -$16.46 | -$28.92 |
| JUMP any second, sell when bid beats model [Up] | 336 | 172 | -$21.15 | 333 | -$23.47 | -$37.13 | -$53.52 | -$94.04 |
| JUMP any second, sell when bid beats model [No] | 335 | 168 | +$9.24 | 333 | -$1.02 | +$18.33 | +$7.79 | +$18.27 |
| JUMP any second, sell when bid beats model [Both] | 480 | 268 | -$5.37 | 478 | -$9.66 | -$0.44 | -$24.14 | -$35.19 |
| stream copy: lock at 92%+ | 440 | 403 | -$5.33 | 444 | -$6.24 |  | -$26.44 | -$27.49 |
| stream copy: 92%+ or call at 1:00 | 504 | 447 | -$8.58 | 503 | -$10.66 |  | -$35.80 | -$40.36 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 83 | 76 | -$1.41 | 65 | -$2.62 |  | -$6.54 | -$7.63 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 83 | 61 | +$1.51 | 65 | -$0.17 |  | +$5.85 | +$6.37 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 83 | 71 | +$1.84 | 65 | -$0.34 |  | +$8.42 | +$8.56 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 83 | 76 | -$0.79 | 65 | -$2.02 |  | -$3.76 | -$4.56 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 83 | 72 | +$0.40 | 65 | -$0.59 |  | +$3.84 | +$1.67 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 83 | 76 | +$1.64 | 65 | +$0.07 |  | +$5.88 | +$7.15 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 83 | 76 | -$0.95 | 65 | -$2.27 |  | -$4.64 | -$5.36 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 83 | 61 | +$1.51 | 65 | -$0.17 |  | +$5.85 | +$6.37 |
| SL 5m, 3 min left, fav 90-97c, no stop | 93 | 89 | +$2.35 | 81 | +$2.57 |  | +$8.57 | +$11.01 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 92 | 68 | +$1.47 | 81 | +$1.26 |  | +$3.42 | +$5.46 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 92 | 76 | +$1.29 | 81 | +$1.50 |  | +$2.03 | +$5.38 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 92 | 86 | +$1.11 | 81 | +$1.57 |  | +$5.06 | +$5.43 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 92 | 75 | +$0.94 | 81 | +$0.65 |  | +$0.61 | +$3.46 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 92 | 81 | +$0.87 | 81 | +$1.23 |  | +$0.37 | +$3.33 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 92 | 87 | +$1.68 | 81 | +$1.87 |  | +$4.51 | +$7.59 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 92 | 68 | +$1.47 | 81 | +$1.26 |  | +$3.42 | +$5.46 |
| SL 15m, 3 min left, fav 90-97c, no stop | 23 | 22 | +$0.62 | 19 | +$0.30 |  | +$1.54 | +$2.35 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 23 | 15 | -$0.31 | 19 | -$0.32 |  | -$1.79 | -$2.56 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 23 | 17 | -$0.45 | 19 | -$0.56 |  | -$0.49 | -$2.67 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 23 | 22 | +$0.74 | 19 | +$0.40 |  | +$2.10 | +$2.91 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 23 | 15 | -$0.61 | 19 | -$0.34 |  | -$2.05 | -$3.84 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 23 | 18 | -$0.71 | 19 | -$0.53 |  | -$1.92 | -$4.33 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 23 | 22 | +$0.70 | 19 | +$0.34 |  | +$1.90 | +$2.70 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 23 | 15 | -$0.31 | 19 | -$0.32 |  | -$1.79 | -$2.56 |
| SL 15m, 5 min left, fav 90-97c, no stop | 33 | 30 | -$0.74 | 32 | -$0.81 |  | -$6.90 | -$4.70 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 32 | 20 | -$0.13 | 31 | -$0.40 |  | -$0.28 | -$0.95 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 32 | 22 | -$0.80 | 31 | -$0.99 |  | -$0.81 | -$2.64 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 32 | 28 | -$0.50 | 31 | -$0.64 |  | -$5.81 | -$3.61 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 32 | 21 | -$0.19 | 31 | -$0.72 |  | +$0.18 | -$1.25 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 32 | 27 | +$0.14 | 31 | +$0.05 |  | -$1.02 | -$0.53 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 32 | 28 | -$0.38 | 31 | -$0.65 |  | -$5.32 | -$3.03 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 32 | 20 | -$0.13 | 31 | -$0.40 |  | -$0.28 | -$0.95 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 993 | 479 | -$94.27 |
| rest: favorite 70-90c | 546 | 389 | -$23.06 |
| rest: 3c under model | 975 | 461 | -$95.00 |
| rest: 15m at best bid | 346 | 172 | -$22.28 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 4158 | $19992.80 | -$1402.80 | 17360 | 101c |
| pair bot: bid and 2c under | 7049 | $34576.90 | -$2416.90 | 30620 | 102c |
| pair bot: tight balance | 3424 | $17168.50 | -$1148.50 | 15120 | 103c |
| pair bot: all window, no balancing | 21883 | $95140.30 | -$8850.30 | 83650 | 95c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 11 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$7.90 | 9 | +$13.04 | 15 | -$5.14 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | +$5.00 | 57 | +$0.72 | 62 | +$4.28 | holding up |
| JUMP, sell +50% / -50% [No] | +$4.89 | 57 | -$0.39 | 62 | +$5.28 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$2.60 | 29 | +$1.04 | 29 | +$1.56 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$2.57 | 44 | +$2.21 | 37 | +$0.36 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.87 | 44 | +$1.44 | 37 | +$0.43 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.57 | 44 | +$1.00 | 37 | +$0.57 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$1.50 | 44 | +$0.41 | 37 | +$1.09 | holding up |
| JUMP, sell when bid beats model [Both] | +$1.30 | 99 | +$0.47 | 118 | +$0.83 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.26 | 44 | +$0.66 | 37 | +$0.60 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.26 | 44 | +$0.66 | 37 | +$0.60 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$1.23 | 44 | +$0.53 | 37 | +$0.70 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.07 | 7 | +$0.57 | 6 | +$0.50 | unproven: under 30 trades |
| 5m, 4 min left, 60-75c, 04-08 UTC | +$0.93 | 12 | +$5.22 | 10 | -$4.28 | unproven: under 30 trades |
| 15m, 3 min left, 90-95c, BTC $50+ | +$0.82 | 4 | +$0.32 | 6 | +$0.50 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.65 | 44 | +$0.33 | 37 | +$0.32 | holding up |
| JUMP, hold to end [Both] | +$0.63 | 99 | -$5.96 | 118 | +$6.59 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.40 | 10 | +$0.72 | 9 | -$0.32 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.34 | 10 | +$0.72 | 9 | -$0.38 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, no stop | +$0.30 | 10 | +$0.72 | 9 | -$0.42 | unproven: under 30 trades |
| JUMP, hold to end [No] | +$0.09 | 57 | -$4.55 | 62 | +$4.64 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$0.07 | 34 | +$0.10 | 31 | -$0.03 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.05 | 4 | +$0.57 | 4 | -$0.51 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$0.05 | 16 | -$0.24 | 15 | +$0.29 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | -$0.08 | 5 | -$0.57 | 4 | +$0.49 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$0.17 | 34 | -$0.41 | 31 | +$0.24 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$0.17 | 34 | -$0.41 | 31 | +$0.24 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.32 | 10 | +$0.29 | 9 | -$0.61 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.32 | 10 | +$0.29 | 9 | -$0.61 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.34 | 10 | +$0.36 | 9 | -$0.70 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.34 | 34 | -$0.24 | 31 | -$0.10 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.40 | 16 | -$0.15 | 15 | -$0.25 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.40 | 16 | -$0.15 | 15 | -$0.25 | losing |
| JUMP, sell +50% / -50% [Both] | -$0.41 | 99 | -$0.06 | 118 | -$0.36 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.53 | 10 | +$0.72 | 9 | -$1.25 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.56 | 10 | +$0.72 | 9 | -$1.28 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | -$0.59 | 34 | -$0.40 | 31 | -$0.19 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.64 | 16 | -$0.39 | 15 | -$0.25 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.65 | 16 | -$0.40 | 15 | -$0.25 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.72 | 16 | -$0.66 | 15 | -$0.06 | losing |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.81 | 16 | +$0.03 | 16 | -$0.84 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$0.99 | 16 | -$0.54 | 15 | -$0.46 | losing |
| JUMP any second, sell when bid beats model [No] | -$1.02 | 167 | -$1.54 | 166 | +$0.52 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$2.02 | 34 | -$0.57 | 31 | -$1.45 | losing |
| near close underdog 5m | -$2.13 | 1 | -$1.06 | 1 | -$1.07 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.27 | 34 | -$0.69 | 31 | -$1.58 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$2.62 | 34 | -$1.03 | 31 | -$1.59 | losing |
| 15m momentum, 11 min left | -$3.47 | 54 | -$6.72 | 51 | +$3.25 | losing |
| 15m fade, 1 min left | -$3.68 | 3 | -$3.17 | 5 | -$0.51 | unproven: under 30 trades |
| JUMP, sell when bid beats model [Up] | -$5.76 | 53 | -$1.85 | 68 | -$3.91 | losing |
| JUMP, hold to end [Up] | -$6.05 | 53 | -$4.99 | 68 | -$1.06 | losing |
| stream copy: lock at 92%+ | -$6.24 | 227 | -$1.91 | 217 | -$4.33 | losing |
| JUMP, sell +50% / -50% [Up] | -$8.58 | 53 | -$1.89 | 68 | -$6.69 | losing |
| JUMP any second, sell when bid beats model [Both] | -$9.66 | 236 | -$3.47 | 242 | -$6.19 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$10.25 | 6 | +$0.79 | 12 | -$11.04 | unproven: under 30 trades |
| stream copy: 92%+ or call at 1:00 | -$10.66 | 254 | -$5.52 | 249 | -$5.15 | losing |
| JUMP any second, sell when bid beats model [Up] | -$23.47 | 160 | -$9.05 | 173 | -$14.42 | losing |
| 5m buy the 15c dip, sell +10% | -$74.70 | 193 | -$19.33 | 201 | -$55.37 | losing |
