# Paper results

Updated 2026-12-15 13:02 UTC. 595 windows traded. No real money.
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
| 5m underdog, 2 min left, 25-40c | 38 | 14 | +$8.94 | 19 | +$5.19 |  | +$13.63 | +$23.06 |
| 5m volatility gap 3 sigma, 4 min left | 8 | 7 | -$0.24 | 7 | -$0.31 |  | +$1.60 | +$1.60 |
| 15m momentum, 11 min left | 114 | 72 | -$5.33 | 88 | -$1.52 |  | -$11.66 | -$29.62 |
| 15m fade, 1 min left | 10 | 6 | +$3.48 | 7 | -$2.63 |  | +$2.30 | +$3.66 |
| 15m BTC-only model, 2 min left, 12c edge | 21 | 4 | -$8.41 | 16 | -$8.12 |  | -$5.91 | -$7.95 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 60 | 55 | +$3.76 | 46 | +$2.57 |  | +$14.55 | +$18.75 |
| 5m buy the 15c dip, sell +10% | 392 | 279 | -$59.11 | 339 | -$60.59 |  | -$159.03 | -$247.53 |
| JUMP, sell when bid beats model [Up] | 156 | 98 | -$10.67 | 104 | -$4.18 | -$33.59 | -$21.01 | -$38.28 |
| JUMP, sell when bid beats model [No] | 153 | 106 | +$9.34 | 102 | +$4.68 | +$26.61 | +$20.69 | +$33.90 |
| JUMP, sell when bid beats model [Both] | 262 | 178 | +$0.36 | 186 | +$3.19 | +$1.21 | -$16.47 | -$2.85 |
| JUMP, sell +50% / -50% [Up] | 156 | 104 | -$8.37 | 104 | -$7.14 | -$31.43 | -$14.36 | -$29.49 |
| JUMP, sell +50% / -50% [No] | 153 | 122 | +$9.14 | 102 | +$4.72 | +$30.62 | +$22.98 | +$38.14 |
| JUMP, sell +50% / -50% [Both] | 262 | 198 | +$4.28 | 186 | +$1.03 | +$7.50 | +$12.36 | +$20.09 |
| JUMP, hold to end [Up] | 156 | 115 | -$13.21 | 104 | -$4.97 | -$50.16 | -$27.74 | -$47.36 |
| JUMP, hold to end [No] | 153 | 128 | +$5.14 | 102 | +$1.53 | +$18.90 | +$23.02 | +$20.77 |
| JUMP, hold to end [Both] | 262 | 214 | +$0.13 | 186 | +$3.02 | -$9.16 | +$3.71 | -$0.78 |
| JUMP any second, sell when bid beats model [Up] | 285 | 149 | -$17.05 | 282 | -$17.64 | -$29.71 | -$43.20 | -$79.53 |
| JUMP any second, sell when bid beats model [No] | 286 | 144 | +$7.89 | 285 | -$0.01 | +$14.82 | +$7.21 | +$16.64 |
| JUMP any second, sell when bid beats model [Both] | 411 | 231 | -$3.23 | 409 | -$6.43 | +$3.80 | -$15.44 | -$21.18 |
| stream copy: lock at 92%+ | 380 | 353 | +$0.74 | 384 | -$0.03 |  | +$4.12 | +$3.63 |
| stream copy: 92%+ or call at 1:00 | 435 | 390 | -$3.34 | 434 | -$5.44 |  | -$13.75 | -$13.27 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 73 | 67 | -$1.24 | 56 | -$2.52 |  | -$8.41 | -$7.25 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 73 | 57 | +$1.89 | 56 | -$0.05 |  | +$6.67 | +$8.15 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 73 | 63 | +$1.73 | 56 | -$0.42 |  | +$7.92 | +$8.14 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 73 | 67 | -$0.63 | 56 | -$1.91 |  | -$5.62 | -$4.18 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 73 | 63 | -$0.01 | 56 | -$1.35 |  | +$1.40 | -$0.31 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 73 | 67 | +$1.35 | 56 | -$0.56 |  | +$3.55 | +$5.68 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 73 | 67 | -$0.79 | 56 | -$2.17 |  | -$6.51 | -$4.98 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 73 | 57 | +$1.89 | 56 | -$0.05 |  | +$6.67 | +$8.15 |
| SL 5m, 3 min left, fav 90-97c, no stop | 83 | 80 | +$2.68 | 71 | +$2.95 |  | +$11.59 | +$12.78 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 82 | 61 | +$1.45 | 71 | +$1.22 |  | +$4.07 | +$5.81 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 82 | 68 | +$1.26 | 71 | +$1.47 |  | +$2.78 | +$5.58 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 82 | 77 | +$1.31 | 71 | +$1.78 |  | +$7.42 | +$6.54 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 82 | 68 | +$1.10 | 71 | +$0.83 |  | +$1.76 | +$4.70 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 82 | 73 | +$1.13 | 71 | +$1.48 |  | +$1.96 | +$4.82 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 82 | 78 | +$1.89 | 71 | +$2.18 |  | +$6.92 | +$8.76 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 82 | 61 | +$1.45 | 71 | +$1.22 |  | +$4.07 | +$5.81 |
| SL 15m, 3 min left, fav 90-97c, no stop | 23 | 22 | +$0.62 | 19 | +$0.30 |  | +$1.54 | +$2.35 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 23 | 15 | -$0.31 | 19 | -$0.32 |  | -$1.79 | -$2.56 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 23 | 17 | -$0.45 | 19 | -$0.56 |  | -$0.49 | -$2.67 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 23 | 22 | +$0.74 | 19 | +$0.40 |  | +$2.10 | +$2.91 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 23 | 15 | -$0.61 | 19 | -$0.34 |  | -$2.05 | -$3.84 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 23 | 18 | -$0.71 | 19 | -$0.53 |  | -$1.92 | -$4.33 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 23 | 22 | +$0.70 | 19 | +$0.34 |  | +$1.90 | +$2.70 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 23 | 15 | -$0.31 | 19 | -$0.32 |  | -$1.79 | -$2.56 |
| SL 15m, 5 min left, fav 90-97c, no stop | 29 | 27 | -$0.02 | 28 | -$0.10 |  | -$2.41 | -$0.98 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 28 | 18 | -$0.08 | 27 | -$0.32 |  | +$0.14 | -$0.52 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 28 | 19 | -$0.86 | 27 | -$1.06 |  | -$0.25 | -$2.85 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 28 | 25 | +$0.03 | 27 | -$0.08 |  | -$2.29 | -$0.86 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 28 | 19 | -$0.12 | 27 | -$0.63 |  | +$0.96 | -$0.71 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 28 | 24 | +$0.15 | 27 | +$0.05 |  | -$0.10 | -$0.38 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 28 | 25 | +$0.14 | 27 | -$0.13 |  | -$1.85 | -$0.33 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 28 | 18 | -$0.08 | 27 | -$0.32 |  | +$0.14 | -$0.52 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 858 | 416 | -$83.32 |
| rest: favorite 70-90c | 471 | 342 | -$10.99 |
| rest: 3c under model | 839 | 397 | -$88.05 |
| rest: 15m at best bid | 298 | 148 | -$21.42 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 3590 | $17234.20 | -$1204.20 | 15010 | 101c |
| pair bot: bid and 2c under | 6057 | $29715.20 | -$2145.20 | 26320 | 102c |
| pair bot: tight balance | 2968 | $14902.30 | -$992.30 | 13130 | 103c |
| pair bot: all window, no balancing | 18798 | $81516.00 | -$7686.00 | 71820 | 95c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 12 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$5.19 | 8 | +$10.25 | 11 | -$5.06 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | +$4.72 | 49 | +$0.60 | 53 | +$4.12 | holding up |
| JUMP, sell when bid beats model [No] | +$4.68 | 49 | +$0.79 | 53 | +$3.90 | holding up |
| JUMP, sell when bid beats model [Both] | +$3.19 | 83 | +$0.84 | 103 | +$2.34 | holding up |
| JUMP, hold to end [Both] | +$3.02 | 83 | -$3.39 | 103 | +$6.41 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, no stop | +$2.95 | 37 | +$1.68 | 34 | +$1.27 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$2.57 | 23 | +$0.95 | 23 | +$1.62 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.18 | 37 | +$0.91 | 34 | +$1.27 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.78 | 37 | +$0.47 | 34 | +$1.31 | holding up |
| JUMP, hold to end [No] | +$1.53 | 49 | -$3.20 | 53 | +$4.73 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$1.48 | 37 | +$0.00 | 34 | +$1.48 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$1.47 | 37 | +$0.47 | 34 | +$1.00 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.22 | 37 | +$0.47 | 34 | +$0.75 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.22 | 37 | +$0.47 | 34 | +$0.75 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.07 | 5 | +$0.44 | 8 | +$0.63 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [Both] | +$1.03 | 83 | +$1.39 | 103 | -$0.35 | watch: only one half is positive |
| 5m, 4 min left, 60-75c, 04-08 UTC | +$0.93 | 12 | +$5.22 | 10 | -$4.28 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.83 | 37 | +$0.36 | 34 | +$0.47 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$0.82 | 3 | +$0.24 | 7 | +$0.57 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.40 | 8 | +$0.59 | 11 | -$0.19 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.34 | 8 | +$0.59 | 11 | -$0.25 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, no stop | +$0.30 | 8 | +$0.59 | 11 | -$0.29 | unproven: under 30 trades |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.05 | 4 | +$0.57 | 4 | -$0.51 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$0.05 | 14 | -$0.43 | 13 | +$0.48 | unproven: under 30 trades |
| JUMP any second, sell when bid beats model [No] | -$0.01 | 141 | -$0.99 | 144 | +$0.98 | losing |
| stream copy: lock at 92%+ | -$0.03 | 199 | -$0.76 | 185 | +$0.72 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$0.05 | 29 | -$0.54 | 27 | +$0.49 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$0.05 | 29 | -$0.54 | 27 | +$0.49 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.08 | 14 | -$0.58 | 13 | +$0.50 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.10 | 14 | -$0.16 | 14 | +$0.06 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.13 | 14 | -$0.59 | 13 | +$0.46 | unproven: under 30 trades |
| 5m volatility gap 3 sigma, 4 min left | -$0.31 | 5 | -$0.57 | 2 | +$0.26 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.32 | 8 | +$0.39 | 11 | -$0.71 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.32 | 8 | +$0.39 | 11 | -$0.71 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.32 | 14 | +$0.22 | 13 | -$0.54 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.32 | 14 | +$0.22 | 13 | -$0.54 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.34 | 8 | +$0.40 | 11 | -$0.74 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.42 | 29 | -$0.52 | 27 | +$0.10 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.53 | 8 | +$0.59 | 11 | -$1.12 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.56 | 8 | +$0.59 | 11 | -$1.15 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | -$0.56 | 29 | -$0.18 | 27 | -$0.38 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.63 | 14 | -$0.41 | 13 | -$0.23 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$1.06 | 14 | -$0.44 | 13 | -$0.62 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | -$1.35 | 29 | -$0.68 | 27 | -$0.67 | losing |
| 15m momentum, 11 min left | -$1.52 | 46 | -$6.42 | 42 | +$4.89 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$1.91 | 29 | -$0.85 | 27 | -$1.06 | losing |
| near close underdog 5m | -$2.13 | 1 | -$1.06 | 1 | -$1.07 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.17 | 29 | -$0.96 | 27 | -$1.20 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$2.52 | 29 | -$1.31 | 27 | -$1.21 | losing |
| 15m fade, 1 min left | -$2.63 | 3 | -$3.17 | 4 | +$0.54 | unproven: under 30 trades |
| JUMP, sell when bid beats model [Up] | -$4.18 | 45 | -$1.54 | 59 | -$2.64 | losing |
| JUMP, hold to end [Up] | -$4.97 | 45 | -$3.78 | 59 | -$1.19 | losing |
| stream copy: 92%+ or call at 1:00 | -$5.44 | 220 | -$0.90 | 214 | -$4.54 | losing |
| JUMP any second, sell when bid beats model [Both] | -$6.43 | 203 | -$1.91 | 206 | -$4.52 | losing |
| JUMP, sell +50% / -50% [Up] | -$7.14 | 45 | -$1.43 | 59 | -$5.71 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$8.12 | 4 | +$2.91 | 12 | -$11.03 | unproven: under 30 trades |
| JUMP any second, sell when bid beats model [Up] | -$17.64 | 139 | -$7.35 | 143 | -$10.29 | losing |
| 5m buy the 15c dip, sell +10% | -$60.59 | 167 | -$22.95 | 172 | -$37.64 | losing |
