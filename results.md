# Paper results

Updated 2027-01-01 07:30 UTC. 6941 windows traded. No real money.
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
| 5m, 4 min left, 60-75c, 04-08 UTC | 329 | 224 | +$1.15 | 220 | -$5.43 |  | +$12.51 | +$10.21 |
| 5m underdog, 2 min left, 25-40c | 394 | 118 | -$8.32 | 256 | -$30.12 |  | -$28.78 | -$5.71 |
| 5m volatility gap 3 sigma, 4 min left | 120 | 112 | +$5.95 | 95 | +$4.08 |  | +$26.89 | +$31.59 |
| 15m momentum, 11 min left | 1285 | 793 | +$4.71 | 1089 | -$14.97 |  | +$4.31 | -$27.49 |
| 15m fade, 1 min left | 119 | 50 | +$4.93 | 87 | +$13.68 |  | -$36.00 | -$68.18 |
| 15m BTC-only model, 2 min left, 12c edge | 282 | 76 | -$0.70 | 203 | -$30.07 |  | +$12.11 | +$6.54 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 595 | 526 | +$18.90 | 477 | +$11.85 |  | +$75.86 | +$92.61 |
| 5m buy the 15c dip, sell +10% | 4741 | 3442 | -$510.00 | 4072 | -$812.84 |  | -$1469.67 | -$2215.08 |
| JUMP, sell when bid beats model [Up] | 1835 | 1262 | -$32.96 | 1315 | -$37.34 | -$114.11 | -$114.88 | -$141.78 |
| JUMP, sell when bid beats model [No] | 1827 | 1156 | +$3.66 | 1351 | -$12.27 | +$34.81 | +$11.53 | +$42.23 |
| JUMP, sell when bid beats model [Both] | 3181 | 2133 | -$25.27 | 2403 | -$38.46 | -$58.09 | -$75.61 | -$98.74 |
| JUMP, sell +50% / -50% [Up] | 1835 | 1316 | -$32.62 | 1315 | -$52.09 | -$113.92 | -$70.79 | -$127.54 |
| JUMP, sell +50% / -50% [No] | 1827 | 1334 | -$9.46 | 1351 | -$11.28 | +$11.66 | -$11.43 | -$17.71 |
| JUMP, sell +50% / -50% [Both] | 3181 | 2338 | -$27.67 | 2403 | -$50.20 | -$65.60 | -$31.78 | -$108.81 |
| JUMP, hold to end [Up] | 1845 | 1443 | -$64.62 | 1324 | -$66.60 | -$204.14 | -$244.72 | -$286.74 |
| JUMP, hold to end [No] | 1841 | 1474 | -$0.28 | 1357 | -$1.06 | +$52.04 | +$36.63 | -$0.73 |
| JUMP, hold to end [Both] | 3200 | 2568 | -$55.72 | 2416 | -$65.86 | -$142.34 | -$175.30 | -$262.87 |
| JUMP any second, sell when bid beats model [Up] | 3411 | 1867 | -$70.36 | 3395 | -$148.19 | -$70.27 | -$156.14 | -$250.48 |
| JUMP any second, sell when bid beats model [No] | 3368 | 1570 | -$39.60 | 3346 | -$117.77 | -$38.59 | -$84.98 | -$76.54 |
| JUMP any second, sell when bid beats model [Both] | 4911 | 2699 | -$65.69 | 4891 | -$157.34 | -$51.05 | -$213.87 | -$229.67 |
| stream copy: lock at 92%+ | 4386 | 4067 | -$7.99 | 4360 | -$15.18 |  | -$46.75 | -$37.26 |
| stream copy: 92%+ or call at 1:00 | 5175 | 4620 | -$33.82 | 5128 | -$30.34 |  | -$106.19 | -$148.50 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 937 | 881 | +$6.64 | 756 | +$6.02 |  | +$16.89 | +$30.12 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 932 | 656 | +$0.20 | 752 | -$1.68 |  | -$3.63 | +$1.65 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 932 | 763 | +$3.52 | 752 | -$0.23 |  | +$9.74 | +$13.76 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 932 | 870 | +$3.81 | 752 | +$3.72 |  | +$0.38 | +$15.35 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 932 | 786 | +$8.68 | 752 | +$3.84 |  | +$28.13 | +$39.16 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 932 | 841 | +$7.55 | 752 | +$2.25 |  | +$20.56 | +$34.08 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 932 | 875 | +$6.10 | 752 | +$5.25 |  | +$12.87 | +$27.40 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 932 | 656 | +$0.17 | 752 | -$1.68 |  | -$3.80 | +$1.49 |
| SL 5m, 3 min left, fav 90-97c, no stop | 768 | 727 | +$13.17 | 673 | +$12.20 |  | +$53.15 | +$62.10 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 762 | 537 | +$5.59 | 670 | +$5.18 |  | +$15.95 | +$22.28 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 762 | 635 | +$11.19 | 670 | +$8.04 |  | +$35.34 | +$51.12 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 762 | 715 | +$11.08 | 670 | +$11.52 |  | +$43.45 | +$51.84 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 762 | 625 | +$11.61 | 670 | +$9.52 |  | +$40.95 | +$53.69 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 762 | 680 | +$10.23 | 670 | +$8.81 |  | +$33.51 | +$47.73 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 762 | 719 | +$12.51 | 670 | +$11.42 |  | +$48.39 | +$58.68 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 762 | 537 | +$5.59 | 670 | +$5.18 |  | +$15.95 | +$22.28 |
| SL 15m, 3 min left, fav 90-97c, no stop | 293 | 271 | -$2.43 | 253 | -$2.57 |  | -$18.26 | -$13.69 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 291 | 191 | -$2.33 | 252 | -$1.02 |  | -$8.22 | -$10.64 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 291 | 226 | -$2.82 | 252 | -$2.77 |  | -$10.92 | -$16.69 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 291 | 266 | -$0.79 | 252 | -$0.75 |  | -$10.40 | -$5.84 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 291 | 221 | -$5.58 | 252 | -$5.57 |  | -$26.22 | -$30.25 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 291 | 248 | -$3.05 | 252 | -$2.68 |  | -$15.76 | -$17.70 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 291 | 268 | -$1.27 | 252 | -$1.70 |  | -$13.35 | -$8.01 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 291 | 191 | -$2.33 | 252 | -$1.02 |  | -$8.22 | -$10.64 |
| SL 15m, 5 min left, fav 90-97c, no stop | 315 | 304 | +$10.35 | 289 | +$10.04 |  | +$42.57 | +$50.18 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 313 | 223 | +$3.96 | 287 | +$2.90 |  | +$9.51 | +$15.92 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 313 | 265 | +$6.10 | 287 | +$5.50 |  | +$19.40 | +$29.82 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 313 | 297 | +$8.87 | 287 | +$8.24 |  | +$32.09 | +$42.33 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 313 | 249 | +$3.48 | 287 | +$2.97 |  | +$5.99 | +$14.41 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 313 | 284 | +$8.00 | 287 | +$7.28 |  | +$26.90 | +$37.43 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 313 | 297 | +$9.13 | 287 | +$7.96 |  | +$33.29 | +$43.62 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 313 | 223 | +$3.96 | 287 | +$2.90 |  | +$9.51 | +$15.92 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 10139 | 4941 | -$894.47 |
| rest: favorite 70-90c | 5472 | 3881 | -$294.98 |
| rest: 3c under model | 9918 | 4719 | -$934.16 |
| rest: 15m at best bid | 3473 | 1735 | -$183.85 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 42549 | $206262.60 | -$16242.60 | 177010 | 102c |
| pair bot: bid and 2c under | 70845 | $351021.20 | -$27071.20 | 306670 | 103c |
| pair bot: tight balance | 35036 | $176901.70 | -$12911.70 | 155550 | 104c |
| pair bot: all window, no balancing | 222919 | $961976.30 | -$90796.30 | 844400 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 23 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 15m fade, 1 min left | +$13.68 | 49 | -$29.17 | 38 | +$42.84 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, no stop | +$12.20 | 333 | +$10.53 | 340 | +$1.68 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$11.85 | 254 | +$8.93 | 223 | +$2.91 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$11.52 | 331 | +$10.33 | 339 | +$1.19 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$11.42 | 331 | +$10.01 | 339 | +$1.41 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$10.04 | 147 | +$2.53 | 142 | +$7.51 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$9.52 | 331 | +$4.73 | 339 | +$4.78 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.81 | 331 | +$6.89 | 339 | +$1.92 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$8.24 | 146 | +$2.56 | 141 | +$5.68 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$8.04 | 331 | +$4.07 | 339 | +$3.98 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.96 | 146 | +$2.06 | 141 | +$5.89 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$7.28 | 146 | +$3.00 | 141 | +$4.28 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$6.02 | 403 | +$1.13 | 353 | +$4.89 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$5.50 | 146 | +$1.89 | 141 | +$3.61 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.25 | 401 | +$1.39 | 351 | +$3.85 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$5.18 | 331 | +$1.58 | 339 | +$3.59 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$5.18 | 331 | +$1.58 | 339 | +$3.59 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$4.08 | 43 | +$3.09 | 52 | +$1.00 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.84 | 401 | +$2.98 | 351 | +$0.86 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$3.72 | 401 | +$0.09 | 351 | +$3.63 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.97 | 146 | +$2.05 | 141 | +$0.92 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.90 | 146 | +$0.69 | 141 | +$2.22 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.90 | 146 | +$0.69 | 141 | +$2.22 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.25 | 401 | +$1.68 | 351 | +$0.57 | holding up |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.23 | 401 | +$0.91 | 351 | -$1.14 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.75 | 121 | -$0.87 | 131 | +$0.12 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$1.02 | 121 | -$0.18 | 131 | -$0.84 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$1.02 | 121 | -$0.18 | 131 | -$0.84 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$1.04 | 70 | +$0.33 | 73 | -$1.37 | losing |
| JUMP, hold to end [No] | -$1.06 | 674 | +$2.26 | 683 | -$3.32 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.26 | 53 | -$1.15 | 39 | -$0.10 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$1.68 | 401 | +$1.96 | 351 | -$3.64 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$1.68 | 401 | +$1.96 | 351 | -$3.64 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.70 | 121 | -$2.15 | 131 | +$0.45 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$1.83 | 35 | +$1.31 | 37 | -$3.14 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.57 | 121 | -$3.13 | 132 | +$0.56 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.68 | 121 | -$2.00 | 131 | -$0.68 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.77 | 121 | -$1.23 | 131 | -$1.54 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$5.43 | 106 | -$3.65 | 114 | -$1.77 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.57 | 121 | -$1.74 | 131 | -$3.83 | losing |
| near close underdog 5m | -$9.59 | 7 | -$7.46 | 2 | -$2.13 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$11.28 | 671 | -$2.40 | 680 | -$8.88 | losing |
| JUMP, sell when bid beats model [No] | -$12.27 | 671 | -$7.69 | 680 | -$4.58 | losing |
| 15m momentum, 11 min left | -$14.97 | 550 | -$0.75 | 539 | -$14.22 | losing |
| stream copy: lock at 92%+ | -$15.18 | 2177 | -$19.78 | 2183 | +$4.61 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$30.07 | 106 | -$27.20 | 97 | -$2.87 | losing |
| 5m underdog, 2 min left, 25-40c | -$30.12 | 133 | -$0.15 | 123 | -$29.98 | losing |
| stream copy: 92%+ or call at 1:00 | -$30.34 | 2542 | -$28.10 | 2586 | -$2.24 | losing |
| JUMP, sell when bid beats model [Up] | -$37.34 | 623 | -$28.02 | 692 | -$9.32 | losing |
| JUMP, sell when bid beats model [Both] | -$38.46 | 1160 | -$24.94 | 1243 | -$13.52 | losing |
| JUMP, sell +50% / -50% [Both] | -$50.20 | 1160 | -$21.14 | 1243 | -$29.06 | losing |
| JUMP, sell +50% / -50% [Up] | -$52.09 | 623 | -$29.20 | 692 | -$22.89 | losing |
| JUMP, hold to end [Both] | -$65.86 | 1166 | -$27.83 | 1250 | -$38.03 | losing |
| JUMP, hold to end [Up] | -$66.60 | 627 | -$43.50 | 697 | -$23.10 | losing |
| JUMP any second, sell when bid beats model [No] | -$117.77 | 1689 | -$53.13 | 1657 | -$64.64 | losing |
| JUMP any second, sell when bid beats model [Up] | -$148.19 | 1696 | -$82.37 | 1699 | -$65.82 | losing |
| JUMP any second, sell when bid beats model [Both] | -$157.34 | 2429 | -$91.32 | 2462 | -$66.02 | losing |
| 5m buy the 15c dip, sell +10% | -$812.84 | 2003 | -$364.17 | 2069 | -$448.67 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 957 | 622 | +$14.29 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 713 | 466 | -$16.07 | -$37.98 | -$16.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 944 | 617 | +$12.35 | -$23.77 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 704 | 466 | -$9.03 | -$37.49 | -$9.33 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 882 | 608 | +$37.89 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 662 | 459 | +$11.71 | -$21.43 | -$1.62 |
