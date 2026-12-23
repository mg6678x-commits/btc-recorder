# Paper results

Updated 2026-12-23 16:02 UTC. 3653 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 91 | 85 | +$1.17 | 75 | +$0.76 |  | +$5.98 | +$5.32 |
| 15m, 3 min left, 90-95c, BTC $50+ | 69 | 63 | -$0.78 | 54 | -$1.08 |  | +$1.12 | -$4.24 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 54 | 51 | +$3.57 | 38 | +$1.81 |  | +$15.65 | +$16.26 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 182 | 120 | -$4.31 | 122 | -$8.11 |  | -$22.83 | -$24.25 |
| 5m underdog, 2 min left, 25-40c | 223 | 67 | +$4.40 | 141 | -$4.96 |  | +$3.35 | +$32.00 |
| 5m volatility gap 3 sigma, 4 min left | 59 | 56 | +$3.97 | 45 | +$3.32 |  | +$19.89 | +$22.36 |
| 15m momentum, 11 min left | 695 | 431 | +$17.80 | 581 | +$1.81 |  | +$25.63 | +$50.79 |
| 15m fade, 1 min left | 70 | 30 | -$27.83 | 51 | -$29.92 |  | -$53.54 | -$80.36 |
| 15m BTC-only model, 2 min left, 12c edge | 154 | 41 | -$27.62 | 114 | -$32.31 |  | -$49.12 | -$65.49 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 335 | 301 | +$15.52 | 262 | +$10.14 |  | +$57.68 | +$76.19 |
| 5m buy the 15c dip, sell +10% | 2492 | 1818 | -$271.29 | 2125 | -$370.94 |  | -$765.30 | -$1160.59 |
| JUMP, sell when bid beats model [Up] | 941 | 630 | -$28.00 | 656 | -$28.40 | -$78.47 | -$86.73 | -$121.82 |
| JUMP, sell when bid beats model [No] | 977 | 621 | +$4.06 | 705 | -$10.62 | +$21.97 | +$21.01 | +$27.36 |
| JUMP, sell when bid beats model [Both] | 1654 | 1093 | -$23.80 | 1222 | -$28.42 | -$53.74 | -$87.33 | -$101.65 |
| JUMP, sell +50% / -50% [Up] | 941 | 664 | -$17.62 | 656 | -$28.86 | -$68.28 | -$26.85 | -$62.53 |
| JUMP, sell +50% / -50% [No] | 977 | 724 | +$6.23 | 705 | -$5.02 | +$21.12 | +$39.52 | +$35.62 |
| JUMP, sell +50% / -50% [Both] | 1654 | 1213 | -$7.57 | 1222 | -$24.32 | -$42.18 | +$23.28 | -$22.83 |
| JUMP, hold to end [Up] | 947 | 730 | -$42.05 | 661 | -$40.88 | -$129.86 | -$163.51 | -$194.82 |
| JUMP, hold to end [No] | 983 | 795 | +$6.58 | 708 | +$1.90 | +$44.13 | +$60.06 | +$28.96 |
| JUMP, hold to end [Both] | 1663 | 1338 | -$20.94 | 1229 | -$29.20 | -$62.79 | -$37.38 | -$91.42 |
| JUMP any second, sell when bid beats model [Up] | 1803 | 979 | -$36.84 | 1794 | -$75.74 | -$63.42 | -$86.22 | -$120.98 |
| JUMP any second, sell when bid beats model [No] | 1797 | 827 | -$18.93 | 1786 | -$63.24 | -$3.26 | -$56.53 | -$55.47 |
| JUMP any second, sell when bid beats model [Both] | 2584 | 1401 | -$44.98 | 2573 | -$90.92 | -$43.07 | -$144.35 | -$171.03 |
| stream copy: lock at 92%+ | 2319 | 2140 | -$14.22 | 2307 | -$18.29 |  | -$44.83 | -$66.49 |
| stream copy: 92%+ or call at 1:00 | 2717 | 2423 | -$25.08 | 2694 | -$28.08 |  | -$58.08 | -$106.50 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 531 | 497 | +$0.56 | 426 | +$0.42 |  | -$9.35 | +$0.42 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 529 | 379 | +$1.65 | 424 | +$1.94 |  | -$4.86 | +$4.05 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 529 | 437 | +$2.25 | 424 | +$0.67 |  | +$4.55 | +$8.57 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 529 | 492 | -$0.09 | 424 | -$0.53 |  | -$13.96 | -$3.29 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 529 | 455 | +$5.94 | 424 | +$2.89 |  | +$18.57 | +$26.65 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 529 | 477 | +$3.06 | 424 | +$1.27 |  | +$3.45 | +$13.20 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 529 | 495 | +$0.94 | 424 | +$0.68 |  | -$7.81 | +$2.33 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 529 | 379 | +$1.62 | 424 | +$1.94 |  | -$5.03 | +$3.88 |
| SL 5m, 3 min left, fav 90-97c, no stop | 416 | 398 | +$12.07 | 363 | +$11.75 |  | +$53.39 | +$58.48 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 412 | 288 | +$2.09 | 361 | +$1.81 |  | +$4.01 | +$7.91 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 412 | 341 | +$5.52 | 361 | +$4.72 |  | +$12.46 | +$24.20 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 412 | 391 | +$10.83 | 361 | +$11.64 |  | +$49.13 | +$52.78 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 412 | 333 | +$6.07 | 361 | +$5.69 |  | +$19.15 | +$27.21 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 412 | 370 | +$7.87 | 361 | +$8.75 |  | +$23.17 | +$35.88 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 412 | 393 | +$11.63 | 361 | +$11.23 |  | +$50.36 | +$56.18 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 412 | 288 | +$2.09 | 361 | +$1.81 |  | +$4.01 | +$7.91 |
| SL 15m, 3 min left, fav 90-97c, no stop | 151 | 139 | -$2.03 | 128 | -$2.60 |  | -$13.78 | -$10.83 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 151 | 104 | +$0.77 | 128 | -$0.10 |  | -$0.18 | +$1.03 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 151 | 121 | -$0.04 | 128 | -$1.33 |  | -$0.22 | -$1.57 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 151 | 139 | +$0.34 | 128 | -$0.34 |  | -$2.19 | +$0.98 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 151 | 118 | -$0.81 | 128 | -$1.79 |  | -$7.23 | -$6.56 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 151 | 129 | -$1.99 | 128 | -$2.62 |  | -$8.44 | -$10.75 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 151 | 139 | -$0.95 | 128 | -$1.61 |  | -$8.35 | -$5.40 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 151 | 104 | +$0.77 | 128 | -$0.10 |  | -$0.18 | +$1.03 |
| SL 15m, 5 min left, fav 90-97c, no stop | 170 | 162 | +$3.39 | 155 | +$3.06 |  | +$10.03 | +$15.58 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 169 | 118 | +$1.76 | 154 | +$0.56 |  | +$5.05 | +$7.15 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 169 | 140 | +$2.06 | 154 | +$1.59 |  | +$5.61 | +$10.90 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 169 | 158 | +$2.86 | 154 | +$2.41 |  | +$6.69 | +$12.76 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 169 | 134 | +$1.83 | 154 | +$1.54 |  | +$3.86 | +$7.95 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 169 | 152 | +$3.24 | 154 | +$2.49 |  | +$10.54 | +$14.78 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 169 | 158 | +$2.72 | 154 | +$1.94 |  | +$5.90 | +$12.06 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 169 | 118 | +$1.76 | 154 | +$0.56 |  | +$5.05 | +$7.15 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 5325 | 2592 | -$470.47 |
| rest: favorite 70-90c | 2931 | 2064 | -$175.00 |
| rest: 3c under model | 5213 | 2479 | -$470.34 |
| rest: 15m at best bid | 1828 | 913 | -$82.29 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 22604 | $109606.20 | -$8476.20 | 94430 | 101c |
| pair bot: bid and 2c under | 37629 | $186420.20 | -$14470.20 | 163130 | 103c |
| pair bot: tight balance | 18533 | $93617.20 | -$6827.20 | 82360 | 104c |
| pair bot: all window, no balancing | 118462 | $512191.50 | -$45441.50 | 452520 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 17 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$11.75 | 201 | +$3.15 | 162 | +$8.60 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$11.64 | 200 | +$2.78 | 161 | +$8.86 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$11.23 | 200 | +$2.59 | 161 | +$8.65 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$10.14 | 148 | +$5.25 | 114 | +$4.89 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.75 | 200 | +$1.32 | 161 | +$7.43 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$5.69 | 200 | +$1.61 | 161 | +$4.08 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$4.72 | 200 | +$1.35 | 161 | +$3.38 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.32 | 22 | +$1.60 | 23 | +$1.72 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$3.06 | 76 | +$0.04 | 79 | +$3.02 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$2.89 | 196 | +$3.38 | 228 | -$0.50 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.49 | 75 | +$0.71 | 79 | +$1.78 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$2.41 | 75 | -$0.42 | 79 | +$2.84 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.94 | 75 | -$0.55 | 79 | +$2.49 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.94 | 196 | +$1.59 | 228 | +$0.35 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.94 | 196 | +$1.59 | 228 | +$0.35 | holding up |
| JUMP, hold to end [No] | +$1.90 | 337 | -$0.26 | 371 | +$2.15 | watch: only one half is positive |
| 15m momentum, 11 min left | +$1.81 | 292 | -$4.38 | 289 | +$6.20 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.81 | 23 | -$0.29 | 15 | +$2.11 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.81 | 200 | +$0.61 | 161 | +$1.20 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.81 | 200 | +$0.61 | 161 | +$1.20 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.59 | 75 | -$0.21 | 79 | +$1.80 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.54 | 75 | +$0.14 | 79 | +$1.40 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$1.27 | 196 | +$2.60 | 228 | -$1.33 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.76 | 37 | +$3.08 | 38 | -$2.31 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.68 | 196 | -$0.12 | 228 | +$0.80 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.67 | 196 | +$0.95 | 228 | -$0.28 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.56 | 75 | +$0.13 | 79 | +$0.43 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.56 | 75 | +$0.13 | 79 | +$0.43 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$0.42 | 196 | -$0.47 | 230 | +$0.89 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.10 | 56 | +$0.65 | 72 | -$0.75 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.10 | 56 | +$0.65 | 72 | -$0.75 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.34 | 56 | +$0.32 | 72 | -$0.66 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$0.53 | 196 | +$0.16 | 228 | -$0.69 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.08 | 31 | +$2.49 | 23 | -$3.58 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$1.33 | 56 | -$0.52 | 72 | -$0.81 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.61 | 56 | +$0.08 | 72 | -$1.69 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.79 | 56 | -$0.98 | 72 | -$0.81 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.60 | 56 | -$0.11 | 72 | -$2.49 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.62 | 56 | -$0.67 | 72 | -$1.95 | losing |
| 5m underdog, 2 min left, 25-40c | -$4.96 | 73 | +$6.89 | 68 | -$11.85 | losing |
| JUMP, sell +50% / -50% [No] | -$5.02 | 336 | -$8.52 | 369 | +$3.50 | losing |
| near close underdog 5m | -$7.46 | 4 | -$4.27 | 3 | -$3.20 | unproven: under 30 trades |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$8.11 | 57 | -$3.74 | 65 | -$4.37 | losing |
| JUMP, sell when bid beats model [No] | -$10.62 | 336 | -$3.64 | 369 | -$6.98 | losing |
| stream copy: lock at 92%+ | -$18.29 | 1178 | -$13.38 | 1129 | -$4.91 | losing |
| JUMP, sell +50% / -50% [Both] | -$24.32 | 588 | -$26.18 | 634 | +$1.86 | losing |
| stream copy: 92%+ or call at 1:00 | -$28.08 | 1354 | -$15.25 | 1340 | -$12.83 | losing |
| JUMP, sell when bid beats model [Up] | -$28.40 | 326 | -$24.35 | 330 | -$4.05 | losing |
| JUMP, sell when bid beats model [Both] | -$28.42 | 588 | -$20.19 | 634 | -$8.23 | losing |
| JUMP, sell +50% / -50% [Up] | -$28.86 | 326 | -$24.06 | 330 | -$4.80 | losing |
| JUMP, hold to end [Both] | -$29.20 | 589 | -$19.51 | 640 | -$9.69 | losing |
| 15m fade, 1 min left | -$29.92 | 22 | -$15.16 | 29 | -$14.76 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$32.31 | 51 | -$22.28 | 63 | -$10.04 | losing |
| JUMP, hold to end [Up] | -$40.88 | 326 | -$26.23 | 335 | -$14.65 | losing |
| JUMP any second, sell when bid beats model [No] | -$63.24 | 902 | -$22.92 | 884 | -$40.32 | losing |
| JUMP any second, sell when bid beats model [Up] | -$75.74 | 903 | -$48.75 | 891 | -$26.99 | losing |
| JUMP any second, sell when bid beats model [Both] | -$90.92 | 1289 | -$46.52 | 1284 | -$44.41 | losing |
| 5m buy the 15c dip, sell +10% | -$370.94 | 1058 | -$208.11 | 1067 | -$162.84 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 539 | 356 | +$22.88 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 394 | 263 | +$6.28 | -$18.76 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 529 | 353 | +$22.55 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 387 | 263 | +$11.21 | -$19.58 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 491 | 348 | +$40.83 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 360 | 258 | +$24.43 | -$12.52 | -$1.62 |
