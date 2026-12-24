# Paper results

Updated 2026-12-24 16:09 UTC. 4038 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 99 | 93 | +$1.87 | 83 | +$1.46 |  | +$9.51 | +$8.85 |
| 15m, 3 min left, 90-95c, BTC $50+ | 73 | 67 | -$0.44 | 58 | -$0.72 |  | +$2.83 | -$2.53 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 65 | 60 | +$2.77 | 47 | +$0.70 |  | +$9.87 | +$11.90 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 197 | 132 | -$1.87 | 130 | -$4.48 |  | -$12.40 | -$13.35 |
| 5m underdog, 2 min left, 25-40c | 239 | 71 | +$0.28 | 151 | -$10.45 |  | -$5.84 | +$22.81 |
| 5m volatility gap 3 sigma, 4 min left | 70 | 67 | +$5.08 | 52 | +$4.09 |  | +$25.43 | +$27.90 |
| 15m momentum, 11 min left | 768 | 473 | +$9.30 | 646 | -$9.04 |  | -$2.62 | +$1.63 |
| 15m fade, 1 min left | 76 | 32 | -$30.52 | 56 | -$31.31 |  | -$58.19 | -$88.07 |
| 15m BTC-only model, 2 min left, 12c edge | 172 | 43 | -$40.33 | 131 | -$43.88 |  | -$60.88 | -$78.27 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 375 | 334 | +$14.80 | 293 | +$8.95 |  | +$51.64 | +$72.42 |
| 5m buy the 15c dip, sell +10% | 2755 | 1995 | -$317.98 | 2358 | -$434.56 |  | -$892.34 | -$1370.49 |
| JUMP, sell when bid beats model [Up] | 1057 | 723 | -$21.08 | 736 | -$21.62 | -$61.16 | -$70.13 | -$92.87 |
| JUMP, sell when bid beats model [No] | 1058 | 670 | +$2.54 | 762 | -$14.09 | +$21.90 | +$16.44 | +$21.32 |
| JUMP, sell when bid beats model [Both] | 1830 | 1224 | -$18.10 | 1351 | -$26.19 | -$36.95 | -$65.01 | -$75.38 |
| JUMP, sell +50% / -50% [Up] | 1057 | 757 | -$12.23 | 736 | -$25.81 | -$57.39 | -$12.92 | -$40.26 |
| JUMP, sell +50% / -50% [No] | 1058 | 781 | +$3.29 | 762 | -$8.46 | +$19.54 | +$30.68 | +$22.30 |
| JUMP, sell +50% / -50% [Both] | 1830 | 1351 | -$3.73 | 1351 | -$24.05 | -$33.27 | +$36.25 | -$4.08 |
| JUMP, hold to end [Up] | 1063 | 827 | -$40.82 | 741 | -$36.65 | -$128.05 | -$171.82 | -$191.79 |
| JUMP, hold to end [No] | 1064 | 858 | +$4.27 | 765 | -$1.57 | +$45.73 | +$44.65 | +$17.51 |
| JUMP, hold to end [Both] | 1839 | 1485 | -$20.53 | 1358 | -$29.87 | -$62.21 | -$35.50 | -$82.47 |
| JUMP any second, sell when bid beats model [Up] | 2000 | 1104 | -$26.28 | 1991 | -$67.29 | -$42.26 | -$75.72 | -$85.77 |
| JUMP any second, sell when bid beats model [No] | 1959 | 901 | -$25.78 | 1947 | -$75.32 | -$17.89 | -$74.11 | -$81.24 |
| JUMP any second, sell when bid beats model [Both] | 2856 | 1566 | -$37.69 | 2845 | -$87.18 | -$36.55 | -$141.54 | -$147.94 |
| stream copy: lock at 92%+ | 2572 | 2377 | -$11.94 | 2559 | -$16.62 |  | -$36.38 | -$55.35 |
| stream copy: 92%+ or call at 1:00 | 3006 | 2686 | -$23.60 | 2979 | -$23.33 |  | -$52.43 | -$99.62 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 573 | 537 | +$1.27 | 458 | +$1.49 |  | -$7.37 | +$3.79 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 571 | 409 | +$2.00 | 456 | +$1.71 |  | -$3.31 | +$5.31 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 571 | 474 | +$3.33 | 456 | +$1.36 |  | +$7.09 | +$13.57 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 571 | 532 | +$0.61 | 456 | +$0.54 |  | -$11.98 | +$0.09 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 571 | 491 | +$6.66 | 456 | +$3.73 |  | +$18.37 | +$29.74 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 571 | 517 | +$4.30 | 456 | +$2.46 |  | +$8.11 | +$19.25 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 571 | 535 | +$1.65 | 456 | +$1.75 |  | -$5.83 | +$5.70 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 571 | 409 | +$1.97 | 456 | +$1.71 |  | -$3.47 | +$5.15 |
| SL 5m, 3 min left, fav 90-97c, no stop | 465 | 443 | +$11.33 | 405 | +$11.42 |  | +$50.06 | +$54.40 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 461 | 324 | +$2.52 | 403 | +$2.41 |  | +$4.33 | +$9.37 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 461 | 384 | +$6.84 | 403 | +$5.71 |  | +$16.71 | +$30.23 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 461 | 436 | +$10.33 | 403 | +$11.49 |  | +$47.00 | +$49.89 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 461 | 375 | +$6.78 | 403 | +$6.30 |  | +$20.10 | +$30.13 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 461 | 413 | +$8.39 | 403 | +$9.32 |  | +$24.27 | +$37.93 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 461 | 438 | +$11.09 | 403 | +$11.10 |  | +$48.02 | +$53.08 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 461 | 324 | +$2.52 | 403 | +$2.41 |  | +$4.33 | +$9.37 |
| SL 15m, 3 min left, fav 90-97c, no stop | 169 | 157 | -$0.86 | 145 | -$1.49 |  | -$7.93 | -$4.98 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 169 | 120 | +$1.49 | 145 | +$0.59 |  | +$2.31 | +$4.53 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 169 | 138 | +$0.66 | 145 | -$0.73 |  | +$2.23 | +$1.83 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 169 | 157 | +$1.51 | 145 | +$0.77 |  | +$3.65 | +$6.83 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 169 | 135 | -$0.09 | 145 | -$1.09 |  | -$4.67 | -$3.04 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 169 | 147 | -$0.82 | 145 | -$1.51 |  | -$3.07 | -$4.94 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 169 | 157 | +$0.22 | 145 | -$0.50 |  | -$2.50 | +$0.45 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 169 | 120 | +$1.49 | 145 | +$0.59 |  | +$2.31 | +$4.53 |
| SL 15m, 5 min left, fav 90-97c, no stop | 189 | 181 | +$4.80 | 172 | +$4.27 |  | +$17.10 | +$22.65 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 188 | 132 | +$2.17 | 171 | +$0.96 |  | +$6.39 | +$8.73 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 188 | 157 | +$2.89 | 171 | +$2.24 |  | +$8.27 | +$14.62 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 188 | 177 | +$4.27 | 171 | +$3.63 |  | +$12.91 | +$19.73 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 188 | 150 | +$2.40 | 171 | +$2.26 |  | +$4.77 | +$10.27 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 188 | 169 | +$4.01 | 171 | +$3.50 |  | +$12.72 | +$18.24 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 188 | 177 | +$4.13 | 171 | +$3.15 |  | +$12.12 | +$19.02 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 188 | 132 | +$2.17 | 171 | +$0.96 |  | +$6.39 | +$8.73 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 5885 | 2863 | -$518.53 |
| rest: favorite 70-90c | 3211 | 2274 | -$177.67 |
| rest: 3c under model | 5757 | 2734 | -$532.26 |
| rest: 15m at best bid | 2020 | 1009 | -$94.79 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 24899 | $120668.00 | -$9448.00 | 103860 | 101c |
| pair bot: bid and 2c under | 41403 | $204887.10 | -$15927.10 | 179280 | 103c |
| pair bot: tight balance | 20402 | $102996.20 | -$7566.20 | 90590 | 104c |
| pair bot: all window, no balancing | 130150 | $561610.40 | -$51500.40 | 494970 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 16 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$11.49 | 224 | +$4.90 | 179 | +$6.59 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$11.42 | 225 | +$5.27 | 180 | +$6.15 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$11.10 | 224 | +$4.71 | 179 | +$6.39 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$9.32 | 224 | +$1.42 | 179 | +$7.90 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$8.95 | 166 | +$5.95 | 127 | +$3.01 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$6.30 | 224 | +$1.23 | 179 | +$5.08 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$5.71 | 224 | +$1.23 | 179 | +$4.48 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$4.27 | 83 | -$0.54 | 89 | +$4.81 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$4.09 | 26 | +$1.85 | 26 | +$2.24 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.73 | 224 | +$3.78 | 232 | -$0.05 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$3.63 | 82 | -$1.00 | 89 | +$4.63 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$3.50 | 82 | +$0.32 | 89 | +$3.18 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.15 | 82 | -$1.13 | 89 | +$4.28 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.46 | 224 | +$3.28 | 232 | -$0.82 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$2.41 | 224 | +$0.07 | 179 | +$2.34 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$2.41 | 224 | +$0.07 | 179 | +$2.34 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.26 | 82 | -$0.07 | 89 | +$2.33 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$2.24 | 82 | -$0.38 | 89 | +$2.62 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.75 | 224 | +$0.79 | 232 | +$0.96 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.71 | 224 | +$1.44 | 232 | +$0.26 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.71 | 224 | +$1.44 | 232 | +$0.26 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$1.49 | 225 | +$0.48 | 233 | +$1.01 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.46 | 39 | +$3.26 | 44 | -$1.80 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.36 | 224 | +$1.45 | 232 | -$0.10 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.96 | 82 | -$0.34 | 89 | +$1.31 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.96 | 82 | -$0.34 | 89 | +$1.31 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.77 | 62 | +$0.65 | 83 | +$0.12 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.70 | 24 | -$0.22 | 23 | +$0.92 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.59 | 62 | +$0.81 | 83 | -$0.22 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.59 | 62 | +$0.81 | 83 | -$0.22 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$0.54 | 224 | +$1.07 | 232 | -$0.53 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.50 | 62 | +$0.41 | 83 | -$0.91 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.72 | 33 | +$2.68 | 25 | -$3.40 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.73 | 62 | -$0.19 | 83 | -$0.54 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.09 | 62 | -$0.65 | 83 | -$0.43 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.49 | 62 | +$0.22 | 83 | -$1.71 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.51 | 62 | -$0.34 | 83 | -$1.17 | losing |
| JUMP, hold to end [No] | -$1.57 | 377 | -$1.47 | 388 | -$0.10 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.48 | 65 | -$2.24 | 65 | -$2.24 | losing |
| JUMP, sell +50% / -50% [No] | -$8.46 | 376 | -$6.69 | 386 | -$1.77 | losing |
| near close underdog 5m | -$8.53 | 4 | -$4.27 | 4 | -$4.26 | unproven: under 30 trades |
| 15m momentum, 11 min left | -$9.04 | 324 | -$7.23 | 322 | -$1.81 | losing |
| 5m underdog, 2 min left, 25-40c | -$10.45 | 76 | +$3.74 | 75 | -$14.19 | losing |
| JUMP, sell when bid beats model [No] | -$14.09 | 376 | -$1.36 | 386 | -$12.73 | losing |
| stream copy: lock at 92%+ | -$16.62 | 1302 | -$10.41 | 1257 | -$6.21 | losing |
| JUMP, sell when bid beats model [Up] | -$21.62 | 361 | -$24.01 | 375 | +$2.39 | losing |
| stream copy: 92%+ or call at 1:00 | -$23.33 | 1493 | -$8.17 | 1486 | -$15.16 | losing |
| JUMP, sell +50% / -50% [Both] | -$24.05 | 656 | -$23.10 | 695 | -$0.95 | losing |
| JUMP, sell +50% / -50% [Up] | -$25.81 | 361 | -$24.44 | 375 | -$1.37 | losing |
| JUMP, sell when bid beats model [Both] | -$26.19 | 656 | -$18.78 | 695 | -$7.41 | losing |
| JUMP, hold to end [Both] | -$29.87 | 657 | -$21.52 | 701 | -$8.34 | losing |
| 15m fade, 1 min left | -$31.31 | 27 | -$20.48 | 29 | -$10.83 | losing |
| JUMP, hold to end [Up] | -$36.65 | 361 | -$29.45 | 380 | -$7.20 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$43.88 | 58 | -$16.61 | 73 | -$27.27 | losing |
| JUMP any second, sell when bid beats model [Up] | -$67.29 | 1000 | -$51.03 | 991 | -$16.25 | losing |
| JUMP any second, sell when bid beats model [No] | -$75.32 | 989 | -$19.19 | 958 | -$56.14 | losing |
| JUMP any second, sell when bid beats model [Both] | -$87.18 | 1422 | -$47.69 | 1423 | -$39.48 | losing |
| 5m buy the 15c dip, sell +10% | -$434.56 | 1168 | -$219.48 | 1190 | -$215.08 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 593 | 392 | +$18.65 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 434 | 289 | +$0.37 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 583 | 389 | +$18.31 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 426 | 289 | +$6.35 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 545 | 384 | +$36.87 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 400 | 284 | +$18.80 | -$14.90 | -$1.62 |
