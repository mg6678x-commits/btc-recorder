# Paper results

Updated 2026-12-30 17:02 UTC. 6357 windows traded. No real money.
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
| 5m volatility gap 3 sigma, 4 min left | 106 | 99 | +$5.07 | 84 | +$3.47 |  | +$25.05 | +$27.35 |
| 15m momentum, 11 min left | 1189 | 726 | -$2.89 | 1006 | -$25.19 |  | -$16.06 | -$60.08 |
| 15m fade, 1 min left | 109 | 44 | +$4.42 | 82 | +$7.25 |  | -$34.39 | -$68.10 |
| 15m BTC-only model, 2 min left, 12c edge | 261 | 71 | +$6.31 | 190 | -$29.51 |  | +$20.85 | +$11.40 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 548 | 483 | +$16.55 | 439 | +$10.32 |  | +$65.44 | +$81.34 |
| 5m buy the 15c dip, sell +10% | 4353 | 3158 | -$483.55 | 3729 | -$748.50 |  | -$1390.10 | -$2091.07 |
| JUMP, sell when bid beats model [Up] | 1687 | 1163 | -$26.25 | 1204 | -$31.05 | -$83.53 | -$86.82 | -$110.88 |
| JUMP, sell when bid beats model [No] | 1671 | 1051 | -$2.05 | 1239 | -$21.26 | +$23.34 | +$3.44 | +$15.46 |
| JUMP, sell when bid beats model [Both] | 2915 | 1954 | -$24.92 | 2198 | -$38.93 | -$44.25 | -$67.97 | -$92.29 |
| JUMP, sell +50% / -50% [Up] | 1687 | 1211 | -$25.85 | 1204 | -$45.11 | -$89.95 | -$46.07 | -$95.13 |
| JUMP, sell +50% / -50% [No] | 1671 | 1215 | -$13.86 | 1239 | -$16.26 | -$4.21 | -$17.35 | -$36.19 |
| JUMP, sell +50% / -50% [Both] | 2915 | 2140 | -$27.40 | 2198 | -$45.51 | -$65.47 | -$11.93 | -$105.72 |
| JUMP, hold to end [Up] | 1695 | 1328 | -$54.11 | 1211 | -$56.65 | -$165.25 | -$203.86 | -$234.60 |
| JUMP, hold to end [No] | 1682 | 1344 | -$3.74 | 1244 | -$0.98 | +$42.22 | +$42.31 | -$15.93 |
| JUMP, hold to end [Both] | 2930 | 2353 | -$49.71 | 2208 | -$53.78 | -$115.82 | -$136.50 | -$232.41 |
| JUMP any second, sell when bid beats model [Up] | 3144 | 1723 | -$58.19 | 3129 | -$127.47 | -$61.88 | -$126.26 | -$197.69 |
| JUMP any second, sell when bid beats model [No] | 3082 | 1424 | -$44.45 | 3063 | -$115.46 | -$40.65 | -$93.82 | -$99.43 |
| JUMP any second, sell when bid beats model [Both] | 4502 | 2467 | -$63.59 | 4485 | -$148.03 | -$52.41 | -$199.81 | -$217.90 |
| stream copy: lock at 92%+ | 4018 | 3722 | -$10.41 | 3993 | -$16.16 |  | -$49.18 | -$48.61 |
| stream copy: 92%+ or call at 1:00 | 4741 | 4229 | -$34.67 | 4695 | -$32.25 |  | -$98.40 | -$152.20 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 870 | 817 | +$4.94 | 699 | +$3.83 |  | +$10.50 | +$21.82 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 865 | 608 | +$0.66 | 695 | -$1.67 |  | -$1.78 | +$3.44 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 865 | 707 | +$3.17 | 695 | -$1.26 |  | +$10.55 | +$12.49 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 865 | 807 | +$3.06 | 695 | +$2.15 |  | -$2.86 | +$11.80 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 865 | 729 | +$7.62 | 695 | +$2.68 |  | +$25.60 | +$34.36 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 865 | 782 | +$7.96 | 695 | +$2.88 |  | +$21.02 | +$36.15 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 865 | 811 | +$4.41 | 695 | +$3.05 |  | +$6.47 | +$19.10 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 865 | 608 | +$0.62 | 695 | -$1.67 |  | -$1.94 | +$3.28 |
| SL 5m, 3 min left, fav 90-97c, no stop | 710 | 674 | +$14.45 | 621 | +$13.92 |  | +$60.02 | +$68.96 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 705 | 499 | +$5.61 | 618 | +$5.23 |  | +$16.17 | +$23.38 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 705 | 588 | +$10.69 | 618 | +$7.94 |  | +$34.06 | +$48.97 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 705 | 663 | +$12.03 | 618 | +$12.91 |  | +$49.07 | +$57.07 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 705 | 577 | +$10.53 | 618 | +$9.20 |  | +$37.84 | +$48.92 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 705 | 630 | +$10.61 | 618 | +$9.64 |  | +$36.21 | +$49.92 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 705 | 667 | +$13.65 | 618 | +$12.99 |  | +$54.55 | +$64.83 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 705 | 499 | +$5.61 | 618 | +$5.23 |  | +$16.17 | +$23.38 |
| SL 15m, 3 min left, fav 90-97c, no stop | 269 | 247 | -$4.15 | 233 | -$4.08 |  | -$26.84 | -$22.30 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 268 | 176 | -$1.49 | 233 | -$0.79 |  | -$6.32 | -$6.84 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 268 | 209 | -$2.00 | 233 | -$2.70 |  | -$9.10 | -$12.65 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 268 | 244 | -$2.03 | 233 | -$1.76 |  | -$15.87 | -$11.97 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 268 | 204 | -$5.03 | 233 | -$5.21 |  | -$24.15 | -$27.33 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 268 | 228 | -$3.36 | 233 | -$2.83 |  | -$16.03 | -$19.05 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 268 | 245 | -$2.93 | 233 | -$3.14 |  | -$21.62 | -$16.31 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 268 | 176 | -$1.49 | 233 | -$0.79 |  | -$6.32 | -$6.84 |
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
| rest: at best bid | 9287 | 4526 | -$809.84 |
| rest: favorite 70-90c | 5011 | 3551 | -$272.66 |
| rest: 3c under model | 9084 | 4322 | -$838.60 |
| rest: 15m at best bid | 3180 | 1589 | -$166.48 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 39075 | $189394.30 | -$14594.30 | 162680 | 101c |
| pair bot: bid and 2c under | 65091 | $322396.10 | -$24486.10 | 281930 | 103c |
| pair bot: tight balance | 32150 | $162247.20 | -$11657.20 | 142760 | 104c |
| pair bot: all window, no balancing | 204469 | $882486.30 | -$81826.30 | 775950 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 20 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$13.92 | 313 | +$8.88 | 308 | +$5.04 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$12.99 | 311 | +$8.36 | 307 | +$4.62 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$12.91 | 311 | +$8.68 | 307 | +$4.23 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$10.32 | 238 | +$8.54 | 201 | +$1.78 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$9.84 | 132 | +$2.61 | 138 | +$7.23 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$9.64 | 311 | +$5.24 | 307 | +$4.40 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$9.20 | 311 | +$3.27 | 307 | +$5.93 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$7.94 | 311 | +$2.42 | 307 | +$5.52 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.64 | 131 | +$2.15 | 137 | +$5.49 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.51 | 131 | +$2.02 | 137 | +$5.49 | holding up |
| 15m fade, 1 min left | +$7.25 | 43 | -$27.09 | 39 | +$34.33 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$6.35 | 131 | +$2.64 | 137 | +$3.72 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$5.26 | 131 | +$1.94 | 137 | +$3.32 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$5.23 | 311 | +$0.81 | 307 | +$4.41 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$5.23 | 311 | +$0.81 | 307 | +$4.41 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$3.83 | 372 | +$0.50 | 327 | +$3.33 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.47 | 40 | +$3.76 | 44 | -$0.28 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.05 | 371 | +$0.83 | 324 | +$2.22 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.88 | 371 | +$1.50 | 324 | +$1.38 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.74 | 131 | +$2.11 | 137 | +$0.64 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$2.68 | 371 | +$3.39 | 324 | -$0.71 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.47 | 131 | +$0.27 | 137 | +$2.20 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.47 | 131 | +$0.27 | 137 | +$2.20 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$2.15 | 371 | -$0.47 | 324 | +$2.62 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.79 | 114 | -$0.38 | 119 | -$0.41 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.79 | 114 | -$0.38 | 119 | -$0.41 | losing |
| JUMP, hold to end [No] | -$0.98 | 621 | -$0.44 | 623 | -$0.54 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.99 | 34 | +$1.19 | 35 | -$2.19 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$1.26 | 371 | +$0.89 | 324 | -$2.15 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.63 | 50 | -$1.47 | 38 | -$0.16 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$1.67 | 371 | +$1.42 | 324 | -$3.09 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$1.67 | 371 | +$1.42 | 324 | -$3.09 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$1.76 | 114 | -$0.45 | 119 | -$1.31 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$1.85 | 67 | +$0.01 | 68 | -$1.87 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.70 | 114 | -$1.38 | 119 | -$1.31 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.83 | 114 | -$2.08 | 119 | -$0.75 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$3.14 | 114 | -$1.66 | 119 | -$1.48 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$4.08 | 114 | -$2.64 | 119 | -$1.43 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.21 | 114 | -$1.80 | 119 | -$3.41 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$6.10 | 106 | -$3.65 | 92 | -$2.45 | losing |
| near close underdog 5m | -$9.59 | 6 | -$6.40 | 3 | -$3.20 | unproven: under 30 trades |
| stream copy: lock at 92%+ | -$16.16 | 1996 | -$20.65 | 1997 | +$4.49 | losing |
| JUMP, sell +50% / -50% [No] | -$16.26 | 619 | -$2.77 | 620 | -$13.50 | losing |
| 5m underdog, 2 min left, 25-40c | -$17.13 | 119 | +$1.88 | 122 | -$19.01 | losing |
| JUMP, sell when bid beats model [No] | -$21.26 | 619 | -$5.02 | 620 | -$16.24 | losing |
| 15m momentum, 11 min left | -$25.19 | 505 | -$7.11 | 501 | -$18.08 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$29.51 | 97 | -$27.18 | 93 | -$2.34 | losing |
| JUMP, sell when bid beats model [Up] | -$31.05 | 580 | -$30.32 | 624 | -$0.73 | losing |
| stream copy: 92%+ or call at 1:00 | -$32.25 | 2334 | -$35.70 | 2361 | +$3.44 | losing |
| JUMP, sell when bid beats model [Both] | -$38.93 | 1071 | -$24.81 | 1127 | -$14.12 | losing |
| JUMP, sell +50% / -50% [Up] | -$45.11 | 580 | -$30.73 | 624 | -$14.38 | losing |
| JUMP, sell +50% / -50% [Both] | -$45.51 | 1071 | -$22.48 | 1127 | -$23.03 | losing |
| JUMP, hold to end [Both] | -$53.78 | 1076 | -$27.84 | 1132 | -$25.94 | losing |
| JUMP, hold to end [Up] | -$56.65 | 584 | -$41.93 | 627 | -$14.72 | losing |
| JUMP any second, sell when bid beats model [No] | -$115.46 | 1555 | -$47.65 | 1508 | -$67.81 | losing |
| JUMP any second, sell when bid beats model [Up] | -$127.47 | 1555 | -$87.24 | 1574 | -$40.23 | losing |
| JUMP any second, sell when bid beats model [Both] | -$148.03 | 2231 | -$85.74 | 2254 | -$62.29 | losing |
| 5m buy the 15c dip, sell +10% | -$748.50 | 1847 | -$337.23 | 1882 | -$411.26 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 885 | 574 | +$18.36 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 662 | 433 | -$4.32 | -$26.50 | -$4.88 |
| COMBO + pause underdog 1h after 6 losses | simple | 873 | 570 | +$17.79 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 654 | 433 | +$1.66 | -$27.06 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 815 | 561 | +$40.33 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 614 | 426 | +$20.29 | -$14.90 | -$1.62 |
