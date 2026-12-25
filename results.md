# Paper results

Updated 2026-12-25 00:12 UTC. 4167 windows traded. No real money.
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
| 5m underdog, 2 min left, 25-40c | 245 | 74 | +$2.74 | 156 | -$8.86 |  | -$5.40 | +$23.25 |
| 5m volatility gap 3 sigma, 4 min left | 72 | 69 | +$5.22 | 54 | +$4.22 |  | +$26.12 | +$28.58 |
| 15m momentum, 11 min left | 789 | 485 | +$7.78 | 664 | -$9.49 |  | -$8.45 | -$8.39 |
| 15m fade, 1 min left | 76 | 32 | -$30.52 | 56 | -$31.31 |  | -$58.19 | -$88.07 |
| 15m BTC-only model, 2 min left, 12c edge | 175 | 43 | -$43.38 | 133 | -$46.01 |  | -$63.93 | -$81.32 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 385 | 341 | +$13.48 | 302 | +$7.91 |  | +$46.26 | +$65.46 |
| 5m buy the 15c dip, sell +10% | 2847 | 2057 | -$337.17 | 2438 | -$456.85 |  | -$943.81 | -$1441.19 |
| JUMP, sell when bid beats model [Up] | 1094 | 750 | -$20.65 | 766 | -$20.46 | -$59.32 | -$70.57 | -$92.34 |
| JUMP, sell when bid beats model [No] | 1094 | 686 | -$1.24 | 791 | -$16.69 | +$12.31 | +$8.10 | +$11.63 |
| JUMP, sell when bid beats model [Both] | 1891 | 1262 | -$20.30 | 1401 | -$26.97 | -$41.42 | -$73.92 | -$88.66 |
| JUMP, sell +50% / -50% [Up] | 1094 | 786 | -$10.84 | 766 | -$23.91 | -$53.39 | -$12.25 | -$34.95 |
| JUMP, sell +50% / -50% [No] | 1094 | 802 | -$0.20 | 791 | -$9.62 | +$11.24 | +$21.23 | +$6.88 |
| JUMP, sell +50% / -50% [Both] | 1891 | 1394 | -$5.63 | 1401 | -$23.89 | -$37.96 | +$25.40 | -$17.29 |
| JUMP, hold to end [Up] | 1100 | 859 | -$38.40 | 771 | -$34.39 | -$123.64 | -$166.99 | -$180.08 |
| JUMP, hold to end [No] | 1100 | 882 | +$0.42 | 794 | -$2.45 | +$32.30 | +$30.71 | -$1.53 |
| JUMP, hold to end [Both] | 1900 | 1534 | -$20.23 | 1408 | -$29.06 | -$66.55 | -$36.88 | -$84.59 |
| JUMP any second, sell when bid beats model [Up] | 2059 | 1138 | -$26.63 | 2050 | -$66.86 | -$37.48 | -$83.88 | -$97.56 |
| JUMP any second, sell when bid beats model [No] | 2025 | 927 | -$29.86 | 2012 | -$81.94 | -$21.39 | -$82.11 | -$92.00 |
| JUMP any second, sell when bid beats model [Both] | 2946 | 1611 | -$41.84 | 2934 | -$92.64 | -$36.00 | -$155.48 | -$163.18 |
| stream copy: lock at 92%+ | 2657 | 2454 | -$13.91 | 2641 | -$19.28 |  | -$43.70 | -$65.89 |
| stream copy: 92%+ or call at 1:00 | 3103 | 2772 | -$24.15 | 3075 | -$24.86 |  | -$56.59 | -$103.31 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 591 | 554 | +$1.80 | 470 | +$2.60 |  | -$5.96 | +$6.33 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 589 | 420 | +$1.87 | 468 | +$1.72 |  | -$3.90 | +$4.55 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 589 | 490 | +$4.24 | 468 | +$2.02 |  | +$10.00 | +$17.96 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 589 | 549 | +$1.15 | 468 | +$1.65 |  | -$10.52 | +$2.68 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 589 | 506 | +$7.11 | 468 | +$4.38 |  | +$20.72 | +$31.80 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 589 | 533 | +$4.68 | 468 | +$2.91 |  | +$8.71 | +$20.98 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 589 | 552 | +$2.18 | 468 | +$2.87 |  | -$4.42 | +$8.25 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 589 | 420 | +$1.83 | 468 | +$1.72 |  | -$4.06 | +$4.39 |
| SL 5m, 3 min left, fav 90-97c, no stop | 481 | 459 | +$12.60 | 420 | +$12.55 |  | +$56.40 | +$60.74 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 477 | 340 | +$3.79 | 418 | +$3.54 |  | +$10.67 | +$15.71 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 477 | 400 | +$8.10 | 418 | +$6.84 |  | +$23.05 | +$36.57 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 477 | 452 | +$11.60 | 418 | +$12.62 |  | +$53.34 | +$56.23 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 477 | 391 | +$8.05 | 418 | +$7.43 |  | +$26.43 | +$36.47 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 477 | 429 | +$9.66 | 418 | +$10.45 |  | +$30.61 | +$44.27 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 477 | 454 | +$12.35 | 418 | +$12.23 |  | +$54.36 | +$59.42 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 477 | 340 | +$3.79 | 418 | +$3.54 |  | +$10.67 | +$15.71 |
| SL 15m, 3 min left, fav 90-97c, no stop | 173 | 161 | -$0.51 | 148 | -$0.57 |  | -$6.15 | -$3.20 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 173 | 121 | +$0.95 | 148 | +$1.19 |  | +$1.18 | +$2.11 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 173 | 140 | +$0.23 | 148 | -$0.15 |  | +$1.80 | +$0.11 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 173 | 161 | +$1.87 | 148 | +$1.69 |  | +$5.43 | +$8.61 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 173 | 137 | -$0.53 | 148 | -$0.67 |  | -$5.59 | -$4.93 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 173 | 150 | -$1.08 | 148 | -$1.10 |  | -$4.58 | -$6.31 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 173 | 161 | +$0.58 | 148 | +$0.42 |  | -$0.72 | +$2.23 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 173 | 121 | +$0.95 | 148 | +$1.19 |  | +$1.18 | +$2.11 |
| SL 15m, 5 min left, fav 90-97c, no stop | 195 | 187 | +$5.25 | 178 | +$4.76 |  | +$19.34 | +$24.89 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 194 | 137 | +$2.39 | 177 | +$1.01 |  | +$6.60 | +$9.76 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 194 | 162 | +$2.98 | 177 | +$2.21 |  | +$8.41 | +$15.07 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 194 | 183 | +$4.72 | 177 | +$4.12 |  | +$15.15 | +$21.97 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 194 | 155 | +$2.59 | 177 | +$2.16 |  | +$5.36 | +$11.17 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 194 | 174 | +$3.93 | 177 | +$3.42 |  | +$11.42 | +$17.76 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 194 | 183 | +$4.58 | 177 | +$3.65 |  | +$14.36 | +$21.26 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 194 | 137 | +$2.39 | 177 | +$1.01 |  | +$6.60 | +$9.76 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 6074 | 2955 | -$536.37 |
| rest: favorite 70-90c | 3304 | 2342 | -$178.32 |
| rest: 3c under model | 5937 | 2817 | -$547.76 |
| rest: 15m at best bid | 2084 | 1041 | -$100.12 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 25713 | $124584.60 | -$9654.60 | 107240 | 101c |
| pair bot: bid and 2c under | 42781 | $211581.80 | -$16261.80 | 185250 | 102c |
| pair bot: tight balance | 21078 | $106359.10 | -$7729.10 | 93590 | 104c |
| pair bot: all window, no balancing | 134474 | $580468.50 | -$53038.50 | 511490 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 23 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$12.62 | 231 | +$5.51 | 187 | +$7.11 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$12.55 | 232 | +$5.88 | 188 | +$6.67 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$12.23 | 231 | +$5.32 | 187 | +$6.91 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$10.45 | 231 | +$2.03 | 187 | +$8.42 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$7.91 | 174 | +$6.06 | 128 | +$1.85 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$7.43 | 231 | +$1.43 | 187 | +$6.00 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$6.84 | 231 | +$1.51 | 187 | +$5.33 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$4.76 | 89 | -$0.08 | 89 | +$4.84 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.38 | 229 | +$3.76 | 239 | +$0.63 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$4.22 | 28 | +$2.07 | 26 | +$2.15 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$4.12 | 88 | -$0.54 | 89 | +$4.66 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.65 | 88 | -$0.67 | 89 | +$4.31 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.54 | 231 | +$0.27 | 187 | +$3.27 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.54 | 231 | +$0.27 | 187 | +$3.27 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$3.42 | 88 | +$0.78 | 89 | +$2.64 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.91 | 229 | +$3.66 | 239 | -$0.75 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.87 | 229 | +$1.17 | 239 | +$1.70 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$2.60 | 230 | +$0.85 | 240 | +$1.75 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$2.21 | 88 | +$0.08 | 89 | +$2.13 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.16 | 88 | +$0.39 | 89 | +$1.78 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$2.02 | 229 | +$1.14 | 239 | +$0.88 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.72 | 229 | +$1.10 | 239 | +$0.62 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.72 | 229 | +$1.10 | 239 | +$0.62 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.69 | 66 | -$0.04 | 82 | +$1.73 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.69 | 40 | +$2.25 | 45 | -$0.57 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$1.65 | 229 | +$1.44 | 239 | +$0.21 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.19 | 66 | +$0.58 | 82 | +$0.61 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$1.19 | 66 | +$0.58 | 82 | +$0.61 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$1.01 | 88 | -$0.07 | 89 | +$1.08 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$1.01 | 88 | -$0.07 | 89 | +$1.08 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.70 | 30 | +$0.54 | 17 | +$0.16 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.42 | 66 | -$0.35 | 82 | +$0.77 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.15 | 66 | -$0.20 | 82 | +$0.05 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.50 | 34 | +$1.67 | 26 | -$2.17 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.57 | 66 | -$0.61 | 82 | +$0.04 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.67 | 66 | -$0.59 | 82 | -$0.08 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.10 | 66 | -$0.46 | 82 | -$0.64 | losing |
| JUMP, hold to end [No] | -$2.45 | 392 | -$0.93 | 402 | -$1.53 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.48 | 65 | -$2.24 | 65 | -$2.24 | losing |
| near close underdog 5m | -$8.53 | 4 | -$4.27 | 4 | -$4.26 | unproven: under 30 trades |
| 5m underdog, 2 min left, 25-40c | -$8.86 | 78 | +$5.63 | 78 | -$14.50 | losing |
| 15m momentum, 11 min left | -$9.49 | 335 | -$11.81 | 329 | +$2.32 | losing |
| JUMP, sell +50% / -50% [No] | -$9.62 | 391 | -$6.16 | 400 | -$3.45 | losing |
| JUMP, sell when bid beats model [No] | -$16.69 | 391 | -$0.82 | 400 | -$15.87 | losing |
| stream copy: lock at 92%+ | -$19.28 | 1343 | -$12.61 | 1298 | -$6.67 | losing |
| JUMP, sell when bid beats model [Up] | -$20.46 | 378 | -$26.84 | 388 | +$6.38 | losing |
| JUMP, sell +50% / -50% [Both] | -$23.89 | 683 | -$25.24 | 718 | +$1.35 | losing |
| JUMP, sell +50% / -50% [Up] | -$23.91 | 378 | -$27.84 | 388 | +$3.93 | losing |
| stream copy: 92%+ or call at 1:00 | -$24.86 | 1542 | -$10.68 | 1533 | -$14.18 | losing |
| JUMP, sell when bid beats model [Both] | -$26.97 | 683 | -$20.92 | 718 | -$6.05 | losing |
| JUMP, hold to end [Both] | -$29.06 | 684 | -$25.11 | 724 | -$3.95 | losing |
| 15m fade, 1 min left | -$31.31 | 29 | -$21.35 | 27 | -$9.96 | losing |
| JUMP, hold to end [Up] | -$34.39 | 378 | -$33.69 | 393 | -$0.71 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$46.01 | 62 | -$18.37 | 71 | -$27.64 | losing |
| JUMP any second, sell when bid beats model [Up] | -$66.86 | 1034 | -$53.61 | 1016 | -$13.26 | losing |
| JUMP any second, sell when bid beats model [No] | -$81.94 | 1022 | -$19.44 | 990 | -$62.50 | losing |
| JUMP any second, sell when bid beats model [Both] | -$92.64 | 1469 | -$48.89 | 1465 | -$43.75 | losing |
| 5m buy the 15c dip, sell +10% | -$456.85 | 1207 | -$222.17 | 1231 | -$234.67 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 609 | 402 | +$19.79 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 448 | 297 | +$0.92 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 599 | 399 | +$19.46 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 440 | 297 | +$6.91 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 561 | 394 | +$38.01 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 414 | 292 | +$19.36 | -$14.90 | -$1.62 |
