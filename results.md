# Paper results

Updated 2026-12-19 03:26 UTC. 1943 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 6 | 0 | -$6.12 | 4 | -$4.27 |  | -$6.12 | -$6.12 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 50 | 50 | +$4.30 | 39 | +$3.26 |  | +$20.53 | +$20.53 |
| 15m, 3 min left, 90-95c, BTC $50+ | 44 | 44 | +$3.73 | 33 | +$2.68 |  | +$17.78 | +$17.78 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 35 | 32 | +$1.03 | 23 | -$0.29 |  | +$3.30 | +$3.57 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 88 | 57 | -$2.95 | 57 | -$3.74 |  | -$13.03 | -$15.38 |
| 5m underdog, 2 min left, 25-40c | 126 | 41 | +$15.11 | 74 | +$5.84 |  | +$21.94 | +$47.31 |
| 5m volatility gap 3 sigma, 4 min left | 34 | 33 | +$2.68 | 25 | +$1.79 |  | +$16.24 | +$16.24 |
| 15m momentum, 11 min left | 379 | 225 | -$3.01 | 310 | -$11.35 |  | +$3.44 | -$30.31 |
| 15m fade, 1 min left | 30 | 13 | -$8.41 | 23 | -$16.22 |  | -$18.35 | -$30.78 |
| 15m BTC-only model, 2 min left, 12c edge | 79 | 22 | -$5.92 | 56 | -$16.04 |  | -$14.19 | -$25.49 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 199 | 180 | +$9.84 | 156 | +$5.53 |  | +$38.30 | +$49.12 |
| 5m buy the 15c dip, sell +10% | 1311 | 940 | -$178.32 | 1115 | -$210.78 |  | -$489.93 | -$739.63 |
| JUMP, sell when bid beats model [Up] | 486 | 309 | -$28.55 | 343 | -$24.24 | -$88.37 | -$73.57 | -$111.90 |
| JUMP, sell when bid beats model [No] | 512 | 326 | +$6.92 | 359 | -$3.73 | +$19.21 | +$16.08 | +$31.88 |
| JUMP, sell when bid beats model [Both] | 850 | 550 | -$17.54 | 625 | -$20.05 | -$59.62 | -$69.10 | -$65.44 |
| JUMP, sell +50% / -50% [Up] | 486 | 329 | -$18.48 | 343 | -$23.80 | -$73.07 | -$38.77 | -$66.87 |
| JUMP, sell +50% / -50% [No] | 512 | 373 | -$3.19 | 359 | -$8.24 | -$1.18 | +$0.57 | -$9.90 |
| JUMP, sell +50% / -50% [Both] | 850 | 608 | -$17.06 | 625 | -$24.48 | -$70.10 | -$40.69 | -$74.11 |
| JUMP, hold to end [Up] | 487 | 363 | -$35.07 | 343 | -$27.15 | -$113.47 | -$117.56 | -$151.94 |
| JUMP, hold to end [No] | 513 | 412 | -$2.60 | 360 | -$2.62 | +$11.02 | +$13.83 | -$15.25 |
| JUMP, hold to end [Both] | 852 | 676 | -$22.42 | 626 | -$20.81 | -$76.51 | -$59.32 | -$104.91 |
| JUMP any second, sell when bid beats model [Up] | 957 | 508 | -$33.06 | 951 | -$49.18 | -$56.10 | -$84.12 | -$128.11 |
| JUMP any second, sell when bid beats model [No] | 951 | 457 | +$7.06 | 948 | -$18.97 | +$16.61 | +$8.05 | +$23.52 |
| JUMP any second, sell when bid beats model [Both] | 1364 | 746 | -$26.45 | 1359 | -$48.17 | -$30.70 | -$98.92 | -$98.77 |
| stream copy: lock at 92%+ | 1249 | 1150 | -$9.56 | 1245 | -$11.68 |  | -$35.51 | -$47.15 |
| stream copy: 92%+ or call at 1:00 | 1440 | 1287 | -$12.26 | 1428 | -$12.39 |  | -$24.65 | -$52.90 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 265 | 250 | +$2.39 | 211 | +$0.43 |  | +$9.81 | +$10.94 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 264 | 190 | +$2.45 | 210 | +$1.43 |  | +$3.65 | +$8.95 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 264 | 224 | +$4.00 | 210 | +$1.48 |  | +$16.14 | +$18.23 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 264 | 249 | +$2.98 | 210 | +$1.02 |  | +$12.49 | +$13.91 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 264 | 233 | +$5.90 | 210 | +$3.70 |  | +$24.62 | +$28.27 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 264 | 246 | +$6.32 | 210 | +$3.46 |  | +$24.23 | +$30.01 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 264 | 249 | +$2.80 | 210 | +$0.75 |  | +$11.50 | +$13.00 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 264 | 190 | +$2.45 | 210 | +$1.43 |  | +$3.65 | +$8.95 |
| SL 5m, 3 min left, fav 90-97c, no stop | 245 | 231 | +$3.05 | 212 | +$4.03 |  | +$11.81 | +$13.71 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 242 | 162 | -$0.02 | 211 | +$0.77 |  | -$1.38 | -$0.04 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 242 | 195 | +$1.66 | 211 | +$1.83 |  | -$1.70 | +$6.19 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 242 | 225 | +$1.40 | 211 | +$3.66 |  | +$5.54 | +$6.00 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 242 | 189 | +$1.38 | 211 | +$1.88 |  | +$2.59 | +$5.50 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 242 | 211 | +$0.37 | 211 | +$1.87 |  | -$6.52 | -$0.76 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 242 | 227 | +$2.54 | 211 | +$3.47 |  | +$8.47 | +$11.09 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 242 | 162 | -$0.02 | 211 | +$0.77 |  | -$1.38 | -$0.04 |
| SL 15m, 3 min left, fav 90-97c, no stop | 72 | 68 | +$1.19 | 60 | +$0.15 |  | +$3.41 | +$4.97 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 72 | 53 | +$1.34 | 60 | +$0.74 |  | +$2.93 | +$4.96 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 72 | 59 | +$0.90 | 60 | -$0.26 |  | +$4.15 | +$3.91 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 72 | 68 | +$1.61 | 60 | +$0.58 |  | +$5.52 | +$7.09 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 72 | 56 | +$0.51 | 60 | -$0.72 |  | +$1.68 | +$1.29 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 72 | 62 | +$0.23 | 60 | -$0.41 |  | +$3.91 | +$0.79 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 72 | 68 | +$1.48 | 60 | +$0.34 |  | +$4.85 | +$6.42 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 72 | 53 | +$1.34 | 60 | +$0.74 |  | +$2.93 | +$4.96 |
| SL 15m, 5 min left, fav 90-97c, no stop | 87 | 81 | -$0.09 | 81 | -$0.68 |  | -$6.06 | -$1.71 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 86 | 56 | +$0.34 | 80 | -$0.09 |  | +$2.11 | +$0.85 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 86 | 67 | +$0.35 | 80 | -$0.20 |  | +$0.81 | +$2.60 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 86 | 78 | -$0.48 | 80 | -$1.14 |  | -$8.70 | -$3.82 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 86 | 63 | +$0.90 | 80 | -$0.05 |  | +$2.92 | +$3.69 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 86 | 74 | +$0.72 | 80 | +$0.18 |  | -$2.02 | +$1.89 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 86 | 78 | -$0.53 | 80 | -$1.27 |  | -$9.04 | -$4.08 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 86 | 56 | +$0.34 | 80 | -$0.09 |  | +$2.11 | +$0.85 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 2818 | 1365 | -$300.45 |
| rest: favorite 70-90c | 1556 | 1110 | -$72.65 |
| rest: 3c under model | 2760 | 1307 | -$308.97 |
| rest: 15m at best bid | 972 | 485 | -$44.20 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 11912 | $57648.80 | -$4488.80 | 49670 | 101c |
| pair bot: bid and 2c under | 19816 | $97808.70 | -$7418.70 | 85760 | 102c |
| pair bot: tight balance | 9744 | $49076.30 | -$3396.30 | 43200 | 104c |
| pair bot: all window, no balancing | 62344 | $269799.00 | -$22719.00 | 239010 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 17 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$5.84 | 36 | +$13.76 | 38 | -$7.92 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$5.53 | 81 | +$3.09 | 75 | +$2.44 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$4.03 | 110 | +$1.88 | 102 | +$2.16 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.70 | 104 | +$0.61 | 106 | +$3.09 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$3.66 | 110 | +$1.09 | 101 | +$2.58 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.47 | 110 | +$1.32 | 101 | +$2.15 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.46 | 104 | +$0.73 | 106 | +$2.73 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$3.26 | 23 | +$2.01 | 16 | +$1.25 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$2.68 | 18 | +$1.53 | 15 | +$1.15 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$1.88 | 110 | +$1.35 | 101 | +$0.54 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$1.87 | 110 | +$1.13 | 101 | +$0.74 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$1.83 | 110 | +$1.50 | 101 | +$0.32 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$1.79 | 11 | +$0.22 | 14 | +$1.57 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.48 | 104 | +$0.88 | 106 | +$0.60 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.43 | 104 | +$0.87 | 106 | +$0.56 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.43 | 104 | +$0.87 | 106 | +$0.56 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$1.02 | 104 | -$1.55 | 106 | +$2.57 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.77 | 110 | +$1.51 | 101 | -$0.74 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.77 | 110 | +$1.51 | 101 | -$0.74 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.75 | 104 | -$1.82 | 106 | +$2.57 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.74 | 30 | +$0.58 | 30 | +$0.16 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.74 | 30 | +$0.58 | 30 | +$0.16 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.58 | 30 | +$1.48 | 30 | -$0.90 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$0.43 | 104 | -$2.17 | 107 | +$2.61 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.34 | 30 | +$1.41 | 30 | -$1.07 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$0.18 | 46 | +$0.01 | 34 | +$0.17 | holding up |
| SL 15m, 3 min left, fav 90-97c, no stop | +$0.15 | 30 | +$1.37 | 30 | -$1.22 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.05 | 46 | -$0.42 | 34 | +$0.38 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.09 | 46 | -$0.43 | 34 | +$0.34 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.09 | 46 | -$0.43 | 34 | +$0.34 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$0.20 | 46 | -$0.83 | 34 | +$0.63 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.26 | 30 | +$0.26 | 30 | -$0.52 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.29 | 11 | +$0.60 | 12 | -$0.89 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.41 | 30 | +$0.55 | 30 | -$0.95 | losing |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.68 | 47 | -$0.81 | 34 | +$0.13 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.72 | 30 | +$0.49 | 30 | -$1.21 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$1.14 | 46 | -$0.64 | 34 | -$0.50 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.27 | 46 | -$0.64 | 34 | -$0.62 | losing |
| JUMP, hold to end [No] | -$2.62 | 177 | +$0.69 | 183 | -$3.31 | losing |
| JUMP, sell when bid beats model [No] | -$3.73 | 177 | +$2.53 | 182 | -$6.26 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$3.74 | 36 | -$2.51 | 21 | -$1.23 | losing |
| near close underdog 5m | -$4.27 | 2 | -$2.13 | 2 | -$2.14 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$8.24 | 177 | +$0.20 | 182 | -$8.44 | losing |
| 15m momentum, 11 min left | -$11.35 | 150 | +$7.43 | 160 | -$18.77 | losing |
| stream copy: lock at 92%+ | -$11.68 | 630 | -$8.48 | 615 | -$3.20 | losing |
| stream copy: 92%+ or call at 1:00 | -$12.39 | 715 | -$11.61 | 713 | -$0.78 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$16.04 | 26 | -$12.87 | 30 | -$3.17 | losing |
| 15m fade, 1 min left | -$16.22 | 10 | -$4.72 | 13 | -$11.50 | unproven: under 30 trades |
| JUMP any second, sell when bid beats model [No] | -$18.97 | 480 | -$4.43 | 468 | -$14.53 | losing |
| JUMP, sell when bid beats model [Both] | -$20.05 | 313 | -$0.82 | 312 | -$19.23 | losing |
| JUMP, hold to end [Both] | -$20.81 | 313 | -$3.75 | 313 | -$17.06 | losing |
| JUMP, sell +50% / -50% [Up] | -$23.80 | 171 | -$11.71 | 172 | -$12.09 | losing |
| JUMP, sell when bid beats model [Up] | -$24.24 | 171 | -$6.80 | 172 | -$17.45 | losing |
| JUMP, sell +50% / -50% [Both] | -$24.48 | 313 | -$6.89 | 312 | -$17.59 | losing |
| JUMP, hold to end [Up] | -$27.15 | 171 | -$9.08 | 172 | -$18.07 | losing |
| JUMP any second, sell when bid beats model [Both] | -$48.17 | 681 | -$13.62 | 678 | -$34.55 | losing |
| JUMP any second, sell when bid beats model [Up] | -$49.18 | 464 | -$21.86 | 487 | -$27.32 | losing |
| 5m buy the 15c dip, sell +10% | -$210.78 | 566 | -$128.18 | 549 | -$82.60 | losing |
