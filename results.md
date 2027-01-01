# Paper results

Updated 2027-01-01 05:29 UTC. 6907 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 12 | 0 | -$12.23 | 9 | -$9.59 |  | -$12.23 | -$12.23 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 172 | 158 | -$0.57 | 143 | -$1.04 |  | -$1.40 | -$3.19 |
| 15m, 3 min left, 90-95c, BTC $50+ | 114 | 105 | -$0.36 | 92 | -$1.26 |  | +$0.93 | -$2.29 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 98 | 88 | +$1.27 | 72 | -$1.83 |  | +$1.02 | +$3.89 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 322 | 220 | +$2.45 | 213 | -$4.61 |  | +$15.47 | +$16.70 |
| 5m underdog, 2 min left, 25-40c | 394 | 118 | -$8.32 | 256 | -$30.12 |  | -$28.78 | -$5.71 |
| 5m volatility gap 3 sigma, 4 min left | 119 | 111 | +$5.91 | 95 | +$4.08 |  | +$26.69 | +$31.39 |
| 15m momentum, 11 min left | 1280 | 789 | +$4.98 | 1084 | -$14.78 |  | +$4.88 | -$26.64 |
| 15m fade, 1 min left | 117 | 49 | +$5.60 | 87 | +$13.68 |  | -$35.34 | -$65.15 |
| 15m BTC-only model, 2 min left, 12c edge | 280 | 76 | +$1.42 | 202 | -$29.01 |  | +$16.34 | +$13.95 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 592 | 523 | +$18.58 | 474 | +$11.55 |  | +$74.30 | +$91.05 |
| 5m buy the 15c dip, sell +10% | 4723 | 3429 | -$506.33 | 4055 | -$811.69 |  | -$1459.61 | -$2196.47 |
| JUMP, sell when bid beats model [Up] | 1826 | 1255 | -$32.45 | 1308 | -$37.58 | -$110.93 | -$112.32 | -$139.00 |
| JUMP, sell when bid beats model [No] | 1823 | 1154 | +$4.47 | 1348 | -$12.25 | +$36.67 | +$12.65 | +$44.21 |
| JUMP, sell when bid beats model [Both] | 3171 | 2126 | -$24.62 | 2395 | -$38.49 | -$54.72 | -$74.09 | -$96.25 |
| JUMP, sell +50% / -50% [Up] | 1826 | 1309 | -$31.79 | 1308 | -$52.22 | -$110.15 | -$66.65 | -$123.19 |
| JUMP, sell +50% / -50% [No] | 1823 | 1332 | -$8.17 | 1348 | -$10.80 | +$14.45 | -$8.90 | -$11.95 |
| JUMP, sell +50% / -50% [Both] | 3171 | 2331 | -$26.24 | 2395 | -$49.66 | -$60.69 | -$28.20 | -$102.86 |
| JUMP, hold to end [Up] | 1836 | 1436 | -$63.17 | 1317 | -$66.21 | -$198.57 | -$237.82 | -$279.27 |
| JUMP, hold to end [No] | 1837 | 1472 | +$1.58 | 1354 | +$0.84 | +$56.18 | +$42.15 | +$7.53 |
| JUMP, hold to end [Both] | 3190 | 2561 | -$53.27 | 2408 | -$64.44 | -$134.85 | -$169.80 | -$252.47 |
| JUMP any second, sell when bid beats model [Up] | 3396 | 1857 | -$69.83 | 3380 | -$147.63 | -$70.48 | -$155.92 | -$246.75 |
| JUMP any second, sell when bid beats model [No] | 3353 | 1562 | -$40.31 | 3331 | -$118.34 | -$40.35 | -$85.60 | -$76.56 |
| JUMP any second, sell when bid beats model [Both] | 4888 | 2684 | -$66.58 | 4868 | -$157.97 | -$53.24 | -$216.42 | -$230.75 |
| stream copy: lock at 92%+ | 4362 | 4043 | -$9.72 | 4336 | -$16.80 |  | -$55.45 | -$45.96 |
| stream copy: 92%+ or call at 1:00 | 5150 | 4596 | -$34.56 | 5103 | -$30.96 |  | -$108.73 | -$152.01 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 932 | 876 | +$6.32 | 751 | +$5.66 |  | +$15.87 | +$28.57 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 927 | 652 | +$0.45 | 747 | -$1.96 |  | -$1.78 | +$2.96 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 927 | 759 | +$3.78 | 747 | -$0.50 |  | +$11.59 | +$15.07 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 927 | 865 | +$3.49 | 747 | +$3.36 |  | -$0.63 | +$13.79 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 927 | 781 | +$8.36 | 747 | +$3.48 |  | +$27.11 | +$37.60 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 927 | 836 | +$7.23 | 747 | +$1.90 |  | +$19.55 | +$32.53 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 927 | 870 | +$5.78 | 747 | +$4.89 |  | +$11.85 | +$25.85 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 927 | 652 | +$0.42 | 747 | -$1.96 |  | -$1.95 | +$2.80 |
| SL 5m, 3 min left, fav 90-97c, no stop | 765 | 724 | +$13.00 | 670 | +$12.04 |  | +$52.31 | +$61.25 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 759 | 535 | +$5.64 | 667 | +$5.21 |  | +$16.11 | +$22.59 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 759 | 632 | +$11.02 | 667 | +$7.87 |  | +$34.50 | +$50.27 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 759 | 712 | +$10.91 | 667 | +$11.35 |  | +$42.61 | +$51.00 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 759 | 622 | +$11.44 | 667 | +$9.35 |  | +$40.10 | +$52.85 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 759 | 677 | +$10.06 | 667 | +$8.64 |  | +$32.66 | +$46.89 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 759 | 716 | +$12.34 | 667 | +$11.25 |  | +$47.55 | +$57.84 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 759 | 535 | +$5.64 | 667 | +$5.21 |  | +$16.11 | +$22.59 |
| SL 15m, 3 min left, fav 90-97c, no stop | 291 | 269 | -$2.57 | 251 | -$2.71 |  | -$18.97 | -$14.40 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 289 | 190 | -$2.20 | 250 | -$0.92 |  | -$8.10 | -$10.22 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 289 | 225 | -$2.49 | 250 | -$2.52 |  | -$9.84 | -$15.01 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 289 | 264 | -$0.93 | 250 | -$0.89 |  | -$11.02 | -$6.54 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 289 | 220 | -$5.33 | 250 | -$5.33 |  | -$25.37 | -$28.96 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 289 | 247 | -$2.73 | 250 | -$2.43 |  | -$14.31 | -$16.01 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 289 | 266 | -$1.41 | 250 | -$1.84 |  | -$14.06 | -$8.72 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 289 | 190 | -$2.20 | 250 | -$0.92 |  | -$8.10 | -$10.22 |
| SL 15m, 5 min left, fav 90-97c, no stop | 313 | 302 | +$10.18 | 287 | +$9.87 |  | +$41.91 | +$49.30 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 311 | 222 | +$4.04 | 285 | +$3.03 |  | +$9.90 | +$16.35 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 311 | 263 | +$5.92 | 285 | +$5.34 |  | +$18.74 | +$28.94 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 311 | 295 | +$8.69 | 285 | +$8.07 |  | +$31.43 | +$41.44 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 311 | 247 | +$3.31 | 285 | +$3.04 |  | +$5.33 | +$13.52 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 311 | 282 | +$7.82 | 285 | +$7.11 |  | +$26.24 | +$36.55 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 311 | 295 | +$8.95 | 285 | +$7.79 |  | +$32.64 | +$42.73 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 311 | 222 | +$4.04 | 285 | +$3.03 |  | +$9.90 | +$16.35 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 10089 | 4916 | -$886.56 |
| rest: favorite 70-90c | 5451 | 3864 | -$295.81 |
| rest: 3c under model | 9870 | 4696 | -$927.57 |
| rest: 15m at best bid | 3455 | 1726 | -$181.96 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 42348 | $205297.80 | -$16157.80 | 176140 | 102c |
| pair bot: bid and 2c under | 70493 | $349295.50 | -$26945.50 | 305130 | 103c |
| pair bot: tight balance | 34867 | $176051.60 | -$12861.60 | 154790 | 104c |
| pair bot: all window, no balancing | 221923 | $957629.20 | -$90309.20 | 840540 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 22 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 15m fade, 1 min left | +$13.68 | 49 | -$29.17 | 38 | +$42.84 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, no stop | +$12.04 | 331 | +$10.35 | 339 | +$1.68 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$11.55 | 253 | +$8.73 | 221 | +$2.82 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$11.35 | 329 | +$10.16 | 338 | +$1.19 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$11.25 | 329 | +$9.84 | 338 | +$1.41 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$9.87 | 147 | +$2.53 | 140 | +$7.35 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$9.35 | 329 | +$4.75 | 338 | +$4.60 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.64 | 329 | +$6.71 | 338 | +$1.93 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$8.07 | 146 | +$2.56 | 139 | +$5.52 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$7.87 | 329 | +$3.89 | 338 | +$3.98 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.79 | 146 | +$2.06 | 139 | +$5.73 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$7.11 | 146 | +$3.00 | 139 | +$4.12 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$5.66 | 402 | +$0.99 | 349 | +$4.67 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$5.34 | 146 | +$1.89 | 139 | +$3.44 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$5.21 | 329 | +$1.91 | 338 | +$3.30 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$5.21 | 329 | +$1.91 | 338 | +$3.30 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.89 | 400 | +$1.25 | 347 | +$3.64 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$4.08 | 43 | +$3.09 | 52 | +$1.00 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.48 | 400 | +$2.84 | 347 | +$0.64 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$3.36 | 400 | -$0.05 | 347 | +$3.41 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$3.04 | 146 | +$2.05 | 139 | +$0.99 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$3.03 | 146 | +$0.69 | 139 | +$2.35 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$3.03 | 146 | +$0.69 | 139 | +$2.35 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$1.90 | 400 | +$1.54 | 347 | +$0.35 | holding up |
| JUMP, hold to end [No] | +$0.84 | 672 | +$3.14 | 682 | -$2.30 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.50 | 400 | +$0.77 | 347 | -$1.28 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.89 | 121 | -$0.87 | 129 | -$0.02 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.92 | 121 | -$0.18 | 129 | -$0.73 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.92 | 121 | -$0.18 | 129 | -$0.73 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$1.04 | 70 | +$0.33 | 73 | -$1.37 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.26 | 53 | -$1.15 | 39 | -$0.10 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$1.83 | 35 | +$1.31 | 37 | -$3.14 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.84 | 121 | -$2.15 | 129 | +$0.31 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$1.96 | 400 | +$1.82 | 347 | -$3.78 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$1.96 | 400 | +$1.82 | 347 | -$3.78 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.43 | 121 | -$2.00 | 129 | -$0.43 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.52 | 121 | -$1.23 | 129 | -$1.29 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.71 | 121 | -$3.13 | 130 | +$0.42 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.61 | 106 | -$3.65 | 107 | -$0.95 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.33 | 121 | -$1.74 | 129 | -$3.59 | losing |
| near close underdog 5m | -$9.59 | 7 | -$7.46 | 2 | -$2.13 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$10.80 | 669 | -$1.99 | 679 | -$8.82 | losing |
| JUMP, sell when bid beats model [No] | -$12.25 | 669 | -$7.50 | 679 | -$4.74 | losing |
| 15m momentum, 11 min left | -$14.78 | 549 | -$2.73 | 535 | -$12.05 | losing |
| stream copy: lock at 92%+ | -$16.80 | 2167 | -$19.37 | 2169 | +$2.57 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$29.01 | 106 | -$27.20 | 96 | -$1.81 | losing |
| 5m underdog, 2 min left, 25-40c | -$30.12 | 132 | -$3.09 | 124 | -$27.03 | losing |
| stream copy: 92%+ or call at 1:00 | -$30.96 | 2532 | -$27.69 | 2571 | -$3.27 | losing |
| JUMP, sell when bid beats model [Up] | -$37.58 | 616 | -$28.04 | 692 | -$9.54 | losing |
| JUMP, sell when bid beats model [Both] | -$38.49 | 1153 | -$24.42 | 1242 | -$14.07 | losing |
| JUMP, sell +50% / -50% [Both] | -$49.66 | 1153 | -$20.14 | 1242 | -$29.52 | losing |
| JUMP, sell +50% / -50% [Up] | -$52.22 | 616 | -$28.97 | 692 | -$23.26 | losing |
| JUMP, hold to end [Both] | -$64.44 | 1159 | -$25.42 | 1249 | -$39.02 | losing |
| JUMP, hold to end [Up] | -$66.21 | 620 | -$42.33 | 697 | -$23.88 | losing |
| JUMP any second, sell when bid beats model [No] | -$118.34 | 1683 | -$51.01 | 1648 | -$67.33 | losing |
| JUMP any second, sell when bid beats model [Up] | -$147.63 | 1686 | -$85.16 | 1694 | -$62.47 | losing |
| JUMP any second, sell when bid beats model [Both] | -$157.97 | 2419 | -$90.57 | 2449 | -$67.40 | losing |
| 5m buy the 15c dip, sell +10% | -$811.69 | 1995 | -$361.93 | 2060 | -$449.76 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 954 | 619 | +$13.98 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 710 | 463 | -$16.37 | -$37.98 | -$16.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 941 | 614 | +$12.03 | -$23.77 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 701 | 463 | -$9.33 | -$37.49 | -$9.33 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 879 | 605 | +$37.58 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 659 | 456 | +$11.40 | -$21.43 | -$1.62 |
