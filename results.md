# Paper results

Updated 2026-12-15 11:02 UTC. 563 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 13 | 13 | +$1.08 | 10 | +$0.82 |  | +$4.41 | +$4.41 |
| 15m, 3 min left, 90-95c, BTC $50+ | 10 | 10 | +$0.83 | 7 | +$0.56 |  | +$3.30 | +$3.30 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 12 | 11 | +$0.41 | 6 | -$0.27 |  | -$0.12 | +$0.73 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 34 | 23 | +$0.44 | 22 | +$0.93 |  | +$10.62 | +$7.79 |
| 5m underdog, 2 min left, 25-40c | 34 | 13 | +$9.77 | 18 | +$6.24 |  | +$14.46 | +$23.89 |
| 5m volatility gap 3 sigma, 4 min left | 8 | 7 | -$0.24 | 7 | -$0.31 |  | +$1.60 | +$1.60 |
| 15m momentum, 11 min left | 109 | 67 | -$8.16 | 83 | -$4.38 |  | -$20.90 | -$43.60 |
| 15m fade, 1 min left | 10 | 6 | +$3.48 | 7 | -$2.63 |  | +$2.30 | +$3.66 |
| 15m BTC-only model, 2 min left, 12c edge | 20 | 4 | -$7.39 | 15 | -$7.05 |  | -$4.89 | -$6.93 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 57 | 52 | +$3.34 | 43 | +$2.15 |  | +$12.46 | +$16.66 |
| 5m buy the 15c dip, sell +10% | 370 | 263 | -$56.40 | 319 | -$57.15 |  | -$150.39 | -$234.53 |
| JUMP, sell when bid beats model [Up] | 144 | 90 | -$10.01 | 95 | -$6.75 | -$27.68 | -$19.11 | -$34.37 |
| JUMP, sell when bid beats model [No] | 146 | 101 | +$8.34 | 97 | +$3.06 | +$22.49 | +$17.61 | +$29.90 |
| JUMP, sell when bid beats model [Both] | 243 | 165 | +$0.03 | 172 | -$1.00 | +$3.00 | -$14.13 | -$2.79 |
| JUMP, sell +50% / -50% [Up] | 144 | 94 | -$9.96 | 95 | -$9.57 | -$29.29 | -$20.41 | -$37.21 |
| JUMP, sell +50% / -50% [No] | 146 | 117 | +$8.45 | 97 | +$3.70 | +$27.36 | +$19.80 | +$34.63 |
| JUMP, sell +50% / -50% [Both] | 243 | 183 | +$2.00 | 172 | -$2.41 | +$6.38 | +$2.18 | +$9.15 |
| JUMP, hold to end [Up] | 144 | 105 | -$14.92 | 95 | -$7.63 | -$45.90 | -$35.15 | -$55.46 |
| JUMP, hold to end [No] | 146 | 121 | +$2.88 | 97 | -$0.60 | +$12.97 | +$12.79 | +$9.48 |
| JUMP, hold to end [Both] | 243 | 197 | -$3.83 | 172 | -$1.77 | -$10.83 | -$12.57 | -$20.29 |
| JUMP any second, sell when bid beats model [Up] | 269 | 141 | -$14.95 | 266 | -$16.96 | -$25.24 | -$38.61 | -$70.58 |
| JUMP any second, sell when bid beats model [No] | 270 | 139 | +$9.45 | 269 | +$0.70 | +$15.55 | +$10.37 | +$19.80 |
| JUMP any second, sell when bid beats model [Both] | 389 | 219 | -$2.52 | 387 | -$7.73 | +$2.08 | -$11.60 | -$16.28 |
| stream copy: lock at 92%+ | 360 | 334 | +$0.18 | 364 | -$0.43 |  | +$1.68 | +$0.94 |
| stream copy: 92%+ or call at 1:00 | 411 | 369 | -$2.00 | 410 | -$3.90 |  | -$5.92 | -$6.35 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 70 | 65 | -$0.44 | 53 | -$1.69 |  | -$4.39 | -$3.24 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 70 | 56 | +$1.98 | 53 | +$0.26 |  | +$6.65 | +$8.49 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 70 | 62 | +$2.20 | 53 | -$0.12 |  | +$9.30 | +$10.22 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 70 | 65 | +$0.15 | 53 | -$1.12 |  | -$1.76 | -$0.32 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 70 | 62 | +$0.19 | 53 | -$0.50 |  | +$1.67 | +$0.50 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 70 | 65 | +$1.94 | 53 | +$0.06 |  | +$6.53 | +$8.66 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 70 | 65 | +$0.02 | 53 | -$1.34 |  | -$2.49 | -$0.97 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 70 | 56 | +$1.98 | 53 | +$0.26 |  | +$6.65 | +$8.49 |
| SL 5m, 3 min left, fav 90-97c, no stop | 76 | 74 | +$3.34 | 65 | +$3.68 |  | +$14.87 | +$16.07 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 75 | 57 | +$1.56 | 65 | +$1.26 |  | +$4.37 | +$6.23 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 75 | 64 | +$1.85 | 65 | +$1.53 |  | +$4.05 | +$8.04 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 75 | 71 | +$1.94 | 65 | +$2.47 |  | +$10.55 | +$9.67 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 75 | 64 | +$1.55 | 65 | +$1.57 |  | +$2.73 | +$6.54 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 75 | 67 | +$1.58 | 65 | +$2.00 |  | +$4.54 | +$7.03 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 75 | 72 | +$2.55 | 65 | +$2.91 |  | +$10.21 | +$12.04 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 75 | 57 | +$1.56 | 65 | +$1.26 |  | +$4.37 | +$6.23 |
| SL 15m, 3 min left, fav 90-97c, no stop | 19 | 18 | +$0.29 | 16 | +$0.04 |  | -$0.11 | +$0.69 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 19 | 13 | +$0.02 | 16 | +$0.02 |  | -$0.28 | -$0.85 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 19 | 15 | -$0.01 | 16 | -$0.12 |  | +$1.25 | -$0.40 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 19 | 18 | +$0.41 | 16 | +$0.15 |  | +$0.45 | +$1.25 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 19 | 13 | -$0.40 | 16 | -$0.03 |  | -$1.12 | -$2.74 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 19 | 16 | -$0.14 | 16 | +$0.17 |  | +$0.61 | -$1.40 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 19 | 18 | +$0.36 | 16 | +$0.08 |  | +$0.24 | +$1.05 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 19 | 13 | +$0.02 | 16 | +$0.02 |  | -$0.28 | -$0.85 |
| SL 15m, 5 min left, fav 90-97c, no stop | 28 | 26 | -$0.06 | 28 | -$0.10 |  | -$2.61 | -$1.18 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 27 | 17 | -$0.12 | 27 | -$0.32 |  | +$0.05 | -$0.72 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 27 | 18 | -$0.90 | 27 | -$1.06 |  | -$0.46 | -$3.06 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 27 | 24 | -$0.01 | 27 | -$0.08 |  | -$2.50 | -$1.06 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 27 | 18 | -$0.16 | 27 | -$0.63 |  | +$0.76 | -$0.92 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 27 | 23 | +$0.11 | 27 | +$0.05 |  | -$0.30 | -$0.58 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 27 | 24 | +$0.09 | 27 | -$0.13 |  | -$2.05 | -$0.53 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 27 | 17 | -$0.12 | 27 | -$0.32 |  | +$0.05 | -$0.72 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 812 | 394 | -$77.90 |
| rest: favorite 70-90c | 446 | 325 | -$8.67 |
| rest: 3c under model | 793 | 375 | -$84.36 |
| rest: 15m at best bid | 282 | 140 | -$20.24 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 3377 | $16186.40 | -$1156.40 | 14080 | 101c |
| pair bot: bid and 2c under | 5718 | $28052.60 | -$2062.60 | 24860 | 102c |
| pair bot: tight balance | 2799 | $14047.40 | -$947.40 | 12380 | 103c |
| pair bot: all window, no balancing | 17737 | $76805.50 | -$7205.50 | 67680 | 95c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 11 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$6.24 | 8 | +$10.25 | 10 | -$4.01 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | +$3.70 | 44 | +$1.18 | 53 | +$2.52 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$3.68 | 37 | +$1.68 | 28 | +$2.00 | holding up |
| JUMP, sell when bid beats model [No] | +$3.06 | 44 | +$1.09 | 53 | +$1.97 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.91 | 37 | +$0.91 | 28 | +$2.00 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$2.47 | 37 | +$0.47 | 28 | +$2.00 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$2.15 | 22 | +$0.83 | 21 | +$1.31 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$2.00 | 37 | +$0.00 | 28 | +$2.00 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$1.57 | 37 | +$0.36 | 28 | +$1.20 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$1.53 | 37 | +$0.47 | 28 | +$1.06 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.26 | 37 | +$0.47 | 28 | +$0.79 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.26 | 37 | +$0.47 | 28 | +$0.79 | holding up |
| 5m, 4 min left, 60-75c, 04-08 UTC | +$0.93 | 12 | +$5.22 | 10 | -$4.28 | unproven: under 30 trades |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.82 | 5 | +$0.44 | 5 | +$0.38 | unproven: under 30 trades |
| JUMP any second, sell when bid beats model [No] | +$0.70 | 134 | -$1.43 | 135 | +$2.12 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $50+ | +$0.56 | 3 | +$0.24 | 4 | +$0.32 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.26 | 25 | -$0.54 | 28 | +$0.80 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.26 | 25 | -$0.54 | 28 | +$0.80 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | +$0.17 | 8 | +$0.59 | 8 | -$0.42 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.15 | 8 | +$0.59 | 8 | -$0.44 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.08 | 8 | +$0.59 | 8 | -$0.51 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$0.06 | 25 | -$0.42 | 28 | +$0.48 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$0.05 | 14 | -$0.43 | 13 | +$0.48 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, no stop | +$0.04 | 8 | +$0.59 | 8 | -$0.55 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.02 | 8 | +$0.39 | 8 | -$0.37 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.02 | 8 | +$0.39 | 8 | -$0.37 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.03 | 8 | +$0.40 | 8 | -$0.43 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.08 | 14 | -$0.58 | 13 | +$0.50 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.10 | 14 | -$0.16 | 14 | +$0.06 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.12 | 8 | +$0.59 | 8 | -$0.71 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.12 | 25 | -$0.76 | 28 | +$0.64 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.13 | 14 | -$0.59 | 13 | +$0.46 | unproven: under 30 trades |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.27 | 4 | +$0.57 | 2 | -$0.83 | unproven: under 30 trades |
| 5m volatility gap 3 sigma, 4 min left | -$0.31 | 5 | -$0.57 | 2 | +$0.26 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.32 | 14 | +$0.22 | 13 | -$0.54 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.32 | 14 | +$0.22 | 13 | -$0.54 | unproven: under 30 trades |
| stream copy: lock at 92%+ | -$0.43 | 186 | -$1.78 | 178 | +$1.34 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | -$0.50 | 25 | -$0.92 | 28 | +$0.42 | losing |
| JUMP, hold to end [No] | -$0.60 | 44 | -$2.08 | 53 | +$1.48 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.63 | 14 | -$0.41 | 13 | -$0.23 | unproven: under 30 trades |
| JUMP, sell when bid beats model [Both] | -$1.00 | 76 | +$0.46 | 96 | -$1.46 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$1.06 | 14 | -$0.44 | 13 | -$0.62 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$1.12 | 25 | -$1.09 | 28 | -$0.03 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.34 | 25 | -$1.20 | 28 | -$0.13 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$1.69 | 25 | -$1.55 | 28 | -$0.14 | losing |
| JUMP, hold to end [Both] | -$1.77 | 76 | -$2.96 | 96 | +$1.20 | losing |
| near close underdog 5m | -$2.13 | 1 | -$1.06 | 1 | -$1.07 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [Both] | -$2.41 | 76 | +$1.28 | 96 | -$3.70 | losing |
| 15m fade, 1 min left | -$2.63 | 3 | -$3.17 | 4 | +$0.54 | unproven: under 30 trades |
| stream copy: 92%+ or call at 1:00 | -$3.90 | 207 | -$1.92 | 203 | -$1.98 | losing |
| 15m momentum, 11 min left | -$4.38 | 44 | -$7.24 | 39 | +$2.86 | losing |
| JUMP, sell when bid beats model [Up] | -$6.75 | 41 | -$3.30 | 54 | -$3.45 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$7.05 | 4 | +$2.91 | 11 | -$9.96 | unproven: under 30 trades |
| JUMP, hold to end [Up] | -$7.63 | 41 | -$5.54 | 54 | -$2.09 | losing |
| JUMP any second, sell when bid beats model [Both] | -$7.73 | 192 | -$2.50 | 195 | -$5.23 | losing |
| JUMP, sell +50% / -50% [Up] | -$9.57 | 41 | -$2.76 | 54 | -$6.81 | losing |
| JUMP any second, sell when bid beats model [Up] | -$16.96 | 131 | -$8.39 | 135 | -$8.57 | losing |
| 5m buy the 15c dip, sell +10% | -$57.15 | 156 | -$18.83 | 163 | -$38.32 | losing |
