# Paper results

Updated 2026-12-20 11:37 UTC. 2460 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 7 | 0 | -$7.14 | 5 | -$5.33 |  | -$7.14 | -$7.14 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 61 | 59 | +$3.05 | 49 | +$1.92 |  | +$13.62 | +$14.05 |
| 15m, 3 min left, 90-95c, BTC $50+ | 48 | 46 | +$1.87 | 37 | +$0.81 |  | +$10.91 | +$8.35 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 44 | 41 | +$2.11 | 31 | +$0.72 |  | +$8.35 | +$8.95 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 112 | 76 | +$1.36 | 76 | -$0.28 |  | -$4.59 | +$4.44 |
| 5m underdog, 2 min left, 25-40c | 145 | 48 | +$20.57 | 87 | +$12.32 |  | +$25.54 | +$51.61 |
| 5m volatility gap 3 sigma, 4 min left | 43 | 41 | +$2.53 | 32 | +$2.57 |  | +$14.39 | +$15.26 |
| 15m momentum, 11 min left | 478 | 290 | +$5.52 | 397 | -$10.13 |  | +$18.07 | +$13.19 |
| 15m fade, 1 min left | 47 | 18 | -$19.79 | 36 | -$25.05 |  | -$33.77 | -$47.23 |
| 15m BTC-only model, 2 min left, 12c edge | 100 | 26 | -$15.03 | 71 | -$26.03 |  | -$27.36 | -$38.66 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 248 | 222 | +$10.36 | 192 | +$6.15 |  | +$38.46 | +$51.36 |
| 5m buy the 15c dip, sell +10% | 1672 | 1208 | -$205.97 | 1434 | -$256.98 |  | -$587.03 | -$870.99 |
| JUMP, sell when bid beats model [Up] | 632 | 408 | -$30.36 | 448 | -$28.37 | -$84.56 | -$78.54 | -$121.89 |
| JUMP, sell when bid beats model [No] | 667 | 426 | +$8.44 | 470 | -$3.11 | +$28.96 | +$25.18 | +$47.73 |
| JUMP, sell when bid beats model [Both] | 1108 | 723 | -$18.66 | 817 | -$22.73 | -$48.81 | -$72.53 | -$70.86 |
| JUMP, sell +50% / -50% [Up] | 632 | 434 | -$19.55 | 448 | -$25.30 | -$65.91 | -$32.25 | -$70.61 |
| JUMP, sell +50% / -50% [No] | 667 | 492 | +$2.04 | 470 | -$2.87 | +$13.35 | +$21.98 | +$12.11 |
| JUMP, sell +50% / -50% [Both] | 1108 | 803 | -$12.08 | 817 | -$19.86 | -$48.77 | -$4.37 | -$43.54 |
| JUMP, hold to end [Up] | 635 | 477 | -$41.51 | 450 | -$35.15 | -$121.04 | -$131.07 | -$181.31 |
| JUMP, hold to end [No] | 669 | 538 | -$1.89 | 471 | -$1.81 | +$35.31 | +$20.00 | -$13.64 |
| JUMP, hold to end [Both] | 1112 | 887 | -$22.09 | 820 | -$22.83 | -$50.92 | -$54.11 | -$95.95 |
| JUMP any second, sell when bid beats model [Up] | 1227 | 653 | -$43.66 | 1220 | -$67.82 | -$74.89 | -$108.75 | -$164.00 |
| JUMP any second, sell when bid beats model [No] | 1207 | 567 | +$5.06 | 1200 | -$28.97 | +$21.43 | -$5.89 | +$10.31 |
| JUMP any second, sell when bid beats model [Both] | 1735 | 942 | -$38.28 | 1727 | -$70.32 | -$44.85 | -$135.14 | -$159.49 |
| stream copy: lock at 92%+ | 1574 | 1451 | -$10.81 | 1566 | -$13.83 |  | -$32.11 | -$50.53 |
| stream copy: 92%+ or call at 1:00 | 1828 | 1633 | -$12.78 | 1811 | -$17.11 |  | -$18.49 | -$50.60 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 342 | 323 | +$3.65 | 273 | +$1.88 |  | +$13.04 | +$16.95 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 341 | 246 | +$1.39 | 272 | +$1.36 |  | -$3.61 | +$3.13 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 341 | 287 | +$3.48 | 272 | +$1.29 |  | +$12.54 | +$15.64 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 341 | 321 | +$3.43 | 272 | +$2.18 |  | +$10.29 | +$15.58 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 341 | 300 | +$6.55 | 272 | +$3.96 |  | +$24.39 | +$30.91 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 341 | 315 | +$6.34 | 272 | +$3.22 |  | +$21.85 | +$29.69 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 341 | 322 | +$4.09 | 272 | +$2.21 |  | +$14.84 | +$19.12 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 341 | 246 | +$1.35 | 272 | +$1.36 |  | -$3.77 | +$2.96 |
| SL 5m, 3 min left, fav 90-97c, no stop | 302 | 287 | +$6.45 | 264 | +$7.22 |  | +$28.00 | +$30.62 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 298 | 201 | -$0.30 | 262 | +$0.61 |  | -$3.25 | -$2.23 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 298 | 241 | +$1.99 | 262 | +$2.03 |  | -$2.71 | +$7.25 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 298 | 280 | +$4.93 | 262 | +$6.93 |  | +$22.38 | +$23.56 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 298 | 234 | +$1.60 | 262 | +$1.94 |  | +$1.49 | +$5.81 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 298 | 262 | +$1.95 | 262 | +$3.50 |  | -$2.34 | +$6.76 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 298 | 282 | +$6.00 | 262 | +$6.71 |  | +$24.98 | +$28.33 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 298 | 201 | -$0.30 | 262 | +$0.61 |  | -$3.25 | -$2.23 |
| SL 15m, 3 min left, fav 90-97c, no stop | 98 | 92 | +$0.71 | 84 | -$0.50 |  | -$0.53 | +$2.39 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 98 | 70 | +$1.17 | 84 | +$0.64 |  | +$2.41 | +$4.17 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 98 | 82 | +$1.51 | 84 | +$0.38 |  | +$5.69 | +$6.81 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 98 | 92 | +$1.22 | 84 | +$0.06 |  | +$2.02 | +$4.94 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 98 | 78 | +$0.80 | 84 | -$0.24 |  | +$0.72 | +$2.49 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 98 | 86 | +$0.73 | 84 | -$0.11 |  | +$4.87 | +$3.12 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 98 | 92 | +$1.07 | 84 | -$0.25 |  | +$1.29 | +$4.22 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 98 | 70 | +$1.17 | 84 | +$0.64 |  | +$2.41 | +$4.17 |
| SL 15m, 5 min left, fav 90-97c, no stop | 116 | 110 | +$2.02 | 107 | +$1.19 |  | +$4.42 | +$8.83 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 115 | 77 | +$0.84 | 106 | +$0.54 |  | +$3.23 | +$3.03 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 115 | 93 | +$1.55 | 106 | +$1.35 |  | +$5.18 | +$8.39 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 115 | 107 | +$1.63 | 106 | +$0.73 |  | +$1.78 | +$6.72 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 115 | 88 | +$2.16 | 106 | +$1.33 |  | +$6.92 | +$9.71 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 115 | 103 | +$2.83 | 106 | +$2.05 |  | +$8.46 | +$12.43 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 115 | 107 | +$1.58 | 106 | +$0.60 |  | +$1.44 | +$6.46 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 115 | 77 | +$0.84 | 106 | +$0.54 |  | +$3.23 | +$3.03 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 3571 | 1730 | -$364.79 |
| rest: favorite 70-90c | 1974 | 1392 | -$116.67 |
| rest: 3c under model | 3492 | 1651 | -$359.11 |
| rest: 15m at best bid | 1230 | 614 | -$55.81 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 15036 | $72847.40 | -$5847.40 | 62660 | 101c |
| pair bot: bid and 2c under | 24963 | $123550.60 | -$9820.60 | 107890 | 103c |
| pair bot: tight balance | 12281 | $62026.10 | -$4586.10 | 54430 | 104c |
| pair bot: all window, no balancing | 78869 | $340911.90 | -$30071.90 | 300750 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 12 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$12.32 | 55 | +$11.20 | 32 | +$1.13 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$7.22 | 133 | -$0.74 | 131 | +$7.96 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$6.93 | 133 | -$1.47 | 129 | +$8.40 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$6.71 | 133 | -$1.27 | 129 | +$7.97 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$6.15 | 92 | +$4.78 | 100 | +$1.36 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.96 | 127 | +$0.65 | 145 | +$3.31 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$3.50 | 133 | -$0.79 | 129 | +$4.30 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.22 | 127 | +$0.88 | 145 | +$2.34 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$2.57 | 13 | +$0.47 | 19 | +$2.10 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.21 | 127 | -$2.12 | 145 | +$4.33 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$2.18 | 127 | -$1.85 | 145 | +$4.03 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.05 | 54 | -$0.03 | 52 | +$2.08 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$2.03 | 133 | +$0.58 | 129 | +$1.46 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$1.94 | 133 | +$0.66 | 129 | +$1.28 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.92 | 27 | +$2.29 | 22 | -$0.37 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$1.88 | 127 | -$2.47 | 146 | +$4.35 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.36 | 127 | +$0.38 | 145 | +$0.98 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.36 | 127 | +$0.38 | 145 | +$0.98 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.35 | 54 | -$0.62 | 52 | +$1.97 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.33 | 54 | -$0.44 | 52 | +$1.78 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.29 | 127 | +$0.42 | 145 | +$0.87 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$1.19 | 55 | -$0.27 | 52 | +$1.46 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $50+ | +$0.81 | 22 | +$1.81 | 15 | -$1.01 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$0.73 | 54 | -$0.74 | 52 | +$1.46 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.72 | 11 | +$0.60 | 20 | +$0.12 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.64 | 36 | +$0.66 | 48 | -$0.02 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.64 | 36 | +$0.66 | 48 | -$0.02 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.61 | 133 | +$0.81 | 129 | -$0.20 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.61 | 133 | +$0.81 | 129 | -$0.20 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.60 | 54 | -$0.86 | 52 | +$1.46 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.54 | 54 | -$0.68 | 52 | +$1.22 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.54 | 54 | -$0.68 | 52 | +$1.22 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | +$0.38 | 36 | +$0.32 | 48 | +$0.06 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.06 | 36 | +$1.86 | 48 | -$1.80 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.11 | 36 | +$0.93 | 48 | -$1.04 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.24 | 36 | +$0.55 | 48 | -$0.79 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.25 | 36 | +$1.79 | 48 | -$2.04 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$0.28 | 40 | -$1.91 | 36 | +$1.62 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.50 | 36 | +$1.75 | 48 | -$2.26 | losing |
| JUMP, hold to end [No] | -$1.81 | 223 | +$0.11 | 248 | -$1.92 | losing |
| JUMP, sell +50% / -50% [No] | -$2.87 | 222 | -$3.22 | 248 | +$0.35 | losing |
| JUMP, sell when bid beats model [No] | -$3.11 | 222 | -$2.73 | 248 | -$0.38 | losing |
| near close underdog 5m | -$5.33 | 4 | -$4.27 | 1 | -$1.07 | unproven: under 30 trades |
| 15m momentum, 11 min left | -$10.13 | 190 | +$2.01 | 207 | -$12.14 | losing |
| stream copy: lock at 92%+ | -$13.83 | 786 | -$13.65 | 780 | -$0.17 | losing |
| stream copy: 92%+ or call at 1:00 | -$17.11 | 898 | -$15.88 | 913 | -$1.24 | losing |
| JUMP, sell +50% / -50% [Both] | -$19.86 | 387 | -$14.87 | 430 | -$4.99 | losing |
| JUMP, sell when bid beats model [Both] | -$22.73 | 387 | -$10.78 | 430 | -$11.94 | losing |
| JUMP, hold to end [Both] | -$22.83 | 388 | -$11.90 | 432 | -$10.93 | losing |
| 15m fade, 1 min left | -$25.05 | 11 | -$5.79 | 25 | -$19.27 | losing |
| JUMP, sell +50% / -50% [Up] | -$25.30 | 216 | -$16.84 | 232 | -$8.46 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$26.03 | 36 | -$18.06 | 35 | -$7.97 | losing |
| JUMP, sell when bid beats model [Up] | -$28.37 | 216 | -$14.15 | 232 | -$14.22 | losing |
| JUMP any second, sell when bid beats model [No] | -$28.97 | 605 | -$10.36 | 595 | -$18.61 | losing |
| JUMP, hold to end [Up] | -$35.15 | 216 | -$17.73 | 234 | -$17.42 | losing |
| JUMP any second, sell when bid beats model [Up] | -$67.82 | 595 | -$33.20 | 625 | -$34.62 | losing |
| JUMP any second, sell when bid beats model [Both] | -$70.32 | 854 | -$29.77 | 873 | -$40.55 | losing |
| 5m buy the 15c dip, sell +10% | -$256.98 | 708 | -$147.16 | 726 | -$109.83 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 376 | 260 | +$34.24 | -$16.54 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 272 | 191 | +$19.92 | -$12.33 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 371 | 259 | +$34.19 | -$13.18 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 267 | 192 | +$26.46 | -$9.20 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 349 | 256 | +$42.75 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 255 | 189 | +$29.33 | -$12.23 | -$1.62 |
