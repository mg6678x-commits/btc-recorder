# Paper results

Updated 2026-12-19 15:30 UTC. 2139 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 52 | 51 | +$3.38 | 41 | +$2.32 |  | +$15.60 | +$15.82 |
| 15m, 3 min left, 90-95c, BTC $50+ | 45 | 44 | +$2.73 | 34 | +$1.67 |  | +$12.77 | +$12.77 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 43 | 40 | +$1.93 | 30 | +$0.54 |  | +$7.48 | +$8.08 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 99 | 66 | -$0.17 | 65 | -$2.24 |  | -$4.55 | -$1.84 |
| 5m underdog, 2 min left, 25-40c | 134 | 45 | +$21.94 | 80 | +$12.14 |  | +$28.28 | +$57.40 |
| 5m volatility gap 3 sigma, 4 min left | 37 | 36 | +$2.95 | 28 | +$2.07 |  | +$17.59 | +$17.59 |
| 15m momentum, 11 min left | 419 | 250 | +$1.51 | 344 | -$11.95 |  | +$20.79 | +$1.74 |
| 15m fade, 1 min left | 38 | 15 | -$14.12 | 30 | -$21.17 |  | -$25.07 | -$37.51 |
| 15m BTC-only model, 2 min left, 12c edge | 87 | 25 | -$3.50 | 62 | -$18.37 |  | -$13.79 | -$25.10 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 228 | 206 | +$10.93 | 177 | +$6.45 |  | +$44.05 | +$54.89 |
| 5m buy the 15c dip, sell +10% | 1446 | 1044 | -$184.82 | 1234 | -$225.57 |  | -$521.08 | -$771.45 |
| JUMP, sell when bid beats model [Up] | 549 | 348 | -$33.30 | 389 | -$27.10 | -$97.07 | -$87.21 | -$134.72 |
| JUMP, sell when bid beats model [No] | 567 | 366 | +$11.54 | 396 | -$0.78 | +$30.52 | +$31.61 | +$52.95 |
| JUMP, sell when bid beats model [Both] | 949 | 617 | -$18.98 | 699 | -$21.14 | -$60.70 | -$77.13 | -$76.62 |
| JUMP, sell +50% / -50% [Up] | 549 | 370 | -$24.07 | 389 | -$27.10 | -$82.89 | -$55.74 | -$92.81 |
| JUMP, sell +50% / -50% [No] | 567 | 418 | +$0.10 | 396 | -$5.71 | +$8.27 | +$17.04 | +$5.74 |
| JUMP, sell +50% / -50% [Both] | 949 | 682 | -$18.08 | 699 | -$24.04 | -$67.35 | -$41.03 | -$80.62 |
| JUMP, hold to end [Up] | 551 | 409 | -$44.37 | 390 | -$35.04 | -$130.11 | -$142.30 | -$194.53 |
| JUMP, hold to end [No] | 569 | 461 | +$2.09 | 397 | -$0.97 | +$31.68 | +$38.48 | +$7.82 |
| JUMP, hold to end [Both] | 952 | 757 | -$25.48 | 701 | -$26.50 | -$73.30 | -$66.48 | -$122.07 |
| JUMP any second, sell when bid beats model [Up] | 1064 | 569 | -$38.02 | 1057 | -$56.84 | -$68.10 | -$104.85 | -$151.61 |
| JUMP any second, sell when bid beats model [No] | 1043 | 496 | +$7.81 | 1040 | -$20.31 | +$21.32 | +$4.50 | +$18.80 |
| JUMP any second, sell when bid beats model [Both] | 1505 | 830 | -$24.18 | 1499 | -$49.67 | -$30.88 | -$106.65 | -$102.21 |
| stream copy: lock at 92%+ | 1375 | 1266 | -$10.26 | 1369 | -$12.74 |  | -$35.63 | -$49.64 |
| stream copy: 92%+ or call at 1:00 | 1587 | 1419 | -$11.03 | 1574 | -$11.77 |  | -$17.54 | -$45.27 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 297 | 281 | +$3.56 | 237 | +$1.35 |  | +$14.80 | +$16.69 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 296 | 213 | +$2.35 | 236 | +$1.60 |  | +$3.99 | +$8.53 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 296 | 250 | +$4.13 | 236 | +$1.64 |  | +$17.97 | +$19.30 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 296 | 280 | +$4.16 | 236 | +$1.94 |  | +$17.53 | +$19.72 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 296 | 262 | +$7.07 | 236 | +$4.26 |  | +$29.33 | +$33.88 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 296 | 276 | +$7.32 | 236 | +$4.16 |  | +$29.45 | +$34.83 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 296 | 280 | +$3.97 | 236 | +$1.67 |  | +$16.49 | +$18.75 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 296 | 213 | +$2.35 | 236 | +$1.60 |  | +$3.99 | +$8.53 |
| SL 5m, 3 min left, fav 90-97c, no stop | 270 | 256 | +$5.19 | 236 | +$6.18 |  | +$22.52 | +$24.42 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 267 | 178 | -$0.26 | 235 | +$0.57 |  | -$2.22 | -$1.57 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 267 | 214 | +$1.47 | 235 | +$1.80 |  | -$3.69 | +$4.98 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 267 | 250 | +$3.54 | 235 | +$5.81 |  | +$16.25 | +$16.71 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 267 | 207 | +$1.11 | 235 | +$1.73 |  | +$0.67 | +$3.66 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 267 | 232 | +$0.44 | 235 | +$2.33 |  | -$9.07 | -$0.70 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 267 | 252 | +$4.68 | 235 | +$5.61 |  | +$19.17 | +$21.80 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 267 | 178 | -$0.26 | 235 | +$0.57 |  | -$2.22 | -$1.57 |
| SL 15m, 3 min left, fav 90-97c, no stop | 80 | 75 | +$0.56 | 68 | -$0.51 |  | -$0.39 | +$1.74 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 80 | 59 | +$1.39 | 68 | +$0.68 |  | +$3.08 | +$5.18 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 80 | 66 | +$1.03 | 68 | -$0.10 |  | +$4.15 | +$4.48 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 80 | 75 | +$1.07 | 68 | +$0.06 |  | +$2.16 | +$4.29 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 80 | 63 | +$0.71 | 68 | -$0.49 |  | +$2.03 | +$2.21 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 80 | 69 | +$0.33 | 68 | -$0.36 |  | +$3.69 | +$1.15 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 80 | 75 | +$0.93 | 68 | -$0.25 |  | +$1.43 | +$3.57 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 80 | 59 | +$1.39 | 68 | +$0.68 |  | +$3.08 | +$5.18 |
| SL 15m, 5 min left, fav 90-97c, no stop | 101 | 95 | +$1.07 | 93 | +$0.28 |  | -$0.35 | +$4.07 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 100 | 66 | +$0.67 | 92 | +$0.29 |  | +$3.13 | +$2.29 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 100 | 79 | +$0.88 | 92 | +$0.44 |  | +$2.40 | +$5.07 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 100 | 92 | +$0.68 | 92 | -$0.18 |  | -$2.99 | +$1.95 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 100 | 75 | +$1.62 | 92 | +$0.75 |  | +$5.38 | +$7.08 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 100 | 88 | +$1.88 | 92 | +$1.14 |  | +$3.70 | +$7.66 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 100 | 92 | +$0.62 | 92 | -$0.31 |  | -$3.33 | +$1.69 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 100 | 66 | +$0.67 | 92 | +$0.29 |  | +$3.13 | +$2.29 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 3101 | 1501 | -$337.05 |
| rest: favorite 70-90c | 1708 | 1217 | -$84.06 |
| rest: 3c under model | 3038 | 1438 | -$340.39 |
| rest: 15m at best bid | 1070 | 534 | -$49.76 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 13108 | $63426.10 | -$4916.10 | 54720 | 101c |
| pair bot: bid and 2c under | 21799 | $107662.80 | -$8232.80 | 94350 | 102c |
| pair bot: tight balance | 10717 | $54000.20 | -$3800.20 | 47510 | 104c |
| pair bot: all window, no balancing | 68687 | $296882.80 | -$25412.80 | 262500 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 14 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$12.14 | 45 | +$4.29 | 35 | +$7.85 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$6.45 | 84 | +$3.73 | 93 | +$2.72 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$6.18 | 117 | +$0.27 | 119 | +$5.91 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$5.81 | 117 | -$0.46 | 118 | +$6.26 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.61 | 117 | -$0.26 | 118 | +$5.87 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.26 | 110 | +$0.44 | 126 | +$3.81 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$4.16 | 110 | +$0.38 | 126 | +$3.78 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$2.33 | 117 | -$0.29 | 118 | +$2.61 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.32 | 25 | +$2.15 | 16 | +$0.17 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$2.07 | 11 | +$0.22 | 17 | +$1.86 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$1.94 | 110 | -$2.26 | 126 | +$4.20 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$1.80 | 117 | +$0.69 | 118 | +$1.11 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$1.73 | 117 | +$0.63 | 118 | +$1.10 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$1.67 | 20 | +$1.67 | 14 | -$0.00 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.67 | 110 | -$2.54 | 126 | +$4.20 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.64 | 110 | +$0.61 | 126 | +$1.03 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.60 | 110 | +$0.66 | 126 | +$0.94 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.60 | 110 | +$0.66 | 126 | +$0.94 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$1.35 | 110 | -$2.89 | 127 | +$4.24 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$1.14 | 48 | +$0.11 | 44 | +$1.03 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$0.75 | 48 | -$0.31 | 44 | +$1.06 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.68 | 34 | +$0.52 | 34 | +$0.16 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.68 | 34 | +$0.52 | 34 | +$0.16 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.57 | 117 | +$1.31 | 118 | -$0.75 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.57 | 117 | +$1.31 | 118 | -$0.75 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.54 | 11 | +$0.60 | 19 | -$0.06 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$0.44 | 48 | -$0.72 | 44 | +$1.16 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.29 | 48 | -$0.32 | 44 | +$0.61 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.29 | 48 | -$0.32 | 44 | +$0.61 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$0.28 | 49 | -$0.70 | 44 | +$0.99 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.06 | 34 | +$1.72 | 34 | -$1.66 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.10 | 34 | +$0.17 | 34 | -$0.27 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.18 | 48 | -$0.53 | 44 | +$0.35 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.25 | 34 | +$1.65 | 34 | -$1.90 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.31 | 48 | -$0.54 | 44 | +$0.23 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.36 | 34 | +$0.79 | 34 | -$1.15 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.49 | 34 | +$0.41 | 34 | -$0.91 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.51 | 34 | +$1.61 | 34 | -$2.12 | losing |
| JUMP, sell when bid beats model [No] | -$0.78 | 200 | -$3.21 | 196 | +$2.43 | losing |
| JUMP, hold to end [No] | -$0.97 | 201 | -$4.13 | 196 | +$3.16 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$2.24 | 36 | -$2.51 | 29 | +$0.26 | losing |
| near close underdog 5m | -$4.27 | 4 | -$4.27 | 0 | +$0.00 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$5.71 | 200 | -$4.03 | 196 | -$1.69 | losing |
| stream copy: 92%+ or call at 1:00 | -$11.77 | 781 | -$16.93 | 793 | +$5.16 | losing |
| 15m momentum, 11 min left | -$11.95 | 165 | +$4.69 | 179 | -$16.64 | losing |
| stream copy: lock at 92%+ | -$12.74 | 690 | -$12.76 | 679 | +$0.02 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$18.37 | 29 | -$12.80 | 33 | -$5.56 | losing |
| JUMP any second, sell when bid beats model [No] | -$20.31 | 535 | -$9.13 | 505 | -$11.18 | losing |
| JUMP, sell when bid beats model [Both] | -$21.14 | 343 | -$7.47 | 356 | -$13.67 | losing |
| 15m fade, 1 min left | -$21.17 | 11 | -$5.79 | 19 | -$15.38 | losing |
| JUMP, sell +50% / -50% [Both] | -$24.04 | 343 | -$10.15 | 356 | -$13.89 | losing |
| JUMP, hold to end [Both] | -$26.50 | 344 | -$6.32 | 357 | -$20.18 | losing |
| JUMP, sell when bid beats model [Up] | -$27.10 | 187 | -$9.45 | 202 | -$17.65 | losing |
| JUMP, sell +50% / -50% [Up] | -$27.10 | 187 | -$11.27 | 202 | -$15.83 | losing |
| JUMP, hold to end [Up] | -$35.04 | 187 | -$10.24 | 203 | -$24.79 | losing |
| JUMP any second, sell when bid beats model [Both] | -$49.67 | 744 | -$22.70 | 755 | -$26.97 | losing |
| JUMP any second, sell when bid beats model [Up] | -$56.84 | 508 | -$31.77 | 549 | -$25.07 | losing |
| 5m buy the 15c dip, sell +10% | -$225.57 | 617 | -$128.99 | 617 | -$96.58 | losing |
