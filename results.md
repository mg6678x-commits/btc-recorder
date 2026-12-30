# Paper results

Updated 2026-12-30 15:01 UTC. 6325 windows traded. No real money.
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
| 5m underdog, 2 min left, 25-40c | 367 | 111 | -$2.21 | 241 | -$17.13 |  | -$17.89 | +$6.21 |
| 5m volatility gap 3 sigma, 4 min left | 105 | 98 | +$4.97 | 83 | +$3.36 |  | +$24.86 | +$26.86 |
| 15m momentum, 11 min left | 1182 | 723 | -$0.53 | 999 | -$22.68 |  | -$10.75 | -$52.75 |
| 15m fade, 1 min left | 109 | 44 | +$4.42 | 82 | +$7.25 |  | -$34.39 | -$68.10 |
| 15m BTC-only model, 2 min left, 12c edge | 260 | 71 | +$7.33 | 189 | -$28.44 |  | +$22.89 | +$13.44 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 545 | 481 | +$17.01 | 437 | +$10.00 |  | +$67.86 | +$83.73 |
| 5m buy the 15c dip, sell +10% | 4331 | 3141 | -$481.40 | 3708 | -$743.41 |  | -$1378.14 | -$2079.66 |
| JUMP, sell when bid beats model [Up] | 1680 | 1160 | -$24.74 | 1200 | -$30.29 | -$79.68 | -$84.34 | -$105.55 |
| JUMP, sell when bid beats model [No] | 1660 | 1044 | -$2.17 | 1232 | -$21.12 | +$21.07 | +$2.66 | +$14.64 |
| JUMP, sell when bid beats model [Both] | 2900 | 1947 | -$22.99 | 2188 | -$37.98 | -$39.95 | -$64.13 | -$85.47 |
| JUMP, sell +50% / -50% [Up] | 1680 | 1207 | -$25.22 | 1200 | -$43.92 | -$87.56 | -$44.28 | -$91.46 |
| JUMP, sell +50% / -50% [No] | 1660 | 1207 | -$13.92 | 1232 | -$16.46 | -$6.38 | -$16.66 | -$35.41 |
| JUMP, sell +50% / -50% [Both] | 2900 | 2131 | -$26.28 | 2188 | -$44.47 | -$62.53 | -$11.29 | -$100.32 |
| JUMP, hold to end [Up] | 1688 | 1324 | -$52.29 | 1207 | -$54.86 | -$158.64 | -$199.70 | -$225.78 |
| JUMP, hold to end [No] | 1671 | 1334 | -$5.66 | 1237 | -$3.44 | +$38.54 | +$36.20 | -$25.06 |
| JUMP, hold to end [Both] | 2915 | 2342 | -$49.26 | 2198 | -$54.41 | -$110.16 | -$135.97 | -$229.47 |
| JUMP any second, sell when bid beats model [Up] | 3125 | 1718 | -$53.24 | 3110 | -$122.21 | -$55.55 | -$119.30 | -$188.84 |
| JUMP any second, sell when bid beats model [No] | 3066 | 1415 | -$47.16 | 3047 | -$117.94 | -$43.83 | -$97.81 | -$106.23 |
| JUMP any second, sell when bid beats model [Both] | 4479 | 2459 | -$60.50 | 4462 | -$144.64 | -$47.93 | -$194.30 | -$208.74 |
| stream copy: lock at 92%+ | 3998 | 3703 | -$11.01 | 3973 | -$16.76 |  | -$50.26 | -$51.42 |
| stream copy: 92%+ or call at 1:00 | 4717 | 4206 | -$38.33 | 4671 | -$35.88 |  | -$114.36 | -$170.28 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 864 | 811 | +$4.55 | 695 | +$3.59 |  | +$8.56 | +$19.88 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 859 | 605 | +$0.86 | 691 | -$1.44 |  | -$1.30 | +$4.58 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 859 | 703 | +$3.45 | 691 | -$1.16 |  | +$11.75 | +$14.00 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 859 | 801 | +$2.67 | 691 | +$1.91 |  | -$4.80 | +$9.86 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 859 | 724 | +$7.55 | 691 | +$2.44 |  | +$25.32 | +$34.07 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 859 | 776 | +$7.57 | 691 | +$2.64 |  | +$19.30 | +$34.21 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 859 | 805 | +$4.02 | 691 | +$2.81 |  | +$4.53 | +$17.16 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 859 | 605 | +$0.83 | 691 | -$1.44 |  | -$1.46 | +$4.42 |
| SL 5m, 3 min left, fav 90-97c, no stop | 708 | 672 | +$14.29 | 619 | +$13.76 |  | +$59.22 | +$68.15 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 703 | 498 | +$5.62 | 616 | +$5.26 |  | +$16.30 | +$23.54 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 703 | 587 | +$10.80 | 616 | +$8.12 |  | +$34.40 | +$49.67 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 703 | 662 | +$12.61 | 616 | +$13.50 |  | +$52.41 | +$60.08 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 703 | 576 | +$10.69 | 616 | +$9.42 |  | +$38.27 | +$49.82 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 703 | 629 | +$10.97 | 616 | +$10.14 |  | +$37.04 | +$51.83 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 703 | 665 | +$13.49 | 616 | +$12.83 |  | +$53.75 | +$64.03 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 703 | 498 | +$5.62 | 616 | +$5.26 |  | +$16.30 | +$23.54 |
| SL 15m, 3 min left, fav 90-97c, no stop | 268 | 246 | -$4.21 | 232 | -$4.14 |  | -$27.03 | -$22.61 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 267 | 176 | -$1.38 | 232 | -$0.67 |  | -$5.99 | -$6.29 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 267 | 208 | -$2.06 | 232 | -$2.76 |  | -$9.29 | -$12.96 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 267 | 243 | -$2.09 | 232 | -$1.82 |  | -$16.06 | -$12.28 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 267 | 203 | -$5.09 | 232 | -$5.27 |  | -$24.33 | -$27.65 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 267 | 227 | -$3.42 | 232 | -$2.89 |  | -$16.22 | -$19.37 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 267 | 244 | -$2.99 | 232 | -$3.20 |  | -$21.81 | -$16.62 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 267 | 176 | -$1.38 | 232 | -$0.67 |  | -$5.99 | -$6.29 |
| SL 15m, 5 min left, fav 90-97c, no stop | 294 | 285 | +$10.99 | 270 | +$9.84 |  | +$47.24 | +$53.55 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 292 | 207 | +$3.47 | 268 | +$2.47 |  | +$8.60 | +$13.74 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 292 | 248 | +$5.89 | 268 | +$5.26 |  | +$19.61 | +$29.07 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 292 | 278 | +$8.88 | 268 | +$7.64 |  | +$33.58 | +$42.53 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 292 | 232 | +$3.03 | 268 | +$2.74 |  | +$5.06 | +$12.39 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 292 | 265 | +$7.25 | 268 | +$6.35 |  | +$24.60 | +$33.84 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 292 | 278 | +$9.11 | 268 | +$7.51 |  | +$34.69 | +$43.71 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 292 | 207 | +$3.47 | 268 | +$2.47 |  | +$8.60 | +$13.74 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 9239 | 4502 | -$803.41 |
| rest: favorite 70-90c | 4983 | 3533 | -$268.52 |
| rest: 3c under model | 9038 | 4300 | -$831.91 |
| rest: 15m at best bid | 3164 | 1581 | -$164.76 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 38855 | $188286.80 | -$14516.80 | 161740 | 101c |
| pair bot: bid and 2c under | 64753 | $320637.50 | -$24327.50 | 280490 | 103c |
| pair bot: tight balance | 31990 | $161426.80 | -$11586.80 | 142050 | 104c |
| pair bot: all window, no balancing | 203309 | $877242.20 | -$81482.20 | 771370 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 20 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$13.76 | 312 | +$8.80 | 307 | +$4.97 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$13.50 | 310 | +$8.60 | 306 | +$4.90 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$12.83 | 310 | +$8.28 | 306 | +$4.55 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$10.14 | 310 | +$5.16 | 306 | +$4.98 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$10.00 | 237 | +$8.34 | 200 | +$1.66 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$9.84 | 132 | +$2.61 | 138 | +$7.23 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$9.42 | 310 | +$3.19 | 306 | +$6.23 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$8.12 | 310 | +$2.34 | 306 | +$5.79 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.64 | 131 | +$2.15 | 137 | +$5.49 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.51 | 131 | +$2.02 | 137 | +$5.49 | holding up |
| 15m fade, 1 min left | +$7.25 | 43 | -$27.09 | 39 | +$34.33 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$6.35 | 131 | +$2.64 | 137 | +$3.72 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$5.26 | 310 | +$0.73 | 306 | +$4.53 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$5.26 | 310 | +$0.73 | 306 | +$4.53 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$5.26 | 131 | +$1.94 | 137 | +$3.32 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$3.59 | 371 | +$0.40 | 324 | +$3.18 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.36 | 40 | +$3.76 | 43 | -$0.40 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.81 | 370 | +$0.74 | 321 | +$2.08 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.74 | 131 | +$2.11 | 137 | +$0.64 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.64 | 370 | +$1.40 | 321 | +$1.24 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.47 | 131 | +$0.27 | 137 | +$2.20 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.47 | 131 | +$0.27 | 137 | +$2.20 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$2.44 | 370 | +$3.29 | 321 | -$0.86 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$1.91 | 370 | -$0.56 | 321 | +$2.47 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.67 | 113 | -$0.43 | 119 | -$0.24 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.67 | 113 | -$0.43 | 119 | -$0.24 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.99 | 34 | +$1.19 | 35 | -$2.19 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$1.16 | 370 | +$0.80 | 321 | -$1.96 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$1.44 | 370 | +$1.33 | 321 | -$2.76 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$1.44 | 370 | +$1.33 | 321 | -$2.76 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.63 | 50 | -$1.47 | 38 | -$0.16 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$1.82 | 113 | -$0.50 | 119 | -$1.32 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$1.85 | 67 | +$0.01 | 68 | -$1.87 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.76 | 113 | -$1.43 | 119 | -$1.32 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.89 | 113 | -$2.13 | 119 | -$0.76 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$3.20 | 113 | -$1.71 | 119 | -$1.49 | losing |
| JUMP, hold to end [No] | -$3.44 | 615 | -$0.54 | 622 | -$2.91 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$4.14 | 113 | -$2.69 | 119 | -$1.44 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.27 | 113 | -$1.85 | 119 | -$3.42 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$6.10 | 103 | -$3.35 | 95 | -$2.75 | losing |
| near close underdog 5m | -$9.59 | 6 | -$6.40 | 3 | -$3.20 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$16.46 | 613 | -$2.59 | 619 | -$13.87 | losing |
| stream copy: lock at 92%+ | -$16.76 | 1988 | -$21.35 | 1985 | +$4.59 | losing |
| 5m underdog, 2 min left, 25-40c | -$17.13 | 118 | +$2.93 | 123 | -$20.06 | losing |
| JUMP, sell when bid beats model [No] | -$21.12 | 613 | -$3.96 | 619 | -$17.15 | losing |
| 15m momentum, 11 min left | -$22.68 | 500 | -$6.22 | 499 | -$16.46 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$28.44 | 97 | -$27.18 | 92 | -$1.27 | losing |
| JUMP, sell when bid beats model [Up] | -$30.29 | 578 | -$29.84 | 622 | -$0.45 | losing |
| stream copy: 92%+ or call at 1:00 | -$35.88 | 2322 | -$35.96 | 2349 | +$0.08 | losing |
| JUMP, sell when bid beats model [Both] | -$37.98 | 1064 | -$23.69 | 1124 | -$14.29 | losing |
| JUMP, sell +50% / -50% [Up] | -$43.92 | 578 | -$30.24 | 622 | -$13.68 | losing |
| JUMP, sell +50% / -50% [Both] | -$44.47 | 1064 | -$21.98 | 1124 | -$22.50 | losing |
| JUMP, hold to end [Both] | -$54.41 | 1069 | -$26.54 | 1129 | -$27.87 | losing |
| JUMP, hold to end [Up] | -$54.86 | 582 | -$40.95 | 625 | -$13.91 | losing |
| JUMP any second, sell when bid beats model [No] | -$117.94 | 1547 | -$47.02 | 1500 | -$70.92 | losing |
| JUMP any second, sell when bid beats model [Up] | -$122.21 | 1547 | -$86.83 | 1563 | -$35.38 | losing |
| JUMP any second, sell when bid beats model [Both] | -$144.64 | 2219 | -$85.26 | 2243 | -$59.38 | losing |
| 5m buy the 15c dip, sell +10% | -$743.41 | 1840 | -$334.54 | 1868 | -$408.87 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 882 | 572 | +$18.82 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 660 | 431 | -$4.65 | -$26.50 | -$4.88 |
| COMBO + pause underdog 1h after 6 losses | simple | 870 | 568 | +$18.24 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 652 | 431 | +$1.34 | -$27.06 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 812 | 559 | +$40.79 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 612 | 424 | +$19.97 | -$14.90 | -$1.62 |
