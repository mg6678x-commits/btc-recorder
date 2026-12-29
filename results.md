# Paper results

Updated 2026-12-29 20:52 UTC. 6034 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 155 | 142 | -$0.91 | 131 | -$1.05 |  | -$2.99 | -$4.80 |
| 15m, 3 min left, 90-95c, BTC $50+ | 104 | 96 | -$0.06 | 84 | -$0.83 |  | +$3.15 | -$0.76 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 83 | 76 | +$2.87 | 62 | +$0.41 |  | +$9.01 | +$12.30 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 282 | 191 | +$0.33 | 188 | -$6.24 |  | +$11.86 | +$4.92 |
| 5m underdog, 2 min left, 25-40c | 349 | 107 | +$3.52 | 228 | -$6.90 |  | -$14.05 | +$13.09 |
| 5m volatility gap 3 sigma, 4 min left | 99 | 93 | +$5.37 | 77 | +$3.67 |  | +$27.82 | +$29.09 |
| 15m momentum, 11 min left | 1128 | 688 | -$0.16 | 950 | -$21.90 |  | -$30.53 | -$58.42 |
| 15m fade, 1 min left | 104 | 42 | +$5.67 | 77 | +$8.80 |  | -$32.12 | -$63.91 |
| 15m BTC-only model, 2 min left, 12c edge | 249 | 69 | +$14.57 | 182 | -$23.32 |  | +$33.16 | +$24.72 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 518 | 459 | +$17.91 | 415 | +$11.45 |  | +$71.00 | +$88.01 |
| 5m buy the 15c dip, sell +10% | 4140 | 3009 | -$453.18 | 3538 | -$694.42 |  | -$1294.74 | -$1954.78 |
| JUMP, sell when bid beats model [Up] | 1604 | 1099 | -$30.21 | 1141 | -$33.95 | -$91.02 | -$106.14 | -$130.97 |
| JUMP, sell when bid beats model [No] | 1596 | 1005 | -$3.19 | 1183 | -$18.64 | +$16.58 | +$2.69 | +$11.62 |
| JUMP, sell when bid beats model [Both] | 2776 | 1856 | -$27.54 | 2088 | -$39.54 | -$55.49 | -$74.62 | -$105.55 |
| JUMP, sell +50% / -50% [Up] | 1604 | 1146 | -$29.09 | 1141 | -$46.91 | -$91.74 | -$61.25 | -$110.57 |
| JUMP, sell +50% / -50% [No] | 1596 | 1165 | -$8.37 | 1183 | -$10.34 | +$1.67 | -$1.44 | -$14.72 |
| JUMP, sell +50% / -50% [Both] | 2776 | 2037 | -$26.17 | 2088 | -$42.93 | -$63.44 | -$9.33 | -$101.16 |
| JUMP, hold to end [Up] | 1611 | 1258 | -$55.61 | 1147 | -$56.96 | -$168.65 | -$216.20 | -$240.45 |
| JUMP, hold to end [No] | 1606 | 1286 | +$0.59 | 1188 | +$3.76 | +$46.79 | +$57.08 | +$6.95 |
| JUMP, hold to end [Both] | 2789 | 2239 | -$45.87 | 2097 | -$50.86 | -$112.49 | -$103.54 | -$208.06 |
| JUMP any second, sell when bid beats model [Up] | 2982 | 1631 | -$52.75 | 2969 | -$115.86 | -$60.39 | -$127.10 | -$192.06 |
| JUMP any second, sell when bid beats model [No] | 2942 | 1357 | -$45.53 | 2924 | -$114.10 | -$42.89 | -$97.57 | -$100.26 |
| JUMP any second, sell when bid beats model [Both] | 4276 | 2336 | -$61.67 | 4260 | -$138.85 | -$55.31 | -$189.69 | -$205.85 |
| stream copy: lock at 92%+ | 3818 | 3537 | -$9.14 | 3793 | -$14.46 |  | -$33.33 | -$40.72 |
| stream copy: 92%+ or call at 1:00 | 4500 | 4018 | -$31.21 | 4455 | -$27.28 |  | -$87.57 | -$133.91 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 832 | 781 | +$4.42 | 667 | +$2.62 |  | +$5.98 | +$19.41 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 827 | 581 | +$0.50 | 663 | -$2.41 |  | -$3.23 | +$2.95 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 827 | 677 | +$3.48 | 663 | -$1.20 |  | +$11.11 | +$14.38 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 827 | 771 | +$2.53 | 663 | +$0.94 |  | -$7.40 | +$9.33 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 827 | 698 | +$8.06 | 663 | +$2.53 |  | +$27.64 | +$36.84 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 827 | 748 | +$7.55 | 663 | +$2.34 |  | +$19.73 | +$34.38 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 827 | 775 | +$3.89 | 663 | +$1.85 |  | +$1.95 | +$16.68 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 827 | 581 | +$0.47 | 663 | -$2.41 |  | -$3.40 | +$2.78 |
| SL 5m, 3 min left, fav 90-97c, no stop | 680 | 644 | +$12.46 | 598 | +$12.35 |  | +$50.08 | +$59.02 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 676 | 477 | +$5.13 | 596 | +$4.64 |  | +$15.20 | +$21.65 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 676 | 565 | +$10.89 | 596 | +$7.59 |  | +$34.74 | +$50.44 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 676 | 635 | +$10.91 | 596 | +$12.20 |  | +$43.88 | +$51.55 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 676 | 554 | +$10.42 | 596 | +$8.76 |  | +$36.96 | +$48.78 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 676 | 605 | +$10.77 | 596 | +$9.99 |  | +$36.27 | +$50.93 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 676 | 638 | +$11.78 | 596 | +$11.53 |  | +$45.22 | +$55.49 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 676 | 477 | +$5.13 | 596 | +$4.64 |  | +$15.20 | +$21.65 |
| SL 15m, 3 min left, fav 90-97c, no stop | 260 | 239 | -$3.62 | 225 | -$3.45 |  | -$23.24 | -$19.59 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 259 | 169 | -$1.63 | 225 | -$0.98 |  | -$6.41 | -$7.33 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 259 | 201 | -$2.24 | 225 | -$2.76 |  | -$9.38 | -$13.82 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 259 | 236 | -$1.50 | 225 | -$1.13 |  | -$12.27 | -$9.26 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 259 | 196 | -$5.35 | 225 | -$5.38 |  | -$24.81 | -$28.89 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 259 | 220 | -$3.05 | 225 | -$2.56 |  | -$13.57 | -$17.48 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 259 | 237 | -$2.40 | 225 | -$2.51 |  | -$18.02 | -$13.60 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 259 | 169 | -$1.63 | 225 | -$0.98 |  | -$6.41 | -$7.33 |
| SL 15m, 5 min left, fav 90-97c, no stop | 282 | 273 | +$10.22 | 258 | +$9.07 |  | +$43.34 | +$49.66 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 280 | 198 | +$3.33 | 256 | +$2.20 |  | +$8.44 | +$13.24 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 280 | 237 | +$5.54 | 256 | +$4.98 |  | +$18.54 | +$27.36 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 280 | 267 | +$8.93 | 256 | +$7.69 |  | +$34.56 | +$42.86 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 280 | 222 | +$3.04 | 256 | +$2.82 |  | +$5.93 | +$12.63 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 280 | 254 | +$7.27 | 256 | +$6.45 |  | +$25.42 | +$34.01 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 280 | 267 | +$9.03 | 256 | +$7.34 |  | +$34.97 | +$43.35 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 280 | 198 | +$3.33 | 256 | +$2.20 |  | +$8.44 | +$13.24 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 8817 | 4298 | -$758.10 |
| rest: favorite 70-90c | 4771 | 3386 | -$251.75 |
| rest: 3c under model | 8631 | 4111 | -$792.78 |
| rest: 15m at best bid | 3018 | 1508 | -$156.44 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 37079 | $179700.00 | -$13840.00 | 154410 | 101c |
| pair bot: bid and 2c under | 61831 | $306093.30 | -$23213.30 | 267900 | 102c |
| pair bot: tight balance | 30518 | $154014.90 | -$10994.90 | 135550 | 104c |
| pair bot: all window, no balancing | 194154 | $837632.20 | -$77342.20 | 737020 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 20 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$12.35 | 300 | +$7.90 | 298 | +$4.45 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$12.20 | 298 | +$7.70 | 298 | +$4.50 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$11.53 | 298 | +$7.38 | 298 | +$4.15 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$11.45 | 227 | +$6.91 | 188 | +$4.54 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$9.99 | 298 | +$5.18 | 298 | +$4.81 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$9.07 | 126 | +$2.31 | 132 | +$6.76 | holding up |
| 15m fade, 1 min left | +$8.80 | 41 | -$26.41 | 36 | +$35.21 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$8.76 | 298 | +$3.25 | 298 | +$5.51 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.69 | 125 | +$1.85 | 131 | +$5.84 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$7.59 | 298 | +$2.36 | 298 | +$5.23 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.34 | 125 | +$1.72 | 131 | +$5.62 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$6.45 | 125 | +$2.34 | 131 | +$4.11 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.98 | 125 | +$1.64 | 131 | +$3.34 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$4.64 | 298 | +$1.00 | 298 | +$3.65 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$4.64 | 298 | +$1.00 | 298 | +$3.65 | holding up |
| JUMP, hold to end [No] | +$3.76 | 582 | +$1.02 | 606 | +$2.74 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.67 | 39 | +$3.63 | 38 | +$0.04 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.82 | 125 | +$1.81 | 131 | +$1.01 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$2.62 | 348 | +$1.68 | 319 | +$0.94 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$2.53 | 347 | +$2.87 | 316 | -$0.34 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.34 | 347 | +$2.40 | 316 | -$0.06 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.20 | 125 | +$0.13 | 131 | +$2.06 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.20 | 125 | +$0.13 | 131 | +$2.06 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.85 | 347 | +$2.01 | 316 | -$0.16 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$0.94 | 347 | +$1.24 | 316 | -$0.30 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.41 | 34 | +$1.19 | 28 | -$0.79 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.83 | 46 | -$0.71 | 38 | -$0.13 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.98 | 107 | -$0.59 | 118 | -$0.39 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.98 | 107 | -$0.59 | 118 | -$0.39 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$1.05 | 63 | +$0.78 | 68 | -$1.83 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$1.13 | 107 | +$0.17 | 118 | -$1.30 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$1.20 | 347 | +$0.29 | 316 | -$1.49 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$2.41 | 347 | +$0.55 | 316 | -$2.96 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$2.41 | 347 | +$0.55 | 316 | -$2.96 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.51 | 107 | -$1.04 | 118 | -$1.47 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.56 | 107 | -$1.60 | 118 | -$0.95 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.76 | 107 | -$1.42 | 118 | -$1.34 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.45 | 107 | -$2.02 | 118 | -$1.43 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.38 | 107 | -$1.84 | 118 | -$3.55 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$6.24 | 92 | -$2.97 | 96 | -$3.26 | losing |
| 5m underdog, 2 min left, 25-40c | -$6.90 | 110 | -$0.43 | 118 | -$6.47 | losing |
| near close underdog 5m | -$9.59 | 6 | -$6.40 | 3 | -$3.20 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$10.34 | 580 | -$1.19 | 603 | -$9.15 | losing |
| stream copy: lock at 92%+ | -$14.46 | 1896 | -$22.84 | 1897 | +$8.38 | losing |
| JUMP, sell when bid beats model [No] | -$18.64 | 580 | -$4.39 | 603 | -$14.25 | losing |
| 15m momentum, 11 min left | -$21.90 | 476 | +$0.44 | 474 | -$22.34 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$23.32 | 95 | -$27.18 | 87 | +$3.87 | losing |
| stream copy: 92%+ or call at 1:00 | -$27.28 | 2220 | -$38.05 | 2235 | +$10.77 | losing |
| JUMP, sell when bid beats model [Up] | -$33.95 | 556 | -$28.34 | 585 | -$5.60 | losing |
| JUMP, sell when bid beats model [Both] | -$39.54 | 1014 | -$22.49 | 1074 | -$17.04 | losing |
| JUMP, sell +50% / -50% [Both] | -$42.93 | 1014 | -$20.27 | 1074 | -$22.65 | losing |
| JUMP, sell +50% / -50% [Up] | -$46.91 | 556 | -$29.72 | 585 | -$17.19 | losing |
| JUMP, hold to end [Both] | -$50.86 | 1019 | -$22.56 | 1078 | -$28.30 | losing |
| JUMP, hold to end [Up] | -$56.96 | 560 | -$37.47 | 587 | -$19.49 | losing |
| JUMP any second, sell when bid beats model [No] | -$114.10 | 1477 | -$48.30 | 1447 | -$65.80 | losing |
| JUMP any second, sell when bid beats model [Up] | -$115.86 | 1482 | -$85.65 | 1487 | -$30.21 | losing |
| JUMP any second, sell when bid beats model [Both] | -$138.85 | 2120 | -$86.77 | 2140 | -$52.08 | losing |
| 5m buy the 15c dip, sell +10% | -$694.42 | 1756 | -$320.56 | 1782 | -$373.86 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 838 | 547 | +$25.58 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 625 | 413 | +$7.04 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 827 | 543 | +$23.99 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 617 | 413 | +$13.02 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 770 | 534 | +$47.42 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 579 | 406 | +$29.55 | -$14.90 | -$1.62 |
