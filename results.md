# Paper results

Updated 2026-12-18 09:20 UTC. 1656 windows traded. No real money.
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
| 5m, 4 min left, 85-95c, 08-12 UTC | 30 | 28 | +$1.55 | 19 | +$0.35 |  | +$5.58 | +$6.43 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 88 | 57 | -$2.95 | 57 | -$3.74 |  | -$13.03 | -$15.38 |
| 5m underdog, 2 min left, 25-40c | 113 | 38 | +$17.69 | 66 | +$6.83 |  | +$24.88 | +$51.26 |
| 5m volatility gap 3 sigma, 4 min left | 26 | 25 | +$1.87 | 17 | +$0.99 |  | +$12.19 | +$12.19 |
| 15m momentum, 11 min left | 322 | 196 | -$5.90 | 266 | +$3.12 |  | +$10.73 | -$17.10 |
| 15m fade, 1 min left | 26 | 12 | -$5.41 | 20 | -$13.03 |  | -$14.32 | -$26.76 |
| 15m BTC-only model, 2 min left, 12c edge | 68 | 18 | -$9.59 | 48 | -$20.93 |  | -$15.95 | -$23.46 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 171 | 156 | +$9.58 | 133 | +$5.52 |  | +$40.65 | +$48.31 |
| 5m buy the 15c dip, sell +10% | 1119 | 793 | -$162.62 | 958 | -$193.37 |  | -$430.14 | -$662.90 |
| JUMP, sell when bid beats model [Up] | 418 | 263 | -$26.06 | 299 | -$22.08 | -$78.38 | -$61.56 | -$101.10 |
| JUMP, sell when bid beats model [No] | 441 | 278 | +$6.16 | 309 | -$5.10 | +$15.47 | +$12.41 | +$27.48 |
| JUMP, sell when bid beats model [Both] | 731 | 467 | -$16.83 | 539 | -$20.55 | -$58.21 | -$60.80 | -$60.67 |
| JUMP, sell +50% / -50% [Up] | 418 | 280 | -$17.87 | 299 | -$21.55 | -$67.24 | -$32.50 | -$64.27 |
| JUMP, sell +50% / -50% [No] | 441 | 320 | -$3.31 | 309 | -$8.50 | -$1.40 | -$3.42 | -$12.75 |
| JUMP, sell +50% / -50% [Both] | 731 | 519 | -$17.07 | 539 | -$24.29 | -$67.31 | -$46.09 | -$77.51 |
| JUMP, hold to end [Up] | 418 | 311 | -$29.88 | 299 | -$22.15 | -$95.38 | -$90.47 | -$123.04 |
| JUMP, hold to end [No] | 442 | 354 | -$1.91 | 310 | -$2.84 | +$10.46 | +$7.42 | -$17.38 |
| JUMP, hold to end [Both] | 732 | 579 | -$19.78 | 540 | -$18.81 | -$66.28 | -$46.36 | -$88.50 |
| JUMP any second, sell when bid beats model [Up] | 817 | 423 | -$30.35 | 811 | -$47.09 | -$52.19 | -$71.32 | -$105.47 |
| JUMP any second, sell when bid beats model [No] | 820 | 387 | +$1.65 | 817 | -$21.11 | +$7.99 | -$4.96 | +$4.36 |
| JUMP any second, sell when bid beats model [Both] | 1163 | 625 | -$28.10 | 1158 | -$47.90 | -$32.31 | -$87.88 | -$93.94 |
| stream copy: lock at 92%+ | 1055 | 962 | -$18.43 | 1054 | -$19.87 |  | -$75.04 | -$91.03 |
| stream copy: 92%+ or call at 1:00 | 1226 | 1083 | -$22.00 | 1217 | -$20.36 |  | -$74.72 | -$102.71 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 215 | 200 | -$0.87 | 175 | -$2.37 |  | -$6.45 | -$5.32 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 215 | 156 | +$2.62 | 175 | +$0.91 |  | +$5.27 | +$10.29 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 215 | 182 | +$3.40 | 175 | +$0.55 |  | +$13.18 | +$15.61 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 215 | 200 | -$0.23 | 175 | -$1.74 |  | -$3.57 | -$2.14 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 215 | 189 | +$4.38 | 175 | +$2.31 |  | +$19.30 | +$20.98 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 215 | 198 | +$3.66 | 175 | +$1.06 |  | +$11.57 | +$16.74 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 215 | 200 | -$0.41 | 175 | -$2.01 |  | -$4.55 | -$3.05 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 215 | 156 | +$2.62 | 175 | +$0.91 |  | +$5.27 | +$10.29 |
| SL 5m, 3 min left, fav 90-97c, no stop | 208 | 195 | +$1.32 | 181 | +$2.85 |  | +$3.94 | +$5.21 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 206 | 140 | +$0.40 | 180 | +$1.14 |  | +$0.69 | +$2.40 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 206 | 166 | +$1.39 | 180 | +$1.21 |  | -$1.19 | +$4.94 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 206 | 191 | +$0.41 | 180 | +$2.06 |  | +$1.97 | +$1.23 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 206 | 161 | +$0.89 | 180 | +$1.62 |  | +$0.25 | +$2.79 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 206 | 178 | -$0.96 | 180 | +$0.22 |  | -$10.94 | -$7.12 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 206 | 192 | +$0.85 | 180 | +$2.26 |  | +$0.75 | +$2.75 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 206 | 140 | +$0.40 | 180 | +$1.14 |  | +$0.69 | +$2.40 |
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
| rest: at best bid | 2396 | 1158 | -$249.40 |
| rest: favorite 70-90c | 1346 | 950 | -$74.96 |
| rest: 3c under model | 2348 | 1110 | -$253.48 |
| rest: 15m at best bid | 828 | 413 | -$40.15 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 10122 | $48960.40 | -$3700.40 | 42190 | 101c |
| pair bot: bid and 2c under | 16940 | $83490.00 | -$6070.00 | 73390 | 102c |
| pair bot: tight balance | 8296 | $41757.00 | -$2797.00 | 36790 | 103c |
| pair bot: all window, no balancing | 53160 | $230428.00 | -$19158.00 | 204530 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 16 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$6.83 | 30 | +$11.94 | 36 | -$5.11 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$5.52 | 72 | +$1.76 | 61 | +$3.76 | holding up |
| 15m momentum, 11 min left | +$3.12 | 127 | -$2.71 | 139 | +$5.83 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, no stop | +$2.85 | 96 | +$0.69 | 85 | +$2.16 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.70 | 17 | +$1.48 | 15 | +$1.22 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$2.31 | 83 | -$0.22 | 92 | +$2.53 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.26 | 96 | +$0.13 | 84 | +$2.13 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$2.22 | 13 | +$1.13 | 14 | +$1.09 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$2.06 | 96 | -$0.10 | 84 | +$2.16 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$1.62 | 96 | +$0.41 | 84 | +$1.22 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.57 | 23 | +$0.81 | 23 | +$0.76 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.44 | 23 | +$0.74 | 23 | +$0.70 | holding up |
| SL 15m, 3 min left, fav 90-97c, no stop | +$1.39 | 23 | +$0.70 | 23 | +$0.69 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$1.21 | 96 | +$0.75 | 84 | +$0.47 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.14 | 96 | +$0.82 | 84 | +$0.32 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.14 | 96 | +$0.82 | 84 | +$0.32 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$1.06 | 83 | -$0.39 | 92 | +$1.44 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$0.99 | 11 | +$0.22 | 6 | +$0.78 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.99 | 23 | +$0.09 | 23 | +$0.90 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.99 | 23 | +$0.09 | 23 | +$0.90 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | +$0.95 | 23 | -$0.12 | 23 | +$1.07 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.91 | 83 | +$0.36 | 92 | +$0.55 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.91 | 83 | +$0.36 | 92 | +$0.55 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.55 | 83 | -$0.01 | 92 | +$0.55 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.36 | 23 | +$0.07 | 23 | +$0.30 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.35 | 8 | +$0.05 | 11 | +$0.30 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -20c | +$0.33 | 23 | -$0.15 | 23 | +$0.48 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$0.24 | 41 | -$0.34 | 27 | +$0.58 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$0.22 | 96 | -$0.06 | 84 | +$0.28 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$0.05 | 41 | -$0.38 | 27 | +$0.43 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.18 | 41 | -$0.34 | 27 | +$0.16 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.18 | 41 | -$0.34 | 27 | +$0.16 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$0.36 | 41 | -$0.91 | 27 | +$0.54 | losing |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.43 | 42 | -$1.16 | 27 | +$0.72 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.89 | 41 | -$0.98 | 27 | +$0.09 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.02 | 41 | -$0.99 | 27 | -$0.03 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$1.74 | 83 | -$1.97 | 92 | +$0.23 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.01 | 83 | -$2.22 | 92 | +$0.21 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$2.37 | 83 | -$2.58 | 92 | +$0.21 | losing |
| JUMP, hold to end [No] | -$2.84 | 152 | +$4.82 | 158 | -$7.66 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$3.74 | 22 | +$0.93 | 35 | -$4.67 | losing |
| near close underdog 5m | -$4.27 | 2 | -$2.13 | 2 | -$2.14 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$5.10 | 152 | +$4.01 | 157 | -$9.11 | losing |
| JUMP, sell +50% / -50% [No] | -$8.50 | 152 | +$4.27 | 157 | -$12.78 | losing |
| 15m fade, 1 min left | -$13.03 | 10 | -$4.72 | 10 | -$8.31 | unproven: under 30 trades |
| JUMP, hold to end [Both] | -$18.81 | 267 | +$1.61 | 273 | -$20.42 | losing |
| stream copy: lock at 92%+ | -$19.87 | 539 | -$7.61 | 515 | -$12.25 | losing |
| stream copy: 92%+ or call at 1:00 | -$20.36 | 610 | -$12.84 | 607 | -$7.52 | losing |
| JUMP, sell when bid beats model [Both] | -$20.55 | 267 | +$2.25 | 272 | -$22.80 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$20.93 | 22 | -$8.62 | 26 | -$12.31 | losing |
| JUMP any second, sell when bid beats model [No] | -$21.11 | 407 | -$4.67 | 410 | -$16.44 | losing |
| JUMP, sell +50% / -50% [Up] | -$21.55 | 142 | -$9.36 | 157 | -$12.19 | losing |
| JUMP, sell when bid beats model [Up] | -$22.08 | 142 | -$3.91 | 157 | -$18.17 | losing |
| JUMP, hold to end [Up] | -$22.15 | 142 | -$6.83 | 157 | -$15.32 | losing |
| JUMP, sell +50% / -50% [Both] | -$24.29 | 267 | -$2.37 | 272 | -$21.92 | losing |
| JUMP any second, sell when bid beats model [Up] | -$47.09 | 397 | -$22.99 | 414 | -$24.10 | losing |
| JUMP any second, sell when bid beats model [Both] | -$47.90 | 580 | -$13.51 | 578 | -$34.39 | losing |
| 5m buy the 15c dip, sell +10% | -$193.37 | 484 | -$101.26 | 474 | -$92.10 | losing |
