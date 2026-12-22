# Paper results

Updated 2026-12-22 13:53 UTC. 3232 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 84 | 78 | +$0.52 | 68 | +$0.13 |  | +$2.73 | +$2.07 |
| 15m, 3 min left, 90-95c, BTC $50+ | 66 | 60 | -$1.05 | 51 | -$1.35 |  | -$0.22 | -$5.58 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 49 | 46 | +$2.79 | 35 | +$1.31 |  | +$11.78 | +$12.39 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 160 | 106 | -$3.09 | 106 | -$3.65 |  | -$20.17 | -$17.57 |
| 5m underdog, 2 min left, 25-40c | 196 | 58 | +$3.65 | 126 | +$0.18 |  | +$6.28 | +$32.48 |
| 5m volatility gap 3 sigma, 4 min left | 53 | 50 | +$2.81 | 41 | +$2.75 |  | +$15.34 | +$16.64 |
| 15m momentum, 11 min left | 613 | 377 | +$8.95 | 517 | -$6.75 |  | +$15.64 | +$18.10 |
| 15m fade, 1 min left | 63 | 27 | -$24.97 | 45 | -$28.10 |  | -$47.63 | -$66.48 |
| 15m BTC-only model, 2 min left, 12c edge | 140 | 38 | -$17.79 | 101 | -$23.25 |  | -$35.53 | -$50.89 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 304 | 272 | +$13.06 | 239 | +$8.66 |  | +$47.80 | +$64.17 |
| 5m buy the 15c dip, sell +10% | 2211 | 1613 | -$249.39 | 1888 | -$348.19 |  | -$701.75 | -$1056.09 |
| JUMP, sell when bid beats model [Up] | 832 | 545 | -$30.45 | 591 | -$30.90 | -$90.80 | -$92.24 | -$131.38 |
| JUMP, sell when bid beats model [No] | 883 | 563 | +$7.92 | 633 | -$5.76 | +$28.81 | +$28.11 | +$44.69 |
| JUMP, sell when bid beats model [Both] | 1474 | 966 | -$21.78 | 1093 | -$25.32 | -$56.06 | -$77.73 | -$87.05 |
| JUMP, sell +50% / -50% [Up] | 832 | 576 | -$21.14 | 591 | -$31.73 | -$81.05 | -$33.82 | -$78.81 |
| JUMP, sell +50% / -50% [No] | 883 | 657 | +$7.73 | 633 | -$2.28 | +$24.43 | +$36.87 | +$37.54 |
| JUMP, sell +50% / -50% [Both] | 1474 | 1076 | -$7.98 | 1093 | -$22.99 | -$46.41 | +$18.21 | -$26.19 |
| JUMP, hold to end [Up] | 837 | 635 | -$46.20 | 595 | -$44.51 | -$146.18 | -$165.33 | -$212.79 |
| JUMP, hold to end [No] | 887 | 719 | +$6.06 | 635 | +$2.38 | +$42.88 | +$52.53 | +$23.86 |
| JUMP, hold to end [Both] | 1480 | 1185 | -$24.12 | 1098 | -$28.15 | -$73.85 | -$49.76 | -$104.92 |
| JUMP any second, sell when bid beats model [Up] | 1601 | 855 | -$50.73 | 1592 | -$84.32 | -$82.39 | -$105.47 | -$164.58 |
| JUMP any second, sell when bid beats model [No] | 1595 | 743 | -$5.40 | 1588 | -$47.28 | +$11.14 | -$36.70 | -$27.87 |
| JUMP any second, sell when bid beats model [Both] | 2291 | 1242 | -$42.17 | 2282 | -$84.42 | -$40.42 | -$128.66 | -$148.10 |
| stream copy: lock at 92%+ | 2051 | 1891 | -$14.84 | 2039 | -$17.90 |  | -$46.29 | -$70.03 |
| stream copy: 92%+ or call at 1:00 | 2404 | 2139 | -$27.39 | 2385 | -$29.52 |  | -$66.77 | -$117.10 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 471 | 442 | +$1.78 | 379 | +$1.14 |  | -$2.20 | +$6.82 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 470 | 337 | +$1.47 | 378 | +$1.53 |  | -$5.78 | +$3.19 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 470 | 391 | +$2.93 | 378 | +$1.13 |  | +$6.27 | +$11.67 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 470 | 438 | +$1.04 | 378 | +$0.17 |  | -$7.05 | +$2.65 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 470 | 407 | +$6.36 | 378 | +$3.43 |  | +$18.79 | +$28.58 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 470 | 427 | +$4.25 | 378 | +$1.54 |  | +$8.39 | +$18.02 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 470 | 441 | +$2.22 | 378 | +$1.47 |  | -$0.40 | +$8.99 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 470 | 337 | +$1.43 | 378 | +$1.53 |  | -$5.94 | +$3.03 |
| SL 5m, 3 min left, fav 90-97c, no stop | 363 | 346 | +$9.16 | 317 | +$9.19 |  | +$39.79 | +$44.04 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 359 | 248 | +$0.90 | 315 | +$0.93 |  | +$0.10 | +$2.87 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 359 | 293 | +$3.24 | 315 | +$2.74 |  | +$1.27 | +$13.01 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 359 | 339 | +$7.80 | 315 | +$9.00 |  | +$34.96 | +$37.77 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 359 | 285 | +$3.67 | 315 | +$3.59 |  | +$8.50 | +$15.39 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 359 | 318 | +$4.32 | 315 | +$5.56 |  | +$6.37 | +$18.24 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 359 | 341 | +$8.72 | 315 | +$8.68 |  | +$36.76 | +$41.74 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 359 | 248 | +$0.90 | 315 | +$0.93 |  | +$0.10 | +$2.87 |
| SL 15m, 3 min left, fav 90-97c, no stop | 136 | 125 | -$2.02 | 115 | -$2.53 |  | -$12.97 | -$10.66 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 136 | 95 | +$0.76 | 115 | -$0.27 |  | +$0.43 | +$1.48 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 136 | 109 | -$0.15 | 115 | -$1.27 |  | +$0.33 | -$1.90 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 136 | 125 | +$0.24 | 115 | -$0.34 |  | -$1.94 | +$0.59 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 136 | 106 | -$0.86 | 115 | -$1.68 |  | -$6.51 | -$6.57 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 136 | 117 | -$1.29 | 115 | -$1.96 |  | -$4.69 | -$7.01 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 136 | 125 | -$0.94 | 115 | -$1.55 |  | -$7.54 | -$5.23 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 136 | 95 | +$0.76 | 115 | -$0.27 |  | +$0.43 | +$1.48 |
| SL 15m, 5 min left, fav 90-97c, no stop | 148 | 141 | +$2.85 | 136 | +$2.83 |  | +$7.98 | +$12.93 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 147 | 101 | +$1.19 | 135 | +$0.29 |  | +$3.96 | +$4.53 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 147 | 122 | +$1.91 | 135 | +$1.85 |  | +$5.75 | +$10.07 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 147 | 138 | +$2.46 | 135 | +$2.37 |  | +$5.35 | +$10.82 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 147 | 117 | +$2.00 | 135 | +$2.00 |  | +$4.90 | +$8.79 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 147 | 133 | +$3.31 | 135 | +$2.86 |  | +$9.66 | +$14.73 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 147 | 138 | +$2.40 | 135 | +$2.24 |  | +$5.00 | +$10.56 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 147 | 101 | +$1.19 | 135 | +$0.29 |  | +$3.96 | +$4.53 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 4707 | 2288 | -$436.27 |
| rest: favorite 70-90c | 2589 | 1820 | -$157.64 |
| rest: 3c under model | 4608 | 2188 | -$431.63 |
| rest: 15m at best bid | 1616 | 807 | -$77.08 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 19936 | $96736.60 | -$7556.60 | 83290 | 101c |
| pair bot: bid and 2c under | 33171 | $164336.50 | -$12796.50 | 143530 | 103c |
| pair bot: tight balance | 16368 | $82683.10 | -$6053.10 | 72700 | 104c |
| pair bot: all window, no balancing | 104697 | $452634.30 | -$40084.30 | 399980 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 17 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$9.19 | 178 | +$2.63 | 139 | +$6.57 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$9.00 | 177 | +$1.83 | 138 | +$7.17 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$8.68 | 177 | +$2.04 | 138 | +$6.65 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$8.66 | 132 | +$6.22 | 107 | +$2.43 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$5.56 | 177 | +$0.00 | 138 | +$5.56 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$3.59 | 177 | +$1.40 | 138 | +$2.19 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.43 | 174 | +$2.27 | 204 | +$1.16 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.86 | 68 | +$0.24 | 67 | +$2.62 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$2.83 | 69 | -$0.43 | 67 | +$3.26 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$2.75 | 17 | +$0.99 | 24 | +$1.75 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$2.74 | 177 | +$0.99 | 138 | +$1.75 | holding up |
| JUMP, hold to end [No] | +$2.38 | 304 | -$2.42 | 331 | +$4.80 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$2.37 | 68 | -$0.89 | 67 | +$3.26 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.24 | 68 | -$1.02 | 67 | +$3.26 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.00 | 68 | +$0.05 | 67 | +$1.95 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.85 | 68 | -$0.36 | 67 | +$2.21 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$1.54 | 174 | +$1.02 | 204 | +$0.52 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.53 | 174 | +$0.87 | 204 | +$0.67 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.53 | 174 | +$0.87 | 204 | +$0.67 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.47 | 174 | -$2.05 | 204 | +$3.52 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.31 | 18 | +$1.36 | 17 | -$0.06 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$1.14 | 174 | -$2.40 | 205 | +$3.54 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.13 | 174 | +$0.51 | 204 | +$0.62 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.93 | 177 | +$0.92 | 138 | +$0.01 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.93 | 177 | +$0.92 | 138 | +$0.01 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.29 | 68 | -$0.18 | 67 | +$0.47 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.29 | 68 | -$0.18 | 67 | +$0.47 | watch: only one half is positive |
| 5m underdog, 2 min left, 25-40c | +$0.18 | 65 | +$7.87 | 61 | -$7.69 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$0.17 | 174 | -$1.78 | 204 | +$1.94 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.13 | 32 | +$2.70 | 36 | -$2.57 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.27 | 46 | +$0.99 | 69 | -$1.25 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.27 | 46 | +$0.99 | 69 | -$1.25 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.34 | 46 | +$1.57 | 69 | -$1.90 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$1.27 | 46 | +$0.33 | 69 | -$1.60 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.35 | 27 | +$2.22 | 24 | -$3.58 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.55 | 46 | +$1.44 | 69 | -$2.98 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.68 | 46 | +$0.36 | 69 | -$2.05 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.96 | 46 | +$0.95 | 69 | -$2.91 | losing |
| JUMP, sell +50% / -50% [No] | -$2.28 | 303 | -$7.59 | 330 | +$5.31 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.53 | 46 | +$1.39 | 69 | -$3.92 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$3.65 | 57 | -$3.74 | 49 | +$0.08 | losing |
| JUMP, sell when bid beats model [No] | -$5.76 | 303 | -$4.37 | 330 | -$1.39 | losing |
| near close underdog 5m | -$6.40 | 4 | -$4.27 | 2 | -$2.13 | unproven: under 30 trades |
| 15m momentum, 11 min left | -$6.75 | 262 | +$1.45 | 255 | -$8.21 | losing |
| stream copy: lock at 92%+ | -$17.90 | 1044 | -$20.59 | 995 | +$2.69 | losing |
| JUMP, sell +50% / -50% [Both] | -$22.99 | 531 | -$22.76 | 562 | -$0.23 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$23.25 | 48 | -$20.93 | 53 | -$2.32 | losing |
| JUMP, sell when bid beats model [Both] | -$25.32 | 531 | -$18.85 | 562 | -$6.47 | losing |
| 15m fade, 1 min left | -$28.10 | 20 | -$13.03 | 25 | -$15.07 | losing |
| JUMP, hold to end [Both] | -$28.15 | 532 | -$20.13 | 566 | -$8.02 | losing |
| stream copy: 92%+ or call at 1:00 | -$29.52 | 1201 | -$21.92 | 1184 | -$7.60 | losing |
| JUMP, sell when bid beats model [Up] | -$30.90 | 296 | -$20.85 | 295 | -$10.05 | losing |
| JUMP, sell +50% / -50% [Up] | -$31.73 | 296 | -$20.31 | 295 | -$11.42 | losing |
| JUMP, hold to end [Up] | -$44.51 | 296 | -$22.86 | 299 | -$21.65 | losing |
| JUMP any second, sell when bid beats model [No] | -$47.28 | 804 | -$18.93 | 784 | -$28.35 | losing |
| JUMP any second, sell when bid beats model [Up] | -$84.32 | 799 | -$44.10 | 793 | -$40.22 | losing |
| JUMP any second, sell when bid beats model [Both] | -$84.42 | 1142 | -$43.91 | 1140 | -$40.51 | losing |
| 5m buy the 15c dip, sell +10% | -$348.19 | 945 | -$191.18 | 943 | -$157.01 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 482 | 319 | +$19.87 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 357 | 240 | +$10.14 | -$18.76 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 475 | 318 | +$21.86 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 350 | 240 | +$15.08 | -$17.71 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 437 | 311 | +$34.77 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 326 | 235 | +$25.15 | -$12.52 | -$1.62 |
