# Paper results

Updated 2026-12-24 02:05 UTC. 3813 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 93 | 87 | +$1.35 | 77 | +$0.94 |  | +$6.89 | +$6.23 |
| 15m, 3 min left, 90-95c, BTC $50+ | 69 | 63 | -$0.78 | 54 | -$1.08 |  | +$1.12 | -$4.24 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 54 | 51 | +$3.57 | 38 | +$1.81 |  | +$15.65 | +$16.26 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 182 | 120 | -$4.31 | 122 | -$8.11 |  | -$22.83 | -$24.25 |
| 5m underdog, 2 min left, 25-40c | 230 | 68 | -$0.07 | 146 | -$10.20 |  | -$3.14 | +$25.51 |
| 5m volatility gap 3 sigma, 4 min left | 62 | 59 | +$4.34 | 47 | +$3.59 |  | +$21.75 | +$24.22 |
| 15m momentum, 11 min left | 724 | 447 | +$15.51 | 605 | -$0.02 |  | +$14.40 | +$30.11 |
| 15m fade, 1 min left | 72 | 30 | -$29.87 | 53 | -$32.05 |  | -$55.58 | -$85.45 |
| 15m BTC-only model, 2 min left, 12c edge | 163 | 41 | -$36.78 | 122 | -$40.79 |  | -$58.28 | -$74.65 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 348 | 312 | +$15.60 | 274 | +$10.07 |  | +$56.45 | +$76.33 |
| 5m buy the 15c dip, sell +10% | 2598 | 1897 | -$284.20 | 2223 | -$388.77 |  | -$800.54 | -$1216.89 |
| JUMP, sell when bid beats model [Up] | 987 | 665 | -$26.08 | 688 | -$23.81 | -$75.61 | -$84.39 | -$115.50 |
| JUMP, sell when bid beats model [No] | 1015 | 644 | +$3.67 | 731 | -$12.54 | +$26.14 | +$18.52 | +$24.55 |
| JUMP, sell when bid beats model [Both] | 1728 | 1144 | -$24.62 | 1276 | -$27.72 | -$52.95 | -$86.11 | -$104.51 |
| JUMP, sell +50% / -50% [Up] | 987 | 699 | -$16.58 | 688 | -$27.04 | -$70.51 | -$26.97 | -$59.64 |
| JUMP, sell +50% / -50% [No] | 1015 | 748 | +$2.24 | 731 | -$9.76 | +$16.46 | +$29.58 | +$18.00 |
| JUMP, sell +50% / -50% [Both] | 1728 | 1265 | -$11.59 | 1276 | -$27.57 | -$52.79 | +$13.92 | -$40.74 |
| JUMP, hold to end [Up] | 993 | 766 | -$44.65 | 693 | -$37.79 | -$139.80 | -$178.34 | -$209.36 |
| JUMP, hold to end [No] | 1021 | 822 | +$1.62 | 734 | -$4.10 | +$37.47 | +$38.47 | +$5.11 |
| JUMP, hold to end [Both] | 1737 | 1394 | -$29.11 | 1283 | -$33.12 | -$79.62 | -$57.44 | -$122.87 |
| JUMP any second, sell when bid beats model [Up] | 1881 | 1029 | -$33.06 | 1872 | -$72.49 | -$59.09 | -$73.98 | -$106.02 |
| JUMP any second, sell when bid beats model [No] | 1867 | 859 | -$21.63 | 1856 | -$67.84 | -$8.80 | -$62.99 | -$65.15 |
| JUMP any second, sell when bid beats model [Both] | 2696 | 1467 | -$45.18 | 2685 | -$91.83 | -$48.70 | -$144.38 | -$168.43 |
| stream copy: lock at 92%+ | 2421 | 2237 | -$11.70 | 2408 | -$15.87 |  | -$34.17 | -$54.13 |
| stream copy: 92%+ or call at 1:00 | 2837 | 2532 | -$24.30 | 2812 | -$24.73 |  | -$52.94 | -$102.88 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 551 | 517 | +$1.94 | 442 | +$1.44 |  | -$2.45 | +$7.32 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 549 | 393 | +$1.75 | 440 | +$1.45 |  | -$4.14 | +$4.50 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 549 | 454 | +$2.60 | 440 | +$0.64 |  | +$4.97 | +$10.06 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 549 | 512 | +$1.29 | 440 | +$0.49 |  | -$7.06 | +$3.62 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 549 | 472 | +$6.48 | 440 | +$3.13 |  | +$19.63 | +$29.06 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 549 | 497 | +$4.44 | 440 | +$2.30 |  | +$10.35 | +$20.10 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 549 | 515 | +$2.32 | 440 | +$1.71 |  | -$0.91 | +$9.23 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 549 | 393 | +$1.71 | 440 | +$1.45 |  | -$4.31 | +$4.34 |
| SL 5m, 3 min left, fav 90-97c, no stop | 431 | 410 | +$10.00 | 374 | +$10.41 |  | +$44.96 | +$47.94 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 427 | 298 | +$2.14 | 372 | +$2.06 |  | +$3.38 | +$7.82 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 427 | 352 | +$5.35 | 372 | +$4.61 |  | +$11.78 | +$23.07 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 427 | 403 | +$8.90 | 372 | +$10.40 |  | +$41.41 | +$42.94 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 427 | 344 | +$5.72 | 372 | +$5.32 |  | +$18.00 | +$25.15 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 427 | 381 | +$7.07 | 372 | +$8.39 |  | +$20.18 | +$31.60 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 427 | 405 | +$9.56 | 372 | +$9.90 |  | +$41.94 | +$45.64 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 427 | 298 | +$2.14 | 372 | +$2.06 |  | +$3.38 | +$7.82 |
| SL 15m, 3 min left, fav 90-97c, no stop | 157 | 145 | -$1.68 | 134 | -$2.24 |  | -$11.99 | -$9.04 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 157 | 110 | +$1.12 | 134 | +$0.26 |  | +$1.13 | +$2.78 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 157 | 127 | +$0.32 | 134 | -$0.97 |  | +$1.09 | +$0.17 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 157 | 145 | +$0.70 | 134 | +$0.02 |  | -$0.41 | +$2.77 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 157 | 124 | -$0.45 | 134 | -$1.43 |  | -$5.92 | -$4.82 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 157 | 135 | -$1.63 | 134 | -$2.26 |  | -$7.13 | -$9.01 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 157 | 145 | -$0.59 | 134 | -$1.25 |  | -$6.56 | -$3.61 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 157 | 110 | +$1.12 | 134 | +$0.26 |  | +$1.13 | +$2.78 |
| SL 15m, 5 min left, fav 90-97c, no stop | 176 | 168 | +$3.92 | 160 | +$3.46 |  | +$12.67 | +$18.22 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 175 | 124 | +$2.29 | 159 | +$0.96 |  | +$6.84 | +$9.53 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 175 | 146 | +$2.58 | 159 | +$1.99 |  | +$7.40 | +$13.28 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 175 | 164 | +$3.38 | 159 | +$2.81 |  | +$8.48 | +$15.29 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 175 | 140 | +$2.36 | 159 | +$1.94 |  | +$5.65 | +$10.33 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 175 | 158 | +$3.77 | 159 | +$2.89 |  | +$12.32 | +$17.16 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 175 | 164 | +$3.24 | 159 | +$2.34 |  | +$7.69 | +$14.59 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 175 | 124 | +$2.29 | 159 | +$0.96 |  | +$6.84 | +$9.53 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 5561 | 2708 | -$493.58 |
| rest: favorite 70-90c | 3049 | 2151 | -$178.10 |
| rest: 3c under model | 5448 | 2594 | -$494.90 |
| rest: 15m at best bid | 1908 | 953 | -$86.00 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 23623 | $114571.60 | -$8871.60 | 98680 | 101c |
| pair bot: bid and 2c under | 39286 | $194573.40 | -$15043.40 | 170340 | 103c |
| pair bot: tight balance | 19337 | $97670.40 | -$7150.40 | 85940 | 104c |
| pair bot: all window, no balancing | 123585 | $533952.20 | -$47792.20 | 471480 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 15 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$10.41 | 210 | +$3.79 | 164 | +$6.62 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$10.40 | 209 | +$3.42 | 163 | +$6.98 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$10.07 | 155 | +$5.39 | 119 | +$4.67 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$9.90 | 209 | +$3.22 | 163 | +$6.67 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.39 | 209 | +$1.63 | 163 | +$6.76 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$5.32 | 209 | +$2.02 | 163 | +$3.30 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$4.61 | 209 | +$1.58 | 163 | +$3.03 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.59 | 25 | +$1.79 | 22 | +$1.80 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$3.46 | 80 | -$0.73 | 80 | +$4.19 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.13 | 208 | +$3.60 | 232 | -$0.47 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.89 | 79 | +$0.13 | 80 | +$2.76 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$2.81 | 79 | -$1.19 | 80 | +$4.00 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.34 | 79 | -$1.32 | 80 | +$3.66 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.30 | 208 | +$3.36 | 232 | -$1.06 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$2.06 | 209 | +$0.83 | 163 | +$1.23 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$2.06 | 209 | +$0.83 | 163 | +$1.23 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.99 | 79 | -$0.25 | 80 | +$2.24 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.94 | 79 | -$0.09 | 80 | +$2.03 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.81 | 23 | -$0.29 | 15 | +$2.11 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.71 | 208 | +$0.65 | 232 | +$1.06 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.45 | 208 | +$1.34 | 232 | +$0.12 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.45 | 208 | +$1.34 | 232 | +$0.12 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$1.44 | 209 | +$0.33 | 233 | +$1.11 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.96 | 79 | -$0.14 | 80 | +$1.10 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.96 | 79 | -$0.14 | 80 | +$1.10 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.94 | 39 | +$3.26 | 38 | -$2.32 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.64 | 208 | +$1.38 | 232 | -$0.74 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$0.49 | 208 | +$0.92 | 232 | -$0.43 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.26 | 59 | +$0.70 | 75 | -$0.44 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.26 | 59 | +$0.70 | 75 | -$0.44 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.02 | 59 | +$0.54 | 75 | -$0.52 | watch: only one half is positive |
| 15m momentum, 11 min left | -$0.02 | 307 | -$9.64 | 298 | +$9.62 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.97 | 59 | -$0.29 | 75 | -$0.68 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.08 | 33 | +$2.68 | 21 | -$3.76 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.25 | 59 | +$0.30 | 75 | -$1.56 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.43 | 59 | -$0.76 | 75 | -$0.67 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.24 | 59 | +$0.12 | 75 | -$2.35 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.26 | 59 | -$0.44 | 75 | -$1.81 | losing |
| JUMP, hold to end [No] | -$4.10 | 354 | -$2.27 | 380 | -$1.82 | losing |
| near close underdog 5m | -$7.46 | 4 | -$4.27 | 3 | -$3.20 | unproven: under 30 trades |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$8.11 | 57 | -$3.74 | 65 | -$4.37 | losing |
| JUMP, sell +50% / -50% [No] | -$9.76 | 353 | -$8.32 | 378 | -$1.44 | losing |
| 5m underdog, 2 min left, 25-40c | -$10.20 | 73 | +$6.89 | 73 | -$17.10 | losing |
| JUMP, sell when bid beats model [No] | -$12.54 | 353 | -$4.29 | 378 | -$8.25 | losing |
| stream copy: lock at 92%+ | -$15.87 | 1233 | -$12.55 | 1175 | -$3.32 | losing |
| JUMP, sell when bid beats model [Up] | -$23.81 | 339 | -$23.96 | 349 | +$0.15 | losing |
| stream copy: 92%+ or call at 1:00 | -$24.73 | 1414 | -$13.71 | 1398 | -$11.02 | losing |
| JUMP, sell +50% / -50% [Up] | -$27.04 | 339 | -$23.99 | 349 | -$3.06 | losing |
| JUMP, sell +50% / -50% [Both] | -$27.57 | 617 | -$25.24 | 659 | -$2.32 | losing |
| JUMP, sell when bid beats model [Both] | -$27.72 | 617 | -$20.35 | 659 | -$7.38 | losing |
| 15m fade, 1 min left | -$32.05 | 22 | -$15.16 | 31 | -$16.88 | losing |
| JUMP, hold to end [Both] | -$33.12 | 618 | -$21.43 | 665 | -$11.69 | losing |
| JUMP, hold to end [Up] | -$37.79 | 339 | -$27.18 | 354 | -$10.60 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$40.79 | 54 | -$13.92 | 68 | -$26.87 | losing |
| JUMP any second, sell when bid beats model [No] | -$67.84 | 938 | -$23.19 | 918 | -$44.65 | losing |
| JUMP any second, sell when bid beats model [Up] | -$72.49 | 943 | -$47.03 | 929 | -$25.46 | losing |
| JUMP any second, sell when bid beats model [Both] | -$91.83 | 1346 | -$47.70 | 1339 | -$44.13 | losing |
| 5m buy the 15c dip, sell +10% | -$388.77 | 1104 | -$211.23 | 1119 | -$177.55 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 559 | 368 | +$18.50 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 411 | 273 | +$0.97 | -$20.65 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 549 | 365 | +$18.16 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 404 | 273 | +$5.90 | -$22.25 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 511 | 360 | +$36.44 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 377 | 268 | +$19.12 | -$12.52 | -$1.62 |
