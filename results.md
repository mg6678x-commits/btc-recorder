# Paper results

Updated 2026-12-31 21:16 UTC. 6809 windows traded. No real money.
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
| 5m, 4 min left, 60-75c, 04-08 UTC | 312 | 213 | +$2.51 | 205 | -$4.07 |  | +$18.86 | +$17.75 |
| 5m underdog, 2 min left, 25-40c | 390 | 118 | -$4.27 | 253 | -$26.97 |  | -$24.73 | -$1.65 |
| 5m volatility gap 3 sigma, 4 min left | 115 | 107 | +$5.23 | 91 | +$3.40 |  | +$23.85 | +$27.97 |
| 15m momentum, 11 min left | 1268 | 782 | +$6.17 | 1075 | -$13.33 |  | +$9.12 | -$23.56 |
| 15m fade, 1 min left | 115 | 48 | +$4.30 | 85 | +$6.71 |  | -$35.62 | -$69.33 |
| 15m BTC-only model, 2 min left, 12c edge | 275 | 73 | -$4.63 | 197 | -$35.59 |  | +$10.19 | +$0.74 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 588 | 519 | +$18.02 | 470 | +$11.02 |  | +$71.48 | +$88.23 |
| 5m buy the 15c dip, sell +10% | 4659 | 3383 | -$501.11 | 3998 | -$800.91 |  | -$1434.64 | -$2168.26 |
| JUMP, sell when bid beats model [Up] | 1805 | 1241 | -$32.93 | 1293 | -$37.59 | -$111.58 | -$113.82 | -$140.91 |
| JUMP, sell when bid beats model [No] | 1791 | 1134 | +$4.04 | 1326 | -$12.81 | +$38.55 | +$13.93 | +$41.07 |
| JUMP, sell when bid beats model [Both] | 3122 | 2094 | -$25.42 | 2360 | -$38.03 | -$53.22 | -$74.04 | -$98.23 |
| JUMP, sell +50% / -50% [Up] | 1805 | 1294 | -$31.91 | 1293 | -$53.43 | -$111.60 | -$67.31 | -$123.77 |
| JUMP, sell +50% / -50% [No] | 1791 | 1308 | -$8.29 | 1326 | -$10.02 | +$13.64 | -$0.61 | -$11.03 |
| JUMP, sell +50% / -50% [Both] | 3122 | 2294 | -$27.32 | 2360 | -$49.26 | -$64.15 | -$24.17 | -$106.02 |
| JUMP, hold to end [Up] | 1815 | 1420 | -$62.74 | 1302 | -$66.81 | -$196.69 | -$238.74 | -$277.60 |
| JUMP, hold to end [No] | 1804 | 1445 | +$1.27 | 1332 | +$1.22 | +$54.43 | +$50.79 | +$7.73 |
| JUMP, hold to end [Both] | 3140 | 2520 | -$54.38 | 2373 | -$63.62 | -$137.45 | -$161.63 | -$255.81 |
| JUMP any second, sell when bid beats model [Up] | 3357 | 1840 | -$67.63 | 3341 | -$143.46 | -$69.47 | -$154.71 | -$244.93 |
| JUMP any second, sell when bid beats model [No] | 3305 | 1543 | -$37.22 | 3283 | -$115.65 | -$34.69 | -$80.48 | -$68.59 |
| JUMP any second, sell when bid beats model [Both] | 4825 | 2654 | -$65.36 | 4805 | -$156.41 | -$49.11 | -$210.88 | -$229.67 |
| stream copy: lock at 92%+ | 4311 | 3994 | -$11.60 | 4286 | -$18.38 |  | -$63.17 | -$55.12 |
| stream copy: 92%+ or call at 1:00 | 5079 | 4533 | -$34.42 | 5033 | -$30.69 |  | -$102.83 | -$150.63 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 926 | 871 | +$6.94 | 745 | +$6.23 |  | +$18.97 | +$31.67 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 921 | 648 | +$0.44 | 741 | -$1.89 |  | -$1.90 | +$2.95 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 921 | 755 | +$4.06 | 741 | -$0.29 |  | +$12.48 | +$16.58 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 921 | 860 | +$4.11 | 741 | +$3.92 |  | +$2.46 | +$16.89 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 921 | 777 | +$8.57 | 741 | +$3.65 |  | +$27.81 | +$38.73 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 921 | 832 | +$8.00 | 741 | +$2.40 |  | +$21.82 | +$36.45 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 921 | 865 | +$6.40 | 741 | +$5.45 |  | +$14.95 | +$28.94 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 921 | 648 | +$0.40 | 741 | -$1.89 |  | -$2.07 | +$2.79 |
| SL 5m, 3 min left, fav 90-97c, no stop | 757 | 716 | +$12.42 | 663 | +$11.42 |  | +$49.38 | +$58.32 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 752 | 531 | +$5.72 | 660 | +$4.92 |  | +$16.67 | +$23.18 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 752 | 626 | +$10.90 | 660 | +$7.69 |  | +$34.52 | +$49.71 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 752 | 705 | +$10.41 | 660 | +$10.73 |  | +$40.10 | +$48.50 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 752 | 616 | +$11.20 | 660 | +$9.01 |  | +$39.57 | +$51.73 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 752 | 671 | +$9.99 | 660 | +$8.43 |  | +$32.90 | +$46.54 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 752 | 709 | +$11.84 | 660 | +$10.63 |  | +$45.05 | +$55.33 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 752 | 531 | +$5.72 | 660 | +$4.92 |  | +$16.67 | +$23.18 |
| SL 15m, 3 min left, fav 90-97c, no stop | 289 | 267 | -$2.71 | 249 | -$2.88 |  | -$19.66 | -$15.08 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 287 | 189 | -$2.14 | 248 | -$1.09 |  | -$7.92 | -$9.92 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 287 | 223 | -$2.63 | 248 | -$2.70 |  | -$10.06 | -$15.50 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 287 | 262 | -$1.07 | 248 | -$1.06 |  | -$11.38 | -$7.23 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 287 | 218 | -$5.47 | 248 | -$5.51 |  | -$25.60 | -$29.45 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 287 | 245 | -$2.86 | 248 | -$2.60 |  | -$14.66 | -$16.70 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 287 | 264 | -$1.55 | 248 | -$2.01 |  | -$14.75 | -$9.40 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 287 | 189 | -$2.14 | 248 | -$1.09 |  | -$7.92 | -$9.92 |
| SL 15m, 5 min left, fav 90-97c, no stop | 310 | 300 | +$11.03 | 284 | +$10.74 |  | +$46.73 | +$53.67 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 308 | 220 | +$4.01 | 282 | +$3.02 |  | +$10.29 | +$16.28 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 308 | 261 | +$6.06 | 282 | +$5.50 |  | +$20.02 | +$29.76 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 308 | 293 | +$9.14 | 282 | +$8.54 |  | +$34.24 | +$43.81 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 308 | 245 | +$3.32 | 282 | +$3.08 |  | +$5.94 | +$13.68 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 308 | 280 | +$7.93 | 282 | +$7.25 |  | +$27.35 | +$37.20 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 308 | 293 | +$9.40 | 282 | +$8.40 |  | +$35.45 | +$45.10 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 308 | 220 | +$4.01 | 282 | +$3.02 |  | +$10.29 | +$16.28 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 9948 | 4848 | -$874.39 |
| rest: favorite 70-90c | 5371 | 3811 | -$285.86 |
| rest: 3c under model | 9730 | 4629 | -$914.07 |
| rest: 15m at best bid | 3406 | 1702 | -$176.64 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 41800 | $202590.60 | -$15840.60 | 173900 | 102c |
| pair bot: bid and 2c under | 69588 | $344759.00 | -$26509.00 | 301280 | 103c |
| pair bot: tight balance | 34423 | $173768.40 | -$12648.40 | 152810 | 104c |
| pair bot: all window, no balancing | 218991 | $944926.00 | -$88866.00 | 829830 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 22 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$11.42 | 328 | +$10.12 | 335 | +$1.30 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$11.02 | 250 | +$9.19 | 220 | +$1.83 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$10.74 | 143 | +$2.29 | 141 | +$8.45 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$10.73 | 326 | +$9.92 | 334 | +$0.81 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$10.63 | 326 | +$9.60 | 334 | +$1.03 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$9.01 | 326 | +$4.51 | 334 | +$4.50 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$8.54 | 142 | +$2.31 | 140 | +$6.22 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.43 | 326 | +$6.48 | 334 | +$1.96 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$8.40 | 142 | +$1.82 | 140 | +$6.58 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$7.69 | 326 | +$3.66 | 334 | +$4.03 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$7.25 | 142 | +$2.76 | 140 | +$4.49 | holding up |
| 15m fade, 1 min left | +$6.71 | 47 | -$27.04 | 38 | +$33.75 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$6.23 | 395 | +$0.38 | 350 | +$5.84 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$5.50 | 142 | +$2.01 | 140 | +$3.49 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.45 | 393 | +$0.65 | 348 | +$4.81 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$4.92 | 326 | +$1.85 | 334 | +$3.07 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$4.92 | 326 | +$1.85 | 334 | +$3.07 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$3.92 | 393 | -$0.65 | 348 | +$4.58 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.65 | 393 | +$2.24 | 348 | +$1.41 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.40 | 43 | +$3.09 | 48 | +$0.31 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$3.08 | 142 | +$2.17 | 140 | +$0.90 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$3.02 | 142 | +$0.63 | 140 | +$2.39 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$3.02 | 142 | +$0.63 | 140 | +$2.39 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.40 | 393 | +$0.94 | 348 | +$1.47 | holding up |
| JUMP, hold to end [No] | +$1.22 | 660 | -$0.11 | 672 | +$1.33 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.29 | 393 | +$0.17 | 348 | -$0.45 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$1.04 | 70 | +$0.33 | 73 | -$1.37 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$1.06 | 121 | -$0.87 | 127 | -$0.20 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$1.09 | 121 | -$0.18 | 127 | -$0.91 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$1.09 | 121 | -$0.18 | 127 | -$0.91 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.26 | 53 | -$1.15 | 39 | -$0.10 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$1.83 | 35 | +$1.31 | 37 | -$3.14 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$1.89 | 393 | +$1.22 | 348 | -$3.11 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$1.89 | 393 | +$1.22 | 348 | -$3.11 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.01 | 121 | -$2.15 | 127 | +$0.13 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.60 | 121 | -$2.00 | 127 | -$0.60 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.70 | 121 | -$1.23 | 127 | -$1.47 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.88 | 121 | -$3.13 | 128 | +$0.25 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.07 | 106 | -$3.65 | 99 | -$0.41 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.51 | 121 | -$1.74 | 127 | -$3.77 | losing |
| near close underdog 5m | -$9.59 | 6 | -$6.40 | 3 | -$3.20 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$10.02 | 657 | -$4.80 | 669 | -$5.22 | losing |
| JUMP, sell when bid beats model [No] | -$12.81 | 657 | -$8.86 | 669 | -$3.95 | losing |
| 15m momentum, 11 min left | -$13.33 | 542 | -$6.30 | 533 | -$7.03 | losing |
| stream copy: lock at 92%+ | -$18.38 | 2138 | -$20.39 | 2148 | +$2.01 | losing |
| 5m underdog, 2 min left, 25-40c | -$26.97 | 132 | -$3.09 | 121 | -$23.88 | losing |
| stream copy: 92%+ or call at 1:00 | -$30.69 | 2497 | -$29.11 | 2536 | -$1.58 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$35.59 | 105 | -$26.15 | 92 | -$9.44 | losing |
| JUMP, sell when bid beats model [Up] | -$37.59 | 610 | -$28.13 | 683 | -$9.46 | losing |
| JUMP, sell when bid beats model [Both] | -$38.03 | 1135 | -$25.86 | 1225 | -$12.17 | losing |
| JUMP, sell +50% / -50% [Both] | -$49.26 | 1135 | -$23.04 | 1225 | -$26.22 | losing |
| JUMP, sell +50% / -50% [Up] | -$53.43 | 610 | -$29.05 | 683 | -$24.38 | losing |
| JUMP, hold to end [Both] | -$63.62 | 1141 | -$28.54 | 1232 | -$35.08 | losing |
| JUMP, hold to end [Up] | -$66.81 | 614 | -$42.21 | 688 | -$24.59 | losing |
| JUMP any second, sell when bid beats model [No] | -$115.65 | 1658 | -$52.73 | 1625 | -$62.91 | losing |
| JUMP any second, sell when bid beats model [Up] | -$143.46 | 1669 | -$83.83 | 1672 | -$59.63 | losing |
| JUMP any second, sell when bid beats model [Both] | -$156.41 | 2388 | -$89.48 | 2417 | -$66.93 | losing |
| 5m buy the 15c dip, sell +10% | -$800.91 | 1974 | -$352.69 | 2024 | -$448.22 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 947 | 616 | +$17.62 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 704 | 460 | -$13.62 | -$35.57 | -$13.95 |
| COMBO + pause underdog 1h after 6 losses | simple | 934 | 611 | +$15.67 | -$22.14 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 696 | 460 | -$7.63 | -$36.12 | -$7.97 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 872 | 602 | +$41.22 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 653 | 453 | +$14.15 | -$19.01 | -$1.62 |
