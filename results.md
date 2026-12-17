# Paper results

Updated 2026-12-17 17:15 UTC. 1399 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 39 | 39 | +$3.43 | 30 | +$2.49 |  | +$16.17 | +$16.17 |
| 15m, 3 min left, 90-95c, BTC $50+ | 34 | 34 | +$2.94 | 25 | +$2.01 |  | +$13.84 | +$13.84 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 29 | 28 | +$2.56 | 18 | +$1.36 |  | +$10.59 | +$11.44 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 73 | 48 | -$1.38 | 48 | -$0.78 |  | -$5.60 | -$4.12 |
| 5m underdog, 2 min left, 25-40c | 103 | 35 | +$18.20 | 59 | +$10.33 |  | +$27.89 | +$55.29 |
| 5m volatility gap 3 sigma, 4 min left | 23 | 22 | +$1.50 | 15 | +$0.76 |  | +$10.29 | +$10.29 |
| 15m momentum, 11 min left | 267 | 161 | -$11.68 | 216 | -$4.79 |  | -$5.54 | -$33.65 |
| 15m fade, 1 min left | 22 | 11 | -$2.44 | 16 | -$9.91 |  | -$9.42 | -$20.83 |
| 15m BTC-only model, 2 min left, 12c edge | 61 | 16 | -$8.95 | 42 | -$21.80 |  | -$15.09 | -$17.52 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 146 | 133 | +$8.14 | 111 | +$4.40 |  | +$34.62 | +$41.24 |
| 5m buy the 15c dip, sell +10% | 942 | 667 | -$136.13 | 806 | -$163.09 |  | -$358.63 | -$550.14 |
| JUMP, sell when bid beats model [Up] | 353 | 223 | -$22.44 | 246 | -$18.81 | -$66.69 | -$55.36 | -$88.51 |
| JUMP, sell when bid beats model [No] | 367 | 234 | +$4.87 | 253 | -$3.31 | +$15.33 | +$10.03 | +$24.88 |
| JUMP, sell when bid beats model [Both] | 612 | 395 | -$13.50 | 442 | -$15.59 | -$42.89 | -$51.54 | -$48.03 |
| JUMP, sell +50% / -50% [Up] | 353 | 236 | -$17.35 | 246 | -$21.19 | -$60.66 | -$36.86 | -$68.53 |
| JUMP, sell +50% / -50% [No] | 367 | 269 | +$0.22 | 253 | -$3.21 | +$9.49 | +$7.14 | +$6.85 |
| JUMP, sell +50% / -50% [Both] | 612 | 437 | -$12.88 | 442 | -$18.96 | -$48.93 | -$32.49 | -$56.78 |
| JUMP, hold to end [Up] | 353 | 260 | -$28.67 | 246 | -$23.13 | -$95.92 | -$85.78 | -$116.57 |
| JUMP, hold to end [No] | 368 | 298 | +$2.90 | 254 | +$0.87 | +$15.56 | +$25.49 | +$9.12 |
| JUMP, hold to end [Both] | 613 | 485 | -$16.38 | 443 | -$16.93 | -$62.74 | -$48.85 | -$76.79 |
| JUMP any second, sell when bid beats model [Up] | 687 | 354 | -$32.48 | 682 | -$44.68 | -$56.76 | -$87.76 | -$123.42 |
| JUMP any second, sell when bid beats model [No] | 689 | 330 | +$3.69 | 686 | -$13.91 | +$12.26 | +$2.42 | +$15.26 |
| JUMP any second, sell when bid beats model [Both] | 980 | 528 | -$26.41 | 975 | -$40.58 | -$28.25 | -$76.51 | -$77.68 |
| stream copy: lock at 92%+ | 895 | 816 | -$16.18 | 895 | -$16.99 |  | -$70.05 | -$82.21 |
| stream copy: 92%+ or call at 1:00 | 1033 | 911 | -$24.23 | 1026 | -$21.40 |  | -$78.53 | -$110.41 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 186 | 172 | -$1.80 | 150 | -$3.05 |  | -$10.46 | -$9.93 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 186 | 135 | +$2.51 | 150 | +$0.48 |  | +$5.42 | +$9.98 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 186 | 157 | +$2.92 | 150 | -$0.21 |  | +$12.12 | +$13.42 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 186 | 172 | -$1.16 | 150 | -$2.42 |  | -$7.57 | -$6.75 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 186 | 161 | +$2.87 | 150 | +$1.07 |  | +$12.39 | +$13.47 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 186 | 170 | +$2.32 | 150 | +$0.18 |  | +$5.53 | +$10.09 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 186 | 172 | -$1.34 | 150 | -$2.69 |  | -$8.56 | -$7.66 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 186 | 135 | +$2.51 | 150 | +$0.48 |  | +$5.42 | +$9.98 |
| SL 5m, 3 min left, fav 90-97c, no stop | 174 | 162 | -$0.24 | 151 | +$0.51 |  | -$3.31 | -$2.54 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 173 | 118 | +$0.60 | 151 | +$1.10 |  | +$0.92 | +$2.79 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 173 | 140 | +$1.09 | 151 | +$0.58 |  | -$1.82 | +$3.48 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 173 | 159 | -$1.07 | 151 | -$0.22 |  | -$4.86 | -$6.09 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 173 | 138 | +$1.48 | 151 | +$1.40 |  | +$1.31 | +$5.16 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 173 | 149 | -$1.35 | 151 | -$0.68 |  | -$11.68 | -$8.75 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 173 | 160 | -$0.63 | 151 | -$0.02 |  | -$6.07 | -$4.57 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 173 | 118 | +$0.60 | 151 | +$1.10 |  | +$0.92 | +$2.79 |
| SL 15m, 3 min left, fav 90-97c, no stop | 50 | 49 | +$2.92 | 40 | +$1.98 |  | +$13.00 | +$13.80 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 50 | 38 | +$1.19 | 40 | +$0.89 |  | +$3.45 | +$4.52 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 50 | 42 | +$1.18 | 40 | +$0.55 |  | +$5.53 | +$5.28 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 50 | 49 | +$3.03 | 40 | +$2.09 |  | +$13.56 | +$14.37 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 50 | 40 | +$1.14 | 40 | +$0.78 |  | +$4.48 | +$4.65 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 50 | 45 | +$1.58 | 40 | +$1.16 |  | +$8.49 | +$7.03 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 50 | 49 | +$2.99 | 40 | +$2.02 |  | +$13.36 | +$14.16 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 50 | 38 | +$1.19 | 40 | +$0.89 |  | +$3.45 | +$4.52 |
| SL 15m, 5 min left, fav 90-97c, no stop | 63 | 59 | +$0.29 | 60 | +$0.05 |  | -$2.81 | +$0.34 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 62 | 38 | -$0.27 | 59 | -$0.56 |  | -$0.16 | -$1.89 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 62 | 47 | -$0.16 | 59 | -$0.64 |  | -$0.16 | +$0.28 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 62 | 56 | -$0.10 | 59 | -$0.41 |  | -$5.45 | -$1.78 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 62 | 44 | +$0.41 | 59 | -$0.36 |  | +$1.55 | +$1.48 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 62 | 53 | +$0.39 | 59 | -$0.04 |  | -$1.26 | +$0.52 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 62 | 56 | -$0.15 | 59 | -$0.54 |  | -$5.80 | -$2.04 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 62 | 38 | -$0.27 | 59 | -$0.56 |  | -$0.16 | -$1.89 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 2021 | 976 | -$210.79 |
| rest: favorite 70-90c | 1130 | 794 | -$66.86 |
| rest: 3c under model | 1980 | 935 | -$212.82 |
| rest: 15m at best bid | 700 | 349 | -$30.99 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 8525 | $41254.80 | -$3124.80 | 35600 | 101c |
| pair bot: bid and 2c under | 14295 | $70421.40 | -$5121.40 | 62000 | 102c |
| pair bot: tight balance | 7018 | $35371.00 | -$2351.00 | 31170 | 103c |
| pair bot: all window, no balancing | 44961 | $195004.30 | -$16114.30 | 173200 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 9 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$10.33 | 26 | +$8.58 | 33 | +$1.75 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$4.40 | 58 | +$2.60 | 53 | +$1.80 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.49 | 13 | +$1.07 | 17 | +$1.42 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$2.09 | 19 | +$0.40 | 21 | +$1.69 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.02 | 19 | +$0.34 | 21 | +$1.69 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$2.01 | 10 | +$0.82 | 15 | +$1.20 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, no stop | +$1.98 | 19 | +$0.30 | 21 | +$1.69 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$1.40 | 83 | +$0.76 | 68 | +$0.64 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.36 | 8 | +$0.05 | 10 | +$1.31 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | +$1.16 | 19 | -$0.53 | 21 | +$1.69 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.10 | 83 | +$1.31 | 68 | -$0.21 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.10 | 83 | +$1.31 | 68 | -$0.21 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$1.07 | 66 | -$0.55 | 84 | +$1.62 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.89 | 19 | -$0.32 | 21 | +$1.21 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.89 | 19 | -$0.32 | 21 | +$1.21 | watch: only one half is positive |
| JUMP, hold to end [No] | +$0.87 | 123 | +$0.33 | 131 | +$0.54 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.78 | 19 | -$0.34 | 21 | +$1.12 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$0.76 | 9 | -$0.08 | 6 | +$0.84 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$0.58 | 83 | +$1.19 | 68 | -$0.61 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | +$0.55 | 19 | -$0.56 | 21 | +$1.10 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, no stop | +$0.51 | 83 | +$1.80 | 68 | -$1.29 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.48 | 66 | -$0.13 | 84 | +$0.61 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.48 | 66 | -$0.13 | 84 | +$0.61 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$0.18 | 66 | +$0.11 | 84 | +$0.06 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$0.05 | 33 | -$0.77 | 27 | +$0.82 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.02 | 83 | +$1.10 | 68 | -$1.12 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | -$0.04 | 32 | +$0.09 | 27 | -$0.13 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.21 | 66 | -$0.30 | 84 | +$0.09 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.22 | 83 | +$0.80 | 68 | -$1.02 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.36 | 32 | -$0.68 | 27 | +$0.32 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.41 | 32 | -$0.60 | 27 | +$0.19 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.54 | 32 | -$0.61 | 27 | +$0.07 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.56 | 32 | -$0.36 | 27 | -$0.20 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.56 | 32 | -$0.36 | 27 | -$0.20 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$0.64 | 32 | -$0.96 | 27 | +$0.32 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.68 | 83 | +$0.91 | 68 | -$1.59 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$0.78 | 22 | +$0.93 | 26 | -$1.71 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$2.42 | 66 | -$1.98 | 84 | -$0.44 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.69 | 66 | -$2.23 | 84 | -$0.46 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$3.05 | 66 | -$2.58 | 84 | -$0.46 | losing |
| JUMP, sell +50% / -50% [No] | -$3.21 | 123 | +$4.48 | 130 | -$7.69 | losing |
| JUMP, sell when bid beats model [No] | -$3.31 | 123 | +$3.83 | 130 | -$7.14 | losing |
| near close underdog 5m | -$4.27 | 2 | -$2.13 | 2 | -$2.14 | unproven: under 30 trades |
| 15m momentum, 11 min left | -$4.79 | 109 | -$3.15 | 107 | -$1.64 | losing |
| 15m fade, 1 min left | -$9.91 | 8 | -$3.68 | 8 | -$6.23 | unproven: under 30 trades |
| JUMP any second, sell when bid beats model [No] | -$13.91 | 341 | -$1.77 | 345 | -$12.14 | losing |
| JUMP, sell when bid beats model [Both] | -$15.59 | 221 | +$0.13 | 221 | -$15.72 | losing |
| JUMP, hold to end [Both] | -$16.93 | 221 | +$0.87 | 222 | -$17.80 | losing |
| stream copy: lock at 92%+ | -$16.99 | 453 | -$7.75 | 442 | -$9.24 | losing |
| JUMP, sell when bid beats model [Up] | -$18.81 | 121 | -$5.76 | 125 | -$13.05 | losing |
| JUMP, sell +50% / -50% [Both] | -$18.96 | 221 | -$0.82 | 221 | -$18.14 | losing |
| JUMP, sell +50% / -50% [Up] | -$21.19 | 121 | -$8.58 | 125 | -$12.61 | losing |
| stream copy: 92%+ or call at 1:00 | -$21.40 | 513 | -$11.93 | 513 | -$9.46 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$21.80 | 18 | -$10.25 | 24 | -$11.55 | losing |
| JUMP, hold to end [Up] | -$23.13 | 121 | -$6.05 | 125 | -$17.07 | losing |
| JUMP any second, sell when bid beats model [Both] | -$40.58 | 488 | -$10.34 | 487 | -$30.24 | losing |
| JUMP any second, sell when bid beats model [Up] | -$44.68 | 339 | -$21.46 | 343 | -$23.21 | losing |
| 5m buy the 15c dip, sell +10% | -$163.09 | 402 | -$76.65 | 404 | -$86.44 | losing |
