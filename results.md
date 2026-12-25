# Paper results

Updated 2026-12-25 04:14 UTC. 4231 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 104 | 97 | +$1.30 | 87 | +$0.79 |  | +$6.63 | +$5.97 |
| 15m, 3 min left, 90-95c, BTC $50+ | 78 | 71 | -$1.02 | 62 | -$1.40 |  | -$0.05 | -$5.41 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 65 | 60 | +$2.77 | 47 | +$0.70 |  | +$9.87 | +$11.90 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 197 | 132 | -$1.87 | 130 | -$4.48 |  | -$12.40 | -$13.35 |
| 5m underdog, 2 min left, 25-40c | 250 | 78 | +$11.45 | 160 | +$2.20 |  | +$14.15 | +$48.85 |
| 5m volatility gap 3 sigma, 4 min left | 73 | 70 | +$5.34 | 55 | +$4.36 |  | +$26.72 | +$29.19 |
| 15m momentum, 11 min left | 802 | 494 | +$7.05 | 677 | -$10.37 |  | -$8.06 | -$11.92 |
| 15m fade, 1 min left | 77 | 32 | -$31.54 | 57 | -$32.37 |  | -$59.21 | -$90.11 |
| 15m BTC-only model, 2 min left, 12c edge | 177 | 43 | -$45.42 | 135 | -$48.14 |  | -$65.97 | -$83.36 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 392 | 346 | +$12.68 | 307 | +$7.80 |  | +$43.76 | +$61.71 |
| 5m buy the 15c dip, sell +10% | 2893 | 2095 | -$338.38 | 2475 | -$463.09 |  | -$946.67 | -$1447.43 |
| JUMP, sell when bid beats model [Up] | 1113 | 760 | -$23.06 | 782 | -$21.87 | -$63.92 | -$80.41 | -$103.63 |
| JUMP, sell when bid beats model [No] | 1115 | 700 | +$0.77 | 807 | -$15.18 | +$16.71 | +$12.13 | +$19.46 |
| JUMP, sell when bid beats model [Both] | 1923 | 1280 | -$21.56 | 1427 | -$27.68 | -$43.02 | -$78.91 | -$96.95 |
| JUMP, sell +50% / -50% [Up] | 1113 | 797 | -$13.02 | 782 | -$25.73 | -$56.47 | -$20.42 | -$43.71 |
| JUMP, sell +50% / -50% [No] | 1115 | 818 | +$1.80 | 807 | -$8.36 | +$15.77 | +$27.36 | +$14.75 |
| JUMP, sell +50% / -50% [Both] | 1923 | 1415 | -$6.51 | 1427 | -$23.98 | -$37.75 | +$20.04 | -$23.38 |
| JUMP, hold to end [Up] | 1119 | 870 | -$44.00 | 787 | -$39.77 | -$132.92 | -$183.36 | -$203.71 |
| JUMP, hold to end [No] | 1121 | 898 | +$1.88 | 810 | +$0.71 | +$35.40 | +$44.04 | +$7.09 |
| JUMP, hold to end [Both] | 1932 | 1555 | -$25.61 | 1434 | -$33.80 | -$74.50 | -$53.51 | -$110.68 |
| JUMP any second, sell when bid beats model [Up] | 2094 | 1156 | -$28.96 | 2085 | -$70.71 | -$40.83 | -$86.02 | -$100.36 |
| JUMP any second, sell when bid beats model [No] | 2058 | 943 | -$28.92 | 2045 | -$81.91 | -$19.60 | -$84.46 | -$92.60 |
| JUMP any second, sell when bid beats model [Both] | 2993 | 1636 | -$42.90 | 2981 | -$95.29 | -$39.50 | -$161.51 | -$173.34 |
| stream copy: lock at 92%+ | 2696 | 2489 | -$15.00 | 2680 | -$20.40 |  | -$50.28 | -$71.70 |
| stream copy: 92%+ or call at 1:00 | 3151 | 2814 | -$25.27 | 3123 | -$25.26 |  | -$64.42 | -$109.66 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 596 | 559 | +$2.20 | 474 | +$2.92 |  | -$3.93 | +$8.36 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 594 | 424 | +$2.11 | 472 | +$1.84 |  | -$3.52 | +$5.69 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 594 | 495 | +$4.65 | 472 | +$2.33 |  | +$12.02 | +$19.99 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 594 | 554 | +$1.56 | 472 | +$1.97 |  | -$8.49 | +$4.71 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 594 | 510 | +$7.36 | 472 | +$4.70 |  | +$21.41 | +$32.94 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 594 | 538 | +$5.08 | 472 | +$3.23 |  | +$10.73 | +$23.01 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 594 | 557 | +$2.58 | 472 | +$3.18 |  | -$2.39 | +$10.27 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 594 | 424 | +$2.08 | 472 | +$1.84 |  | -$3.68 | +$5.53 |
| SL 5m, 3 min left, fav 90-97c, no stop | 487 | 464 | +$11.95 | 426 | +$11.87 |  | +$52.31 | +$57.40 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 483 | 345 | +$4.03 | 424 | +$3.71 |  | +$11.01 | +$16.81 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 483 | 405 | +$8.16 | 424 | +$6.92 |  | +$22.50 | +$36.78 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 483 | 457 | +$10.95 | 424 | +$11.94 |  | +$49.24 | +$52.89 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 483 | 396 | +$8.26 | 424 | +$7.53 |  | +$26.66 | +$37.46 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 483 | 434 | +$9.16 | 424 | +$9.87 |  | +$27.27 | +$41.68 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 483 | 459 | +$11.70 | 424 | +$11.55 |  | +$50.27 | +$56.08 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 483 | 345 | +$4.03 | 424 | +$3.71 |  | +$11.01 | +$16.81 |
| SL 15m, 3 min left, fav 90-97c, no stop | 176 | 163 | -$1.35 | 151 | -$1.43 |  | -$10.35 | -$7.40 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 176 | 123 | +$0.97 | 151 | +$1.20 |  | +$1.03 | +$2.00 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 176 | 142 | +$0.15 | 151 | -$0.30 |  | +$1.36 | -$0.48 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 176 | 163 | +$1.46 | 151 | +$1.49 |  | +$3.39 | +$6.57 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 176 | 139 | -$0.53 | 151 | -$0.72 |  | -$5.80 | -$5.15 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 176 | 152 | -$1.20 | 151 | -$1.23 |  | -$5.27 | -$6.91 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 176 | 163 | +$0.09 | 151 | -$0.18 |  | -$3.19 | -$0.24 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 176 | 123 | +$0.97 | 151 | +$1.20 |  | +$1.03 | +$2.00 |
| SL 15m, 5 min left, fav 90-97c, no stop | 200 | 192 | +$5.56 | 182 | +$4.97 |  | +$20.91 | +$26.46 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 199 | 141 | +$2.52 | 181 | +$1.03 |  | +$7.04 | +$10.35 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 199 | 166 | +$2.98 | 181 | +$2.09 |  | +$8.59 | +$15.02 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 199 | 188 | +$5.03 | 181 | +$4.33 |  | +$16.72 | +$23.54 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 199 | 159 | +$2.56 | 181 | +$2.03 |  | +$5.48 | +$10.96 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 199 | 178 | +$3.71 | 181 | +$3.08 |  | +$11.18 | +$16.65 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 199 | 188 | +$4.89 | 181 | +$3.85 |  | +$15.93 | +$22.83 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 199 | 141 | +$2.52 | 181 | +$1.03 |  | +$7.04 | +$10.35 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 6170 | 3003 | -$544.74 |
| rest: favorite 70-90c | 3353 | 2378 | -$178.59 |
| rest: 3c under model | 6031 | 2863 | -$557.39 |
| rest: 15m at best bid | 2116 | 1057 | -$101.43 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 26096 | $126436.30 | -$9816.30 | 108820 | 101c |
| pair bot: bid and 2c under | 43449 | $214849.60 | -$16459.60 | 188110 | 102c |
| pair bot: tight balance | 21383 | $107889.50 | -$7839.50 | 94930 | 104c |
| pair bot: all window, no balancing | 136610 | $589571.40 | -$53791.40 | 519490 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 26 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$11.94 | 234 | +$5.73 | 190 | +$6.21 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$11.87 | 235 | +$6.10 | 191 | +$5.77 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$11.55 | 234 | +$5.53 | 190 | +$6.02 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$9.87 | 234 | +$2.24 | 190 | +$7.63 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$7.80 | 177 | +$6.45 | 130 | +$1.35 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$7.53 | 234 | +$1.64 | 190 | +$5.89 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$6.92 | 234 | +$1.72 | 190 | +$5.20 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$4.97 | 93 | +$0.28 | 89 | +$4.69 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.70 | 233 | +$4.12 | 239 | +$0.58 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$4.36 | 28 | +$2.07 | 27 | +$2.29 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$4.33 | 92 | -$0.18 | 89 | +$4.50 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.85 | 92 | -$0.31 | 89 | +$4.16 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.71 | 234 | +$0.48 | 190 | +$3.22 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.71 | 234 | +$0.48 | 190 | +$3.22 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.23 | 233 | +$4.02 | 239 | -$0.80 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.18 | 233 | +$1.53 | 239 | +$1.65 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$3.08 | 92 | +$1.14 | 89 | +$1.94 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$2.92 | 234 | +$1.22 | 240 | +$1.70 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$2.33 | 233 | +$1.50 | 239 | +$0.83 | holding up |
| 5m underdog, 2 min left, 25-40c | +$2.20 | 79 | +$8.43 | 81 | -$6.23 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$2.09 | 92 | +$0.44 | 89 | +$1.64 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.03 | 92 | +$0.75 | 89 | +$1.28 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$1.97 | 233 | +$1.80 | 239 | +$0.17 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.84 | 233 | +$1.46 | 239 | +$0.38 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.84 | 233 | +$1.46 | 239 | +$0.38 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.49 | 67 | -$0.01 | 84 | +$1.50 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.20 | 67 | +$0.61 | 84 | +$0.59 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$1.20 | 67 | +$0.61 | 84 | +$0.59 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$1.03 | 92 | +$0.29 | 89 | +$0.74 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$1.03 | 92 | +$0.29 | 89 | +$0.74 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.79 | 40 | +$2.25 | 47 | -$1.47 | watch: only one half is positive |
| JUMP, hold to end [No] | +$0.71 | 394 | -$0.34 | 416 | +$1.05 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.70 | 30 | +$0.54 | 17 | +$0.16 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.18 | 67 | -$0.32 | 84 | +$0.14 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.30 | 67 | -$0.17 | 84 | -$0.13 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.72 | 67 | -$0.56 | 84 | -$0.16 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.23 | 67 | -$0.44 | 84 | -$0.80 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.40 | 34 | +$1.67 | 28 | -$3.07 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.43 | 67 | -$0.58 | 84 | -$0.85 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.48 | 65 | -$2.24 | 65 | -$2.24 | losing |
| JUMP, sell +50% / -50% [No] | -$8.36 | 393 | -$5.57 | 414 | -$2.79 | losing |
| near close underdog 5m | -$8.53 | 4 | -$4.27 | 4 | -$4.26 | unproven: under 30 trades |
| 15m momentum, 11 min left | -$10.37 | 341 | -$10.57 | 336 | +$0.20 | losing |
| JUMP, sell when bid beats model [No] | -$15.18 | 393 | -$0.92 | 414 | -$14.26 | losing |
| stream copy: lock at 92%+ | -$20.40 | 1361 | -$12.28 | 1319 | -$8.12 | losing |
| JUMP, sell when bid beats model [Up] | -$21.87 | 387 | -$26.85 | 395 | +$4.98 | losing |
| JUMP, sell +50% / -50% [Both] | -$23.98 | 694 | -$23.40 | 733 | -$0.58 | losing |
| stream copy: 92%+ or call at 1:00 | -$25.26 | 1564 | -$11.84 | 1559 | -$13.41 | losing |
| JUMP, sell +50% / -50% [Up] | -$25.73 | 387 | -$26.59 | 395 | +$0.86 | losing |
| JUMP, sell when bid beats model [Both] | -$27.68 | 694 | -$21.03 | 733 | -$6.65 | losing |
| 15m fade, 1 min left | -$32.37 | 29 | -$21.35 | 28 | -$11.02 | losing |
| JUMP, hold to end [Both] | -$33.80 | 696 | -$24.90 | 738 | -$8.90 | losing |
| JUMP, hold to end [Up] | -$39.77 | 388 | -$34.07 | 399 | -$5.70 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$48.14 | 62 | -$18.37 | 73 | -$29.77 | losing |
| JUMP any second, sell when bid beats model [Up] | -$70.71 | 1050 | -$55.78 | 1035 | -$14.93 | losing |
| JUMP any second, sell when bid beats model [No] | -$81.91 | 1034 | -$21.21 | 1011 | -$60.70 | losing |
| JUMP any second, sell when bid beats model [Both] | -$95.29 | 1490 | -$49.81 | 1491 | -$45.48 | losing |
| 5m buy the 15c dip, sell +10% | -$463.09 | 1226 | -$224.59 | 1249 | -$238.50 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 621 | 411 | +$27.70 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 457 | 305 | +$11.87 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 611 | 408 | +$27.36 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 449 | 305 | +$17.85 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 573 | 403 | +$45.92 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 423 | 300 | +$30.30 | -$14.90 | -$1.62 |
