# Paper results

Updated 2026-12-16 01:06 UTC. 788 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 21 | 21 | +$1.82 | 16 | +$1.39 |  | +$8.14 | +$8.14 |
| 15m, 3 min left, 90-95c, BTC $50+ | 17 | 17 | +$1.48 | 12 | +$1.04 |  | +$6.54 | +$6.54 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 14 | 13 | +$0.75 | 8 | +$0.05 |  | +$1.55 | +$2.39 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 34 | 23 | +$0.44 | 22 | +$0.93 |  | +$10.62 | +$7.79 |
| 5m underdog, 2 min left, 25-40c | 53 | 22 | +$18.81 | 28 | +$10.04 |  | +$24.70 | +$43.62 |
| 5m volatility gap 3 sigma, 4 min left | 13 | 12 | +$0.30 | 11 | +$0.22 |  | +$4.29 | +$4.29 |
| 15m momentum, 11 min left | 152 | 95 | -$3.95 | 121 | -$1.25 |  | -$7.72 | -$21.84 |
| 15m fade, 1 min left | 12 | 7 | +$2.91 | 8 | -$3.68 |  | -$1.01 | +$0.79 |
| 15m BTC-only model, 2 min left, 12c edge | 28 | 4 | -$15.54 | 21 | -$13.44 |  | -$13.04 | -$15.08 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 86 | 76 | +$3.06 | 67 | +$1.24 |  | +$12.83 | +$16.24 |
| 5m buy the 15c dip, sell +10% | 525 | 380 | -$69.08 | 451 | -$84.99 |  | -$189.02 | -$292.79 |
| JUMP, sell when bid beats model [Up] | 197 | 123 | -$11.08 | 131 | -$3.60 | -$42.37 | -$28.96 | -$44.56 |
| JUMP, sell when bid beats model [No] | 211 | 143 | +$9.86 | 143 | +$4.14 | +$29.36 | +$19.39 | +$33.45 |
| JUMP, sell when bid beats model [Both] | 351 | 234 | +$0.90 | 251 | +$2.60 | -$5.61 | -$21.71 | -$7.14 |
| JUMP, sell +50% / -50% [Up] | 197 | 131 | -$8.47 | 131 | -$8.77 | -$37.53 | -$14.16 | -$31.52 |
| JUMP, sell +50% / -50% [No] | 211 | 165 | +$9.08 | 143 | +$3.90 | +$28.42 | +$24.59 | +$36.93 |
| JUMP, sell +50% / -50% [Both] | 351 | 261 | +$3.90 | 251 | -$1.60 | -$3.26 | +$7.66 | +$14.15 |
| JUMP, hold to end [Up] | 197 | 144 | -$15.26 | 131 | -$4.89 | -$60.22 | -$51.06 | -$61.59 |
| JUMP, hold to end [No] | 211 | 175 | +$5.45 | 143 | +$2.49 | +$20.89 | +$21.01 | +$21.79 |
| JUMP, hold to end [Both] | 351 | 283 | -$0.30 | 251 | +$4.19 | -$17.78 | -$6.80 | -$7.60 |
| JUMP any second, sell when bid beats model [Up] | 376 | 191 | -$21.48 | 373 | -$24.37 | -$42.15 | -$58.04 | -$102.72 |
| JUMP any second, sell when bid beats model [No] | 387 | 191 | +$8.67 | 385 | -$4.06 | +$17.01 | +$3.92 | +$16.43 |
| JUMP any second, sell when bid beats model [Both] | 547 | 301 | -$8.35 | 545 | -$14.56 | -$5.28 | -$35.19 | -$51.80 |
| stream copy: lock at 92%+ | 503 | 459 | -$7.77 | 506 | -$8.89 |  | -$40.05 | -$40.26 |
| stream copy: 92%+ or call at 1:00 | 577 | 508 | -$13.86 | 574 | -$15.38 |  | -$59.64 | -$67.46 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 95 | 87 | -$1.75 | 75 | -$3.16 |  | -$8.65 | -$9.37 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 95 | 69 | +$1.46 | 75 | -$0.23 |  | +$5.13 | +$6.00 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 95 | 81 | +$1.97 | 75 | -$0.59 |  | +$8.66 | +$9.18 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 95 | 87 | -$1.13 | 75 | -$2.55 |  | -$5.87 | -$6.30 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 95 | 82 | +$0.35 | 75 | -$0.80 |  | +$3.21 | +$1.40 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 95 | 86 | +$1.03 | 75 | -$0.97 |  | +$2.41 | +$4.05 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 95 | 87 | -$1.29 | 75 | -$2.81 |  | -$6.75 | -$7.10 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 95 | 69 | +$1.46 | 75 | -$0.23 |  | +$5.13 | +$6.00 |
| SL 5m, 3 min left, fav 90-97c, no stop | 107 | 100 | +$0.31 | 92 | +$0.42 |  | -$0.04 | +$0.58 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 106 | 74 | +$0.79 | 92 | +$0.79 |  | +$1.96 | +$2.74 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 106 | 85 | +$0.50 | 92 | +$0.47 |  | -$1.67 | +$1.27 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 106 | 97 | -$0.66 | 92 | -$0.37 |  | -$2.23 | -$3.68 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 106 | 84 | +$0.80 | 92 | +$0.13 |  | -$0.96 | +$2.44 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 106 | 91 | -$0.23 | 92 | -$0.33 |  | -$4.34 | -$2.51 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 106 | 98 | -$0.23 | 92 | -$0.14 |  | -$3.47 | -$2.21 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 106 | 74 | +$0.79 | 92 | +$0.79 |  | +$1.96 | +$2.74 |
| SL 15m, 3 min left, fav 90-97c, no stop | 27 | 26 | +$1.04 | 22 | +$0.61 |  | +$3.61 | +$4.42 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 27 | 19 | +$0.10 | 22 | -$0.00 |  | -$0.76 | -$0.58 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 27 | 21 | -$0.04 | 22 | -$0.24 |  | +$0.54 | -$0.69 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 27 | 26 | +$1.15 | 22 | +$0.72 |  | +$4.18 | +$4.98 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 27 | 19 | -$0.19 | 22 | -$0.03 |  | -$1.03 | -$1.87 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 27 | 22 | -$0.30 | 22 | -$0.21 |  | -$0.89 | -$2.35 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 27 | 26 | +$1.11 | 22 | +$0.65 |  | +$3.97 | +$4.78 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 27 | 19 | +$0.10 | 22 | -$0.00 |  | -$0.76 | -$0.58 |
| SL 15m, 5 min left, fav 90-97c, no stop | 41 | 37 | -$1.29 | 40 | -$1.39 |  | -$10.39 | -$7.56 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 40 | 25 | -$0.20 | 39 | -$0.57 |  | -$0.70 | -$1.38 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 40 | 28 | -$0.84 | 39 | -$1.14 |  | -$1.98 | -$2.99 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 40 | 35 | -$1.05 | 39 | -$1.22 |  | -$9.30 | -$6.46 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 40 | 27 | -$0.05 | 39 | -$0.61 |  | -$0.01 | -$0.68 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 40 | 33 | -$0.35 | 39 | -$0.57 |  | -$4.07 | -$3.13 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 40 | 35 | -$0.93 | 39 | -$1.22 |  | -$8.81 | -$5.88 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 40 | 25 | -$0.20 | 39 | -$0.57 |  | -$0.70 | -$1.38 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 1137 | 550 | -$96.38 |
| rest: favorite 70-90c | 625 | 440 | -$34.27 |
| rest: 3c under model | 1116 | 529 | -$100.93 |
| rest: 15m at best bid | 394 | 196 | -$22.40 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 4770 | $22972.00 | -$1682.00 | 19940 | 101c |
| pair bot: bid and 2c under | 8090 | $39730.40 | -$2800.40 | 35130 | 102c |
| pair bot: tight balance | 3930 | $19745.60 | -$1325.60 | 17390 | 103c |
| pair bot: all window, no balancing | 25021 | $108776.00 | -$9806.00 | 95920 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 4 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$10.04 | 12 | +$9.89 | 16 | +$0.15 | unproven: under 30 trades |
| JUMP, hold to end [Both] | +$4.19 | 121 | -$5.15 | 130 | +$9.33 | watch: only one half is positive |
| JUMP, sell when bid beats model [No] | +$4.14 | 70 | +$0.48 | 73 | +$3.66 | holding up |
| JUMP, sell +50% / -50% [No] | +$3.90 | 70 | +$1.88 | 73 | +$2.03 | holding up |
| JUMP, sell when bid beats model [Both] | +$2.60 | 121 | -$1.64 | 130 | +$4.24 | watch: only one half is positive |
| JUMP, hold to end [No] | +$2.49 | 70 | -$4.32 | 73 | +$6.81 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.39 | 9 | +$0.71 | 7 | +$0.67 | unproven: under 30 trades |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$1.24 | 34 | +$1.71 | 33 | -$0.47 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $50+ | +$1.04 | 6 | +$0.46 | 6 | +$0.58 | unproven: under 30 trades |
| 5m, 4 min left, 60-75c, 04-08 UTC | +$0.93 | 12 | +$5.22 | 10 | -$4.28 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.79 | 48 | +$0.53 | 44 | +$0.26 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.79 | 48 | +$0.53 | 44 | +$0.26 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.72 | 13 | -$0.03 | 9 | +$0.75 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.65 | 13 | -$0.10 | 9 | +$0.75 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, no stop | +$0.61 | 13 | -$0.14 | 9 | +$0.75 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$0.47 | 48 | +$0.68 | 44 | -$0.21 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, no stop | +$0.42 | 48 | +$2.48 | 44 | -$2.07 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$0.22 | 7 | -$0.31 | 4 | +$0.53 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.13 | 48 | +$0.60 | 44 | -$0.46 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.05 | 4 | +$0.57 | 4 | -$0.51 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.00 | 13 | +$0.07 | 9 | -$0.07 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.00 | 13 | +$0.07 | 9 | -$0.07 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.03 | 13 | +$0.06 | 9 | -$0.09 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.14 | 48 | +$1.71 | 44 | -$1.85 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.21 | 13 | -$0.01 | 9 | -$0.20 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$0.23 | 37 | -$0.07 | 38 | -$0.16 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$0.23 | 37 | -$0.07 | 38 | -$0.16 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.24 | 13 | +$0.34 | 9 | -$0.58 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.33 | 48 | +$0.80 | 44 | -$1.13 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.37 | 48 | +$1.27 | 44 | -$1.64 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | -$0.57 | 17 | -$0.14 | 22 | -$0.44 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.57 | 17 | -$0.36 | 22 | -$0.21 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.57 | 17 | -$0.36 | 22 | -$0.21 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.59 | 37 | +$0.10 | 38 | -$0.69 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.61 | 17 | -$0.92 | 22 | +$0.31 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | -$0.80 | 37 | -$0.06 | 38 | -$0.74 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | -$0.97 | 37 | +$0.44 | 38 | -$1.41 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$1.14 | 17 | -$0.78 | 22 | -$0.36 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$1.22 | 17 | -$0.29 | 22 | -$0.93 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.22 | 17 | -$0.30 | 22 | -$0.92 | losing |
| 15m momentum, 11 min left | -$1.25 | 59 | -$6.78 | 62 | +$5.53 | losing |
| SL 15m, 5 min left, fav 90-97c, no stop | -$1.39 | 17 | +$0.13 | 23 | -$1.52 | losing |
| JUMP, sell +50% / -50% [Both] | -$1.60 | 121 | -$1.37 | 130 | -$0.22 | losing |
| near close underdog 5m | -$2.13 | 1 | -$1.06 | 1 | -$1.07 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$2.55 | 37 | -$0.23 | 38 | -$2.32 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.81 | 37 | -$0.35 | 38 | -$2.46 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$3.16 | 37 | -$0.69 | 38 | -$2.47 | losing |
| JUMP, sell when bid beats model [Up] | -$3.60 | 66 | -$5.12 | 65 | +$1.52 | losing |
| 15m fade, 1 min left | -$3.68 | 5 | -$3.39 | 3 | -$0.30 | unproven: under 30 trades |
| JUMP any second, sell when bid beats model [No] | -$4.06 | 191 | -$1.65 | 194 | -$2.40 | losing |
| JUMP, hold to end [Up] | -$4.89 | 66 | -$7.48 | 65 | +$2.59 | losing |
| JUMP, sell +50% / -50% [Up] | -$8.77 | 66 | -$6.07 | 65 | -$2.69 | losing |
| stream copy: lock at 92%+ | -$8.89 | 259 | +$0.36 | 247 | -$9.25 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$13.44 | 9 | -$2.41 | 12 | -$11.03 | unproven: under 30 trades |
| JUMP any second, sell when bid beats model [Both] | -$14.56 | 270 | -$4.69 | 275 | -$9.88 | losing |
| stream copy: 92%+ or call at 1:00 | -$15.38 | 289 | -$4.57 | 285 | -$10.81 | losing |
| JUMP any second, sell when bid beats model [Up] | -$24.37 | 185 | -$11.54 | 188 | -$12.83 | losing |
| 5m buy the 15c dip, sell +10% | -$84.99 | 222 | -$22.84 | 229 | -$62.15 | losing |
