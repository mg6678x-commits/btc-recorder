# Paper results

Updated 2026-12-21 19:47 UTC. 2975 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 78 | 73 | +$1.07 | 62 | +$0.67 |  | +$6.35 | +$4.90 |
| 15m, 3 min left, 90-95c, BTC $50+ | 60 | 55 | -$0.50 | 45 | -$0.81 |  | +$3.50 | -$2.75 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 48 | 45 | +$2.67 | 34 | +$1.19 |  | +$11.17 | +$11.78 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 138 | 91 | -$2.49 | 92 | -$2.97 |  | -$17.12 | -$13.80 |
| 5m underdog, 2 min left, 25-40c | 177 | 52 | +$3.64 | 110 | -$0.43 |  | +$8.30 | +$33.35 |
| 5m volatility gap 3 sigma, 4 min left | 51 | 49 | +$3.68 | 39 | +$3.63 |  | +$19.69 | +$20.99 |
| 15m momentum, 11 min left | 563 | 348 | +$15.75 | 470 | +$0.21 |  | +$33.90 | +$56.10 |
| 15m fade, 1 min left | 58 | 24 | -$23.53 | 41 | -$26.41 |  | -$42.46 | -$59.87 |
| 15m BTC-only model, 2 min left, 12c edge | 131 | 33 | -$24.33 | 95 | -$27.18 |  | -$38.57 | -$52.92 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 284 | 254 | +$11.85 | 221 | +$6.85 |  | +$44.32 | +$58.38 |
| 5m buy the 15c dip, sell +10% | 2026 | 1469 | -$240.60 | 1736 | -$317.15 |  | -$660.22 | -$1005.82 |
| JUMP, sell when bid beats model [Up] | 760 | 491 | -$33.21 | 547 | -$29.31 | -$101.18 | -$94.95 | -$141.81 |
| JUMP, sell when bid beats model [No] | 811 | 517 | +$8.22 | 575 | -$4.49 | +$30.04 | +$17.81 | +$41.94 |
| JUMP, sell when bid beats model [Both] | 1349 | 877 | -$25.32 | 1001 | -$24.15 | -$70.58 | -$92.16 | -$106.88 |
| JUMP, sell +50% / -50% [Up] | 760 | 520 | -$24.41 | 547 | -$30.52 | -$90.27 | -$38.66 | -$92.14 |
| JUMP, sell +50% / -50% [No] | 811 | 605 | +$8.17 | 575 | -$1.11 | +$25.23 | +$31.21 | +$37.05 |
| JUMP, sell +50% / -50% [Both] | 1349 | 980 | -$11.90 | 1001 | -$21.57 | -$58.83 | +$3.80 | -$44.16 |
| JUMP, hold to end [Up] | 765 | 578 | -$43.18 | 551 | -$37.44 | -$142.23 | -$148.53 | -$194.88 |
| JUMP, hold to end [No] | 815 | 659 | +$2.88 | 577 | +$0.29 | +$39.79 | +$29.72 | +$5.40 |
| JUMP, hold to end [Both] | 1355 | 1083 | -$24.13 | 1006 | -$24.27 | -$74.26 | -$46.62 | -$104.95 |
| JUMP any second, sell when bid beats model [Up] | 1471 | 771 | -$57.38 | 1463 | -$90.39 | -$97.21 | -$135.87 | -$207.07 |
| JUMP any second, sell when bid beats model [No] | 1470 | 681 | -$8.16 | 1463 | -$46.95 | +$7.88 | -$37.05 | -$31.93 |
| JUMP any second, sell when bid beats model [Both] | 2104 | 1128 | -$48.60 | 2095 | -$88.48 | -$55.38 | -$149.54 | -$181.91 |
| stream copy: lock at 92%+ | 1883 | 1730 | -$20.45 | 1873 | -$23.40 |  | -$68.57 | -$97.43 |
| stream copy: 92%+ or call at 1:00 | 2211 | 1958 | -$34.14 | 2194 | -$38.87 |  | -$87.22 | -$149.36 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 428 | 402 | +$1.71 | 343 | +$1.34 |  | -$0.40 | +$6.67 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 427 | 304 | +$0.86 | 342 | +$1.31 |  | -$7.10 | +$0.17 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 427 | 354 | +$1.81 | 342 | +$0.42 |  | +$3.40 | +$6.53 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 427 | 399 | +$1.52 | 342 | +$0.91 |  | -$3.43 | +$5.45 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 427 | 369 | +$5.58 | 342 | +$2.53 |  | +$17.12 | +$25.07 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 427 | 389 | +$4.39 | 342 | +$2.07 |  | +$10.02 | +$19.10 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 427 | 401 | +$2.14 | 342 | +$1.67 |  | +$1.40 | +$8.84 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 427 | 304 | +$0.83 | 342 | +$1.31 |  | -$7.27 | +$0.01 |
| SL 5m, 3 min left, fav 90-97c, no stop | 338 | 321 | +$7.33 | 294 | +$7.51 |  | +$30.62 | +$34.87 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 334 | 228 | +$0.55 | 292 | +$0.98 |  | -$0.37 | +$1.43 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 334 | 270 | +$2.29 | 292 | +$1.97 |  | -$2.00 | +$8.40 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 334 | 314 | +$5.97 | 292 | +$7.32 |  | +$25.80 | +$28.61 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 334 | 263 | +$2.69 | 292 | +$2.86 |  | +$4.30 | +$10.64 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 334 | 295 | +$3.38 | 292 | +$4.79 |  | +$3.09 | +$13.63 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 334 | 316 | +$6.88 | 292 | +$7.00 |  | +$27.60 | +$32.57 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 334 | 228 | +$0.55 | 292 | +$0.98 |  | -$0.37 | +$1.43 |
| SL 15m, 3 min left, fav 90-97c, no stop | 123 | 113 | -$1.73 | 105 | -$2.17 |  | -$10.77 | -$9.10 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 123 | 86 | +$0.88 | 105 | -$0.52 |  | +$0.93 | +$2.16 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 123 | 99 | +$0.12 | 105 | -$1.20 |  | +$0.70 | -$0.61 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 123 | 113 | +$0.54 | 105 | +$0.02 |  | +$0.25 | +$2.15 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 123 | 95 | -$0.88 | 105 | -$1.61 |  | -$6.00 | -$6.52 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 123 | 105 | -$1.15 | 105 | -$1.76 |  | -$3.27 | -$6.22 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 123 | 113 | -$0.64 | 105 | -$1.19 |  | -$5.35 | -$3.67 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 123 | 86 | +$0.88 | 105 | -$0.52 |  | +$0.93 | +$2.16 |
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
| rest: at best bid | 4329 | 2103 | -$413.65 |
| rest: favorite 70-90c | 2384 | 1678 | -$142.15 |
| rest: 3c under model | 4238 | 2011 | -$408.75 |
| rest: 15m at best bid | 1488 | 743 | -$69.02 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 18304 | $88749.20 | -$7059.20 | 76410 | 101c |
| pair bot: bid and 2c under | 30424 | $150728.00 | -$11918.00 | 131620 | 103c |
| pair bot: tight balance | 15020 | $75845.30 | -$5585.30 | 66740 | 104c |
| pair bot: all window, no balancing | 96210 | $416196.00 | -$36776.00 | 367300 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 14 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$7.51 | 161 | +$1.37 | 133 | +$6.14 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$7.32 | 161 | +$0.65 | 131 | +$6.67 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.00 | 161 | +$0.85 | 131 | +$6.15 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$6.85 | 116 | +$4.85 | 105 | +$2.00 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$4.79 | 161 | -$0.74 | 131 | +$5.53 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$3.63 | 16 | +$0.84 | 23 | +$2.79 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$2.86 | 161 | +$1.17 | 131 | +$1.70 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$2.53 | 160 | +$1.34 | 182 | +$1.20 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.28 | 61 | +$0.09 | 63 | +$2.19 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$2.25 | 62 | +$0.18 | 63 | +$2.08 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.07 | 160 | +$0.08 | 182 | +$1.99 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$1.97 | 161 | +$0.76 | 131 | +$1.21 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$1.79 | 61 | -$0.28 | 63 | +$2.08 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.75 | 61 | -$0.23 | 63 | +$1.98 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.67 | 160 | -$2.99 | 182 | +$4.66 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.67 | 61 | -$0.41 | 63 | +$2.08 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.58 | 61 | -$0.51 | 63 | +$2.09 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$1.34 | 160 | -$3.34 | 183 | +$4.68 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.31 | 160 | +$0.91 | 182 | +$0.40 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.31 | 160 | +$0.91 | 182 | +$0.40 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.19 | 18 | +$1.36 | 16 | -$0.17 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.98 | 161 | +$1.10 | 131 | -$0.12 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.98 | 161 | +$1.10 | 131 | -$0.12 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$0.91 | 160 | -$2.71 | 182 | +$3.62 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.67 | 32 | +$2.70 | 30 | -$2.03 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.42 | 160 | +$0.12 | 182 | +$0.30 | holding up |
| JUMP, hold to end [No] | +$0.29 | 275 | +$1.10 | 302 | -$0.81 | watch: only one half is positive |
| 15m momentum, 11 min left | +$0.21 | 235 | -$3.19 | 235 | +$3.41 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.07 | 61 | -$0.43 | 63 | +$0.50 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.07 | 61 | -$0.43 | 63 | +$0.50 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.02 | 45 | +$2.50 | 60 | -$2.48 | watch: only one half is positive |
| 5m underdog, 2 min left, 25-40c | -$0.43 | 63 | +$9.97 | 47 | -$10.41 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.52 | 45 | +$1.07 | 60 | -$1.59 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.52 | 45 | +$1.07 | 60 | -$1.59 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.81 | 27 | +$2.22 | 18 | -$3.03 | losing |
| JUMP, sell +50% / -50% [No] | -$1.11 | 274 | -$4.86 | 301 | +$3.75 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.19 | 45 | +$2.43 | 60 | -$3.62 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$1.20 | 45 | +$0.96 | 60 | -$2.15 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.61 | 45 | +$0.96 | 60 | -$2.57 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.76 | 45 | +$1.57 | 60 | -$3.32 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.17 | 45 | +$2.39 | 60 | -$4.57 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$2.97 | 48 | -$0.78 | 44 | -$2.19 | losing |
| JUMP, sell when bid beats model [No] | -$4.49 | 274 | -$3.77 | 301 | -$0.73 | losing |
| near close underdog 5m | -$5.33 | 4 | -$4.27 | 1 | -$1.07 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [Both] | -$21.57 | 479 | -$19.89 | 522 | -$1.68 | losing |
| stream copy: lock at 92%+ | -$23.40 | 954 | -$21.08 | 919 | -$2.33 | losing |
| JUMP, sell when bid beats model [Both] | -$24.15 | 479 | -$16.95 | 522 | -$7.19 | losing |
| JUMP, hold to end [Both] | -$24.27 | 480 | -$14.21 | 526 | -$10.06 | losing |
| 15m fade, 1 min left | -$26.41 | 17 | -$9.83 | 24 | -$16.58 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$27.18 | 44 | -$23.92 | 51 | -$3.26 | losing |
| JUMP, sell when bid beats model [Up] | -$29.31 | 268 | -$20.93 | 279 | -$8.38 | losing |
| JUMP, sell +50% / -50% [Up] | -$30.52 | 268 | -$21.05 | 279 | -$9.47 | losing |
| JUMP, hold to end [Up] | -$37.44 | 268 | -$22.84 | 283 | -$14.60 | losing |
| stream copy: 92%+ or call at 1:00 | -$38.87 | 1099 | -$21.72 | 1095 | -$17.15 | losing |
| JUMP any second, sell when bid beats model [No] | -$46.95 | 740 | -$13.20 | 723 | -$33.75 | losing |
| JUMP any second, sell when bid beats model [Both] | -$88.48 | 1046 | -$43.82 | 1049 | -$44.65 | losing |
| JUMP any second, sell when bid beats model [Up] | -$90.39 | 731 | -$51.17 | 732 | -$39.21 | losing |
| 5m buy the 15c dip, sell +10% | -$317.15 | 863 | -$175.47 | 873 | -$141.69 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 444 | 296 | +$18.80 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 324 | 219 | +$7.87 | -$18.76 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 437 | 295 | +$20.79 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 317 | 219 | +$12.80 | -$17.71 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 410 | 292 | +$34.42 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 302 | 217 | +$22.53 | -$12.52 | -$1.62 |
