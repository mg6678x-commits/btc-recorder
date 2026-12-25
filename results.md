# Paper results

Updated 2026-12-25 02:13 UTC. 4199 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 102 | 96 | +$2.18 | 85 | +$1.69 |  | +$11.03 | +$10.37 |
| 15m, 3 min left, 90-95c, BTC $50+ | 76 | 70 | -$0.14 | 60 | -$0.50 |  | +$4.35 | -$1.01 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 65 | 60 | +$2.77 | 47 | +$0.70 |  | +$9.87 | +$11.90 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 197 | 132 | -$1.87 | 130 | -$4.48 |  | -$12.40 | -$13.35 |
| 5m underdog, 2 min left, 25-40c | 246 | 75 | +$5.57 | 157 | -$6.34 |  | +$0.26 | +$28.91 |
| 5m volatility gap 3 sigma, 4 min left | 72 | 69 | +$5.22 | 54 | +$4.22 |  | +$26.12 | +$28.58 |
| 15m momentum, 11 min left | 795 | 491 | +$9.66 | 670 | -$7.66 |  | -$1.27 | +$0.86 |
| 15m fade, 1 min left | 76 | 32 | -$30.52 | 56 | -$31.31 |  | -$58.19 | -$88.07 |
| 15m BTC-only model, 2 min left, 12c edge | 176 | 43 | -$44.40 | 134 | -$47.07 |  | -$64.95 | -$82.34 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 387 | 342 | +$12.87 | 303 | +$8.08 |  | +$45.66 | +$62.86 |
| 5m buy the 15c dip, sell +10% | 2869 | 2076 | -$336.28 | 2456 | -$457.61 |  | -$936.91 | -$1437.23 |
| JUMP, sell when bid beats model [Up] | 1104 | 757 | -$20.89 | 775 | -$19.48 | -$61.43 | -$75.12 | -$94.67 |
| JUMP, sell when bid beats model [No] | 1102 | 691 | -$1.50 | 797 | -$17.56 | +$10.35 | +$5.75 | +$8.99 |
| JUMP, sell when bid beats model [Both] | 1905 | 1270 | -$21.47 | 1414 | -$27.29 | -$46.54 | -$78.31 | -$95.03 |
| JUMP, sell +50% / -50% [Up] | 1104 | 794 | -$10.09 | 775 | -$21.98 | -$53.23 | -$13.72 | -$31.77 |
| JUMP, sell +50% / -50% [No] | 1102 | 807 | -$0.44 | 797 | -$10.03 | +$9.31 | +$19.46 | +$4.10 |
| JUMP, sell +50% / -50% [Both] | 1905 | 1403 | -$6.32 | 1414 | -$22.80 | -$41.31 | +$22.21 | -$21.16 |
| JUMP, hold to end [Up] | 1110 | 867 | -$38.39 | 780 | -$33.73 | -$126.53 | -$170.98 | -$181.07 |
| JUMP, hold to end [No] | 1108 | 886 | -$2.66 | 800 | -$4.67 | +$25.90 | +$24.68 | -$14.63 |
| JUMP, hold to end [Both] | 1914 | 1543 | -$22.77 | 1421 | -$31.03 | -$75.69 | -$44.73 | -$96.80 |
| JUMP any second, sell when bid beats model [Up] | 2078 | 1152 | -$24.95 | 2069 | -$66.20 | -$36.08 | -$78.78 | -$89.20 |
| JUMP any second, sell when bid beats model [No] | 2040 | 933 | -$30.44 | 2027 | -$83.17 | -$21.53 | -$84.30 | -$94.47 |
| JUMP any second, sell when bid beats model [Both] | 2970 | 1625 | -$42.21 | 2958 | -$93.71 | -$38.50 | -$157.82 | -$166.51 |
| stream copy: lock at 92%+ | 2678 | 2473 | -$14.51 | 2662 | -$19.80 |  | -$48.14 | -$69.05 |
| stream copy: 92%+ or call at 1:00 | 3127 | 2794 | -$23.93 | 3099 | -$23.57 |  | -$57.81 | -$102.38 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 595 | 558 | +$2.14 | 473 | +$2.87 |  | -$4.25 | +$8.05 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 593 | 423 | +$2.05 | 471 | +$1.79 |  | -$3.64 | +$5.38 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 593 | 494 | +$4.59 | 471 | +$2.28 |  | +$11.71 | +$19.68 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 593 | 553 | +$1.50 | 471 | +$1.92 |  | -$8.80 | +$4.40 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 593 | 509 | +$7.30 | 471 | +$4.65 |  | +$21.29 | +$32.63 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 593 | 537 | +$5.02 | 471 | +$3.18 |  | +$10.42 | +$22.70 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 593 | 556 | +$2.52 | 471 | +$3.13 |  | -$2.71 | +$9.96 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 593 | 423 | +$2.02 | 471 | +$1.79 |  | -$3.81 | +$5.21 |
| SL 5m, 3 min left, fav 90-97c, no stop | 485 | 462 | +$11.84 | 424 | +$11.76 |  | +$51.81 | +$56.83 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 481 | 343 | +$3.91 | 422 | +$3.60 |  | +$10.51 | +$16.23 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 481 | 403 | +$8.05 | 422 | +$6.81 |  | +$22.00 | +$36.21 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 481 | 455 | +$10.83 | 422 | +$11.83 |  | +$48.74 | +$52.32 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 481 | 394 | +$8.15 | 422 | +$7.43 |  | +$26.16 | +$36.88 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 481 | 432 | +$9.04 | 422 | +$9.76 |  | +$26.77 | +$41.11 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 481 | 457 | +$11.59 | 422 | +$11.44 |  | +$49.77 | +$55.51 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 481 | 343 | +$3.91 | 422 | +$3.60 |  | +$10.51 | +$16.23 |
| SL 15m, 3 min left, fav 90-97c, no stop | 174 | 162 | -$0.47 | 149 | -$0.53 |  | -$5.95 | -$3.00 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 174 | 122 | +$0.99 | 149 | +$1.23 |  | +$1.22 | +$2.23 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 174 | 141 | +$0.27 | 149 | -$0.11 |  | +$1.84 | +$0.24 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 174 | 162 | +$1.91 | 149 | +$1.73 |  | +$5.64 | +$8.81 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 174 | 138 | -$0.49 | 149 | -$0.63 |  | -$5.55 | -$4.81 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 174 | 151 | -$1.04 | 149 | -$1.06 |  | -$4.50 | -$6.10 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 174 | 162 | +$0.62 | 149 | +$0.45 |  | -$0.52 | +$2.43 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 174 | 122 | +$0.99 | 149 | +$1.23 |  | +$1.22 | +$2.23 |
| SL 15m, 5 min left, fav 90-97c, no stop | 198 | 190 | +$5.42 | 181 | +$4.91 |  | +$20.17 | +$25.72 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 197 | 139 | +$2.38 | 180 | +$0.97 |  | +$6.51 | +$9.61 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 197 | 164 | +$2.84 | 180 | +$2.03 |  | +$8.06 | +$14.28 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 197 | 186 | +$4.89 | 180 | +$4.27 |  | +$15.98 | +$22.80 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 197 | 157 | +$2.41 | 180 | +$1.97 |  | +$4.95 | +$10.22 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 197 | 176 | +$3.57 | 180 | +$3.02 |  | +$10.65 | +$15.91 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 197 | 186 | +$4.74 | 180 | +$3.80 |  | +$15.19 | +$22.09 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 197 | 139 | +$2.38 | 180 | +$0.97 |  | +$6.51 | +$9.61 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 6122 | 2979 | -$540.29 |
| rest: favorite 70-90c | 3328 | 2361 | -$177.14 |
| rest: 3c under model | 5985 | 2841 | -$552.96 |
| rest: 15m at best bid | 2100 | 1049 | -$100.98 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 25907 | $125525.50 | -$9765.50 | 108030 | 101c |
| pair bot: bid and 2c under | 43106 | $213205.40 | -$16425.40 | 186630 | 102c |
| pair bot: tight balance | 21230 | $107124.30 | -$7814.30 | 94260 | 104c |
| pair bot: all window, no balancing | 135513 | $584888.00 | -$53468.00 | 515320 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 26 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$11.83 | 232 | +$5.56 | 190 | +$6.27 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$11.76 | 233 | +$5.93 | 191 | +$5.83 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$11.44 | 232 | +$5.37 | 190 | +$6.07 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$9.76 | 232 | +$2.08 | 190 | +$7.68 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$8.08 | 175 | +$6.15 | 128 | +$1.93 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$7.43 | 232 | +$1.48 | 190 | +$5.94 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$6.81 | 232 | +$1.56 | 190 | +$5.26 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$4.91 | 91 | +$0.10 | 90 | +$4.81 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.65 | 231 | +$3.91 | 240 | +$0.74 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$4.27 | 90 | -$0.36 | 90 | +$4.63 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$4.22 | 28 | +$2.07 | 26 | +$2.15 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.80 | 90 | -$0.49 | 90 | +$4.29 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.60 | 232 | +$0.32 | 190 | +$3.28 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.60 | 232 | +$0.32 | 190 | +$3.28 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.18 | 231 | +$3.81 | 240 | -$0.64 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.13 | 231 | +$1.32 | 240 | +$1.81 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$3.02 | 90 | +$0.96 | 90 | +$2.07 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$2.87 | 232 | +$1.01 | 241 | +$1.86 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$2.28 | 231 | +$1.29 | 240 | +$0.99 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$2.03 | 90 | +$0.26 | 90 | +$1.77 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.97 | 90 | +$0.56 | 90 | +$1.40 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$1.92 | 231 | +$1.60 | 240 | +$0.33 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.79 | 231 | +$1.25 | 240 | +$0.54 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.79 | 231 | +$1.25 | 240 | +$0.54 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.73 | 67 | -$0.01 | 82 | +$1.74 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.69 | 40 | +$2.25 | 45 | -$0.57 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.23 | 67 | +$0.61 | 82 | +$0.62 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$1.23 | 67 | +$0.61 | 82 | +$0.62 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.97 | 90 | +$0.11 | 90 | +$0.86 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.97 | 90 | +$0.11 | 90 | +$0.86 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.70 | 30 | +$0.54 | 17 | +$0.16 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.45 | 67 | -$0.32 | 82 | +$0.78 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.11 | 67 | -$0.17 | 82 | +$0.06 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.50 | 34 | +$1.67 | 26 | -$2.17 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.53 | 67 | -$0.58 | 82 | +$0.05 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.63 | 67 | -$0.56 | 82 | -$0.07 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.06 | 67 | -$0.44 | 82 | -$0.63 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.48 | 65 | -$2.24 | 65 | -$2.24 | losing |
| JUMP, hold to end [No] | -$4.67 | 393 | -$0.79 | 407 | -$3.88 | losing |
| 5m underdog, 2 min left, 25-40c | -$6.34 | 79 | +$8.43 | 78 | -$14.77 | losing |
| 15m momentum, 11 min left | -$7.66 | 339 | -$12.32 | 331 | +$4.67 | losing |
| near close underdog 5m | -$8.53 | 4 | -$4.27 | 4 | -$4.26 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$10.03 | 392 | -$6.02 | 405 | -$4.01 | losing |
| JUMP, sell when bid beats model [No] | -$17.56 | 392 | -$0.68 | 405 | -$16.88 | losing |
| JUMP, sell when bid beats model [Up] | -$19.48 | 383 | -$27.63 | 392 | +$8.15 | losing |
| stream copy: lock at 92%+ | -$19.80 | 1351 | -$11.93 | 1311 | -$7.87 | losing |
| JUMP, sell +50% / -50% [Up] | -$21.98 | 383 | -$27.37 | 392 | +$5.39 | losing |
| JUMP, sell +50% / -50% [Both] | -$22.80 | 689 | -$24.63 | 725 | +$1.83 | losing |
| stream copy: 92%+ or call at 1:00 | -$23.57 | 1552 | -$10.64 | 1547 | -$12.92 | losing |
| JUMP, sell when bid beats model [Both] | -$27.29 | 689 | -$21.57 | 725 | -$5.71 | losing |
| JUMP, hold to end [Both] | -$31.03 | 691 | -$26.13 | 730 | -$4.90 | losing |
| 15m fade, 1 min left | -$31.31 | 29 | -$21.35 | 27 | -$9.96 | losing |
| JUMP, hold to end [Up] | -$33.73 | 384 | -$34.85 | 396 | +$1.12 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$47.07 | 62 | -$18.37 | 72 | -$28.71 | losing |
| JUMP any second, sell when bid beats model [Up] | -$66.20 | 1041 | -$53.75 | 1028 | -$12.45 | losing |
| JUMP any second, sell when bid beats model [No] | -$83.17 | 1028 | -$20.12 | 999 | -$63.05 | losing |
| JUMP any second, sell when bid beats model [Both] | -$93.71 | 1479 | -$48.95 | 1479 | -$44.77 | losing |
| 5m buy the 15c dip, sell +10% | -$457.61 | 1214 | -$224.09 | 1242 | -$233.53 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 612 | 404 | +$22.01 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 450 | 299 | +$3.61 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 602 | 401 | +$21.68 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 442 | 299 | +$9.59 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 564 | 396 | +$40.23 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 416 | 294 | +$22.04 | -$14.90 | -$1.62 |
