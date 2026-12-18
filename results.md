# Paper results

Updated 2026-12-18 13:22 UTC. 1720 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 44 | 44 | +$3.85 | 35 | +$2.92 |  | +$18.25 | +$18.25 |
| 15m, 3 min left, 90-95c, BTC $50+ | 38 | 38 | +$3.27 | 29 | +$2.34 |  | +$15.50 | +$15.50 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 35 | 32 | +$1.03 | 23 | -$0.29 |  | +$3.30 | +$3.57 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 88 | 57 | -$2.95 | 57 | -$3.74 |  | -$13.03 | -$15.38 |
| 5m underdog, 2 min left, 25-40c | 119 | 40 | +$18.76 | 70 | +$6.21 |  | +$28.64 | +$55.02 |
| 5m volatility gap 3 sigma, 4 min left | 30 | 29 | +$2.33 | 21 | +$1.46 |  | +$14.44 | +$14.44 |
| 15m momentum, 11 min left | 334 | 200 | -$10.65 | 275 | -$0.74 |  | +$7.05 | -$24.76 |
| 15m fade, 1 min left | 28 | 13 | -$6.37 | 21 | -$14.10 |  | -$16.31 | -$28.74 |
| 15m BTC-only model, 2 min left, 12c edge | 70 | 20 | -$8.30 | 49 | -$20.17 |  | -$13.93 | -$20.15 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 179 | 163 | +$9.73 | 140 | +$5.49 |  | +$40.77 | +$48.86 |
| 5m buy the 15c dip, sell +10% | 1161 | 829 | -$160.96 | 988 | -$196.08 |  | -$424.53 | -$654.31 |
| JUMP, sell when bid beats model [Up] | 433 | 272 | -$28.19 | 311 | -$23.54 | -$87.53 | -$67.21 | -$108.85 |
| JUMP, sell when bid beats model [No] | 455 | 286 | +$5.49 | 320 | -$4.95 | +$14.97 | +$13.84 | +$26.51 |
| JUMP, sell when bid beats model [Both] | 757 | 483 | -$18.64 | 560 | -$20.59 | -$63.14 | -$63.77 | -$70.01 |
| JUMP, sell +50% / -50% [Up] | 433 | 290 | -$19.02 | 311 | -$22.58 | -$72.35 | -$35.63 | -$68.48 |
| JUMP, sell +50% / -50% [No] | 455 | 330 | -$3.61 | 320 | -$8.17 | -$2.67 | -$4.85 | -$14.09 |
| JUMP, sell +50% / -50% [Both] | 757 | 537 | -$18.57 | 560 | -$24.75 | -$73.07 | -$50.40 | -$85.83 |
| JUMP, hold to end [Up] | 433 | 321 | -$32.38 | 311 | -$24.13 | -$103.49 | -$97.02 | -$136.02 |
| JUMP, hold to end [No] | 456 | 367 | -$0.30 | 321 | -$1.47 | +$13.25 | +$14.44 | -$9.45 |
| JUMP, hold to end [Both] | 758 | 600 | -$20.83 | 561 | -$19.25 | -$71.20 | -$52.79 | -$93.28 |
| JUMP any second, sell when bid beats model [Up] | 846 | 439 | -$32.41 | 840 | -$48.24 | -$54.91 | -$79.38 | -$120.99 |
| JUMP any second, sell when bid beats model [No] | 853 | 405 | +$0.82 | 850 | -$22.07 | +$7.21 | -$4.93 | +$4.44 |
| JUMP any second, sell when bid beats model [Both] | 1209 | 654 | -$27.74 | 1204 | -$47.17 | -$33.54 | -$92.54 | -$100.14 |
| stream copy: lock at 92%+ | 1095 | 1001 | -$15.77 | 1094 | -$17.33 |  | -$62.56 | -$77.81 |
| stream copy: 92%+ or call at 1:00 | 1274 | 1128 | -$19.22 | 1264 | -$18.42 |  | -$58.63 | -$88.14 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 225 | 210 | -$0.13 | 183 | -$1.33 |  | -$2.75 | -$1.62 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 225 | 162 | +$2.33 | 183 | +$1.47 |  | +$4.10 | +$8.84 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 225 | 189 | +$2.85 | 183 | +$0.53 |  | +$10.95 | +$12.69 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 225 | 210 | +$0.51 | 183 | -$0.70 |  | +$0.13 | +$1.56 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 225 | 197 | +$4.38 | 183 | +$2.84 |  | +$18.82 | +$20.85 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 225 | 207 | +$3.85 | 183 | +$1.74 |  | +$11.88 | +$17.66 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 225 | 210 | +$0.33 | 183 | -$0.97 |  | -$0.85 | +$0.65 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 225 | 162 | +$2.33 | 183 | +$1.47 |  | +$4.10 | +$8.84 |
| SL 5m, 3 min left, fav 90-97c, no stop | 217 | 203 | +$0.87 | 190 | +$2.38 |  | +$0.95 | +$2.85 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 215 | 145 | +$0.12 | 189 | +$0.74 |  | -$0.06 | +$1.10 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 215 | 172 | +$0.84 | 189 | +$0.72 |  | -$3.50 | +$2.30 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 215 | 199 | +$0.05 | 189 | +$2.01 |  | -$0.54 | -$0.65 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 215 | 166 | +$0.39 | 189 | +$1.07 |  | -$0.79 | +$0.80 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 215 | 186 | -$0.73 | 189 | +$0.55 |  | -$10.52 | -$6.07 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 215 | 200 | +$0.45 | 189 | +$1.82 |  | -$1.97 | +$0.65 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 215 | 145 | +$0.12 | 189 | +$0.74 |  | -$0.06 | +$1.10 |
| SL 15m, 3 min left, fav 90-97c, no stop | 60 | 58 | +$2.56 | 50 | +$1.65 |  | +$10.60 | +$11.96 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 60 | 44 | +$1.11 | 50 | +$0.69 |  | +$3.17 | +$4.07 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 60 | 49 | +$0.71 | 50 | -$0.05 |  | +$4.34 | +$3.16 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 60 | 58 | +$2.73 | 50 | +$1.83 |  | +$11.42 | +$12.78 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 60 | 46 | +$0.46 | 50 | +$0.06 |  | +$2.43 | +$1.23 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 60 | 52 | +$0.69 | 50 | +$0.24 |  | +$6.65 | +$3.23 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 60 | 58 | +$2.66 | 50 | +$1.70 |  | +$11.06 | +$12.42 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 60 | 44 | +$1.11 | 50 | +$0.69 |  | +$3.17 | +$4.07 |
| SL 15m, 5 min left, fav 90-97c, no stop | 74 | 69 | -$0.06 | 71 | -$0.33 |  | -$5.15 | -$1.44 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 73 | 47 | +$0.08 | 70 | -$0.08 |  | +$1.19 | -$0.27 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 73 | 57 | +$0.25 | 70 | -$0.26 |  | +$0.87 | +$2.20 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 73 | 66 | -$0.45 | 70 | -$0.80 |  | -$7.79 | -$3.56 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 73 | 54 | +$0.93 | 70 | +$0.15 |  | +$3.01 | +$3.94 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 73 | 63 | +$0.72 | 70 | +$0.34 |  | -$0.53 | +$2.06 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 73 | 66 | -$0.50 | 70 | -$0.92 |  | -$8.13 | -$3.82 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 73 | 47 | +$0.08 | 70 | -$0.08 |  | +$1.19 | -$0.27 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 2491 | 1205 | -$258.52 |
| rest: favorite 70-90c | 1398 | 991 | -$72.23 |
| rest: 3c under model | 2441 | 1155 | -$261.46 |
| rest: 15m at best bid | 860 | 429 | -$42.64 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 10568 | $51173.30 | -$3843.30 | 44140 | 101c |
| pair bot: bid and 2c under | 17674 | $87154.70 | -$6294.70 | 76660 | 102c |
| pair bot: tight balance | 8662 | $43618.40 | -$2908.40 | 38440 | 103c |
| pair bot: all window, no balancing | 55428 | $240441.10 | -$19631.10 | 213470 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 16 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$6.21 | 33 | +$14.04 | 37 | -$7.84 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$5.49 | 75 | +$2.13 | 65 | +$3.36 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.92 | 20 | +$1.77 | 15 | +$1.15 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$2.84 | 87 | -$0.01 | 96 | +$2.85 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, no stop | +$2.38 | 100 | +$1.11 | 90 | +$1.27 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$2.34 | 15 | +$1.30 | 14 | +$1.05 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$2.01 | 100 | +$0.32 | 89 | +$1.69 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.83 | 26 | +$1.10 | 24 | +$0.73 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.82 | 100 | +$0.55 | 89 | +$1.27 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$1.74 | 87 | -$0.18 | 96 | +$1.92 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.70 | 26 | +$1.03 | 24 | +$0.67 | holding up |
| SL 15m, 3 min left, fav 90-97c, no stop | +$1.65 | 26 | +$1.00 | 24 | +$0.66 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.47 | 87 | +$0.57 | 96 | +$0.90 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.47 | 87 | +$0.57 | 96 | +$0.90 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$1.46 | 11 | +$0.22 | 10 | +$1.24 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$1.07 | 100 | +$0.82 | 89 | +$0.25 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.74 | 100 | +$1.24 | 89 | -$0.50 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.74 | 100 | +$1.24 | 89 | -$0.50 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$0.72 | 100 | +$1.16 | 89 | -$0.45 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.69 | 26 | +$0.38 | 24 | +$0.31 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.69 | 26 | +$0.38 | 24 | +$0.31 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$0.55 | 100 | +$0.36 | 89 | +$0.19 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.53 | 87 | +$0.20 | 96 | +$0.33 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$0.34 | 42 | -$0.25 | 28 | +$0.58 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | +$0.24 | 26 | +$0.17 | 24 | +$0.07 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$0.15 | 42 | -$0.49 | 28 | +$0.64 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.06 | 26 | +$0.36 | 24 | -$0.29 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.05 | 26 | +$0.14 | 24 | -$0.19 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.08 | 42 | -$0.42 | 28 | +$0.34 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.08 | 42 | -$0.42 | 28 | +$0.34 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$0.26 | 42 | -$0.81 | 28 | +$0.55 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.29 | 8 | +$0.05 | 15 | -$0.35 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.33 | 43 | -$1.06 | 28 | +$0.73 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$0.70 | 87 | -$1.76 | 96 | +$1.06 | losing |
| 15m momentum, 11 min left | -$0.74 | 133 | -$2.71 | 142 | +$1.97 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.80 | 42 | -$0.89 | 28 | +$0.10 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.92 | 42 | -$0.90 | 28 | -$0.03 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.97 | 87 | -$2.02 | 96 | +$1.04 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$1.33 | 87 | -$2.37 | 96 | +$1.04 | losing |
| JUMP, hold to end [No] | -$1.47 | 157 | +$4.32 | 164 | -$5.79 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$3.74 | 29 | -$1.41 | 28 | -$2.32 | losing |
| near close underdog 5m | -$4.27 | 2 | -$2.13 | 2 | -$2.14 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$4.95 | 157 | +$3.76 | 163 | -$8.71 | losing |
| JUMP, sell +50% / -50% [No] | -$8.17 | 157 | +$3.93 | 163 | -$12.09 | losing |
| 15m fade, 1 min left | -$14.10 | 10 | -$4.72 | 11 | -$9.37 | unproven: under 30 trades |
| stream copy: lock at 92%+ | -$17.33 | 561 | -$7.03 | 533 | -$10.29 | losing |
| stream copy: 92%+ or call at 1:00 | -$18.42 | 635 | -$13.07 | 629 | -$5.35 | losing |
| JUMP, hold to end [Both] | -$19.25 | 277 | -$0.27 | 284 | -$18.98 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$20.17 | 25 | -$11.81 | 24 | -$8.37 | losing |
| JUMP, sell when bid beats model [Both] | -$20.59 | 277 | +$0.91 | 283 | -$21.50 | losing |
| JUMP any second, sell when bid beats model [No] | -$22.07 | 425 | -$4.79 | 425 | -$17.28 | losing |
| JUMP, sell +50% / -50% [Up] | -$22.58 | 149 | -$9.16 | 162 | -$13.43 | losing |
| JUMP, sell when bid beats model [Up] | -$23.54 | 149 | -$4.75 | 162 | -$18.80 | losing |
| JUMP, hold to end [Up] | -$24.13 | 149 | -$7.96 | 162 | -$16.17 | losing |
| JUMP, sell +50% / -50% [Both] | -$24.75 | 277 | -$2.77 | 283 | -$21.98 | losing |
| JUMP any second, sell when bid beats model [Both] | -$47.17 | 604 | -$14.04 | 600 | -$33.14 | losing |
| JUMP any second, sell when bid beats model [Up] | -$48.24 | 414 | -$25.86 | 426 | -$22.37 | losing |
| 5m buy the 15c dip, sell +10% | -$196.08 | 502 | -$106.02 | 486 | -$90.07 | losing |
