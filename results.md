# Paper results

Updated 2026-12-22 23:56 UTC. 3395 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 9 | 0 | -$9.18 | 6 | -$6.40 |  | -$9.18 | -$9.18 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 86 | 80 | +$0.72 | 70 | +$0.33 |  | +$3.77 | +$3.11 |
| 15m, 3 min left, 90-95c, BTC $50+ | 68 | 62 | -$0.84 | 53 | -$1.15 |  | +$0.81 | -$4.55 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 49 | 46 | +$2.79 | 35 | +$1.31 |  | +$11.78 | +$12.39 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 160 | 106 | -$3.09 | 106 | -$3.65 |  | -$20.17 | -$17.57 |
| 5m underdog, 2 min left, 25-40c | 209 | 64 | +$8.86 | 132 | -$3.09 |  | +$9.85 | +$37.54 |
| 5m volatility gap 3 sigma, 4 min left | 56 | 53 | +$3.26 | 43 | +$3.09 |  | +$16.37 | +$18.79 |
| 15m momentum, 11 min left | 645 | 397 | +$10.12 | 544 | -$6.87 |  | +$5.61 | +$21.44 |
| 15m fade, 1 min left | 66 | 29 | -$25.18 | 47 | -$27.04 |  | -$48.85 | -$68.32 |
| 15m BTC-only model, 2 min left, 12c edge | 144 | 39 | -$20.54 | 105 | -$26.15 |  | -$39.99 | -$56.37 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 319 | 285 | +$13.28 | 251 | +$8.48 |  | +$47.50 | +$65.08 |
| 5m buy the 15c dip, sell +10% | 2318 | 1688 | -$259.16 | 1980 | -$356.35 |  | -$738.87 | -$1109.94 |
| JUMP, sell when bid beats model [Up] | 866 | 576 | -$27.72 | 611 | -$28.11 | -$83.92 | -$80.74 | -$118.26 |
| JUMP, sell when bid beats model [No] | 918 | 582 | +$5.07 | 659 | -$8.79 | +$21.36 | +$21.45 | +$31.55 |
| JUMP, sell when bid beats model [Both] | 1537 | 1011 | -$22.06 | 1138 | -$25.77 | -$57.46 | -$78.19 | -$89.18 |
| JUMP, sell +50% / -50% [Up] | 866 | 607 | -$18.53 | 611 | -$29.04 | -$74.78 | -$23.12 | -$66.34 |
| JUMP, sell +50% / -50% [No] | 918 | 679 | +$5.67 | 659 | -$4.09 | +$16.98 | +$36.45 | +$32.65 |
| JUMP, sell +50% / -50% [Both] | 1537 | 1124 | -$7.60 | 1138 | -$22.31 | -$48.41 | +$25.64 | -$22.57 |
| JUMP, hold to end [Up] | 871 | 667 | -$43.36 | 615 | -$42.19 | -$137.90 | -$156.44 | -$199.09 |
| JUMP, hold to end [No] | 924 | 746 | +$3.42 | 662 | +$0.98 | +$36.66 | +$47.81 | +$13.16 |
| JUMP, hold to end [Both] | 1545 | 1239 | -$23.82 | 1144 | -$27.43 | -$71.33 | -$44.92 | -$103.63 |
| JUMP any second, sell when bid beats model [Up] | 1682 | 902 | -$48.84 | 1673 | -$85.00 | -$76.98 | -$104.08 | -$159.92 |
| JUMP any second, sell when bid beats model [No] | 1672 | 776 | -$10.27 | 1662 | -$52.96 | +$4.55 | -$39.92 | -$36.26 |
| JUMP any second, sell when bid beats model [Both] | 2405 | 1304 | -$46.99 | 2394 | -$90.02 | -$45.43 | -$135.75 | -$164.92 |
| stream copy: lock at 92%+ | 2157 | 1988 | -$16.30 | 2145 | -$19.94 |  | -$51.13 | -$76.12 |
| stream copy: 92%+ or call at 1:00 | 2525 | 2250 | -$26.50 | 2505 | -$28.33 |  | -$60.12 | -$111.55 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 492 | 461 | +$1.26 | 397 | +$0.51 |  | -$6.06 | +$4.06 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 490 | 351 | +$1.48 | 395 | +$1.35 |  | -$5.33 | +$3.60 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 490 | 405 | +$2.15 | 395 | +$0.30 |  | +$4.06 | +$8.18 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 490 | 456 | +$0.49 | 395 | -$0.52 |  | -$11.02 | -$0.21 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 490 | 422 | +$5.50 | 395 | +$2.37 |  | +$16.05 | +$24.43 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 490 | 442 | +$3.02 | 395 | +$1.07 |  | +$4.83 | +$13.22 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 490 | 459 | +$1.64 | 395 | +$0.78 |  | -$4.52 | +$5.98 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 490 | 351 | +$1.45 | 395 | +$1.35 |  | -$5.49 | +$3.44 |
| SL 5m, 3 min left, fav 90-97c, no stop | 378 | 361 | +$10.23 | 328 | +$10.12 |  | +$45.13 | +$49.38 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 374 | 263 | +$1.97 | 326 | +$1.85 |  | +$5.19 | +$8.20 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 374 | 308 | +$4.30 | 326 | +$3.66 |  | +$6.61 | +$18.35 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 374 | 354 | +$8.87 | 326 | +$9.92 |  | +$40.30 | +$43.11 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 374 | 300 | +$4.74 | 326 | +$4.51 |  | +$13.84 | +$20.73 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 374 | 333 | +$5.39 | 326 | +$6.48 |  | +$11.71 | +$23.58 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 374 | 356 | +$9.78 | 326 | +$9.60 |  | +$42.10 | +$47.08 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 374 | 263 | +$1.97 | 326 | +$1.85 |  | +$5.19 | +$8.20 |
| SL 15m, 3 min left, fav 90-97c, no stop | 142 | 130 | -$2.65 | 121 | -$3.13 |  | -$16.86 | -$13.91 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 142 | 98 | +$0.68 | 121 | -$0.18 |  | +$0.09 | +$0.80 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 142 | 114 | -$0.11 | 121 | -$1.23 |  | -$0.21 | -$1.80 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 142 | 130 | -$0.27 | 121 | -$0.87 |  | -$5.28 | -$2.10 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 142 | 111 | -$0.89 | 121 | -$1.74 |  | -$7.42 | -$6.83 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 142 | 122 | -$1.41 | 121 | -$2.00 |  | -$6.07 | -$7.74 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 142 | 130 | -$1.56 | 121 | -$2.15 |  | -$11.44 | -$8.48 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 142 | 98 | +$0.68 | 121 | -$0.18 |  | +$0.09 | +$0.80 |
| SL 15m, 5 min left, fav 90-97c, no stop | 157 | 149 | +$2.46 | 144 | +$2.33 |  | +$5.37 | +$10.92 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 156 | 109 | +$1.65 | 143 | +$0.68 |  | +$4.66 | +$6.63 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 156 | 130 | +$2.24 | 143 | +$2.06 |  | +$5.83 | +$11.54 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 156 | 146 | +$2.54 | 143 | +$2.36 |  | +$5.12 | +$11.19 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 156 | 125 | +$2.33 | 143 | +$2.22 |  | +$4.98 | +$10.27 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 156 | 141 | +$3.37 | 143 | +$2.81 |  | +$9.32 | +$14.99 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 156 | 146 | +$2.42 | 143 | +$1.87 |  | +$4.44 | +$10.59 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 156 | 109 | +$1.65 | 143 | +$0.68 |  | +$4.66 | +$6.63 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 4945 | 2405 | -$449.79 |
| rest: favorite 70-90c | 2722 | 1913 | -$168.10 |
| rest: 3c under model | 4843 | 2302 | -$446.18 |
| rest: 15m at best bid | 1698 | 848 | -$78.84 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 20974 | $101716.40 | -$7936.40 | 87640 | 101c |
| pair bot: bid and 2c under | 34956 | $173088.50 | -$13478.50 | 151410 | 103c |
| pair bot: tight balance | 17218 | $86955.80 | -$6345.80 | 76500 | 104c |
| pair bot: all window, no balancing | 109954 | $475301.00 | -$42261.00 | 419840 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 14 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$10.12 | 187 | +$2.24 | 141 | +$7.87 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$9.92 | 186 | +$1.87 | 140 | +$8.05 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$9.60 | 186 | +$1.68 | 140 | +$7.92 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$8.48 | 139 | +$5.38 | 112 | +$3.10 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$6.48 | 186 | +$0.41 | 140 | +$6.07 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$4.51 | 186 | +$0.93 | 140 | +$3.57 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$3.66 | 186 | +$0.58 | 140 | +$3.08 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.09 | 20 | +$1.36 | 23 | +$1.73 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.81 | 70 | +$0.34 | 73 | +$2.47 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$2.37 | 181 | +$2.68 | 214 | -$0.31 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$2.36 | 70 | -$0.80 | 73 | +$3.16 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$2.33 | 71 | -$0.33 | 73 | +$2.67 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.22 | 70 | +$0.15 | 73 | +$2.07 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$2.06 | 70 | -$0.26 | 73 | +$2.32 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.87 | 70 | -$0.92 | 73 | +$2.79 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.85 | 186 | +$0.60 | 140 | +$1.25 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.85 | 186 | +$0.60 | 140 | +$1.25 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.35 | 181 | +$1.31 | 214 | +$0.04 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.35 | 181 | +$1.31 | 214 | +$0.04 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.31 | 23 | -$0.29 | 12 | +$1.60 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$1.07 | 181 | +$1.58 | 214 | -$0.51 | watch: only one half is positive |
| JUMP, hold to end [No] | +$0.98 | 319 | -$1.58 | 343 | +$2.56 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.78 | 181 | -$1.14 | 214 | +$1.92 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.68 | 70 | -$0.08 | 73 | +$0.77 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.68 | 70 | -$0.08 | 73 | +$0.77 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$0.51 | 181 | -$1.49 | 216 | +$2.01 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.33 | 35 | +$2.92 | 35 | -$2.59 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.30 | 181 | +$0.37 | 214 | -$0.07 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.18 | 50 | +$0.69 | 71 | -$0.87 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.18 | 50 | +$0.69 | 71 | -$0.87 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$0.52 | 181 | -$0.86 | 214 | +$0.34 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.87 | 50 | +$1.83 | 71 | -$2.70 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.15 | 29 | +$2.34 | 24 | -$3.50 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$1.23 | 50 | -$0.05 | 71 | -$1.18 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.74 | 50 | +$0.06 | 71 | -$1.81 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.00 | 50 | +$0.24 | 71 | -$2.24 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.15 | 50 | +$1.70 | 71 | -$3.85 | losing |
| 5m underdog, 2 min left, 25-40c | -$3.09 | 69 | +$3.69 | 63 | -$6.78 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.13 | 50 | +$1.65 | 71 | -$4.78 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$3.65 | 57 | -$3.74 | 49 | +$0.08 | losing |
| JUMP, sell +50% / -50% [No] | -$4.09 | 318 | -$8.28 | 341 | +$4.19 | losing |
| near close underdog 5m | -$6.40 | 4 | -$4.27 | 2 | -$2.13 | unproven: under 30 trades |
| 15m momentum, 11 min left | -$6.87 | 274 | +$0.29 | 270 | -$7.16 | losing |
| JUMP, sell when bid beats model [No] | -$8.79 | 318 | -$5.06 | 341 | -$3.72 | losing |
| stream copy: lock at 92%+ | -$19.94 | 1086 | -$16.88 | 1059 | -$3.06 | losing |
| JUMP, sell +50% / -50% [Both] | -$22.31 | 558 | -$24.86 | 580 | +$2.55 | losing |
| JUMP, sell when bid beats model [Both] | -$25.77 | 558 | -$20.70 | 580 | -$5.07 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$26.15 | 49 | -$20.17 | 56 | -$5.98 | losing |
| 15m fade, 1 min left | -$27.04 | 21 | -$14.10 | 26 | -$12.94 | losing |
| JUMP, hold to end [Both] | -$27.43 | 559 | -$19.36 | 585 | -$8.07 | losing |
| JUMP, sell when bid beats model [Up] | -$28.11 | 311 | -$23.54 | 300 | -$4.57 | losing |
| stream copy: 92%+ or call at 1:00 | -$28.33 | 1255 | -$17.99 | 1250 | -$10.33 | losing |
| JUMP, sell +50% / -50% [Up] | -$29.04 | 311 | -$22.58 | 300 | -$6.45 | losing |
| JUMP, hold to end [Up] | -$42.19 | 311 | -$24.13 | 304 | -$18.06 | losing |
| JUMP any second, sell when bid beats model [No] | -$52.96 | 843 | -$22.65 | 819 | -$30.31 | losing |
| JUMP any second, sell when bid beats model [Up] | -$85.00 | 837 | -$46.96 | 836 | -$38.04 | losing |
| JUMP any second, sell when bid beats model [Both] | -$90.02 | 1195 | -$47.00 | 1199 | -$43.02 | losing |
| 5m buy the 15c dip, sell +10% | -$356.35 | 981 | -$197.47 | 999 | -$158.88 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 510 | 338 | +$25.30 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 375 | 251 | +$6.68 | -$18.76 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 501 | 335 | +$23.95 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 368 | 251 | +$11.62 | -$17.71 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 465 | 330 | +$40.20 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 344 | 246 | +$21.69 | -$12.52 | -$1.62 |
