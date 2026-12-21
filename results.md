# Paper results

Updated 2026-12-21 21:48 UTC. 3007 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 8 | 0 | -$8.16 | 6 | -$6.40 |  | -$8.16 | -$8.16 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 79 | 74 | +$1.18 | 63 | +$0.78 |  | +$6.89 | +$5.45 |
| 15m, 3 min left, 90-95c, BTC $50+ | 61 | 56 | -$0.39 | 46 | -$0.71 |  | +$3.93 | -$2.21 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 48 | 45 | +$2.67 | 34 | +$1.19 |  | +$11.17 | +$11.78 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 138 | 91 | -$2.49 | 92 | -$2.97 |  | -$17.12 | -$13.80 |
| 5m underdog, 2 min left, 25-40c | 177 | 52 | +$3.64 | 110 | -$0.43 |  | +$8.30 | +$33.35 |
| 5m volatility gap 3 sigma, 4 min left | 51 | 49 | +$3.68 | 39 | +$3.63 |  | +$19.69 | +$20.99 |
| 15m momentum, 11 min left | 569 | 352 | +$14.72 | 475 | +$0.21 |  | +$30.81 | +$50.76 |
| 15m fade, 1 min left | 58 | 24 | -$23.53 | 41 | -$26.41 |  | -$42.46 | -$59.87 |
| 15m BTC-only model, 2 min left, 12c edge | 132 | 34 | -$23.87 | 95 | -$27.18 |  | -$38.11 | -$52.45 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 290 | 259 | +$11.94 | 227 | +$6.91 |  | +$43.68 | +$58.73 |
| 5m buy the 15c dip, sell +10% | 2050 | 1485 | -$245.09 | 1754 | -$321.25 |  | -$674.87 | -$1028.72 |
| JUMP, sell when bid beats model [Up] | 769 | 498 | -$32.99 | 554 | -$29.53 | -$101.66 | -$96.62 | -$141.20 |
| JUMP, sell when bid beats model [No] | 819 | 522 | +$7.60 | 580 | -$4.39 | +$28.67 | +$16.15 | +$38.76 |
| JUMP, sell when bid beats model [Both] | 1364 | 889 | -$24.62 | 1012 | -$23.68 | -$67.93 | -$90.44 | -$103.51 |
| JUMP, sell +50% / -50% [Up] | 769 | 526 | -$25.16 | 554 | -$30.83 | -$95.20 | -$42.77 | -$96.51 |
| JUMP, sell +50% / -50% [No] | 819 | 611 | +$8.20 | 580 | -$1.19 | +$24.24 | +$29.46 | +$36.44 |
| JUMP, sell +50% / -50% [Both] | 1364 | 992 | -$11.48 | 1012 | -$21.39 | -$60.15 | +$1.42 | -$42.97 |
| JUMP, hold to end [Up] | 774 | 585 | -$43.95 | 558 | -$38.66 | -$145.35 | -$154.73 | -$199.22 |
| JUMP, hold to end [No] | 823 | 667 | +$4.92 | 582 | +$1.02 | +$44.04 | +$36.90 | +$14.97 |
| JUMP, hold to end [Both] | 1370 | 1097 | -$22.60 | 1017 | -$23.75 | -$70.33 | -$42.00 | -$97.95 |
| JUMP any second, sell when bid beats model [Up] | 1487 | 784 | -$54.48 | 1479 | -$87.60 | -$92.33 | -$128.31 | -$193.66 |
| JUMP any second, sell when bid beats model [No] | 1483 | 687 | -$8.85 | 1476 | -$47.91 | +$6.98 | -$38.67 | -$33.69 |
| JUMP any second, sell when bid beats model [Both] | 2126 | 1143 | -$47.13 | 2117 | -$87.10 | -$52.00 | -$149.41 | -$176.15 |
| stream copy: lock at 92%+ | 1905 | 1751 | -$19.89 | 1895 | -$22.89 |  | -$66.55 | -$94.68 |
| stream copy: 92%+ or call at 1:00 | 2235 | 1980 | -$33.86 | 2218 | -$38.59 |  | -$88.75 | -$148.15 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 434 | 408 | +$2.12 | 348 | +$1.68 |  | +$1.67 | +$8.74 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 433 | 307 | +$0.35 | 347 | +$0.55 |  | -$7.88 | -$1.71 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 433 | 359 | +$1.68 | 347 | +$0.29 |  | +$2.40 | +$5.84 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 433 | 405 | +$1.94 | 347 | +$1.24 |  | -$1.36 | +$7.52 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 433 | 375 | +$5.99 | 347 | +$2.87 |  | +$19.19 | +$27.14 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 433 | 395 | +$4.80 | 347 | +$2.40 |  | +$12.09 | +$21.17 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 433 | 407 | +$2.55 | 347 | +$2.01 |  | +$3.47 | +$10.91 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 433 | 307 | +$0.31 | 347 | +$0.55 |  | -$8.04 | -$1.87 |
| SL 5m, 3 min left, fav 90-97c, no stop | 345 | 328 | +$7.81 | 300 | +$7.90 |  | +$33.05 | +$37.30 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 341 | 234 | +$0.75 | 298 | +$1.00 |  | +$0.05 | +$2.37 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 341 | 277 | +$2.78 | 298 | +$2.36 |  | +$0.35 | +$10.83 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 341 | 321 | +$6.46 | 298 | +$7.70 |  | +$28.23 | +$31.03 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 341 | 270 | +$3.17 | 298 | +$3.25 |  | +$6.65 | +$13.07 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 341 | 302 | +$3.86 | 298 | +$5.18 |  | +$5.44 | +$16.06 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 341 | 323 | +$7.37 | 298 | +$7.38 |  | +$30.02 | +$35.00 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 341 | 234 | +$0.75 | 298 | +$1.00 |  | +$0.05 | +$2.37 |
| SL 15m, 3 min left, fav 90-97c, no stop | 124 | 114 | -$1.62 | 106 | -$2.07 |  | -$10.23 | -$8.56 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 124 | 86 | +$0.76 | 106 | -$0.64 |  | +$0.58 | +$1.57 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 124 | 99 | -$0.12 | 106 | -$1.47 |  | -$0.02 | -$1.81 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 124 | 114 | +$0.65 | 106 | +$0.12 |  | +$0.79 | +$2.69 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 124 | 95 | -$1.13 | 106 | -$1.88 |  | -$6.76 | -$7.78 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 124 | 106 | -$1.04 | 106 | -$1.65 |  | -$2.72 | -$5.68 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 124 | 114 | -$0.53 | 106 | -$1.09 |  | -$4.80 | -$3.13 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 124 | 86 | +$0.76 | 106 | -$0.64 |  | +$0.58 | +$1.57 |
| SL 15m, 5 min left, fav 90-97c, no stop | 136 | 129 | +$2.14 | 125 | +$2.25 |  | +$4.84 | +$9.38 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 135 | 91 | +$0.85 | 124 | +$0.07 |  | +$3.50 | +$3.10 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 135 | 111 | +$1.53 | 124 | +$1.58 |  | +$4.26 | +$8.16 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 135 | 126 | +$1.75 | 124 | +$1.79 |  | +$2.20 | +$7.26 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 135 | 106 | +$1.60 | 124 | +$1.75 |  | +$3.30 | +$6.78 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 135 | 121 | +$2.60 | 124 | +$2.28 |  | +$6.51 | +$11.17 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 135 | 126 | +$1.69 | 124 | +$1.67 |  | +$1.86 | +$7.00 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 135 | 91 | +$0.85 | 124 | +$0.07 |  | +$3.50 | +$3.10 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 4376 | 2126 | -$421.02 |
| rest: favorite 70-90c | 2405 | 1694 | -$142.17 |
| rest: 3c under model | 4283 | 2032 | -$417.12 |
| rest: 15m at best bid | 1504 | 751 | -$69.25 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 18501 | $89739.00 | -$7129.00 | 77250 | 101c |
| pair bot: bid and 2c under | 30747 | $152331.30 | -$12011.30 | 133020 | 103c |
| pair bot: tight balance | 15185 | $76701.60 | -$5651.60 | 67490 | 104c |
| pair bot: all window, no balancing | 97180 | $420317.10 | -$37167.10 | 370930 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 11 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$7.90 | 165 | +$1.60 | 135 | +$6.30 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$7.70 | 165 | +$0.88 | 133 | +$6.83 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.38 | 165 | +$1.08 | 133 | +$6.31 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$6.91 | 118 | +$5.20 | 109 | +$1.71 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$5.18 | 165 | -$0.51 | 133 | +$5.68 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$3.63 | 17 | +$0.99 | 22 | +$2.64 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$3.25 | 165 | +$1.40 | 133 | +$1.85 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$2.87 | 162 | +$1.52 | 185 | +$1.34 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.40 | 162 | +$0.27 | 185 | +$2.13 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$2.36 | 165 | +$0.99 | 133 | +$1.36 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.28 | 61 | +$0.09 | 63 | +$2.19 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$2.25 | 62 | +$0.18 | 63 | +$2.08 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.01 | 162 | -$2.80 | 185 | +$4.81 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$1.79 | 61 | -$0.28 | 63 | +$2.08 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.75 | 61 | -$0.23 | 63 | +$1.98 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$1.68 | 162 | -$3.15 | 186 | +$4.83 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.67 | 61 | -$0.41 | 63 | +$2.08 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.58 | 61 | -$0.51 | 63 | +$2.09 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$1.24 | 162 | -$2.53 | 185 | +$3.77 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.19 | 18 | +$1.36 | 16 | -$0.17 | watch: only one half is positive |
| JUMP, hold to end [No] | +$1.02 | 276 | +$1.26 | 306 | -$0.24 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.00 | 165 | +$1.33 | 133 | -$0.33 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.00 | 165 | +$1.33 | 133 | -$0.33 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.78 | 32 | +$2.70 | 31 | -$1.92 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.55 | 162 | +$1.10 | 185 | -$0.55 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.55 | 162 | +$1.10 | 185 | -$0.55 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.29 | 162 | +$0.31 | 185 | -$0.02 | watch: only one half is positive |
| 15m momentum, 11 min left | +$0.21 | 238 | -$2.26 | 237 | +$2.46 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.12 | 45 | +$2.50 | 61 | -$2.38 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.07 | 61 | -$0.43 | 63 | +$0.50 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.07 | 61 | -$0.43 | 63 | +$0.50 | watch: only one half is positive |
| 5m underdog, 2 min left, 25-40c | -$0.43 | 63 | +$9.97 | 47 | -$10.41 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.64 | 45 | +$1.07 | 61 | -$1.71 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.64 | 45 | +$1.07 | 61 | -$1.71 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.71 | 27 | +$2.22 | 19 | -$2.93 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.09 | 45 | +$2.43 | 61 | -$3.52 | losing |
| JUMP, sell +50% / -50% [No] | -$1.19 | 275 | -$4.71 | 305 | +$3.52 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$1.47 | 45 | +$0.96 | 61 | -$2.42 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.65 | 45 | +$1.57 | 61 | -$3.22 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.88 | 45 | +$0.96 | 61 | -$2.85 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.07 | 45 | +$2.39 | 61 | -$4.46 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$2.97 | 48 | -$0.78 | 44 | -$2.19 | losing |
| JUMP, sell when bid beats model [No] | -$4.39 | 275 | -$3.82 | 305 | -$0.57 | losing |
| near close underdog 5m | -$6.40 | 4 | -$4.27 | 2 | -$2.13 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [Both] | -$21.39 | 482 | -$19.46 | 530 | -$1.93 | losing |
| stream copy: lock at 92%+ | -$22.89 | 967 | -$20.17 | 928 | -$2.72 | losing |
| JUMP, sell when bid beats model [Both] | -$23.68 | 482 | -$16.73 | 530 | -$6.95 | losing |
| JUMP, hold to end [Both] | -$23.75 | 483 | -$13.78 | 534 | -$9.96 | losing |
| 15m fade, 1 min left | -$26.41 | 17 | -$9.83 | 24 | -$16.58 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$27.18 | 44 | -$23.92 | 51 | -$3.26 | losing |
| JUMP, sell when bid beats model [Up] | -$29.53 | 270 | -$20.66 | 284 | -$8.87 | losing |
| JUMP, sell +50% / -50% [Up] | -$30.83 | 270 | -$20.78 | 284 | -$10.06 | losing |
| stream copy: 92%+ or call at 1:00 | -$38.59 | 1112 | -$20.82 | 1106 | -$17.77 | losing |
| JUMP, hold to end [Up] | -$38.66 | 270 | -$22.56 | 288 | -$16.10 | losing |
| JUMP any second, sell when bid beats model [No] | -$47.91 | 746 | -$13.77 | 730 | -$34.15 | losing |
| JUMP any second, sell when bid beats model [Both] | -$87.10 | 1059 | -$42.12 | 1058 | -$44.97 | losing |
| JUMP any second, sell when bid beats model [Up] | -$87.60 | 741 | -$50.15 | 738 | -$37.45 | losing |
| 5m buy the 15c dip, sell +10% | -$321.25 | 873 | -$178.04 | 881 | -$143.21 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 450 | 301 | +$18.90 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 330 | 224 | +$7.93 | -$18.76 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 443 | 300 | +$20.88 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 323 | 224 | +$12.86 | -$17.71 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 416 | 297 | +$34.51 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 308 | 222 | +$22.59 | -$12.52 | -$1.62 |
