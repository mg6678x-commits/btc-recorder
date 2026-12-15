# Paper results

Updated 2026-12-15 15:03 UTC. 627 windows traded. No real money.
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
| 5m underdog, 2 min left, 25-40c | 41 | 14 | +$5.90 | 21 | +$3.08 |  | +$9.57 | +$19.00 |
| 5m volatility gap 3 sigma, 4 min left | 10 | 9 | -$0.01 | 9 | -$0.08 |  | +$2.76 | +$2.76 |
| 15m momentum, 11 min left | 121 | 77 | -$3.12 | 95 | +$0.56 |  | -$9.38 | -$19.76 |
| 15m fade, 1 min left | 11 | 7 | +$3.92 | 7 | -$2.63 |  | +$4.07 | +$5.88 |
| 15m BTC-only model, 2 min left, 12c edge | 22 | 4 | -$9.43 | 17 | -$9.18 |  | -$6.93 | -$8.97 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 66 | 60 | +$3.69 | 52 | +$2.47 |  | +$13.03 | +$18.31 |
| 5m buy the 15c dip, sell +10% | 415 | 296 | -$61.83 | 360 | -$68.10 |  | -$170.14 | -$261.86 |
| JUMP, sell when bid beats model [Up] | 162 | 101 | -$11.37 | 109 | -$4.98 | -$36.33 | -$22.64 | -$42.08 |
| JUMP, sell when bid beats model [No] | 163 | 112 | +$9.92 | 110 | +$5.03 | +$28.80 | +$20.16 | +$35.80 |
| JUMP, sell when bid beats model [Both] | 277 | 186 | -$0.79 | 198 | +$1.90 | -$3.46 | -$18.90 | -$8.03 |
| JUMP, sell +50% / -50% [Up] | 162 | 108 | -$8.18 | 109 | -$7.16 | -$32.90 | -$14.79 | -$29.26 |
| JUMP, sell +50% / -50% [No] | 163 | 130 | +$9.55 | 110 | +$5.40 | +$31.26 | +$24.82 | +$39.82 |
| JUMP, sell +50% / -50% [Both] | 277 | 209 | +$4.39 | 198 | +$1.20 | +$4.70 | +$11.95 | +$19.55 |
| JUMP, hold to end [Up] | 162 | 119 | -$13.45 | 109 | -$5.62 | -$54.38 | -$29.88 | -$49.26 |
| JUMP, hold to end [No] | 163 | 136 | +$5.26 | 110 | +$2.18 | +$19.66 | +$25.14 | +$21.00 |
| JUMP, hold to end [Both] | 277 | 225 | -$1.01 | 198 | +$2.20 | -$16.75 | -$1.41 | -$7.60 |
| JUMP any second, sell when bid beats model [Up] | 303 | 158 | -$17.65 | 300 | -$18.42 | -$31.19 | -$45.51 | -$82.61 |
| JUMP any second, sell when bid beats model [No] | 301 | 150 | +$7.55 | 300 | -$0.41 | +$14.07 | +$6.69 | +$16.11 |
| JUMP any second, sell when bid beats model [Both] | 434 | 243 | -$3.67 | 432 | -$6.51 | +$2.95 | -$16.59 | -$24.38 |
| stream copy: lock at 92%+ | 400 | 369 | -$2.01 | 404 | -$2.77 |  | -$7.42 | -$10.44 |
| stream copy: 92%+ or call at 1:00 | 459 | 408 | -$6.73 | 458 | -$8.73 |  | -$21.58 | -$29.73 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 74 | 67 | -$2.24 | 57 | -$3.53 |  | -$9.41 | -$11.26 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 74 | 57 | +$1.71 | 57 | -$0.17 |  | +$6.49 | +$7.61 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 74 | 63 | +$1.29 | 57 | -$0.89 |  | +$7.48 | +$6.81 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 74 | 67 | -$1.63 | 57 | -$2.92 |  | -$6.62 | -$8.18 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 74 | 63 | -$0.44 | 57 | -$1.49 |  | +$0.97 | -$1.60 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 74 | 67 | +$0.81 | 57 | -$0.83 |  | +$3.01 | +$3.52 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 74 | 67 | -$1.79 | 57 | -$3.18 |  | -$7.51 | -$8.99 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 74 | 57 | +$1.71 | 57 | -$0.17 |  | +$6.49 | +$7.61 |
| SL 5m, 3 min left, fav 90-97c, no stop | 85 | 82 | +$2.83 | 73 | +$3.10 |  | +$11.80 | +$13.44 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 84 | 63 | +$1.60 | 73 | +$1.36 |  | +$4.28 | +$6.31 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 84 | 70 | +$1.40 | 73 | +$1.61 |  | +$2.99 | +$6.08 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 84 | 79 | +$1.46 | 73 | +$1.92 |  | +$7.63 | +$7.20 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 84 | 70 | +$1.25 | 73 | +$0.97 |  | +$1.97 | +$5.21 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 84 | 75 | +$1.28 | 73 | +$1.62 |  | +$2.18 | +$5.47 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 84 | 80 | +$2.04 | 73 | +$2.32 |  | +$7.13 | +$9.41 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 84 | 63 | +$1.60 | 73 | +$1.36 |  | +$4.28 | +$6.31 |
| SL 15m, 3 min left, fav 90-97c, no stop | 23 | 22 | +$0.62 | 19 | +$0.30 |  | +$1.54 | +$2.35 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 23 | 15 | -$0.31 | 19 | -$0.32 |  | -$1.79 | -$2.56 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 23 | 17 | -$0.45 | 19 | -$0.56 |  | -$0.49 | -$2.67 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 23 | 22 | +$0.74 | 19 | +$0.40 |  | +$2.10 | +$2.91 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 23 | 15 | -$0.61 | 19 | -$0.34 |  | -$2.05 | -$3.84 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 23 | 18 | -$0.71 | 19 | -$0.53 |  | -$1.92 | -$4.33 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 23 | 22 | +$0.70 | 19 | +$0.34 |  | +$1.90 | +$2.70 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 23 | 15 | -$0.31 | 19 | -$0.32 |  | -$1.79 | -$2.56 |
| SL 15m, 5 min left, fav 90-97c, no stop | 30 | 27 | -$1.02 | 29 | -$1.10 |  | -$7.41 | -$5.98 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 29 | 18 | -$0.21 | 28 | -$0.47 |  | -$0.25 | -$1.16 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 29 | 19 | -$1.08 | 28 | -$1.28 |  | -$1.32 | -$3.92 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 29 | 25 | -$0.78 | 28 | -$0.93 |  | -$6.33 | -$4.89 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 29 | 19 | -$0.27 | 28 | -$0.83 |  | +$0.21 | -$1.46 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 29 | 24 | -$0.14 | 28 | -$0.24 |  | -$1.53 | -$1.81 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 29 | 25 | -$0.66 | 28 | -$0.94 |  | -$5.83 | -$4.31 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 29 | 18 | -$0.21 | 28 | -$0.47 |  | -$0.25 | -$1.16 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 901 | 435 | -$92.78 |
| rest: favorite 70-90c | 495 | 357 | -$14.46 |
| rest: 3c under model | 883 | 417 | -$95.81 |
| rest: 15m at best bid | 314 | 156 | -$21.01 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 3779 | $18103.00 | -$1243.00 | 15770 | 101c |
| pair bot: bid and 2c under | 6339 | $31046.60 | -$2226.60 | 27470 | 102c |
| pair bot: tight balance | 3111 | $15593.30 | -$1043.30 | 13740 | 103c |
| pair bot: all window, no balancing | 19810 | $85908.20 | -$8088.20 | 75650 | 95c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 12 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| JUMP, sell +50% / -50% [No] | +$5.40 | 53 | -$0.01 | 57 | +$5.42 | watch: only one half is positive |
| JUMP, sell when bid beats model [No] | +$5.03 | 53 | +$0.76 | 57 | +$4.26 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$3.10 | 40 | +$1.88 | 33 | +$1.21 | holding up |
| 5m underdog, 2 min left, 25-40c | +$3.08 | 8 | +$10.25 | 13 | -$7.16 | unproven: under 30 trades |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$2.47 | 24 | +$1.03 | 28 | +$1.43 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.32 | 40 | +$1.11 | 33 | +$1.21 | holding up |
| JUMP, hold to end [Both] | +$2.20 | 88 | -$3.94 | 110 | +$6.14 | watch: only one half is positive |
| JUMP, hold to end [No] | +$2.18 | 53 | -$3.81 | 57 | +$5.99 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.92 | 40 | +$0.67 | 33 | +$1.25 | holding up |
| JUMP, sell when bid beats model [Both] | +$1.90 | 88 | +$0.89 | 110 | +$1.01 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$1.62 | 40 | +$0.21 | 33 | +$1.42 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$1.61 | 40 | +$0.34 | 33 | +$1.27 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.36 | 40 | +$0.48 | 33 | +$0.88 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.36 | 40 | +$0.48 | 33 | +$0.88 | holding up |
| JUMP, sell +50% / -50% [Both] | +$1.20 | 88 | +$0.85 | 110 | +$0.35 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.07 | 6 | +$0.50 | 7 | +$0.57 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.97 | 40 | +$0.23 | 33 | +$0.74 | holding up |
| 5m, 4 min left, 60-75c, 04-08 UTC | +$0.93 | 12 | +$5.22 | 10 | -$4.28 | unproven: under 30 trades |
| 15m, 3 min left, 90-95c, BTC $50+ | +$0.82 | 3 | +$0.24 | 7 | +$0.57 | unproven: under 30 trades |
| 15m momentum, 11 min left | +$0.56 | 49 | -$5.67 | 46 | +$6.23 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.40 | 9 | +$0.65 | 10 | -$0.25 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.34 | 9 | +$0.65 | 10 | -$0.31 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, no stop | +$0.30 | 9 | +$0.65 | 10 | -$0.35 | unproven: under 30 trades |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.05 | 4 | +$0.57 | 4 | -$0.51 | unproven: under 30 trades |
| 5m volatility gap 3 sigma, 4 min left | -$0.08 | 5 | -$0.57 | 4 | +$0.49 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$0.17 | 30 | -$0.50 | 27 | +$0.33 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$0.17 | 30 | -$0.50 | 27 | +$0.33 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | -$0.24 | 16 | -$0.24 | 12 | +$0.00 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.32 | 9 | +$0.22 | 10 | -$0.54 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.32 | 9 | +$0.22 | 10 | -$0.54 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.34 | 9 | +$0.29 | 10 | -$0.63 | unproven: under 30 trades |
| JUMP any second, sell when bid beats model [No] | -$0.41 | 149 | +$0.04 | 151 | -$0.45 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.47 | 16 | -$0.15 | 12 | -$0.32 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.47 | 16 | -$0.15 | 12 | -$0.32 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.53 | 9 | +$0.65 | 10 | -$1.18 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.56 | 9 | +$0.65 | 10 | -$1.21 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | -$0.83 | 30 | -$0.14 | 27 | -$0.69 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.83 | 16 | -$0.66 | 12 | -$0.17 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.89 | 30 | -$0.48 | 27 | -$0.41 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.93 | 16 | -$0.39 | 12 | -$0.54 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.94 | 16 | -$0.40 | 12 | -$0.54 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, no stop | -$1.10 | 16 | +$0.03 | 13 | -$1.13 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$1.28 | 16 | -$0.54 | 12 | -$0.75 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | -$1.49 | 30 | -$0.64 | 27 | -$0.85 | losing |
| near close underdog 5m | -$2.13 | 1 | -$1.06 | 1 | -$1.07 | unproven: under 30 trades |
| 15m fade, 1 min left | -$2.63 | 3 | -$3.17 | 4 | +$0.54 | unproven: under 30 trades |
| stream copy: lock at 92%+ | -$2.77 | 210 | -$0.99 | 194 | -$1.78 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$2.92 | 30 | -$0.81 | 27 | -$2.11 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$3.18 | 30 | -$0.93 | 27 | -$2.25 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$3.53 | 30 | -$1.27 | 27 | -$2.26 | losing |
| JUMP, sell when bid beats model [Up] | -$4.98 | 46 | -$1.47 | 63 | -$3.51 | losing |
| JUMP, hold to end [Up] | -$5.62 | 46 | -$3.71 | 63 | -$1.90 | losing |
| JUMP any second, sell when bid beats model [Both] | -$6.51 | 214 | -$1.26 | 218 | -$5.24 | losing |
| JUMP, sell +50% / -50% [Up] | -$7.16 | 46 | -$1.36 | 63 | -$5.80 | losing |
| stream copy: 92%+ or call at 1:00 | -$8.73 | 231 | -$1.14 | 227 | -$7.59 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$9.18 | 5 | +$1.86 | 12 | -$11.04 | unproven: under 30 trades |
| JUMP any second, sell when bid beats model [Up] | -$18.42 | 146 | -$7.97 | 154 | -$10.45 | losing |
| 5m buy the 15c dip, sell +10% | -$68.10 | 175 | -$20.63 | 185 | -$47.47 | losing |
