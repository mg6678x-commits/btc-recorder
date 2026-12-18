# Paper results

Updated 2026-12-18 07:20 UTC. 1623 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 5 | 0 | -$5.10 | 4 | -$4.27 |  | -$5.10 | -$5.10 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 41 | 41 | +$3.64 | 32 | +$2.70 |  | +$17.20 | +$17.20 |
| 15m, 3 min left, 90-95c, BTC $50+ | 36 | 36 | +$3.15 | 27 | +$2.22 |  | +$14.87 | +$14.87 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 29 | 28 | +$2.56 | 18 | +$1.36 |  | +$10.59 | +$11.44 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 86 | 55 | -$4.09 | 56 | -$4.30 |  | -$14.71 | -$20.47 |
| 5m underdog, 2 min left, 25-40c | 111 | 38 | +$19.72 | 64 | +$8.92 |  | +$26.91 | +$54.31 |
| 5m volatility gap 3 sigma, 4 min left | 26 | 25 | +$1.87 | 17 | +$0.99 |  | +$12.19 | +$12.19 |
| 15m momentum, 11 min left | 315 | 192 | -$6.16 | 260 | +$3.51 |  | +$10.60 | -$14.85 |
| 15m fade, 1 min left | 25 | 12 | -$4.39 | 19 | -$11.96 |  | -$13.30 | -$25.74 |
| 15m BTC-only model, 2 min left, 12c edge | 66 | 17 | -$11.40 | 46 | -$22.81 |  | -$18.55 | -$26.06 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 170 | 156 | +$10.33 | 132 | +$6.22 |  | +$44.44 | +$52.10 |
| 5m buy the 15c dip, sell +10% | 1095 | 773 | -$164.89 | 938 | -$191.40 |  | -$442.02 | -$674.32 |
| JUMP, sell when bid beats model [Up] | 409 | 260 | -$23.37 | 292 | -$20.34 | -$69.40 | -$57.00 | -$90.90 |
| JUMP, sell when bid beats model [No] | 428 | 272 | +$6.55 | 299 | -$4.70 | +$19.05 | +$13.03 | +$31.11 |
| JUMP, sell when bid beats model [Both] | 715 | 461 | -$14.16 | 525 | -$18.89 | -$48.48 | -$57.90 | -$53.19 |
| JUMP, sell +50% / -50% [Up] | 409 | 277 | -$15.16 | 292 | -$20.04 | -$59.14 | -$28.06 | -$54.48 |
| JUMP, sell +50% / -50% [No] | 428 | 313 | -$1.76 | 299 | -$6.65 | +$5.08 | +$0.19 | -$3.37 |
| JUMP, sell +50% / -50% [Both] | 715 | 512 | -$13.43 | 525 | -$21.52 | -$55.42 | -$40.40 | -$64.22 |
| JUMP, hold to end [Up] | 409 | 305 | -$28.16 | 292 | -$22.89 | -$95.56 | -$83.24 | -$114.33 |
| JUMP, hold to end [No] | 429 | 346 | +$0.48 | 300 | -$0.80 | +$17.54 | +$14.12 | -$4.19 |
| JUMP, hold to end [Both] | 716 | 569 | -$16.63 | 526 | -$17.76 | -$61.00 | -$40.24 | -$75.85 |
| JUMP any second, sell when bid beats model [Up] | 799 | 417 | -$28.49 | 793 | -$44.60 | -$48.92 | -$69.08 | -$103.64 |
| JUMP any second, sell when bid beats model [No] | 800 | 380 | +$1.42 | 797 | -$19.89 | +$10.68 | -$4.85 | +$5.43 |
| JUMP any second, sell when bid beats model [Both] | 1138 | 616 | -$25.66 | 1133 | -$44.80 | -$26.46 | -$83.37 | -$88.67 |
| stream copy: lock at 92%+ | 1038 | 946 | -$18.86 | 1037 | -$20.22 |  | -$76.47 | -$93.14 |
| stream copy: 92%+ or call at 1:00 | 1201 | 1060 | -$24.14 | 1192 | -$22.03 |  | -$82.93 | -$113.03 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 214 | 199 | -$0.91 | 174 | -$2.40 |  | -$6.66 | -$5.52 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 214 | 155 | +$2.58 | 174 | +$0.87 |  | +$5.10 | +$10.08 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 214 | 181 | +$3.36 | 174 | +$0.51 |  | +$13.02 | +$15.40 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 214 | 199 | -$0.27 | 174 | -$1.78 |  | -$3.77 | -$2.35 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 214 | 188 | +$4.34 | 174 | +$2.27 |  | +$19.09 | +$20.77 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 214 | 197 | +$3.62 | 174 | +$1.02 |  | +$11.37 | +$16.53 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 214 | 199 | -$0.45 | 174 | -$2.05 |  | -$4.76 | -$3.26 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 214 | 155 | +$2.58 | 174 | +$0.87 |  | +$5.10 | +$10.08 |
| SL 5m, 3 min left, fav 90-97c, no stop | 204 | 191 | +$1.05 | 177 | +$2.57 |  | +$2.58 | +$3.85 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 202 | 136 | +$0.13 | 176 | +$0.86 |  | -$0.50 | +$1.21 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 202 | 162 | +$1.12 | 176 | +$0.93 |  | -$2.55 | +$3.57 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 202 | 187 | +$0.13 | 176 | +$1.78 |  | +$0.60 | -$0.14 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 202 | 157 | +$0.62 | 176 | +$1.34 |  | -$0.94 | +$1.48 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 202 | 174 | -$1.24 | 176 | -$0.06 |  | -$12.31 | -$8.49 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 202 | 188 | +$0.57 | 176 | +$1.98 |  | -$0.61 | +$1.38 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 202 | 136 | +$0.13 | 176 | +$0.86 |  | -$0.50 | +$1.21 |
| SL 15m, 3 min left, fav 90-97c, no stop | 56 | 54 | +$2.31 | 46 | +$1.39 |  | +$9.98 | +$10.79 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 56 | 42 | +$1.26 | 46 | +$0.99 |  | +$3.45 | +$4.79 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 56 | 47 | +$1.06 | 46 | +$0.33 |  | +$4.90 | +$4.66 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 56 | 54 | +$2.48 | 46 | +$1.57 |  | +$10.80 | +$11.61 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 56 | 44 | +$0.66 | 46 | +$0.36 |  | +$2.81 | +$2.12 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 56 | 50 | +$1.45 | 46 | +$0.95 |  | +$7.87 | +$6.41 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 56 | 54 | +$2.40 | 46 | +$1.44 |  | +$10.44 | +$11.25 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 56 | 42 | +$1.26 | 46 | +$0.99 |  | +$3.45 | +$4.79 |
| SL 15m, 5 min left, fav 90-97c, no stop | 72 | 67 | -$0.17 | 69 | -$0.43 |  | -$5.72 | -$2.01 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 71 | 45 | -$0.04 | 68 | -$0.18 |  | +$0.61 | -$0.84 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 71 | 55 | +$0.13 | 68 | -$0.36 |  | +$0.30 | +$1.63 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 71 | 64 | -$0.56 | 68 | -$0.89 |  | -$8.36 | -$4.13 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 71 | 52 | +$0.82 | 68 | +$0.05 |  | +$2.44 | +$3.37 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 71 | 61 | +$0.61 | 68 | +$0.24 |  | -$1.10 | +$1.48 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 71 | 64 | -$0.61 | 68 | -$1.02 |  | -$8.70 | -$4.39 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 71 | 45 | -$0.04 | 68 | -$0.18 |  | +$0.61 | -$0.84 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 2347 | 1134 | -$251.81 |
| rest: favorite 70-90c | 1312 | 928 | -$71.20 |
| rest: 3c under model | 2298 | 1085 | -$254.20 |
| rest: 15m at best bid | 812 | 405 | -$39.28 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 9904 | $47859.90 | -$3579.90 | 41260 | 101c |
| pair bot: bid and 2c under | 16564 | $81558.10 | -$5908.10 | 71720 | 102c |
| pair bot: tight balance | 8113 | $40807.00 | -$2717.00 | 35970 | 103c |
| pair bot: all window, no balancing | 51937 | $224894.00 | -$18724.00 | 199650 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 15 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$8.92 | 30 | +$11.94 | 34 | -$3.02 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$6.22 | 70 | +$1.60 | 62 | +$4.62 | holding up |
| 15m momentum, 11 min left | +$3.51 | 125 | -$3.97 | 135 | +$7.48 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.70 | 17 | +$1.48 | 15 | +$1.22 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$2.57 | 93 | +$0.46 | 84 | +$2.11 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$2.27 | 80 | -$0.45 | 94 | +$2.73 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $50+ | +$2.22 | 13 | +$1.13 | 14 | +$1.09 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.98 | 93 | -$0.10 | 83 | +$2.08 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.78 | 93 | -$0.33 | 83 | +$2.11 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.57 | 23 | +$0.81 | 23 | +$0.76 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.44 | 23 | +$0.74 | 23 | +$0.70 | holding up |
| SL 15m, 3 min left, fav 90-97c, no stop | +$1.39 | 23 | +$0.70 | 23 | +$0.69 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.36 | 8 | +$0.05 | 10 | +$1.31 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$1.34 | 93 | +$0.17 | 83 | +$1.17 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$1.02 | 80 | -$0.62 | 94 | +$1.64 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$0.99 | 11 | +$0.22 | 6 | +$0.78 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.99 | 23 | +$0.09 | 23 | +$0.90 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.99 | 23 | +$0.09 | 23 | +$0.90 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | +$0.95 | 23 | -$0.12 | 23 | +$1.07 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$0.93 | 93 | +$0.51 | 83 | +$0.42 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.87 | 80 | +$0.12 | 94 | +$0.75 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.87 | 80 | +$0.12 | 94 | +$0.75 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.86 | 93 | +$0.83 | 83 | +$0.03 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.86 | 93 | +$0.83 | 83 | +$0.03 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.51 | 80 | -$0.24 | 94 | +$0.75 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.36 | 23 | +$0.07 | 23 | +$0.30 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -20c | +$0.33 | 23 | -$0.15 | 23 | +$0.48 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$0.24 | 40 | -$0.45 | 28 | +$0.69 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$0.05 | 40 | -$0.50 | 28 | +$0.55 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.06 | 93 | -$0.29 | 83 | +$0.23 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.18 | 40 | -$0.46 | 28 | +$0.27 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.18 | 40 | -$0.46 | 28 | +$0.27 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$0.36 | 40 | -$1.02 | 28 | +$0.66 | losing |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.43 | 41 | -$1.27 | 28 | +$0.84 | losing |
| JUMP, hold to end [No] | -$0.80 | 149 | +$3.56 | 151 | -$4.36 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.89 | 40 | -$1.10 | 28 | +$0.21 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.02 | 40 | -$1.10 | 28 | +$0.08 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$1.78 | 80 | -$2.21 | 94 | +$0.43 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.05 | 80 | -$2.46 | 94 | +$0.41 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$2.40 | 80 | -$2.81 | 94 | +$0.41 | losing |
| near close underdog 5m | -$4.27 | 2 | -$2.13 | 2 | -$2.14 | unproven: under 30 trades |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.30 | 22 | +$0.93 | 34 | -$5.23 | losing |
| JUMP, sell when bid beats model [No] | -$4.70 | 149 | +$3.82 | 150 | -$8.51 | losing |
| JUMP, sell +50% / -50% [No] | -$6.65 | 149 | +$3.29 | 150 | -$9.94 | losing |
| 15m fade, 1 min left | -$11.96 | 9 | -$3.66 | 10 | -$8.31 | unproven: under 30 trades |
| JUMP, hold to end [Both] | -$17.76 | 261 | +$3.09 | 265 | -$20.85 | losing |
| JUMP, sell when bid beats model [Both] | -$18.89 | 261 | +$2.74 | 264 | -$21.63 | losing |
| JUMP any second, sell when bid beats model [No] | -$19.89 | 398 | -$4.96 | 399 | -$14.92 | losing |
| JUMP, sell +50% / -50% [Up] | -$20.04 | 137 | -$8.57 | 155 | -$11.47 | losing |
| stream copy: lock at 92%+ | -$20.22 | 526 | -$8.58 | 511 | -$11.64 | losing |
| JUMP, sell when bid beats model [Up] | -$20.34 | 137 | -$3.13 | 155 | -$17.21 | losing |
| JUMP, sell +50% / -50% [Both] | -$21.52 | 261 | -$1.88 | 264 | -$19.64 | losing |
| stream copy: 92%+ or call at 1:00 | -$22.03 | 597 | -$13.80 | 595 | -$8.23 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$22.81 | 22 | -$8.62 | 24 | -$14.19 | losing |
| JUMP, hold to end [Up] | -$22.89 | 137 | -$5.05 | 155 | -$17.84 | losing |
| JUMP any second, sell when bid beats model [Up] | -$44.60 | 387 | -$23.35 | 406 | -$21.25 | losing |
| JUMP any second, sell when bid beats model [Both] | -$44.80 | 565 | -$15.18 | 568 | -$29.62 | losing |
| 5m buy the 15c dip, sell +10% | -$191.40 | 472 | -$97.94 | 466 | -$93.46 | losing |
