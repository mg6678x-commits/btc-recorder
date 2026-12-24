# Paper results

Updated 2026-12-24 12:08 UTC. 3974 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 10 | 0 | -$10.20 | 7 | -$7.46 |  | -$10.20 | -$10.20 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 95 | 89 | +$1.53 | 79 | +$1.10 |  | +$7.81 | +$7.15 |
| 15m, 3 min left, 90-95c, BTC $50+ | 69 | 63 | -$0.78 | 54 | -$1.08 |  | +$1.12 | -$4.24 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 65 | 60 | +$2.77 | 47 | +$0.70 |  | +$9.87 | +$11.90 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 197 | 132 | -$1.87 | 130 | -$4.48 |  | -$12.40 | -$13.35 |
| 5m underdog, 2 min left, 25-40c | 236 | 70 | -$0.85 | 150 | -$14.40 |  | -$5.95 | +$22.70 |
| 5m volatility gap 3 sigma, 4 min left | 66 | 63 | +$4.77 | 50 | +$3.86 |  | +$23.88 | +$26.34 |
| 15m momentum, 11 min left | 755 | 466 | +$12.56 | 634 | -$4.77 |  | +$3.31 | +$14.60 |
| 15m fade, 1 min left | 75 | 32 | -$29.50 | 56 | -$31.31 |  | -$55.14 | -$85.01 |
| 15m BTC-only model, 2 min left, 12c edge | 168 | 43 | -$36.25 | 127 | -$39.62 |  | -$54.76 | -$71.13 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 362 | 324 | +$15.79 | 285 | +$9.80 |  | +$54.63 | +$76.94 |
| 5m buy the 15c dip, sell +10% | 2714 | 1967 | -$310.76 | 2323 | -$419.99 |  | -$873.53 | -$1336.54 |
| JUMP, sell when bid beats model [Up] | 1036 | 707 | -$20.63 | 721 | -$20.01 | -$62.50 | -$64.42 | -$90.18 |
| JUMP, sell when bid beats model [No] | 1048 | 666 | +$3.79 | 754 | -$13.39 | +$25.06 | +$20.57 | +$26.73 |
| JUMP, sell when bid beats model [Both] | 1802 | 1204 | -$17.90 | 1329 | -$24.61 | -$40.38 | -$60.90 | -$73.34 |
| JUMP, sell +50% / -50% [Up] | 1036 | 741 | -$12.11 | 721 | -$24.18 | -$60.26 | -$8.99 | -$39.34 |
| JUMP, sell +50% / -50% [No] | 1048 | 774 | +$3.39 | 754 | -$8.14 | +$20.60 | +$32.12 | +$23.16 |
| JUMP, sell +50% / -50% [Both] | 1802 | 1329 | -$4.18 | 1329 | -$22.97 | -$37.08 | +$38.69 | -$5.36 |
| JUMP, hold to end [Up] | 1042 | 809 | -$41.33 | 726 | -$35.97 | -$134.11 | -$169.39 | -$194.01 |
| JUMP, hold to end [No] | 1054 | 851 | +$4.87 | 757 | -$0.62 | +$48.35 | +$48.14 | +$20.81 |
| JUMP, hold to end [Both] | 1811 | 1462 | -$19.97 | 1336 | -$28.00 | -$61.96 | -$26.95 | -$78.86 |
| JUMP any second, sell when bid beats model [Up] | 1967 | 1084 | -$27.09 | 1958 | -$67.50 | -$49.77 | -$70.17 | -$85.81 |
| JUMP any second, sell when bid beats model [No] | 1936 | 892 | -$23.36 | 1925 | -$72.27 | -$12.72 | -$69.36 | -$73.07 |
| JUMP any second, sell when bid beats model [Both] | 2813 | 1539 | -$39.37 | 2802 | -$88.21 | -$41.37 | -$139.25 | -$151.64 |
| stream copy: lock at 92%+ | 2527 | 2336 | -$11.04 | 2514 | -$15.47 |  | -$28.60 | -$50.50 |
| stream copy: 92%+ or call at 1:00 | 2958 | 2644 | -$20.77 | 2931 | -$20.22 |  | -$34.47 | -$84.93 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 568 | 533 | +$2.03 | 454 | +$2.29 |  | -$2.84 | +$7.69 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 566 | 405 | +$1.89 | 452 | +$1.69 |  | -$3.66 | +$4.90 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 566 | 470 | +$3.41 | 452 | +$1.49 |  | +$8.20 | +$14.05 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 566 | 528 | +$1.38 | 452 | +$1.34 |  | -$7.45 | +$3.99 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 566 | 487 | +$6.82 | 452 | +$3.97 |  | +$19.88 | +$30.61 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 566 | 513 | +$4.87 | 452 | +$3.14 |  | +$11.66 | +$22.17 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 566 | 531 | +$2.42 | 452 | +$2.55 |  | -$1.29 | +$9.61 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 566 | 405 | +$1.86 | 452 | +$1.69 |  | -$3.82 | +$4.74 |
| SL 5m, 3 min left, fav 90-97c, no stop | 451 | 430 | +$11.42 | 392 | +$11.68 |  | +$51.21 | +$54.90 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 447 | 315 | +$2.59 | 390 | +$2.33 |  | +$4.73 | +$9.82 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 447 | 371 | +$6.16 | 390 | +$5.20 |  | +$14.05 | +$26.93 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 447 | 423 | +$10.31 | 390 | +$11.66 |  | +$47.66 | +$49.90 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 447 | 363 | +$6.51 | 390 | +$6.04 |  | +$20.22 | +$28.95 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 447 | 400 | +$7.88 | 390 | +$8.98 |  | +$22.45 | +$35.46 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 447 | 425 | +$10.97 | 390 | +$11.16 |  | +$48.19 | +$52.60 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 447 | 315 | +$2.59 | 390 | +$2.33 |  | +$4.73 | +$9.82 |
| SL 15m, 3 min left, fav 90-97c, no stop | 164 | 152 | -$1.25 | 140 | -$1.89 |  | -$9.84 | -$6.89 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 164 | 115 | +$1.11 | 140 | +$0.19 |  | +$0.58 | +$2.62 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 164 | 133 | +$0.28 | 140 | -$1.13 |  | +$0.32 | -$0.08 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 164 | 152 | +$1.13 | 140 | +$0.38 |  | +$1.74 | +$4.92 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 164 | 130 | -$0.47 | 140 | -$1.48 |  | -$6.58 | -$4.95 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 164 | 142 | -$1.20 | 140 | -$1.91 |  | -$4.98 | -$6.86 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 164 | 152 | -$0.16 | 140 | -$0.90 |  | -$4.41 | -$1.46 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 164 | 115 | +$1.11 | 140 | +$0.19 |  | +$0.58 | +$2.62 |
| SL 15m, 5 min left, fav 90-97c, no stop | 186 | 178 | +$4.65 | 169 | +$4.10 |  | +$16.32 | +$21.88 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 185 | 131 | +$2.38 | 168 | +$1.17 |  | +$6.99 | +$9.82 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 185 | 155 | +$2.98 | 168 | +$2.40 |  | +$8.73 | +$15.16 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 185 | 174 | +$4.12 | 168 | +$3.46 |  | +$12.14 | +$18.95 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 185 | 148 | +$2.45 | 168 | +$2.32 |  | +$5.07 | +$10.55 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 185 | 167 | +$4.05 | 168 | +$3.53 |  | +$13.05 | +$18.44 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 185 | 174 | +$3.97 | 168 | +$2.99 |  | +$11.35 | +$18.25 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 185 | 131 | +$2.38 | 168 | +$1.17 |  | +$6.99 | +$9.82 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 5793 | 2819 | -$513.51 |
| rest: favorite 70-90c | 3168 | 2240 | -$179.82 |
| rest: 3c under model | 5669 | 2694 | -$527.50 |
| rest: 15m at best bid | 1988 | 993 | -$92.96 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 24558 | $119091.90 | -$9311.90 | 102480 | 101c |
| pair bot: bid and 2c under | 40837 | $202230.60 | -$15710.60 | 176890 | 103c |
| pair bot: tight balance | 20119 | $101628.90 | -$7458.90 | 89380 | 104c |
| pair bot: all window, no balancing | 128357 | $554081.50 | -$50921.50 | 488300 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 19 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$11.68 | 221 | +$4.77 | 171 | +$6.91 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$11.66 | 220 | +$4.40 | 170 | +$7.27 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$11.16 | 220 | +$4.20 | 170 | +$6.96 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$9.80 | 163 | +$6.47 | 122 | +$3.34 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.98 | 220 | +$1.56 | 170 | +$7.42 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$6.04 | 220 | +$1.71 | 170 | +$4.33 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$5.20 | 220 | +$1.56 | 170 | +$3.64 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$4.10 | 82 | -$0.62 | 87 | +$4.72 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.97 | 220 | +$3.47 | 232 | +$0.51 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.86 | 26 | +$1.85 | 24 | +$2.01 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$3.53 | 81 | +$0.24 | 87 | +$3.29 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$3.46 | 81 | -$1.08 | 87 | +$4.54 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.14 | 220 | +$2.97 | 232 | +$0.17 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.99 | 81 | -$1.21 | 87 | +$4.19 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.55 | 220 | +$0.48 | 232 | +$2.08 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$2.40 | 81 | -$0.46 | 87 | +$2.86 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$2.33 | 220 | +$0.53 | 170 | +$1.79 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$2.33 | 220 | +$0.53 | 170 | +$1.79 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.32 | 81 | -$0.15 | 87 | +$2.47 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$2.29 | 221 | +$0.16 | 233 | +$2.13 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.69 | 220 | +$1.13 | 232 | +$0.56 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.69 | 220 | +$1.13 | 232 | +$0.56 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.49 | 220 | +$1.14 | 232 | +$0.35 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$1.34 | 220 | +$0.75 | 232 | +$0.59 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$1.17 | 81 | -$0.24 | 87 | +$1.41 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$1.17 | 81 | -$0.24 | 87 | +$1.41 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.10 | 39 | +$3.26 | 40 | -$2.16 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.70 | 23 | -$0.29 | 24 | +$0.99 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.38 | 62 | +$0.65 | 78 | -$0.28 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.19 | 62 | +$0.81 | 78 | -$0.62 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.19 | 62 | +$0.81 | 78 | -$0.62 | watch: only one half is positive |
| JUMP, hold to end [No] | -$0.62 | 370 | -$0.29 | 387 | -$0.33 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.90 | 62 | +$0.41 | 78 | -$1.31 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.08 | 33 | +$2.68 | 21 | -$3.76 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$1.13 | 62 | -$0.19 | 78 | -$0.94 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.48 | 62 | -$0.65 | 78 | -$0.83 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.89 | 62 | +$0.22 | 78 | -$2.11 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.91 | 62 | -$0.34 | 78 | -$1.57 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.48 | 63 | -$1.88 | 67 | -$2.59 | losing |
| 15m momentum, 11 min left | -$4.77 | 319 | -$6.50 | 315 | +$1.74 | losing |
| near close underdog 5m | -$7.46 | 4 | -$4.27 | 3 | -$3.20 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$8.14 | 369 | -$6.28 | 385 | -$1.86 | losing |
| JUMP, sell when bid beats model [No] | -$13.39 | 369 | -$1.79 | 385 | -$11.60 | losing |
| 5m underdog, 2 min left, 25-40c | -$14.40 | 74 | +$5.84 | 76 | -$20.24 | losing |
| stream copy: lock at 92%+ | -$15.47 | 1283 | -$9.94 | 1231 | -$5.53 | losing |
| JUMP, sell when bid beats model [Up] | -$20.01 | 355 | -$23.78 | 366 | +$3.77 | losing |
| stream copy: 92%+ or call at 1:00 | -$20.22 | 1473 | -$7.77 | 1458 | -$12.45 | losing |
| JUMP, sell +50% / -50% [Both] | -$22.97 | 644 | -$23.08 | 685 | +$0.11 | losing |
| JUMP, sell +50% / -50% [Up] | -$24.18 | 355 | -$24.11 | 366 | -$0.07 | losing |
| JUMP, sell when bid beats model [Both] | -$24.61 | 644 | -$19.21 | 685 | -$5.40 | losing |
| JUMP, hold to end [Both] | -$28.00 | 645 | -$21.33 | 691 | -$6.67 | losing |
| 15m fade, 1 min left | -$31.31 | 26 | -$19.42 | 30 | -$11.89 | losing |
| JUMP, hold to end [Up] | -$35.97 | 355 | -$29.39 | 371 | -$6.57 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$39.62 | 58 | -$16.61 | 69 | -$23.01 | losing |
| JUMP any second, sell when bid beats model [Up] | -$67.50 | 983 | -$49.28 | 975 | -$18.22 | losing |
| JUMP any second, sell when bid beats model [No] | -$72.27 | 975 | -$19.19 | 950 | -$53.08 | losing |
| JUMP any second, sell when bid beats model [Both] | -$88.21 | 1402 | -$46.76 | 1400 | -$41.46 | losing |
| 5m buy the 15c dip, sell +10% | -$419.99 | 1151 | -$217.38 | 1172 | -$202.62 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 578 | 382 | +$18.64 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 425 | 282 | -$2.72 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 568 | 379 | +$18.31 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 417 | 282 | +$3.26 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 530 | 374 | +$36.87 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 391 | 277 | +$15.71 | -$14.90 | -$1.62 |
