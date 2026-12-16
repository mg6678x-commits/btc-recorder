# Paper results

Updated 2026-12-16 03:06 UTC. 820 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 22 | 22 | +$1.91 | 17 | +$1.48 |  | +$8.57 | +$8.57 |
| 15m, 3 min left, 90-95c, BTC $50+ | 18 | 18 | +$1.57 | 13 | +$1.13 |  | +$6.97 | +$6.97 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 14 | 13 | +$0.75 | 8 | +$0.05 |  | +$1.55 | +$2.39 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 34 | 23 | +$0.44 | 22 | +$0.93 |  | +$10.62 | +$7.79 |
| 5m underdog, 2 min left, 25-40c | 55 | 23 | +$20.78 | 30 | +$11.94 |  | +$24.64 | +$50.49 |
| 5m volatility gap 3 sigma, 4 min left | 13 | 12 | +$0.30 | 11 | +$0.22 |  | +$4.29 | +$4.29 |
| 15m momentum, 11 min left | 158 | 97 | -$7.41 | 125 | -$3.97 |  | -$13.83 | -$35.89 |
| 15m fade, 1 min left | 13 | 8 | +$2.94 | 9 | -$3.66 |  | -$0.98 | +$0.91 |
| 15m BTC-only model, 2 min left, 12c edge | 30 | 5 | -$12.81 | 22 | -$8.62 |  | -$11.33 | -$13.37 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 89 | 79 | +$3.44 | 70 | +$1.60 |  | +$14.73 | +$18.14 |
| 5m buy the 15c dip, sell +10% | 548 | 389 | -$82.15 | 473 | -$97.73 |  | -$213.93 | -$326.95 |
| JUMP, sell when bid beats model [Up] | 204 | 128 | -$11.19 | 137 | -$3.13 | -$42.52 | -$30.17 | -$45.40 |
| JUMP, sell when bid beats model [No] | 219 | 148 | +$10.07 | 150 | +$4.12 | +$29.60 | +$20.78 | +$34.24 |
| JUMP, sell when bid beats model [Both] | 364 | 243 | +$0.55 | 262 | +$3.04 | -$7.00 | -$24.96 | -$9.52 |
| JUMP, sell +50% / -50% [Up] | 204 | 136 | -$8.79 | 137 | -$8.57 | -$37.77 | -$15.75 | -$33.39 |
| JUMP, sell +50% / -50% [No] | 219 | 170 | +$8.41 | 150 | +$3.59 | +$26.75 | +$23.79 | +$33.88 |
| JUMP, sell +50% / -50% [Both] | 364 | 270 | +$2.98 | 262 | -$1.58 | -$6.08 | +$2.81 | +$9.49 |
| JUMP, hold to end [Up] | 204 | 150 | -$15.17 | 137 | -$5.05 | -$58.46 | -$52.95 | -$61.41 |
| JUMP, hold to end [No] | 219 | 182 | +$7.28 | 150 | +$3.86 | +$24.65 | +$26.73 | +$28.71 |
| JUMP, hold to end [Both] | 364 | 294 | -$0.44 | 262 | +$3.39 | -$15.34 | -$4.11 | -$7.95 |
| JUMP any second, sell when bid beats model [Up] | 391 | 201 | -$20.23 | 387 | -$23.35 | -$41.36 | -$58.05 | -$98.24 |
| JUMP any second, sell when bid beats model [No] | 401 | 198 | +$8.19 | 399 | -$4.47 | +$15.32 | +$4.22 | +$15.96 |
| JUMP any second, sell when bid beats model [Both] | 569 | 314 | -$8.30 | 566 | -$14.68 | -$6.22 | -$36.19 | -$52.43 |
| stream copy: lock at 92%+ | 524 | 479 | -$7.24 | 527 | -$8.49 |  | -$38.52 | -$37.73 |
| stream copy: 92%+ or call at 1:00 | 601 | 531 | -$12.10 | 598 | -$13.72 |  | -$51.90 | -$58.72 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 102 | 94 | -$1.17 | 81 | -$2.70 |  | -$5.75 | -$6.47 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 102 | 75 | +$1.81 | 81 | +$0.24 |  | +$5.95 | +$7.63 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 102 | 88 | +$2.55 | 81 | -$0.13 |  | +$10.92 | +$12.03 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 102 | 94 | -$0.55 | 81 | -$2.09 |  | -$2.97 | -$3.40 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 102 | 89 | +$0.93 | 81 | -$0.34 |  | +$5.46 | +$4.26 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 102 | 93 | +$1.61 | 81 | -$0.51 |  | +$4.66 | +$6.91 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 102 | 94 | -$0.71 | 81 | -$2.35 |  | -$3.85 | -$4.20 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 102 | 75 | +$1.81 | 81 | +$0.24 |  | +$5.95 | +$7.63 |
| SL 5m, 3 min left, fav 90-97c, no stop | 109 | 102 | +$0.41 | 94 | +$0.54 |  | +$0.23 | +$1.10 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 108 | 76 | +$0.89 | 94 | +$0.91 |  | +$2.23 | +$3.11 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 108 | 87 | +$0.60 | 94 | +$0.59 |  | -$1.40 | +$1.79 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 108 | 99 | -$0.56 | 94 | -$0.25 |  | -$1.96 | -$3.16 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 108 | 86 | +$0.90 | 94 | +$0.25 |  | -$0.69 | +$2.96 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 108 | 93 | -$0.13 | 94 | -$0.21 |  | -$4.07 | -$1.99 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 108 | 100 | -$0.13 | 94 | -$0.02 |  | -$3.20 | -$1.69 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 108 | 76 | +$0.89 | 94 | +$0.91 |  | +$2.23 | +$3.11 |
| SL 15m, 3 min left, fav 90-97c, no stop | 28 | 27 | +$1.12 | 23 | +$0.70 |  | +$4.04 | +$4.85 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 28 | 20 | +$0.19 | 23 | +$0.09 |  | -$0.34 | -$0.16 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 28 | 22 | +$0.05 | 23 | -$0.15 |  | +$0.97 | -$0.27 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 28 | 27 | +$1.24 | 23 | +$0.81 |  | +$4.60 | +$5.41 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 28 | 20 | -$0.11 | 23 | +$0.07 |  | -$0.60 | -$1.44 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 28 | 23 | -$0.21 | 23 | -$0.12 |  | -$0.47 | -$1.92 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 28 | 27 | +$1.20 | 23 | +$0.74 |  | +$4.40 | +$5.20 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 28 | 20 | +$0.19 | 23 | +$0.09 |  | -$0.34 | -$0.16 |
| SL 15m, 5 min left, fav 90-97c, no stop | 42 | 38 | -$1.18 | 41 | -$1.27 |  | -$10.06 | -$7.01 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 41 | 26 | -$0.09 | 40 | -$0.46 |  | -$0.48 | -$0.95 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 41 | 29 | -$0.73 | 40 | -$1.02 |  | -$1.66 | -$2.45 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 41 | 36 | -$0.94 | 40 | -$1.10 |  | -$8.98 | -$5.92 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 41 | 28 | +$0.06 | 40 | -$0.50 |  | +$0.31 | -$0.13 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 41 | 34 | -$0.24 | 40 | -$0.45 |  | -$3.74 | -$2.58 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 41 | 36 | -$0.82 | 40 | -$1.10 |  | -$8.48 | -$5.34 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 41 | 26 | -$0.09 | 40 | -$0.46 |  | -$0.48 | -$0.95 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 1182 | 571 | -$106.87 |
| rest: favorite 70-90c | 651 | 460 | -$34.07 |
| rest: 3c under model | 1160 | 549 | -$110.12 |
| rest: 15m at best bid | 410 | 204 | -$21.56 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 4946 | $23815.80 | -$1795.80 | 20640 | 101c |
| pair bot: bid and 2c under | 8358 | $41028.80 | -$2958.80 | 36230 | 102c |
| pair bot: tight balance | 4065 | $20413.10 | -$1403.10 | 17960 | 103c |
| pair bot: all window, no balancing | 25958 | $112642.30 | -$10122.30 | 99400 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 6 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$11.94 | 13 | +$8.84 | 17 | +$3.10 | holding up |
| JUMP, sell when bid beats model [No] | +$4.12 | 71 | +$0.50 | 79 | +$3.61 | holding up |
| JUMP, hold to end [No] | +$3.86 | 71 | -$4.30 | 79 | +$8.16 | watch: only one half is positive |
| JUMP, sell +50% / -50% [No] | +$3.59 | 71 | +$1.89 | 79 | +$1.70 | holding up |
| JUMP, hold to end [Both] | +$3.39 | 124 | -$4.60 | 138 | +$7.99 | watch: only one half is positive |
| JUMP, sell when bid beats model [Both] | +$3.04 | 124 | -$2.01 | 138 | +$5.05 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$1.60 | 34 | +$1.71 | 36 | -$0.11 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.48 | 10 | +$0.82 | 7 | +$0.66 | unproven: under 30 trades |
| 15m, 3 min left, 90-95c, BTC $50+ | +$1.13 | 7 | +$0.56 | 6 | +$0.57 | unproven: under 30 trades |
| 5m, 4 min left, 60-75c, 04-08 UTC | +$0.93 | 12 | +$5.22 | 10 | -$4.28 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.91 | 50 | +$0.40 | 44 | +$0.52 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.91 | 50 | +$0.40 | 44 | +$0.52 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.81 | 14 | +$0.07 | 9 | +$0.74 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.74 | 14 | +$0.00 | 9 | +$0.74 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, no stop | +$0.70 | 14 | -$0.04 | 9 | +$0.74 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$0.59 | 50 | +$0.45 | 44 | +$0.14 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$0.54 | 50 | +$2.60 | 44 | -$2.07 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.25 | 50 | +$0.49 | 44 | -$0.23 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.24 | 39 | -$0.49 | 42 | +$0.73 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.24 | 39 | -$0.49 | 42 | +$0.73 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$0.22 | 7 | -$0.31 | 4 | +$0.53 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.09 | 14 | -$0.06 | 9 | +$0.15 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.09 | 14 | -$0.06 | 9 | +$0.15 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.07 | 14 | -$0.10 | 9 | +$0.17 | unproven: under 30 trades |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.05 | 4 | +$0.57 | 4 | -$0.51 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.02 | 50 | +$1.83 | 44 | -$1.85 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.12 | 14 | +$0.09 | 9 | -$0.21 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.13 | 39 | -$0.10 | 42 | -$0.02 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.15 | 14 | -$0.20 | 9 | +$0.05 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.21 | 50 | +$0.92 | 44 | -$1.13 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.25 | 50 | +$1.39 | 44 | -$1.64 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | -$0.34 | 39 | -$0.43 | 42 | +$0.09 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | -$0.45 | 18 | -$0.07 | 22 | -$0.39 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.46 | 18 | -$0.49 | 22 | +$0.04 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.46 | 18 | -$0.49 | 22 | +$0.04 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.50 | 18 | -$1.05 | 22 | +$0.56 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | -$0.51 | 39 | +$0.08 | 42 | -$0.58 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$1.02 | 18 | -$1.33 | 22 | +$0.31 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$1.10 | 18 | -$0.22 | 22 | -$0.88 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.10 | 18 | -$0.23 | 22 | -$0.88 | losing |
| SL 15m, 5 min left, fav 90-97c, no stop | -$1.27 | 18 | +$0.20 | 23 | -$1.48 | losing |
| JUMP, sell +50% / -50% [Both] | -$1.58 | 124 | -$1.89 | 138 | +$0.31 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$2.09 | 39 | -$1.03 | 42 | -$1.06 | losing |
| near close underdog 5m | -$2.13 | 1 | -$1.06 | 1 | -$1.07 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.35 | 39 | -$1.25 | 42 | -$1.10 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$2.70 | 39 | -$1.60 | 42 | -$1.10 | losing |
| JUMP, sell when bid beats model [Up] | -$3.13 | 68 | -$5.51 | 69 | +$2.38 | losing |
| 15m fade, 1 min left | -$3.66 | 7 | -$2.63 | 2 | -$1.02 | unproven: under 30 trades |
| 15m momentum, 11 min left | -$3.97 | 62 | -$8.65 | 63 | +$4.67 | losing |
| JUMP any second, sell when bid beats model [No] | -$4.47 | 198 | -$2.26 | 201 | -$2.21 | losing |
| JUMP, hold to end [Up] | -$5.05 | 68 | -$6.95 | 69 | +$1.90 | losing |
| stream copy: lock at 92%+ | -$8.49 | 269 | -$1.07 | 258 | -$7.43 | losing |
| JUMP, sell +50% / -50% [Up] | -$8.57 | 68 | -$6.61 | 69 | -$1.96 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$8.62 | 10 | -$1.74 | 12 | -$6.87 | unproven: under 30 trades |
| stream copy: 92%+ or call at 1:00 | -$13.72 | 301 | -$5.87 | 297 | -$7.85 | losing |
| JUMP any second, sell when bid beats model [Both] | -$14.68 | 281 | -$4.65 | 285 | -$10.04 | losing |
| JUMP any second, sell when bid beats model [Up] | -$23.35 | 193 | -$11.38 | 194 | -$11.97 | losing |
| 5m buy the 15c dip, sell +10% | -$97.73 | 231 | -$27.29 | 242 | -$70.44 | losing |
