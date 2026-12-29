# Paper results

Updated 2026-12-29 14:49 UTC. 5937 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 151 | 139 | -$0.13 | 128 | -$0.20 |  | +$1.16 | -$0.84 |
| 15m, 3 min left, 90-95c, BTC $50+ | 101 | 93 | -$0.28 | 82 | -$0.98 |  | +$2.04 | -$1.87 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 83 | 76 | +$2.87 | 62 | +$0.41 |  | +$9.01 | +$12.30 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 282 | 191 | +$0.33 | 188 | -$6.24 |  | +$11.86 | +$4.92 |
| 5m underdog, 2 min left, 25-40c | 346 | 106 | +$2.87 | 226 | -$8.80 |  | -$13.69 | +$13.45 |
| 5m volatility gap 3 sigma, 4 min left | 98 | 92 | +$5.30 | 76 | +$3.59 |  | +$27.45 | +$28.72 |
| 15m momentum, 11 min left | 1113 | 679 | +$1.19 | 940 | -$22.69 |  | -$24.20 | -$49.12 |
| 15m fade, 1 min left | 103 | 42 | +$6.69 | 76 | +$9.85 |  | -$30.09 | -$60.86 |
| 15m BTC-only model, 2 min left, 12c edge | 244 | 67 | +$15.31 | 178 | -$23.45 |  | +$33.16 | +$24.72 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 512 | 456 | +$19.61 | 409 | +$12.90 |  | +$76.62 | +$96.25 |
| 5m buy the 15c dip, sell +10% | 4072 | 2958 | -$450.26 | 3479 | -$687.48 |  | -$1288.02 | -$1944.53 |
| JUMP, sell when bid beats model [Up] | 1575 | 1086 | -$27.40 | 1122 | -$32.81 | -$80.25 | -$99.88 | -$121.54 |
| JUMP, sell when bid beats model [No] | 1571 | 987 | -$4.88 | 1163 | -$20.18 | +$5.92 | -$4.41 | +$3.16 |
| JUMP, sell when bid beats model [Both] | 2729 | 1828 | -$27.36 | 2054 | -$40.26 | -$55.55 | -$73.47 | -$105.70 |
| JUMP, sell +50% / -50% [Up] | 1575 | 1132 | -$24.90 | 1122 | -$44.66 | -$81.52 | -$52.08 | -$92.50 |
| JUMP, sell +50% / -50% [No] | 1571 | 1145 | -$9.37 | 1163 | -$10.24 | -$7.17 | -$3.33 | -$19.37 |
| JUMP, sell +50% / -50% [Both] | 2729 | 2006 | -$24.47 | 2054 | -$41.77 | -$63.92 | -$5.50 | -$93.96 |
| JUMP, hold to end [Up] | 1581 | 1237 | -$55.22 | 1127 | -$55.02 | -$163.28 | -$225.13 | -$243.53 |
| JUMP, hold to end [No] | 1580 | 1263 | -$2.57 | 1167 | +$1.41 | +$36.24 | +$46.47 | -$7.84 |
| JUMP, hold to end [Both] | 2741 | 2200 | -$49.35 | 2062 | -$51.05 | -$118.47 | -$124.79 | -$227.84 |
| JUMP any second, sell when bid beats model [Up] | 2936 | 1611 | -$47.98 | 2923 | -$110.68 | -$53.24 | -$115.04 | -$174.44 |
| JUMP any second, sell when bid beats model [No] | 2890 | 1333 | -$42.91 | 2872 | -$112.95 | -$41.93 | -$93.33 | -$93.45 |
| JUMP any second, sell when bid beats model [Both] | 4205 | 2303 | -$55.32 | 4189 | -$131.25 | -$47.89 | -$175.84 | -$186.08 |
| stream copy: lock at 92%+ | 3760 | 3482 | -$10.33 | 3735 | -$15.46 |  | -$38.82 | -$46.39 |
| stream copy: 92%+ or call at 1:00 | 4427 | 3953 | -$32.00 | 4382 | -$28.95 |  | -$87.79 | -$137.17 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 822 | 771 | +$3.64 | 657 | +$1.86 |  | +$2.07 | +$15.50 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 817 | 576 | +$0.70 | 653 | -$2.36 |  | -$3.13 | +$4.10 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 817 | 668 | +$2.98 | 653 | -$1.55 |  | +$9.15 | +$11.98 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 817 | 761 | +$1.75 | 653 | +$0.18 |  | -$11.31 | +$5.43 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 817 | 689 | +$7.45 | 653 | +$2.01 |  | +$25.36 | +$33.90 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 817 | 738 | +$6.77 | 653 | +$1.59 |  | +$16.29 | +$30.52 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 817 | 765 | +$3.11 | 653 | +$1.09 |  | -$1.95 | +$12.78 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 817 | 576 | +$0.67 | 653 | -$2.36 |  | -$3.29 | +$3.94 |
| SL 5m, 3 min left, fav 90-97c, no stop | 667 | 632 | +$12.55 | 587 | +$12.60 |  | +$51.30 | +$59.52 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 663 | 469 | +$5.30 | 585 | +$4.73 |  | +$14.61 | +$21.66 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 663 | 556 | +$11.51 | 585 | +$8.61 |  | +$35.36 | +$52.60 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 663 | 623 | +$11.00 | 585 | +$12.45 |  | +$45.10 | +$52.05 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 663 | 544 | +$11.25 | 585 | +$9.84 |  | +$38.26 | +$52.25 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 663 | 595 | +$11.61 | 585 | +$10.88 |  | +$37.23 | +$54.05 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 663 | 626 | +$11.87 | 585 | +$11.78 |  | +$46.44 | +$55.99 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 663 | 469 | +$5.30 | 585 | +$4.73 |  | +$14.61 | +$21.66 |
| SL 15m, 3 min left, fav 90-97c, no stop | 255 | 235 | -$2.88 | 221 | -$2.64 |  | -$19.29 | -$15.83 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 254 | 166 | -$1.52 | 221 | -$0.77 |  | -$6.09 | -$6.93 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 254 | 198 | -$1.87 | 221 | -$2.33 |  | -$7.68 | -$11.83 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 254 | 232 | -$0.78 | 221 | -$0.34 |  | -$8.43 | -$5.61 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 254 | 193 | -$4.64 | 221 | -$4.66 |  | -$22.15 | -$25.17 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 254 | 217 | -$2.39 | 221 | -$1.82 |  | -$10.71 | -$14.02 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 254 | 233 | -$1.67 | 221 | -$1.71 |  | -$14.13 | -$9.90 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 254 | 166 | -$1.52 | 221 | -$0.77 |  | -$6.09 | -$6.93 |
| SL 15m, 5 min left, fav 90-97c, no stop | 275 | 266 | +$9.76 | 251 | +$8.65 |  | +$41.08 | +$47.40 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 273 | 193 | +$3.25 | 249 | +$2.12 |  | +$8.65 | +$12.98 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 273 | 230 | +$5.08 | 249 | +$4.56 |  | +$16.72 | +$25.10 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 273 | 260 | +$8.48 | 249 | +$7.27 |  | +$32.30 | +$40.60 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 273 | 216 | +$2.79 | 249 | +$2.57 |  | +$5.10 | +$11.36 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 273 | 247 | +$6.82 | 249 | +$6.02 |  | +$23.15 | +$31.75 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 273 | 260 | +$8.58 | 249 | +$6.92 |  | +$32.70 | +$41.09 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 273 | 193 | +$3.25 | 249 | +$2.12 |  | +$8.65 | +$12.98 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 8675 | 4229 | -$746.45 |
| rest: favorite 70-90c | 4688 | 3330 | -$243.84 |
| rest: 3c under model | 8490 | 4043 | -$778.77 |
| rest: 15m at best bid | 2970 | 1484 | -$152.32 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 36478 | $176829.10 | -$13699.10 | 151960 | 101c |
| pair bot: bid and 2c under | 60781 | $300965.80 | -$22925.80 | 263360 | 103c |
| pair bot: tight balance | 30026 | $151564.10 | -$10874.10 | 133400 | 104c |
| pair bot: all window, no balancing | 190766 | $822913.70 | -$76303.70 | 723820 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 19 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m early exit, 4 min left, 85-95c, stop 30c | +$12.90 | 220 | +$6.77 | 189 | +$6.13 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$12.60 | 293 | +$7.41 | 294 | +$5.19 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$12.45 | 291 | +$7.21 | 294 | +$5.24 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$11.78 | 291 | +$6.90 | 294 | +$4.89 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$10.88 | 291 | +$4.69 | 294 | +$6.19 | holding up |
| 15m fade, 1 min left | +$9.85 | 41 | -$26.41 | 35 | +$36.26 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$9.84 | 291 | +$2.76 | 294 | +$7.08 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$8.65 | 124 | +$2.21 | 127 | +$6.45 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$8.61 | 291 | +$1.87 | 294 | +$6.74 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.27 | 123 | +$1.74 | 126 | +$5.53 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$6.92 | 123 | +$1.62 | 126 | +$5.31 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$6.02 | 123 | +$2.23 | 126 | +$3.79 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$4.73 | 291 | +$0.88 | 294 | +$3.86 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$4.73 | 291 | +$0.88 | 294 | +$3.86 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.56 | 123 | +$1.53 | 126 | +$3.03 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.59 | 39 | +$3.63 | 37 | -$0.04 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.57 | 123 | +$1.70 | 126 | +$0.87 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.12 | 123 | +$0.17 | 126 | +$1.95 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.12 | 123 | +$0.17 | 126 | +$1.95 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$2.01 | 341 | +$2.49 | 312 | -$0.48 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$1.86 | 342 | +$1.29 | 315 | +$0.57 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$1.59 | 341 | +$2.02 | 312 | -$0.43 | watch: only one half is positive |
| JUMP, hold to end [No] | +$1.41 | 576 | +$0.24 | 591 | +$1.16 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.09 | 341 | +$1.63 | 312 | -$0.54 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.41 | 34 | +$1.19 | 28 | -$0.79 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$0.18 | 341 | +$0.86 | 312 | -$0.68 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | -$0.20 | 61 | +$0.60 | 67 | -$0.80 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.34 | 103 | -$0.11 | 118 | -$0.23 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.77 | 103 | -$0.65 | 118 | -$0.12 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.77 | 103 | -$0.65 | 118 | -$0.12 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.98 | 45 | -$0.81 | 37 | -$0.17 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$1.55 | 341 | +$0.37 | 312 | -$1.92 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.71 | 103 | -$1.32 | 118 | -$0.39 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.82 | 103 | -$1.89 | 118 | +$0.06 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.33 | 103 | -$1.33 | 118 | -$1.00 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$2.36 | 341 | +$1.26 | 312 | -$3.63 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$2.36 | 341 | +$1.26 | 312 | -$3.63 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.64 | 103 | -$2.30 | 118 | -$0.34 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$4.66 | 103 | -$1.74 | 118 | -$2.92 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$6.24 | 92 | -$2.97 | 96 | -$3.26 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| 5m underdog, 2 min left, 25-40c | -$8.80 | 110 | -$0.43 | 116 | -$8.37 | losing |
| JUMP, sell +50% / -50% [No] | -$10.24 | 574 | -$1.16 | 589 | -$9.08 | losing |
| stream copy: lock at 92%+ | -$15.46 | 1864 | -$24.06 | 1871 | +$8.60 | losing |
| JUMP, sell when bid beats model [No] | -$20.18 | 574 | -$4.54 | 589 | -$15.64 | losing |
| 15m momentum, 11 min left | -$22.69 | 468 | -$0.50 | 472 | -$22.18 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$23.45 | 95 | -$27.18 | 83 | +$3.73 | losing |
| stream copy: 92%+ or call at 1:00 | -$28.95 | 2184 | -$38.51 | 2198 | +$9.56 | losing |
| JUMP, sell when bid beats model [Up] | -$32.81 | 542 | -$28.68 | 580 | -$4.14 | losing |
| JUMP, sell when bid beats model [Both] | -$40.26 | 996 | -$23.51 | 1058 | -$16.75 | losing |
| JUMP, sell +50% / -50% [Both] | -$41.77 | 996 | -$20.82 | 1058 | -$20.95 | losing |
| JUMP, sell +50% / -50% [Up] | -$44.66 | 542 | -$29.77 | 580 | -$14.89 | losing |
| JUMP, hold to end [Both] | -$51.05 | 1001 | -$22.89 | 1061 | -$28.16 | losing |
| JUMP, hold to end [Up] | -$55.02 | 546 | -$36.06 | 581 | -$18.97 | losing |
| JUMP any second, sell when bid beats model [Up] | -$110.68 | 1454 | -$91.16 | 1469 | -$19.52 | losing |
| JUMP any second, sell when bid beats model [No] | -$112.95 | 1458 | -$46.82 | 1414 | -$66.13 | losing |
| JUMP any second, sell when bid beats model [Both] | -$131.25 | 2085 | -$89.38 | 2104 | -$41.87 | losing |
| 5m buy the 15c dip, sell +10% | -$687.48 | 1728 | -$316.68 | 1751 | -$370.79 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 829 | 543 | +$26.63 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 617 | 409 | +$6.59 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 818 | 539 | +$25.03 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 609 | 409 | +$12.57 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 761 | 530 | +$48.46 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 571 | 402 | +$29.10 | -$14.90 | -$1.62 |
