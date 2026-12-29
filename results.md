# Paper results

Updated 2026-12-29 16:50 UTC. 5970 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 153 | 141 | +$0.03 | 129 | -$0.11 |  | +$1.96 | -$0.05 |
| 15m, 3 min left, 90-95c, BTC $50+ | 103 | 95 | -$0.12 | 83 | -$0.89 |  | +$2.83 | -$1.07 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 83 | 76 | +$2.87 | 62 | +$0.41 |  | +$9.01 | +$12.30 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 282 | 191 | +$0.33 | 188 | -$6.24 |  | +$11.86 | +$4.92 |
| 5m underdog, 2 min left, 25-40c | 346 | 106 | +$2.87 | 226 | -$8.80 |  | -$13.69 | +$13.45 |
| 5m volatility gap 3 sigma, 4 min left | 98 | 92 | +$5.30 | 76 | +$3.59 |  | +$27.45 | +$28.72 |
| 15m momentum, 11 min left | 1117 | 682 | +$2.23 | 942 | -$20.71 |  | -$21.66 | -$47.58 |
| 15m fade, 1 min left | 103 | 42 | +$6.69 | 76 | +$9.85 |  | -$30.09 | -$60.86 |
| 15m BTC-only model, 2 min left, 12c edge | 245 | 67 | +$14.29 | 179 | -$24.52 |  | +$32.14 | +$23.70 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 514 | 456 | +$18.29 | 411 | +$11.66 |  | +$72.62 | +$90.27 |
| 5m buy the 15c dip, sell +10% | 4095 | 2972 | -$455.49 | 3497 | -$691.77 |  | -$1304.87 | -$1967.58 |
| JUMP, sell when bid beats model [Up] | 1584 | 1092 | -$26.51 | 1129 | -$31.08 | -$81.23 | -$97.84 | -$118.41 |
| JUMP, sell when bid beats model [No] | 1577 | 992 | -$4.23 | 1167 | -$20.05 | +$8.91 | -$3.51 | +$5.83 |
| JUMP, sell when bid beats model [Both] | 2743 | 1839 | -$25.23 | 2064 | -$37.78 | -$50.51 | -$68.37 | -$96.33 |
| JUMP, sell +50% / -50% [Up] | 1584 | 1138 | -$24.54 | 1129 | -$43.36 | -$83.14 | -$51.48 | -$91.59 |
| JUMP, sell +50% / -50% [No] | 1577 | 1150 | -$9.14 | 1167 | -$10.45 | -$4.59 | -$3.12 | -$18.41 |
| JUMP, sell +50% / -50% [Both] | 2743 | 2017 | -$23.31 | 2064 | -$40.06 | -$60.11 | -$2.73 | -$88.91 |
| JUMP, hold to end [Up] | 1591 | 1246 | -$51.69 | 1135 | -$52.80 | -$157.41 | -$212.59 | -$226.16 |
| JUMP, hold to end [No] | 1587 | 1269 | -$1.68 | 1172 | +$1.86 | +$39.47 | +$50.02 | -$3.64 |
| JUMP, hold to end [Both] | 2756 | 2214 | -$44.71 | 2073 | -$48.25 | -$108.25 | -$106.12 | -$205.06 |
| JUMP any second, sell when bid beats model [Up] | 2951 | 1619 | -$48.27 | 2938 | -$110.51 | -$53.11 | -$117.68 | -$179.25 |
| JUMP any second, sell when bid beats model [No] | 2908 | 1343 | -$42.77 | 2890 | -$113.27 | -$40.12 | -$94.22 | -$95.43 |
| JUMP any second, sell when bid beats model [Both] | 4229 | 2316 | -$56.78 | 4213 | -$133.07 | -$47.87 | -$178.46 | -$191.23 |
| stream copy: lock at 92%+ | 3779 | 3500 | -$10.11 | 3754 | -$15.32 |  | -$38.44 | -$45.33 |
| stream copy: 92%+ or call at 1:00 | 4452 | 3975 | -$31.70 | 4407 | -$28.22 |  | -$90.57 | -$135.85 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 824 | 773 | +$3.73 | 659 | +$1.94 |  | +$2.48 | +$15.91 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 819 | 577 | +$0.63 | 655 | -$2.42 |  | -$3.21 | +$3.75 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 819 | 670 | +$3.06 | 655 | -$1.47 |  | +$9.27 | +$12.35 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 819 | 763 | +$1.83 | 655 | +$0.26 |  | -$10.90 | +$5.84 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 819 | 691 | +$7.53 | 655 | +$2.09 |  | +$25.48 | +$34.27 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 819 | 740 | +$6.85 | 655 | +$1.67 |  | +$16.42 | +$30.88 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 819 | 767 | +$3.19 | 655 | +$1.17 |  | -$1.54 | +$13.19 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 819 | 577 | +$0.59 | 655 | -$2.42 |  | -$3.37 | +$3.59 |
| SL 5m, 3 min left, fav 90-97c, no stop | 671 | 636 | +$12.82 | 590 | +$12.78 |  | +$52.62 | +$60.84 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 667 | 473 | +$5.56 | 588 | +$4.91 |  | +$15.87 | +$22.98 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 667 | 560 | +$11.78 | 588 | +$8.79 |  | +$36.62 | +$53.92 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 667 | 627 | +$11.26 | 588 | +$12.63 |  | +$46.42 | +$53.37 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 667 | 548 | +$11.51 | 588 | +$10.02 |  | +$39.52 | +$53.57 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 667 | 599 | +$11.88 | 588 | +$11.06 |  | +$38.49 | +$55.37 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 667 | 630 | +$12.14 | 588 | +$11.97 |  | +$47.76 | +$57.31 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 667 | 473 | +$5.56 | 588 | +$4.91 |  | +$15.87 | +$22.98 |
| SL 15m, 3 min left, fav 90-97c, no stop | 257 | 237 | -$2.72 | 222 | -$2.55 |  | -$18.50 | -$15.04 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 256 | 167 | -$1.61 | 222 | -$0.97 |  | -$6.18 | -$7.17 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 256 | 199 | -$2.10 | 222 | -$2.63 |  | -$8.79 | -$13.04 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 256 | 234 | -$0.62 | 222 | -$0.25 |  | -$7.63 | -$4.82 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 256 | 194 | -$4.79 | 222 | -$4.88 |  | -$22.95 | -$26.00 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 256 | 218 | -$2.60 | 222 | -$2.05 |  | -$12.06 | -$15.18 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 256 | 235 | -$1.51 | 222 | -$1.62 |  | -$13.33 | -$9.10 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 256 | 167 | -$1.61 | 222 | -$0.97 |  | -$6.18 | -$7.17 |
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
| rest: at best bid | 8722 | 4251 | -$748.06 |
| rest: favorite 70-90c | 4716 | 3348 | -$247.71 |
| rest: 3c under model | 8537 | 4065 | -$783.09 |
| rest: 15m at best bid | 2986 | 1492 | -$153.28 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 36680 | $177773.20 | -$13713.20 | 152780 | 101c |
| pair bot: bid and 2c under | 61138 | $302683.30 | -$22993.30 | 264900 | 103c |
| pair bot: tight balance | 30194 | $152392.00 | -$10912.00 | 134130 | 104c |
| pair bot: all window, no balancing | 191861 | $827527.60 | -$76597.60 | 727890 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 19 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$12.78 | 294 | +$7.51 | 296 | +$5.27 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$12.63 | 292 | +$7.32 | 296 | +$5.31 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$11.97 | 292 | +$7.00 | 296 | +$4.96 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$11.66 | 221 | +$6.85 | 190 | +$4.81 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$11.06 | 292 | +$4.79 | 296 | +$6.27 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$10.02 | 292 | +$2.86 | 296 | +$7.15 | holding up |
| 15m fade, 1 min left | +$9.85 | 41 | -$26.41 | 35 | +$36.26 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$8.85 | 125 | +$2.25 | 130 | +$6.60 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$8.79 | 292 | +$1.97 | 296 | +$6.82 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.47 | 124 | +$1.79 | 129 | +$5.68 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.12 | 124 | +$1.67 | 129 | +$5.46 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$6.22 | 124 | +$2.28 | 129 | +$3.94 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$4.91 | 292 | +$0.98 | 296 | +$3.93 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$4.91 | 292 | +$0.98 | 296 | +$3.93 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.76 | 124 | +$1.58 | 129 | +$3.18 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.59 | 39 | +$3.63 | 37 | -$0.04 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.77 | 124 | +$1.75 | 129 | +$1.02 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.18 | 124 | +$0.07 | 129 | +$2.11 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.18 | 124 | +$0.07 | 129 | +$2.11 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$2.09 | 342 | +$2.53 | 313 | -$0.45 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$1.94 | 343 | +$1.34 | 316 | +$0.60 | holding up |
| JUMP, hold to end [No] | +$1.86 | 577 | +$0.29 | 595 | +$1.56 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$1.67 | 342 | +$2.07 | 313 | -$0.40 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.17 | 342 | +$1.67 | 313 | -$0.51 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.41 | 34 | +$1.19 | 28 | -$0.79 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$0.26 | 342 | +$0.91 | 313 | -$0.65 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | -$0.11 | 62 | +$0.67 | 67 | -$0.78 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.25 | 105 | +$0.02 | 117 | -$0.27 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.89 | 45 | -$0.81 | 38 | -$0.08 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.97 | 105 | -$0.52 | 117 | -$0.45 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.97 | 105 | -$0.52 | 117 | -$0.45 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$1.47 | 342 | +$0.42 | 313 | -$1.89 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.62 | 105 | -$1.19 | 117 | -$0.43 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.05 | 105 | -$1.76 | 117 | -$0.30 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$2.42 | 342 | +$1.31 | 313 | -$3.73 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$2.42 | 342 | +$1.31 | 313 | -$3.73 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.55 | 105 | -$2.17 | 117 | -$0.38 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.63 | 105 | -$1.20 | 117 | -$1.43 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$4.88 | 105 | -$1.61 | 117 | -$3.27 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$6.24 | 92 | -$2.97 | 96 | -$3.26 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| 5m underdog, 2 min left, 25-40c | -$8.80 | 110 | -$0.43 | 116 | -$8.37 | losing |
| JUMP, sell +50% / -50% [No] | -$10.45 | 575 | -$1.11 | 592 | -$9.34 | losing |
| stream copy: lock at 92%+ | -$15.32 | 1874 | -$23.31 | 1880 | +$7.99 | losing |
| JUMP, sell when bid beats model [No] | -$20.05 | 575 | -$4.49 | 592 | -$15.56 | losing |
| 15m momentum, 11 min left | -$20.71 | 470 | +$0.21 | 472 | -$20.92 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$24.52 | 95 | -$27.18 | 84 | +$2.66 | losing |
| stream copy: 92%+ or call at 1:00 | -$28.22 | 2195 | -$38.78 | 2212 | +$10.56 | losing |
| JUMP, sell when bid beats model [Up] | -$31.08 | 547 | -$29.31 | 582 | -$1.77 | losing |
| JUMP, sell when bid beats model [Both] | -$37.78 | 1001 | -$24.15 | 1063 | -$13.64 | losing |
| JUMP, sell +50% / -50% [Both] | -$40.06 | 1001 | -$21.57 | 1063 | -$18.50 | losing |
| JUMP, sell +50% / -50% [Up] | -$43.36 | 547 | -$30.52 | 582 | -$12.84 | losing |
| JUMP, hold to end [Both] | -$48.25 | 1006 | -$24.27 | 1067 | -$23.98 | losing |
| JUMP, hold to end [Up] | -$52.80 | 551 | -$37.44 | 584 | -$15.36 | losing |
| JUMP any second, sell when bid beats model [Up] | -$110.51 | 1464 | -$90.21 | 1474 | -$20.30 | losing |
| JUMP any second, sell when bid beats model [No] | -$113.27 | 1464 | -$47.26 | 1426 | -$66.00 | losing |
| JUMP any second, sell when bid beats model [Both] | -$133.07 | 2097 | -$88.61 | 2116 | -$44.46 | losing |
| 5m buy the 15c dip, sell +10% | -$691.77 | 1736 | -$317.15 | 1761 | -$374.62 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 831 | 543 | +$25.30 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 619 | 409 | +$5.34 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 820 | 539 | +$23.71 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 611 | 409 | +$11.33 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 763 | 530 | +$47.14 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 573 | 402 | +$27.86 | -$14.90 | -$1.62 |
