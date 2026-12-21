# Paper results

Updated 2026-12-21 23:49 UTC. 3039 windows traded. No real money.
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
| 15m momentum, 11 min left | 575 | 355 | +$15.74 | 481 | +$1.28 |  | +$34.34 | +$50.78 |
| 15m fade, 1 min left | 59 | 24 | -$24.55 | 42 | -$27.47 |  | -$44.49 | -$62.92 |
| 15m BTC-only model, 2 min left, 12c edge | 134 | 35 | -$24.32 | 96 | -$26.13 |  | -$40.01 | -$54.36 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 295 | 264 | +$12.62 | 231 | +$7.58 |  | +$47.04 | +$62.09 |
| 5m buy the 15c dip, sell +10% | 2073 | 1503 | -$246.11 | 1773 | -$325.08 |  | -$681.76 | -$1034.64 |
| JUMP, sell when bid beats model [Up] | 780 | 506 | -$32.30 | 561 | -$28.53 | -$100.49 | -$95.99 | -$138.59 |
| JUMP, sell when bid beats model [No] | 824 | 525 | +$7.10 | 583 | -$5.11 | +$27.93 | +$15.18 | +$36.40 |
| JUMP, sell when bid beats model [Both] | 1377 | 899 | -$23.71 | 1020 | -$22.51 | -$64.98 | -$88.06 | -$99.73 |
| JUMP, sell +50% / -50% [Up] | 780 | 535 | -$23.73 | 561 | -$30.04 | -$92.17 | -$37.74 | -$89.72 |
| JUMP, sell +50% / -50% [No] | 824 | 614 | +$7.41 | 583 | -$2.19 | +$22.91 | +$27.87 | +$32.73 |
| JUMP, sell +50% / -50% [Both] | 1377 | 1003 | -$9.78 | 1020 | -$20.48 | -$54.72 | +$8.43 | -$34.79 |
| JUMP, hold to end [Up] | 785 | 593 | -$44.97 | 565 | -$38.75 | -$151.02 | -$159.30 | -$205.15 |
| JUMP, hold to end [No] | 828 | 671 | +$4.30 | 585 | +$0.19 | +$43.07 | +$32.78 | +$11.75 |
| JUMP, hold to end [Both] | 1383 | 1108 | -$22.27 | 1025 | -$22.59 | -$70.15 | -$44.54 | -$96.96 |
| JUMP any second, sell when bid beats model [Up] | 1505 | 797 | -$52.95 | 1497 | -$86.01 | -$89.59 | -$118.91 | -$186.20 |
| JUMP any second, sell when bid beats model [No] | 1497 | 693 | -$9.60 | 1490 | -$48.31 | +$6.55 | -$40.19 | -$35.84 |
| JUMP any second, sell when bid beats model [Both] | 2149 | 1157 | -$47.17 | 2140 | -$86.96 | -$50.04 | -$147.42 | -$172.00 |
| stream copy: lock at 92%+ | 1926 | 1771 | -$19.59 | 1915 | -$22.59 |  | -$65.89 | -$93.33 |
| stream copy: 92%+ or call at 1:00 | 2259 | 2003 | -$32.66 | 2241 | -$37.43 |  | -$83.53 | -$142.24 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 440 | 414 | +$2.52 | 352 | +$2.01 |  | +$3.68 | +$10.75 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 439 | 313 | +$0.75 | 351 | +$0.89 |  | -$6.11 | +$0.22 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 439 | 365 | +$2.08 | 351 | +$0.63 |  | +$4.16 | +$7.85 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 439 | 411 | +$2.34 | 351 | +$1.58 |  | +$0.65 | +$9.54 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 439 | 381 | +$6.39 | 351 | +$3.21 |  | +$21.20 | +$29.15 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 439 | 401 | +$5.21 | 351 | +$2.74 |  | +$14.10 | +$23.18 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 439 | 413 | +$2.96 | 351 | +$2.35 |  | +$5.48 | +$12.92 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 439 | 313 | +$0.71 | 351 | +$0.89 |  | -$6.27 | +$0.05 |
| SL 5m, 3 min left, fav 90-97c, no stop | 347 | 330 | +$7.98 | 302 | +$8.05 |  | +$33.90 | +$38.15 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 343 | 236 | +$0.92 | 300 | +$1.15 |  | +$0.82 | +$3.22 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 343 | 279 | +$2.95 | 300 | +$2.51 |  | +$1.20 | +$11.68 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 343 | 323 | +$6.63 | 300 | +$7.85 |  | +$29.08 | +$31.89 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 343 | 272 | +$3.34 | 300 | +$3.40 |  | +$7.50 | +$13.92 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 343 | 304 | +$4.03 | 300 | +$5.33 |  | +$6.30 | +$16.91 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 343 | 325 | +$7.54 | 300 | +$7.54 |  | +$30.88 | +$35.85 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 343 | 236 | +$0.92 | 300 | +$1.15 |  | +$0.82 | +$3.22 |
| SL 15m, 3 min left, fav 90-97c, no stop | 127 | 117 | -$1.51 | 108 | -$1.97 |  | -$9.67 | -$7.99 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 127 | 89 | +$0.88 | 108 | -$0.54 |  | +$0.80 | +$2.08 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 127 | 102 | -$0.01 | 108 | -$1.37 |  | +$0.19 | -$1.30 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 127 | 117 | +$0.76 | 108 | +$0.22 |  | +$1.35 | +$3.25 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 127 | 98 | -$1.02 | 108 | -$1.79 |  | -$6.55 | -$7.27 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 127 | 109 | -$0.93 | 108 | -$1.55 |  | -$2.16 | -$5.11 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 127 | 117 | -$0.42 | 108 | -$0.99 |  | -$4.24 | -$2.57 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 127 | 89 | +$0.88 | 108 | -$0.54 |  | +$0.80 | +$2.08 |
| SL 15m, 5 min left, fav 90-97c, no stop | 138 | 131 | +$2.26 | 127 | +$2.35 |  | +$5.13 | +$10.01 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 137 | 93 | +$0.98 | 126 | +$0.17 |  | +$3.67 | +$3.52 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 137 | 113 | +$1.65 | 126 | +$1.68 |  | +$4.55 | +$8.79 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 137 | 128 | +$1.87 | 126 | +$1.89 |  | +$2.50 | +$7.89 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 137 | 108 | +$1.72 | 126 | +$1.85 |  | +$3.59 | +$7.41 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 137 | 123 | +$2.73 | 126 | +$2.38 |  | +$6.81 | +$11.80 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 137 | 128 | +$1.82 | 126 | +$1.76 |  | +$2.15 | +$7.63 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 137 | 93 | +$0.98 | 126 | +$0.17 |  | +$3.67 | +$3.52 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 4421 | 2147 | -$431.90 |
| rest: favorite 70-90c | 2431 | 1712 | -$144.34 |
| rest: 3c under model | 4328 | 2053 | -$427.51 |
| rest: 15m at best bid | 1520 | 759 | -$70.44 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 18705 | $90749.70 | -$7209.70 | 78110 | 101c |
| pair bot: bid and 2c under | 31084 | $153980.90 | -$12130.90 | 134460 | 103c |
| pair bot: tight balance | 15348 | $77515.80 | -$5715.80 | 68210 | 104c |
| pair bot: all window, no balancing | 98190 | $424758.20 | -$37588.20 | 374880 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 14 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$8.05 | 166 | +$1.63 | 136 | +$6.42 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$7.85 | 166 | +$0.91 | 134 | +$6.95 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$7.58 | 119 | +$5.33 | 112 | +$2.25 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.54 | 166 | +$1.11 | 134 | +$6.43 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$5.33 | 166 | -$0.48 | 134 | +$5.81 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$3.63 | 17 | +$0.99 | 22 | +$2.64 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$3.40 | 166 | +$1.18 | 134 | +$2.22 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.21 | 163 | +$1.56 | 188 | +$1.64 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.74 | 163 | +$0.31 | 188 | +$2.43 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$2.51 | 166 | +$0.69 | 134 | +$1.82 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.38 | 62 | +$0.17 | 64 | +$2.21 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$2.35 | 63 | +$0.26 | 64 | +$2.09 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.35 | 163 | -$2.76 | 188 | +$5.11 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$2.01 | 163 | -$3.12 | 189 | +$5.13 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$1.89 | 62 | -$0.20 | 64 | +$2.09 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.85 | 62 | -$0.15 | 64 | +$2.00 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.76 | 62 | -$0.33 | 64 | +$2.09 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.68 | 62 | -$0.43 | 64 | +$2.10 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$1.58 | 163 | -$2.49 | 188 | +$4.07 | watch: only one half is positive |
| 15m momentum, 11 min left | +$1.28 | 241 | -$0.60 | 240 | +$1.89 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.19 | 18 | +$1.36 | 16 | -$0.17 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.15 | 166 | +$1.02 | 134 | +$0.13 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.15 | 166 | +$1.02 | 134 | +$0.13 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.89 | 163 | +$1.05 | 188 | -$0.16 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.89 | 163 | +$1.05 | 188 | -$0.16 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.78 | 32 | +$2.70 | 31 | -$1.92 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.63 | 163 | +$0.35 | 188 | +$0.28 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.22 | 45 | +$2.50 | 63 | -$2.28 | watch: only one half is positive |
| JUMP, hold to end [No] | +$0.19 | 278 | +$0.61 | 307 | -$0.42 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.17 | 62 | -$0.35 | 64 | +$0.52 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.17 | 62 | -$0.35 | 64 | +$0.52 | watch: only one half is positive |
| 5m underdog, 2 min left, 25-40c | -$0.43 | 63 | +$9.97 | 47 | -$10.41 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.54 | 45 | +$1.07 | 63 | -$1.61 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.54 | 45 | +$1.07 | 63 | -$1.61 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.71 | 27 | +$2.22 | 19 | -$2.93 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.99 | 45 | +$2.43 | 63 | -$3.42 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$1.37 | 45 | +$0.96 | 63 | -$2.32 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.55 | 45 | +$1.57 | 63 | -$3.12 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.79 | 45 | +$0.96 | 63 | -$2.75 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.97 | 45 | +$2.39 | 63 | -$4.36 | losing |
| JUMP, sell +50% / -50% [No] | -$2.19 | 277 | -$6.14 | 306 | +$3.95 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$2.97 | 48 | -$0.78 | 44 | -$2.19 | losing |
| JUMP, sell when bid beats model [No] | -$5.11 | 277 | -$4.99 | 306 | -$0.13 | losing |
| near close underdog 5m | -$6.40 | 4 | -$4.27 | 2 | -$2.13 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [Both] | -$20.48 | 488 | -$21.11 | 532 | +$0.63 | losing |
| JUMP, sell when bid beats model [Both] | -$22.51 | 488 | -$18.77 | 532 | -$3.73 | losing |
| JUMP, hold to end [Both] | -$22.59 | 489 | -$15.95 | 536 | -$6.64 | losing |
| stream copy: lock at 92%+ | -$22.59 | 976 | -$20.70 | 939 | -$1.89 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$26.13 | 44 | -$23.92 | 52 | -$2.21 | losing |
| 15m fade, 1 min left | -$27.47 | 17 | -$9.83 | 25 | -$17.64 | losing |
| JUMP, sell when bid beats model [Up] | -$28.53 | 274 | -$21.54 | 287 | -$6.99 | losing |
| JUMP, sell +50% / -50% [Up] | -$30.04 | 274 | -$21.00 | 287 | -$9.04 | losing |
| stream copy: 92%+ or call at 1:00 | -$37.43 | 1124 | -$22.18 | 1117 | -$15.25 | losing |
| JUMP, hold to end [Up] | -$38.75 | 274 | -$24.08 | 291 | -$14.68 | losing |
| JUMP any second, sell when bid beats model [No] | -$48.31 | 755 | -$16.40 | 735 | -$31.90 | losing |
| JUMP any second, sell when bid beats model [Up] | -$86.01 | 750 | -$50.96 | 747 | -$35.04 | losing |
| JUMP any second, sell when bid beats model [Both] | -$86.96 | 1071 | -$45.05 | 1069 | -$41.91 | losing |
| 5m buy the 15c dip, sell +10% | -$325.08 | 885 | -$177.16 | 888 | -$147.92 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 455 | 306 | +$19.57 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 334 | 228 | +$8.59 | -$18.76 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 448 | 305 | +$21.55 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 327 | 228 | +$13.53 | -$17.71 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 421 | 302 | +$35.19 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 312 | 226 | +$23.26 | -$12.52 | -$1.62 |
