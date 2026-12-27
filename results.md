# Paper results

Updated 2026-12-27 22:35 UTC. 5291 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 11 | 0 | -$11.21 | 8 | -$8.53 |  | -$11.21 | -$11.21 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 131 | 123 | +$2.39 | 111 | +$1.61 |  | +$10.46 | +$11.28 |
| 15m, 3 min left, 90-95c, BTC $50+ | 92 | 84 | -$1.01 | 74 | -$1.57 |  | -$1.59 | -$5.49 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 77 | 71 | +$3.16 | 56 | +$0.73 |  | +$10.65 | +$13.74 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 248 | 169 | +$1.71 | 166 | -$4.36 |  | +$4.50 | +$2.12 |
| 5m underdog, 2 min left, 25-40c | 315 | 97 | +$5.67 | 208 | -$3.03 |  | -$4.07 | +$24.11 |
| 5m volatility gap 3 sigma, 4 min left | 91 | 85 | +$4.62 | 69 | +$2.95 |  | +$25.15 | +$25.52 |
| 15m momentum, 11 min left | 994 | 607 | -$0.11 | 835 | -$21.71 |  | -$32.44 | -$40.95 |
| 15m fade, 1 min left | 91 | 36 | +$10.41 | 68 | +$12.92 |  | -$21.32 | -$52.21 |
| 15m BTC-only model, 2 min left, 12c edge | 220 | 59 | -$8.69 | 162 | -$47.90 |  | -$16.19 | -$22.18 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 461 | 408 | +$15.95 | 365 | +$10.30 |  | +$62.26 | +$78.29 |
| 5m buy the 15c dip, sell +10% | 3626 | 2633 | -$407.98 | 3092 | -$596.09 |  | -$1172.14 | -$1763.73 |
| JUMP, sell when bid beats model [Up] | 1401 | 960 | -$26.62 | 994 | -$28.05 | -$73.83 | -$95.86 | -$120.42 |
| JUMP, sell when bid beats model [No] | 1389 | 873 | +$0.19 | 1031 | -$15.67 | +$19.67 | +$10.30 | +$26.08 |
| JUMP, sell when bid beats model [Both] | 2412 | 1609 | -$25.01 | 1821 | -$34.03 | -$45.39 | -$77.20 | -$100.28 |
| JUMP, sell +50% / -50% [Up] | 1401 | 1003 | -$22.42 | 994 | -$36.58 | -$70.17 | -$47.48 | -$85.05 |
| JUMP, sell +50% / -50% [No] | 1389 | 1017 | -$2.01 | 1031 | -$8.77 | +$13.55 | +$25.74 | +$15.24 |
| JUMP, sell +50% / -50% [Both] | 2412 | 1771 | -$18.04 | 1821 | -$34.25 | -$44.09 | +$3.67 | -$72.28 |
| JUMP, hold to end [Up] | 1407 | 1097 | -$49.85 | 999 | -$48.61 | -$146.02 | -$209.09 | -$220.02 |
| JUMP, hold to end [No] | 1397 | 1119 | +$3.50 | 1034 | +$2.11 | +$43.03 | +$62.70 | +$17.97 |
| JUMP, hold to end [Both] | 2423 | 1945 | -$37.49 | 1828 | -$44.21 | -$86.64 | -$104.06 | -$171.30 |
| JUMP any second, sell when bid beats model [Up] | 2626 | 1449 | -$31.32 | 2613 | -$86.13 | -$34.57 | -$89.29 | -$131.51 |
| JUMP any second, sell when bid beats model [No] | 2568 | 1182 | -$29.77 | 2552 | -$93.95 | -$29.09 | -$82.75 | -$63.61 |
| JUMP any second, sell when bid beats model [Both] | 3745 | 2046 | -$46.26 | 3730 | -$114.67 | -$38.18 | -$167.89 | -$177.39 |
| stream copy: lock at 92%+ | 3348 | 3099 | -$10.32 | 3325 | -$15.34 |  | -$32.36 | -$46.95 |
| stream copy: 92%+ or call at 1:00 | 3945 | 3527 | -$24.05 | 3905 | -$23.23 |  | -$50.34 | -$98.82 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 740 | 697 | +$6.23 | 586 | +$5.20 |  | +$13.02 | +$28.09 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 735 | 521 | +$1.41 | 582 | -$0.49 |  | -$2.21 | +$4.21 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 735 | 605 | +$3.62 | 582 | -$0.04 |  | +$11.33 | +$15.80 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 735 | 688 | +$4.55 | 582 | +$3.18 |  | +$2.60 | +$19.20 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 735 | 625 | +$8.55 | 582 | +$3.90 |  | +$29.33 | +$39.04 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 735 | 668 | +$7.99 | 582 | +$3.87 |  | +$23.68 | +$37.07 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 735 | 691 | +$5.51 | 582 | +$4.34 |  | +$8.53 | +$24.44 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 735 | 521 | +$1.38 | 582 | -$0.49 |  | -$2.37 | +$4.05 |
| SL 5m, 3 min left, fav 90-97c, no stop | 592 | 560 | +$10.49 | 524 | +$10.29 |  | +$42.71 | +$49.39 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 588 | 415 | +$4.13 | 522 | +$3.29 |  | +$12.07 | +$16.53 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 588 | 490 | +$9.26 | 522 | +$6.70 |  | +$27.84 | +$41.77 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 588 | 551 | +$8.83 | 522 | +$9.98 |  | +$35.98 | +$41.40 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 588 | 478 | +$8.91 | 522 | +$7.73 |  | +$30.11 | +$40.88 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 588 | 525 | +$8.85 | 522 | +$8.32 |  | +$25.41 | +$40.52 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 588 | 554 | +$9.81 | 522 | +$9.48 |  | +$37.85 | +$45.87 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 588 | 415 | +$4.13 | 522 | +$3.29 |  | +$12.07 | +$16.53 |
| SL 15m, 3 min left, fav 90-97c, no stop | 223 | 207 | -$1.14 | 193 | -$1.49 |  | -$12.58 | -$6.69 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 222 | 151 | -$0.21 | 193 | +$0.70 |  | -$2.66 | -$2.04 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 222 | 177 | -$0.46 | 193 | -$0.48 |  | -$2.23 | -$4.45 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 222 | 204 | +$0.14 | 193 | +$0.19 |  | -$3.79 | -$0.56 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 222 | 173 | -$2.23 | 193 | -$2.61 |  | -$14.28 | -$14.54 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 222 | 192 | -$1.16 | 193 | -$0.91 |  | -$5.18 | -$7.24 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 222 | 205 | -$0.21 | 193 | -$0.84 |  | -$8.25 | -$2.16 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 222 | 151 | -$0.21 | 193 | +$0.70 |  | -$2.66 | -$2.04 |
| SL 15m, 5 min left, fav 90-97c, no stop | 248 | 239 | +$7.85 | 225 | +$6.84 |  | +$31.50 | +$37.82 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 246 | 177 | +$3.62 | 223 | +$2.05 |  | +$10.32 | +$14.93 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 246 | 208 | +$4.77 | 223 | +$4.04 |  | +$15.87 | +$23.74 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 246 | 233 | +$6.56 | 223 | +$5.45 |  | +$22.71 | +$31.02 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 246 | 198 | +$3.55 | 223 | +$3.07 |  | +$8.17 | +$15.33 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 246 | 223 | +$6.03 | 223 | +$4.91 |  | +$21.13 | +$28.08 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 246 | 233 | +$6.66 | 223 | +$5.10 |  | +$23.12 | +$31.51 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 246 | 177 | +$3.62 | 223 | +$2.05 |  | +$10.32 | +$14.93 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 7733 | 3771 | -$646.53 |
| rest: favorite 70-90c | 4185 | 2977 | -$208.58 |
| rest: 3c under model | 7569 | 3606 | -$668.15 |
| rest: 15m at best bid | 2646 | 1322 | -$136.95 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 32650 | $158347.00 | -$12277.00 | 136240 | 101c |
| pair bot: bid and 2c under | 54394 | $269479.10 | -$20589.10 | 235800 | 103c |
| pair bot: tight balance | 26849 | $135602.70 | -$9772.70 | 119330 | 104c |
| pair bot: all window, no balancing | 170600 | $736084.50 | -$68534.50 | 647560 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 25 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 15m fade, 1 min left | +$12.92 | 39 | -$25.44 | 29 | +$38.36 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$10.30 | 203 | +$6.95 | 162 | +$3.34 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$10.29 | 278 | +$8.41 | 246 | +$1.88 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$9.98 | 276 | +$8.12 | 246 | +$1.86 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$9.48 | 276 | +$7.90 | 246 | +$1.58 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.32 | 276 | +$4.70 | 246 | +$3.62 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$7.73 | 276 | +$2.43 | 246 | +$5.30 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$6.84 | 111 | +$1.40 | 114 | +$5.44 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$6.70 | 276 | +$2.44 | 246 | +$4.26 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$5.45 | 110 | +$0.93 | 113 | +$4.52 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$5.20 | 299 | +$2.59 | 287 | +$2.61 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.10 | 110 | +$0.81 | 113 | +$4.30 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$4.91 | 110 | +$2.26 | 113 | +$2.65 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.34 | 298 | +$2.93 | 284 | +$1.42 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.04 | 110 | +$1.56 | 113 | +$2.49 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.90 | 298 | +$3.49 | 284 | +$0.41 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.87 | 298 | +$3.24 | 284 | +$0.63 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.29 | 276 | +$1.01 | 246 | +$2.28 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.29 | 276 | +$1.01 | 246 | +$2.28 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$3.18 | 298 | +$2.13 | 284 | +$1.06 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$3.07 | 110 | +$1.54 | 113 | +$1.53 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$2.95 | 34 | +$2.85 | 35 | +$0.10 | holding up |
| JUMP, hold to end [No] | +$2.11 | 516 | -$0.74 | 518 | +$2.85 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.05 | 110 | +$0.62 | 113 | +$1.44 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.05 | 110 | +$0.62 | 113 | +$1.44 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.61 | 52 | +$1.06 | 59 | +$0.54 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.73 | 31 | +$0.72 | 25 | +$0.02 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.70 | 88 | +$0.71 | 105 | -$0.01 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.70 | 88 | +$0.71 | 105 | -$0.01 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.19 | 88 | -$0.19 | 105 | +$0.38 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.04 | 298 | +$0.81 | 284 | -$0.85 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.48 | 88 | +$0.17 | 105 | -$0.64 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$0.49 | 298 | +$1.28 | 284 | -$1.77 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$0.49 | 298 | +$1.28 | 284 | -$1.77 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.84 | 88 | -$1.05 | 105 | +$0.21 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.91 | 88 | -$0.40 | 105 | -$0.50 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.49 | 88 | -$1.30 | 105 | -$0.19 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.57 | 38 | -$0.20 | 36 | -$1.37 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$2.61 | 88 | -$0.23 | 105 | -$2.39 | losing |
| 5m underdog, 2 min left, 25-40c | -$3.03 | 94 | +$4.98 | 114 | -$8.01 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.36 | 76 | -$0.28 | 90 | -$4.07 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$8.77 | 514 | -$1.03 | 517 | -$7.74 | losing |
| stream copy: lock at 92%+ | -$15.34 | 1676 | -$10.66 | 1649 | -$4.68 | losing |
| JUMP, sell when bid beats model [No] | -$15.67 | 514 | -$3.19 | 517 | -$12.49 | losing |
| 15m momentum, 11 min left | -$21.71 | 426 | -$14.81 | 409 | -$6.91 | losing |
| stream copy: 92%+ or call at 1:00 | -$23.23 | 1957 | -$19.82 | 1948 | -$3.41 | losing |
| JUMP, sell when bid beats model [Up] | -$28.05 | 486 | -$26.68 | 508 | -$1.37 | losing |
| JUMP, sell when bid beats model [Both] | -$34.03 | 891 | -$20.00 | 930 | -$14.03 | losing |
| JUMP, sell +50% / -50% [Both] | -$34.25 | 891 | -$16.35 | 930 | -$17.91 | losing |
| JUMP, sell +50% / -50% [Up] | -$36.58 | 486 | -$24.73 | 508 | -$11.85 | losing |
| JUMP, hold to end [Both] | -$44.21 | 895 | -$21.37 | 933 | -$22.84 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$47.90 | 82 | -$34.28 | 80 | -$13.62 | losing |
| JUMP, hold to end [Up] | -$48.61 | 489 | -$31.64 | 510 | -$16.97 | losing |
| JUMP any second, sell when bid beats model [Up] | -$86.13 | 1310 | -$70.68 | 1303 | -$15.45 | losing |
| JUMP any second, sell when bid beats model [No] | -$93.95 | 1300 | -$36.44 | 1252 | -$57.51 | losing |
| JUMP any second, sell when bid beats model [Both] | -$114.67 | 1868 | -$72.72 | 1862 | -$41.95 | losing |
| 5m buy the 15c dip, sell +10% | -$596.09 | 1551 | -$281.61 | 1541 | -$314.48 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 750 | 489 | +$26.13 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 558 | 367 | +$10.10 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 739 | 485 | +$24.53 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 550 | 367 | +$16.08 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 689 | 477 | +$43.19 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 516 | 360 | +$28.42 | -$14.90 | -$1.62 |
