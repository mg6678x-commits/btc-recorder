# Paper results

Updated 2026-12-30 19:03 UTC. 6389 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 160 | 146 | -$1.62 | 135 | -$1.85 |  | -$6.41 | -$8.44 |
| 15m, 3 min left, 90-95c, BTC $50+ | 108 | 99 | -$0.84 | 88 | -$1.63 |  | -$1.28 | -$4.70 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 92 | 83 | +$1.71 | 69 | -$0.99 |  | +$3.56 | +$6.22 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 296 | 200 | -$0.41 | 198 | -$6.10 |  | +$13.02 | +$4.44 |
| 5m underdog, 2 min left, 25-40c | 369 | 112 | -$1.39 | 241 | -$17.13 |  | -$18.08 | +$6.02 |
| 5m volatility gap 3 sigma, 4 min left | 106 | 99 | +$5.07 | 84 | +$3.47 |  | +$25.05 | +$27.35 |
| 15m momentum, 11 min left | 1196 | 732 | +$2.12 | 1011 | -$20.95 |  | -$3.12 | -$47.15 |
| 15m fade, 1 min left | 109 | 44 | +$4.42 | 82 | +$7.25 |  | -$34.39 | -$68.10 |
| 15m BTC-only model, 2 min left, 12c edge | 261 | 71 | +$6.31 | 190 | -$29.51 |  | +$20.85 | +$11.40 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 550 | 485 | +$16.82 | 441 | +$10.59 |  | +$66.41 | +$82.69 |
| 5m buy the 15c dip, sell +10% | 4376 | 3177 | -$482.24 | 3749 | -$753.25 |  | -$1381.12 | -$2085.24 |
| JUMP, sell when bid beats model [Up] | 1693 | 1166 | -$26.88 | 1208 | -$31.31 | -$84.97 | -$88.67 | -$112.73 |
| JUMP, sell when bid beats model [No] | 1680 | 1057 | -$1.95 | 1246 | -$21.85 | +$24.74 | +$2.34 | +$15.75 |
| JUMP, sell when bid beats model [Both] | 2927 | 1961 | -$25.46 | 2209 | -$39.78 | -$45.29 | -$69.44 | -$95.12 |
| JUMP, sell +50% / -50% [Up] | 1693 | 1214 | -$27.01 | 1208 | -$45.84 | -$92.52 | -$48.98 | -$100.36 |
| JUMP, sell +50% / -50% [No] | 1680 | 1222 | -$13.60 | 1246 | -$16.77 | -$3.13 | -$16.80 | -$34.62 |
| JUMP, sell +50% / -50% [Both] | 2927 | 2148 | -$28.11 | 2209 | -$46.75 | -$67.37 | -$15.09 | -$109.97 |
| JUMP, hold to end [Up] | 1701 | 1332 | -$55.07 | 1215 | -$58.13 | -$167.29 | -$205.99 | -$238.64 |
| JUMP, hold to end [No] | 1691 | 1352 | -$3.10 | 1251 | -$0.90 | +$43.74 | +$44.32 | -$12.94 |
| JUMP, hold to end [Both] | 2942 | 2363 | -$49.50 | 2219 | -$55.17 | -$115.76 | -$137.92 | -$231.80 |
| JUMP any second, sell when bid beats model [Up] | 3156 | 1730 | -$57.89 | 3141 | -$127.44 | -$62.26 | -$124.67 | -$196.48 |
| JUMP any second, sell when bid beats model [No] | 3101 | 1435 | -$42.65 | 3082 | -$115.17 | -$38.37 | -$92.20 | -$96.14 |
| JUMP any second, sell when bid beats model [Both] | 4525 | 2483 | -$61.55 | 4508 | -$146.18 | -$51.08 | -$196.53 | -$210.62 |
| stream copy: lock at 92%+ | 4039 | 3743 | -$8.93 | 4014 | -$14.73 |  | -$41.80 | -$41.23 |
| stream copy: 92%+ or call at 1:00 | 4765 | 4253 | -$32.30 | 4719 | -$29.88 |  | -$86.57 | -$140.37 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 875 | 822 | +$5.26 | 702 | +$4.02 |  | +$12.07 | +$23.39 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 870 | 611 | +$0.35 | 698 | -$1.85 |  | -$2.95 | +$2.04 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 870 | 711 | +$3.05 | 698 | -$1.22 |  | +$9.56 | +$11.82 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 870 | 812 | +$3.37 | 698 | +$2.34 |  | -$1.29 | +$13.37 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 870 | 734 | +$7.93 | 698 | +$2.87 |  | +$27.18 | +$35.93 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 870 | 787 | +$8.27 | 698 | +$3.07 |  | +$22.59 | +$37.72 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 870 | 816 | +$4.72 | 698 | +$3.24 |  | +$8.04 | +$20.67 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 870 | 611 | +$0.32 | 698 | -$1.85 |  | -$3.12 | +$1.87 |
| SL 5m, 3 min left, fav 90-97c, no stop | 713 | 677 | +$14.65 | 624 | +$14.16 |  | +$61.02 | +$69.96 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 708 | 500 | +$5.40 | 621 | +$5.47 |  | +$15.70 | +$22.30 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 708 | 591 | +$10.89 | 621 | +$8.19 |  | +$34.70 | +$49.97 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 708 | 666 | +$12.23 | 621 | +$13.16 |  | +$49.72 | +$58.07 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 708 | 580 | +$10.73 | 621 | +$9.45 |  | +$38.49 | +$49.92 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 708 | 633 | +$10.81 | 621 | +$9.89 |  | +$36.85 | +$50.92 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 708 | 670 | +$13.85 | 621 | +$13.23 |  | +$55.55 | +$65.83 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 708 | 500 | +$5.40 | 621 | +$5.47 |  | +$15.70 | +$22.30 |
| SL 15m, 3 min left, fav 90-97c, no stop | 270 | 248 | -$4.12 | 234 | -$4.05 |  | -$26.72 | -$22.15 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 269 | 177 | -$1.46 | 234 | -$0.76 |  | -$6.29 | -$6.72 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 269 | 210 | -$1.97 | 234 | -$2.67 |  | -$8.98 | -$12.49 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 269 | 245 | -$2.00 | 234 | -$1.73 |  | -$15.75 | -$11.82 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 269 | 205 | -$5.00 | 234 | -$5.18 |  | -$24.02 | -$27.18 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 269 | 229 | -$3.33 | 234 | -$2.80 |  | -$15.91 | -$18.90 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 269 | 246 | -$2.90 | 234 | -$3.11 |  | -$21.50 | -$16.15 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 269 | 177 | -$1.46 | 234 | -$0.76 |  | -$6.29 | -$6.72 |
| SL 15m, 5 min left, fav 90-97c, no stop | 296 | 287 | +$11.09 | 272 | +$9.93 |  | +$47.70 | +$54.02 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 294 | 208 | +$3.38 | 270 | +$2.42 |  | +$7.99 | +$13.25 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 294 | 249 | +$5.71 | 270 | +$5.06 |  | +$18.57 | +$28.15 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 294 | 280 | +$8.97 | 270 | +$7.73 |  | +$34.05 | +$42.99 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 294 | 233 | +$2.90 | 270 | +$2.54 |  | +$4.29 | +$11.74 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 294 | 267 | +$7.34 | 270 | +$6.44 |  | +$25.06 | +$34.30 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 294 | 280 | +$9.21 | 270 | +$7.60 |  | +$35.15 | +$44.18 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 294 | 208 | +$3.38 | 270 | +$2.42 |  | +$7.99 | +$13.25 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 9335 | 4550 | -$812.70 |
| rest: favorite 70-90c | 5039 | 3573 | -$271.15 |
| rest: 3c under model | 9131 | 4345 | -$842.19 |
| rest: 15m at best bid | 3196 | 1597 | -$166.47 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 39265 | $190351.50 | -$14701.50 | 163490 | 102c |
| pair bot: bid and 2c under | 65480 | $324365.40 | -$24605.40 | 283640 | 103c |
| pair bot: tight balance | 32331 | $163168.00 | -$11718.00 | 143580 | 104c |
| pair bot: all window, no balancing | 205567 | $887371.40 | -$82341.40 | 780250 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 20 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$14.16 | 314 | +$8.94 | 310 | +$5.23 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$13.23 | 312 | +$8.42 | 309 | +$4.81 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$13.16 | 312 | +$8.74 | 309 | +$4.42 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$10.59 | 238 | +$8.54 | 203 | +$2.05 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$9.93 | 134 | +$2.73 | 138 | +$7.20 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$9.89 | 312 | +$5.30 | 309 | +$4.59 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$9.45 | 312 | +$3.33 | 309 | +$6.11 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$8.19 | 312 | +$2.48 | 309 | +$5.71 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.73 | 133 | +$2.27 | 137 | +$5.46 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.60 | 133 | +$2.14 | 137 | +$5.46 | holding up |
| 15m fade, 1 min left | +$7.25 | 44 | -$27.05 | 38 | +$34.29 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$6.44 | 133 | +$2.76 | 137 | +$3.68 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$5.47 | 312 | +$0.87 | 309 | +$4.60 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$5.47 | 312 | +$0.87 | 309 | +$4.60 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$5.06 | 133 | +$2.06 | 137 | +$3.00 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$4.02 | 373 | +$0.66 | 329 | +$3.35 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.47 | 40 | +$3.76 | 44 | -$0.28 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.24 | 372 | +$1.00 | 326 | +$2.25 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.07 | 372 | +$1.66 | 326 | +$1.41 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$2.87 | 372 | +$3.55 | 326 | -$0.69 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.54 | 133 | +$2.23 | 137 | +$0.32 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.42 | 133 | +$0.39 | 137 | +$2.02 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.42 | 133 | +$0.39 | 137 | +$2.02 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$2.34 | 372 | -$0.30 | 326 | +$2.64 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.76 | 115 | -$0.27 | 119 | -$0.49 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.76 | 115 | -$0.27 | 119 | -$0.49 | losing |
| JUMP, hold to end [No] | -$0.90 | 622 | -$0.42 | 629 | -$0.48 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.99 | 34 | +$1.19 | 35 | -$2.19 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$1.22 | 372 | +$1.05 | 326 | -$2.28 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.63 | 51 | -$1.35 | 37 | -$0.28 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$1.73 | 115 | -$0.34 | 119 | -$1.39 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$1.85 | 68 | +$0.13 | 67 | -$1.98 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$1.85 | 372 | +$1.59 | 326 | -$3.44 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$1.85 | 372 | +$1.59 | 326 | -$3.44 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.67 | 115 | -$1.27 | 119 | -$1.40 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.80 | 115 | -$1.96 | 119 | -$0.83 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$3.11 | 115 | -$1.55 | 119 | -$1.56 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$4.05 | 115 | -$2.53 | 119 | -$1.52 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.18 | 115 | -$1.68 | 119 | -$3.50 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$6.10 | 106 | -$3.65 | 92 | -$2.45 | losing |
| near close underdog 5m | -$9.59 | 6 | -$6.40 | 3 | -$3.20 | unproven: under 30 trades |
| stream copy: lock at 92%+ | -$14.73 | 2006 | -$19.91 | 2008 | +$5.17 | losing |
| JUMP, sell +50% / -50% [No] | -$16.77 | 620 | -$2.75 | 626 | -$14.03 | losing |
| 5m underdog, 2 min left, 25-40c | -$17.13 | 120 | +$3.78 | 121 | -$20.91 | losing |
| 15m momentum, 11 min left | -$20.95 | 508 | -$8.47 | 503 | -$12.48 | losing |
| JUMP, sell when bid beats model [No] | -$21.85 | 620 | -$5.00 | 626 | -$16.85 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$29.51 | 98 | -$28.23 | 92 | -$1.28 | losing |
| stream copy: 92%+ or call at 1:00 | -$29.88 | 2346 | -$34.02 | 2373 | +$4.14 | losing |
| JUMP, sell when bid beats model [Up] | -$31.31 | 583 | -$29.61 | 625 | -$1.70 | losing |
| JUMP, sell when bid beats model [Both] | -$39.78 | 1075 | -$24.09 | 1134 | -$15.69 | losing |
| JUMP, sell +50% / -50% [Up] | -$45.84 | 583 | -$30.03 | 625 | -$15.81 | losing |
| JUMP, sell +50% / -50% [Both] | -$46.75 | 1075 | -$21.76 | 1134 | -$24.99 | losing |
| JUMP, hold to end [Both] | -$55.17 | 1080 | -$27.11 | 1139 | -$28.06 | losing |
| JUMP, hold to end [Up] | -$58.13 | 587 | -$41.23 | 628 | -$16.90 | losing |
| JUMP any second, sell when bid beats model [No] | -$115.17 | 1562 | -$47.45 | 1520 | -$67.72 | losing |
| JUMP any second, sell when bid beats model [Up] | -$127.44 | 1565 | -$86.67 | 1576 | -$40.77 | losing |
| JUMP any second, sell when bid beats model [Both] | -$146.18 | 2243 | -$85.08 | 2265 | -$61.10 | losing |
| 5m buy the 15c dip, sell +10% | -$753.25 | 1858 | -$339.34 | 1891 | -$413.91 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 889 | 577 | +$19.46 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 664 | 435 | -$4.05 | -$26.50 | -$4.88 |
| COMBO + pause underdog 1h after 6 losses | simple | 877 | 573 | +$18.88 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 656 | 435 | +$1.93 | -$27.06 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 819 | 564 | +$41.43 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 616 | 428 | +$20.56 | -$14.90 | -$1.62 |
