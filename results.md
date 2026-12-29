# Paper results

Updated 2026-12-29 18:51 UTC. 6002 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 154 | 141 | -$0.97 | 130 | -$1.11 |  | -$3.05 | -$5.05 |
| 15m, 3 min left, 90-95c, BTC $50+ | 103 | 95 | -$0.12 | 83 | -$0.89 |  | +$2.83 | -$1.07 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 83 | 76 | +$2.87 | 62 | +$0.41 |  | +$9.01 | +$12.30 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 282 | 191 | +$0.33 | 188 | -$6.24 |  | +$11.86 | +$4.92 |
| 5m underdog, 2 min left, 25-40c | 348 | 107 | +$4.54 | 228 | -$6.90 |  | -$12.02 | +$15.12 |
| 5m volatility gap 3 sigma, 4 min left | 98 | 92 | +$5.30 | 76 | +$3.59 |  | +$27.45 | +$28.72 |
| 15m momentum, 11 min left | 1123 | 686 | +$1.75 | 946 | -$20.92 |  | -$26.61 | -$49.67 |
| 15m fade, 1 min left | 104 | 42 | +$5.67 | 77 | +$8.80 |  | -$32.12 | -$63.91 |
| 15m BTC-only model, 2 min left, 12c edge | 247 | 67 | +$12.27 | 180 | -$25.56 |  | +$30.11 | +$21.68 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 515 | 457 | +$18.37 | 412 | +$11.77 |  | +$72.71 | +$90.53 |
| 5m buy the 15c dip, sell +10% | 4119 | 2991 | -$456.36 | 3519 | -$694.25 |  | -$1305.44 | -$1970.08 |
| JUMP, sell when bid beats model [Up] | 1592 | 1094 | -$29.03 | 1133 | -$33.50 | -$87.53 | -$103.38 | -$127.93 |
| JUMP, sell when bid beats model [No] | 1589 | 1001 | -$2.86 | 1178 | -$18.19 | +$15.51 | +$0.17 | +$11.93 |
| JUMP, sell when bid beats model [Both] | 2759 | 1847 | -$27.18 | 2076 | -$39.20 | -$55.47 | -$74.62 | -$106.62 |
| JUMP, sell +50% / -50% [Up] | 1592 | 1141 | -$26.75 | 1133 | -$45.85 | -$86.53 | -$56.15 | -$101.61 |
| JUMP, sell +50% / -50% [No] | 1589 | 1160 | -$8.01 | 1178 | -$9.93 | +$0.80 | -$1.96 | -$13.47 |
| JUMP, sell +50% / -50% [Both] | 2759 | 2027 | -$24.81 | 2076 | -$42.02 | -$62.25 | -$7.97 | -$96.34 |
| JUMP, hold to end [Up] | 1599 | 1250 | -$54.67 | 1139 | -$55.56 | -$161.90 | -$221.00 | -$239.82 |
| JUMP, hold to end [No] | 1599 | 1279 | -$1.07 | 1183 | +$2.37 | +$43.72 | +$48.77 | -$1.36 |
| JUMP, hold to end [Both] | 2772 | 2225 | -$47.28 | 2085 | -$50.53 | -$112.51 | -$114.93 | -$216.05 |
| JUMP any second, sell when bid beats model [Up] | 2965 | 1623 | -$52.12 | 2952 | -$115.17 | -$58.90 | -$123.80 | -$187.58 |
| JUMP any second, sell when bid beats model [No] | 2928 | 1355 | -$41.58 | 2910 | -$110.23 | -$39.06 | -$93.11 | -$93.35 |
| JUMP any second, sell when bid beats model [Both] | 4253 | 2327 | -$59.65 | 4237 | -$136.27 | -$52.67 | -$184.33 | -$199.03 |
| stream copy: lock at 92%+ | 3800 | 3519 | -$10.54 | 3775 | -$15.95 |  | -$40.34 | -$47.73 |
| stream copy: 92%+ or call at 1:00 | 4476 | 3996 | -$32.38 | 4431 | -$29.13 |  | -$95.37 | -$139.61 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 828 | 777 | +$4.00 | 663 | +$2.21 |  | +$3.85 | +$17.27 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 823 | 578 | +$0.31 | 659 | -$2.66 |  | -$3.77 | +$2.56 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 823 | 673 | +$3.06 | 659 | -$1.61 |  | +$9.06 | +$12.25 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 823 | 767 | +$2.10 | 659 | +$0.53 |  | -$9.53 | +$7.20 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 823 | 694 | +$7.63 | 659 | +$2.12 |  | +$25.59 | +$34.71 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 823 | 744 | +$7.12 | 659 | +$1.94 |  | +$17.59 | +$32.25 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 823 | 771 | +$3.46 | 659 | +$1.44 |  | -$0.18 | +$14.55 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 823 | 578 | +$0.28 | 659 | -$2.66 |  | -$3.93 | +$2.40 |
| SL 5m, 3 min left, fav 90-97c, no stop | 676 | 640 | +$12.16 | 594 | +$12.05 |  | +$49.34 | +$57.56 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 672 | 475 | +$5.26 | 592 | +$4.62 |  | +$15.29 | +$21.84 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 672 | 562 | +$10.99 | 592 | +$7.72 |  | +$35.06 | +$50.87 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 672 | 631 | +$10.61 | 592 | +$11.90 |  | +$43.14 | +$50.09 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 672 | 551 | +$10.50 | 592 | +$8.89 |  | +$37.24 | +$49.21 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 672 | 601 | +$10.47 | 592 | +$9.69 |  | +$35.54 | +$49.89 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 672 | 634 | +$11.48 | 592 | +$11.24 |  | +$44.48 | +$54.04 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 672 | 475 | +$5.26 | 592 | +$4.62 |  | +$15.29 | +$21.84 |
| SL 15m, 3 min left, fav 90-97c, no stop | 259 | 238 | -$3.68 | 224 | -$3.51 |  | -$23.30 | -$19.84 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 258 | 168 | -$1.69 | 224 | -$1.04 |  | -$6.47 | -$7.46 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 258 | 200 | -$2.30 | 224 | -$2.82 |  | -$9.44 | -$14.07 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 258 | 235 | -$1.56 | 224 | -$1.19 |  | -$12.33 | -$9.51 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 258 | 195 | -$5.42 | 224 | -$5.44 |  | -$24.87 | -$29.14 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 258 | 219 | -$3.11 | 224 | -$2.62 |  | -$13.63 | -$17.73 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 258 | 236 | -$2.46 | 224 | -$2.57 |  | -$18.08 | -$13.85 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 258 | 168 | -$1.69 | 224 | -$1.04 |  | -$6.47 | -$7.46 |
| SL 15m, 5 min left, fav 90-97c, no stop | 279 | 270 | +$9.99 | 255 | +$8.85 |  | +$42.23 | +$48.55 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 277 | 196 | +$3.33 | 253 | +$2.18 |  | +$8.62 | +$13.29 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 277 | 234 | +$5.31 | 253 | +$4.76 |  | +$17.43 | +$26.25 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 277 | 264 | +$8.71 | 253 | +$7.47 |  | +$33.45 | +$41.75 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 277 | 220 | +$3.02 | 253 | +$2.77 |  | +$5.82 | +$12.51 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 277 | 251 | +$7.05 | 253 | +$6.22 |  | +$24.30 | +$32.90 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 277 | 264 | +$8.81 | 253 | +$7.12 |  | +$33.86 | +$42.24 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 277 | 196 | +$3.33 | 253 | +$2.18 |  | +$8.62 | +$13.29 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 8770 | 4275 | -$749.52 |
| rest: favorite 70-90c | 4742 | 3366 | -$248.95 |
| rest: 3c under model | 8585 | 4089 | -$786.02 |
| rest: 15m at best bid | 3002 | 1500 | -$154.94 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 36875 | $178723.30 | -$13783.30 | 153590 | 101c |
| pair bot: bid and 2c under | 61483 | $304370.80 | -$23090.80 | 266390 | 102c |
| pair bot: tight balance | 30351 | $153194.50 | -$10964.50 | 134810 | 104c |
| pair bot: all window, no balancing | 193046 | $832867.60 | -$76897.60 | 732810 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 19 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$12.05 | 297 | +$7.75 | 297 | +$4.30 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$11.90 | 295 | +$7.55 | 297 | +$4.35 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$11.77 | 226 | +$6.77 | 186 | +$5.00 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$11.24 | 295 | +$7.24 | 297 | +$4.00 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$9.69 | 295 | +$5.03 | 297 | +$4.66 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$8.89 | 295 | +$3.10 | 297 | +$5.79 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$8.85 | 125 | +$2.25 | 130 | +$6.60 | holding up |
| 15m fade, 1 min left | +$8.80 | 41 | -$26.41 | 36 | +$35.21 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$7.72 | 295 | +$2.21 | 297 | +$5.51 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.47 | 124 | +$1.79 | 129 | +$5.68 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.12 | 124 | +$1.67 | 129 | +$5.46 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$6.22 | 124 | +$2.28 | 129 | +$3.94 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.76 | 124 | +$1.58 | 129 | +$3.18 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$4.62 | 295 | +$0.97 | 297 | +$3.65 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$4.62 | 295 | +$0.97 | 297 | +$3.65 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.59 | 39 | +$3.63 | 37 | -$0.04 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.77 | 124 | +$1.75 | 129 | +$1.02 | holding up |
| JUMP, hold to end [No] | +$2.37 | 581 | +$0.99 | 602 | +$1.38 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$2.21 | 345 | +$1.48 | 318 | +$0.73 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.18 | 124 | +$0.07 | 129 | +$2.11 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.18 | 124 | +$0.07 | 129 | +$2.11 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$2.12 | 344 | +$2.68 | 315 | -$0.55 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$1.94 | 344 | +$2.21 | 315 | -$0.27 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.44 | 344 | +$1.82 | 315 | -$0.38 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$0.53 | 344 | +$1.05 | 315 | -$0.52 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.41 | 34 | +$1.19 | 28 | -$0.79 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.89 | 46 | -$0.71 | 37 | -$0.18 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$1.04 | 106 | -$0.64 | 118 | -$0.40 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$1.04 | 106 | -$0.64 | 118 | -$0.40 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$1.11 | 63 | +$0.78 | 67 | -$1.89 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$1.19 | 106 | +$0.12 | 118 | -$1.31 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$1.61 | 344 | +$0.56 | 315 | -$2.17 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.57 | 106 | -$1.09 | 118 | -$1.48 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.62 | 106 | -$1.65 | 118 | -$0.96 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$2.66 | 344 | +$0.99 | 315 | -$3.65 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$2.66 | 344 | +$0.99 | 315 | -$3.65 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.82 | 106 | -$1.47 | 118 | -$1.35 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.51 | 106 | -$2.07 | 118 | -$1.44 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.44 | 106 | -$1.88 | 118 | -$3.56 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$6.24 | 92 | -$2.97 | 96 | -$3.26 | losing |
| 5m underdog, 2 min left, 25-40c | -$6.90 | 110 | -$0.43 | 118 | -$6.47 | losing |
| near close underdog 5m | -$9.59 | 6 | -$6.40 | 3 | -$3.20 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$9.93 | 579 | -$1.22 | 599 | -$8.71 | losing |
| stream copy: lock at 92%+ | -$15.95 | 1886 | -$22.43 | 1889 | +$6.48 | losing |
| JUMP, sell when bid beats model [No] | -$18.19 | 579 | -$4.42 | 599 | -$13.78 | losing |
| 15m momentum, 11 min left | -$20.92 | 473 | +$1.02 | 473 | -$21.94 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$25.56 | 95 | -$27.18 | 85 | +$1.62 | losing |
| stream copy: 92%+ or call at 1:00 | -$29.13 | 2209 | -$38.13 | 2222 | +$9.00 | losing |
| JUMP, sell when bid beats model [Up] | -$33.50 | 551 | -$29.48 | 582 | -$4.02 | losing |
| JUMP, sell when bid beats model [Both] | -$39.20 | 1008 | -$23.66 | 1068 | -$15.54 | losing |
| JUMP, sell +50% / -50% [Both] | -$42.02 | 1008 | -$21.27 | 1068 | -$20.75 | losing |
| JUMP, sell +50% / -50% [Up] | -$45.85 | 551 | -$30.68 | 582 | -$15.17 | losing |
| JUMP, hold to end [Both] | -$50.53 | 1013 | -$23.16 | 1072 | -$27.37 | losing |
| JUMP, hold to end [Up] | -$55.56 | 555 | -$38.05 | 584 | -$17.51 | losing |
| JUMP any second, sell when bid beats model [No] | -$110.23 | 1470 | -$47.36 | 1440 | -$62.88 | losing |
| JUMP any second, sell when bid beats model [Up] | -$115.17 | 1473 | -$88.64 | 1479 | -$26.53 | losing |
| JUMP any second, sell when bid beats model [Both] | -$136.27 | 2109 | -$87.56 | 2128 | -$48.71 | losing |
| 5m buy the 15c dip, sell +10% | -$694.25 | 1745 | -$317.70 | 1774 | -$376.55 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 834 | 545 | +$27.06 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 622 | 411 | +$7.36 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 823 | 541 | +$25.47 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 614 | 411 | +$13.34 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 766 | 532 | +$48.89 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 576 | 404 | +$29.87 | -$14.90 | -$1.62 |
