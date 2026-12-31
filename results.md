# Paper results

Updated 2026-12-31 19:15 UTC. 6776 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 171 | 157 | -$0.65 | 143 | -$1.04 |  | -$1.77 | -$3.56 |
| 15m, 3 min left, 90-95c, BTC $50+ | 113 | 104 | -$0.43 | 92 | -$1.26 |  | +$0.56 | -$2.66 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 98 | 88 | +$1.27 | 72 | -$1.83 |  | +$1.02 | +$3.89 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 312 | 213 | +$2.51 | 205 | -$4.07 |  | +$18.86 | +$17.75 |
| 5m underdog, 2 min left, 25-40c | 390 | 118 | -$4.27 | 253 | -$26.97 |  | -$24.73 | -$1.65 |
| 5m volatility gap 3 sigma, 4 min left | 113 | 105 | +$4.76 | 89 | +$2.95 |  | +$23.09 | +$25.81 |
| 15m momentum, 11 min left | 1261 | 776 | +$4.18 | 1068 | -$15.21 |  | +$2.30 | -$30.38 |
| 15m fade, 1 min left | 113 | 47 | +$4.59 | 84 | +$7.76 |  | -$33.41 | -$67.12 |
| 15m BTC-only model, 2 min left, 12c edge | 272 | 71 | -$4.89 | 196 | -$35.86 |  | +$9.65 | +$0.20 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 586 | 517 | +$17.67 | 468 | +$10.69 |  | +$69.75 | +$86.50 |
| 5m buy the 15c dip, sell +10% | 4639 | 3367 | -$506.42 | 3980 | -$805.41 |  | -$1450.99 | -$2191.45 |
| JUMP, sell when bid beats model [Up] | 1795 | 1234 | -$32.50 | 1285 | -$36.75 | -$108.21 | -$112.84 | -$138.26 |
| JUMP, sell when bid beats model [No] | 1784 | 1131 | +$4.95 | 1320 | -$12.25 | +$40.44 | +$16.24 | +$45.35 |
| JUMP, sell when bid beats model [Both] | 3107 | 2085 | -$24.00 | 2348 | -$36.61 | -$48.17 | -$70.33 | -$91.69 |
| JUMP, sell +50% / -50% [Up] | 1795 | 1287 | -$31.19 | 1285 | -$52.39 | -$107.52 | -$66.04 | -$120.18 |
| JUMP, sell +50% / -50% [No] | 1784 | 1304 | -$6.65 | 1320 | -$8.05 | +$14.73 | +$4.86 | -$2.91 |
| JUMP, sell +50% / -50% [Both] | 3107 | 2284 | -$25.09 | 2348 | -$46.43 | -$59.82 | -$18.95 | -$98.11 |
| JUMP, hold to end [Up] | 1805 | 1412 | -$62.50 | 1294 | -$66.09 | -$191.60 | -$236.48 | -$275.50 |
| JUMP, hold to end [No] | 1797 | 1440 | +$2.50 | 1326 | +$2.76 | +$54.31 | +$57.37 | +$14.29 |
| JUMP, hold to end [Both] | 3125 | 2508 | -$53.48 | 2361 | -$61.97 | -$134.62 | -$154.99 | -$250.30 |
| JUMP any second, sell when bid beats model [Up] | 3339 | 1829 | -$67.52 | 3323 | -$142.99 | -$67.94 | -$154.60 | -$243.97 |
| JUMP any second, sell when bid beats model [No] | 3291 | 1540 | -$33.75 | 3269 | -$111.83 | -$28.87 | -$76.39 | -$63.36 |
| JUMP any second, sell when bid beats model [Both] | 4803 | 2643 | -$63.98 | 4783 | -$154.57 | -$47.70 | -$207.69 | -$222.97 |
| stream copy: lock at 92%+ | 4292 | 3976 | -$11.60 | 4267 | -$18.33 |  | -$62.63 | -$55.04 |
| stream copy: 92%+ or call at 1:00 | 5055 | 4512 | -$34.25 | 5009 | -$30.39 |  | -$100.21 | -$148.92 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 922 | 867 | +$6.68 | 741 | +$5.99 |  | +$17.71 | +$30.41 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 917 | 644 | +$0.18 | 737 | -$2.14 |  | -$3.11 | +$1.69 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 917 | 751 | +$3.81 | 737 | -$0.53 |  | +$11.27 | +$15.32 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 917 | 856 | +$3.86 | 737 | +$3.68 |  | +$1.20 | +$15.63 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 917 | 773 | +$8.31 | 737 | +$3.41 |  | +$26.60 | +$37.47 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 917 | 828 | +$7.74 | 737 | +$2.16 |  | +$20.61 | +$35.19 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 917 | 861 | +$6.15 | 737 | +$5.21 |  | +$13.69 | +$27.68 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 917 | 644 | +$0.15 | 737 | -$2.14 |  | -$3.28 | +$1.53 |
| SL 5m, 3 min left, fav 90-97c, no stop | 756 | 715 | +$12.34 | 662 | +$11.36 |  | +$49.01 | +$57.96 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 751 | 530 | +$5.65 | 659 | +$4.86 |  | +$16.37 | +$22.81 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 751 | 625 | +$10.83 | 659 | +$7.63 |  | +$34.22 | +$49.34 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 751 | 704 | +$10.34 | 659 | +$10.67 |  | +$39.73 | +$48.13 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 751 | 615 | +$11.13 | 659 | +$8.95 |  | +$39.20 | +$51.36 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 751 | 670 | +$9.91 | 659 | +$8.37 |  | +$32.53 | +$46.17 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 751 | 708 | +$11.77 | 659 | +$10.57 |  | +$44.68 | +$54.96 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 751 | 530 | +$5.65 | 659 | +$4.86 |  | +$16.37 | +$22.81 |
| SL 15m, 3 min left, fav 90-97c, no stop | 288 | 266 | -$2.78 | 249 | -$2.88 |  | -$20.03 | -$15.45 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 286 | 189 | -$1.93 | 248 | -$1.09 |  | -$7.71 | -$9.08 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 286 | 223 | -$2.33 | 248 | -$2.70 |  | -$9.76 | -$14.32 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 286 | 261 | -$1.14 | 248 | -$1.06 |  | -$11.45 | -$7.52 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 286 | 218 | -$5.35 | 248 | -$5.51 |  | -$25.47 | -$28.96 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 286 | 244 | -$2.94 | 248 | -$2.60 |  | -$14.74 | -$16.99 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 286 | 263 | -$1.62 | 248 | -$2.01 |  | -$15.12 | -$9.77 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 286 | 189 | -$1.93 | 248 | -$1.09 |  | -$7.71 | -$9.08 |
| SL 15m, 5 min left, fav 90-97c, no stop | 308 | 298 | +$10.87 | 282 | +$10.57 |  | +$45.93 | +$52.87 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 306 | 218 | +$3.85 | 280 | +$2.85 |  | +$9.49 | +$15.49 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 306 | 259 | +$5.90 | 280 | +$5.34 |  | +$19.22 | +$28.96 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 306 | 291 | +$8.98 | 280 | +$8.37 |  | +$33.44 | +$43.01 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 306 | 243 | +$3.16 | 280 | +$2.91 |  | +$5.14 | +$12.88 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 306 | 278 | +$7.77 | 280 | +$7.08 |  | +$26.55 | +$36.41 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 306 | 291 | +$9.24 | 280 | +$8.24 |  | +$34.65 | +$44.30 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 306 | 218 | +$3.85 | 280 | +$2.85 |  | +$9.49 | +$15.49 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 9901 | 4825 | -$868.31 |
| rest: favorite 70-90c | 5342 | 3789 | -$286.03 |
| rest: 3c under model | 9685 | 4608 | -$906.81 |
| rest: 15m at best bid | 3390 | 1694 | -$175.76 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 41587 | $201524.60 | -$15694.60 | 173030 | 101c |
| pair bot: bid and 2c under | 69266 | $343127.10 | -$26337.10 | 299910 | 103c |
| pair bot: tight balance | 34249 | $172863.50 | -$12553.50 | 152050 | 104c |
| pair bot: all window, no balancing | 217888 | $940155.30 | -$88115.30 | 825830 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 22 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$11.36 | 325 | +$9.77 | 337 | +$1.59 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$10.69 | 247 | +$8.88 | 221 | +$1.81 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$10.67 | 323 | +$9.58 | 336 | +$1.09 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$10.57 | 323 | +$9.26 | 336 | +$1.32 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$10.57 | 142 | +$2.17 | 140 | +$8.40 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$8.95 | 323 | +$4.17 | 336 | +$4.78 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.37 | 323 | +$6.13 | 336 | +$2.24 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$8.37 | 141 | +$2.20 | 139 | +$6.17 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$8.24 | 141 | +$1.71 | 139 | +$6.53 | holding up |
| 15m fade, 1 min left | +$7.76 | 47 | -$27.04 | 37 | +$34.79 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$7.63 | 323 | +$3.31 | 336 | +$4.32 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$7.08 | 141 | +$2.64 | 139 | +$4.44 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$5.99 | 394 | +$0.35 | 347 | +$5.64 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$5.34 | 141 | +$1.90 | 139 | +$3.44 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.21 | 392 | +$0.61 | 345 | +$4.60 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$4.86 | 323 | +$1.51 | 336 | +$3.36 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$4.86 | 323 | +$1.51 | 336 | +$3.36 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$3.68 | 392 | -$0.69 | 345 | +$4.38 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.41 | 392 | +$2.20 | 345 | +$1.21 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$2.95 | 43 | +$3.09 | 46 | -$0.14 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.91 | 141 | +$2.06 | 139 | +$0.86 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.85 | 141 | +$0.52 | 139 | +$2.34 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.85 | 141 | +$0.52 | 139 | +$2.34 | holding up |
| JUMP, hold to end [No] | +$2.76 | 655 | +$0.45 | 671 | +$2.30 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.16 | 392 | +$0.90 | 345 | +$1.26 | holding up |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.53 | 392 | +$0.13 | 345 | -$0.65 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$1.04 | 70 | +$0.33 | 73 | -$1.37 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$1.06 | 121 | -$0.87 | 127 | -$0.20 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$1.09 | 121 | -$0.18 | 127 | -$0.91 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$1.09 | 121 | -$0.18 | 127 | -$0.91 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.26 | 53 | -$1.15 | 39 | -$0.10 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$1.83 | 35 | +$1.31 | 37 | -$3.14 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.01 | 121 | -$2.15 | 127 | +$0.13 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$2.14 | 392 | +$1.18 | 345 | -$3.31 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$2.14 | 392 | +$1.18 | 345 | -$3.31 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.60 | 121 | -$2.00 | 127 | -$0.60 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.70 | 121 | -$1.23 | 127 | -$1.47 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.88 | 121 | -$3.13 | 128 | +$0.25 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.07 | 106 | -$3.65 | 99 | -$0.41 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.51 | 121 | -$1.74 | 127 | -$3.77 | losing |
| JUMP, sell +50% / -50% [No] | -$8.05 | 652 | -$3.99 | 668 | -$4.06 | losing |
| near close underdog 5m | -$9.59 | 6 | -$6.40 | 3 | -$3.20 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$12.25 | 652 | -$8.11 | 668 | -$4.14 | losing |
| 15m momentum, 11 min left | -$15.21 | 539 | -$6.78 | 529 | -$8.43 | losing |
| stream copy: lock at 92%+ | -$18.33 | 2125 | -$21.35 | 2142 | +$3.02 | losing |
| 5m underdog, 2 min left, 25-40c | -$26.97 | 131 | -$2.04 | 122 | -$24.93 | losing |
| stream copy: 92%+ or call at 1:00 | -$30.39 | 2483 | -$30.49 | 2526 | +$0.10 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$35.86 | 105 | -$26.15 | 91 | -$9.71 | losing |
| JUMP, sell when bid beats model [Both] | -$36.61 | 1128 | -$25.18 | 1220 | -$11.44 | losing |
| JUMP, sell when bid beats model [Up] | -$36.75 | 608 | -$28.20 | 677 | -$8.56 | losing |
| JUMP, sell +50% / -50% [Both] | -$46.43 | 1128 | -$22.29 | 1220 | -$24.14 | losing |
| JUMP, sell +50% / -50% [Up] | -$52.39 | 608 | -$29.12 | 677 | -$23.27 | losing |
| JUMP, hold to end [Both] | -$61.97 | 1134 | -$28.05 | 1227 | -$33.93 | losing |
| JUMP, hold to end [Up] | -$66.09 | 612 | -$42.28 | 682 | -$23.81 | losing |
| JUMP any second, sell when bid beats model [No] | -$111.83 | 1648 | -$51.33 | 1621 | -$60.50 | losing |
| JUMP any second, sell when bid beats model [Up] | -$142.99 | 1659 | -$84.70 | 1664 | -$58.29 | losing |
| JUMP any second, sell when bid beats model [Both] | -$154.57 | 2374 | -$89.03 | 2409 | -$65.54 | losing |
| 5m buy the 15c dip, sell +10% | -$805.41 | 1963 | -$347.70 | 2017 | -$457.71 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 945 | 614 | +$17.28 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 702 | 458 | -$13.95 | -$35.57 | -$13.95 |
| COMBO + pause underdog 1h after 6 losses | simple | 932 | 609 | +$15.33 | -$22.14 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 694 | 458 | -$7.97 | -$36.12 | -$7.97 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 870 | 600 | +$40.87 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 651 | 451 | +$13.82 | -$19.01 | -$1.62 |
