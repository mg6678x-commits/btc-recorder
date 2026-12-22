# Paper results

Updated 2026-12-22 21:56 UTC. 3363 windows traded. No real money.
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
| 5m underdog, 2 min left, 25-40c | 207 | 63 | +$8.04 | 131 | -$2.04 |  | +$10.04 | +$36.90 |
| 5m volatility gap 3 sigma, 4 min left | 56 | 53 | +$3.26 | 43 | +$3.09 |  | +$16.37 | +$18.79 |
| 15m momentum, 11 min left | 639 | 392 | +$10.01 | 538 | -$6.89 |  | +$5.93 | +$20.92 |
| 15m fade, 1 min left | 66 | 29 | -$25.18 | 47 | -$27.04 |  | -$48.85 | -$68.32 |
| 15m BTC-only model, 2 min left, 12c edge | 144 | 39 | -$20.54 | 105 | -$26.15 |  | -$39.99 | -$56.37 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 315 | 282 | +$13.64 | 247 | +$8.88 |  | +$49.29 | +$66.87 |
| 5m buy the 15c dip, sell +10% | 2297 | 1676 | -$252.56 | 1961 | -$348.16 |  | -$723.50 | -$1078.69 |
| JUMP, sell when bid beats model [Up] | 860 | 570 | -$28.26 | 607 | -$28.23 | -$86.16 | -$83.44 | -$120.96 |
| JUMP, sell when bid beats model [No] | 910 | 577 | +$5.21 | 651 | -$8.53 | +$22.93 | +$22.73 | +$32.71 |
| JUMP, sell when bid beats model [Both] | 1524 | 1001 | -$22.15 | 1126 | -$25.63 | -$56.58 | -$76.28 | -$89.12 |
| JUMP, sell +50% / -50% [Up] | 860 | 601 | -$19.07 | 607 | -$29.15 | -$77.02 | -$25.82 | -$69.04 |
| JUMP, sell +50% / -50% [No] | 910 | 673 | +$5.09 | 651 | -$4.41 | +$17.12 | +$33.26 | +$29.74 |
| JUMP, sell +50% / -50% [Both] | 1524 | 1113 | -$8.41 | 1126 | -$22.75 | -$48.97 | +$22.39 | -$26.44 |
| JUMP, hold to end [Up] | 865 | 661 | -$43.90 | 611 | -$42.31 | -$140.14 | -$159.14 | -$201.79 |
| JUMP, hold to end [No] | 916 | 739 | +$2.47 | 654 | +$0.03 | +$33.88 | +$45.36 | +$8.50 |
| JUMP, hold to end [Both] | 1532 | 1227 | -$25.01 | 1132 | -$28.50 | -$74.79 | -$49.53 | -$109.44 |
| JUMP any second, sell when bid beats model [Up] | 1666 | 893 | -$48.55 | 1657 | -$84.12 | -$75.05 | -$103.40 | -$159.17 |
| JUMP any second, sell when bid beats model [No] | 1655 | 769 | -$9.71 | 1646 | -$51.65 | +$4.25 | -$40.69 | -$34.41 |
| JUMP any second, sell when bid beats model [Both] | 2381 | 1290 | -$47.01 | 2371 | -$89.39 | -$45.97 | -$136.47 | -$164.51 |
| stream copy: lock at 92%+ | 2135 | 1966 | -$17.96 | 2123 | -$21.45 |  | -$59.44 | -$84.43 |
| stream copy: 92%+ or call at 1:00 | 2501 | 2226 | -$28.76 | 2481 | -$30.59 |  | -$71.42 | -$122.85 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 488 | 457 | +$0.97 | 394 | +$0.35 |  | -$7.30 | +$2.64 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 486 | 347 | +$1.20 | 392 | +$1.18 |  | -$6.35 | +$2.37 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 486 | 401 | +$1.86 | 392 | +$0.13 |  | +$3.04 | +$6.95 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 486 | 452 | +$0.21 | 392 | -$0.69 |  | -$12.25 | -$1.64 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 486 | 418 | +$5.22 | 392 | +$2.20 |  | +$14.82 | +$23.00 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 486 | 438 | +$2.73 | 392 | +$0.90 |  | +$3.81 | +$11.98 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 486 | 455 | +$1.36 | 392 | +$0.61 |  | -$5.76 | +$4.55 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 486 | 347 | +$1.16 | 392 | +$1.18 |  | -$6.51 | +$2.20 |
| SL 5m, 3 min left, fav 90-97c, no stop | 374 | 357 | +$9.92 | 325 | +$9.77 |  | +$43.58 | +$47.83 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 370 | 259 | +$1.66 | 323 | +$1.51 |  | +$3.65 | +$6.66 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 370 | 304 | +$4.00 | 323 | +$3.31 |  | +$5.07 | +$16.81 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 370 | 350 | +$8.56 | 323 | +$9.58 |  | +$38.76 | +$41.57 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 370 | 296 | +$4.43 | 323 | +$4.17 |  | +$12.29 | +$19.19 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 370 | 329 | +$5.08 | 323 | +$6.13 |  | +$10.16 | +$22.03 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 370 | 352 | +$9.47 | 323 | +$9.26 |  | +$40.56 | +$45.53 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 370 | 259 | +$1.66 | 323 | +$1.51 |  | +$3.65 | +$6.66 |
| SL 15m, 3 min left, fav 90-97c, no stop | 142 | 130 | -$2.65 | 121 | -$3.13 |  | -$16.86 | -$13.91 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 142 | 98 | +$0.68 | 121 | -$0.18 |  | +$0.09 | +$0.80 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 142 | 114 | -$0.11 | 121 | -$1.23 |  | -$0.21 | -$1.80 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 142 | 130 | -$0.27 | 121 | -$0.87 |  | -$5.28 | -$2.10 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 142 | 111 | -$0.89 | 121 | -$1.74 |  | -$7.42 | -$6.83 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 142 | 122 | -$1.41 | 121 | -$2.00 |  | -$6.07 | -$7.74 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 142 | 130 | -$1.56 | 121 | -$2.15 |  | -$11.44 | -$8.48 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 142 | 98 | +$0.68 | 121 | -$0.18 |  | +$0.09 | +$0.80 |
| SL 15m, 5 min left, fav 90-97c, no stop | 155 | 147 | +$2.28 | 142 | +$2.17 |  | +$4.80 | +$10.06 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 154 | 107 | +$1.48 | 141 | +$0.52 |  | +$4.09 | +$5.77 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 154 | 128 | +$2.07 | 141 | +$1.90 |  | +$5.26 | +$10.68 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 154 | 144 | +$2.37 | 141 | +$2.20 |  | +$4.55 | +$10.33 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 154 | 123 | +$2.16 | 141 | +$2.06 |  | +$4.41 | +$9.40 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 154 | 139 | +$3.20 | 141 | +$2.64 |  | +$8.74 | +$14.12 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 154 | 144 | +$2.25 | 141 | +$1.71 |  | +$3.87 | +$9.73 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 154 | 107 | +$1.48 | 141 | +$0.52 |  | +$4.09 | +$5.77 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 4898 | 2382 | -$443.60 |
| rest: favorite 70-90c | 2696 | 1894 | -$167.37 |
| rest: 3c under model | 4796 | 2279 | -$442.27 |
| rest: 15m at best bid | 1682 | 840 | -$77.06 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 20775 | $100780.10 | -$7850.10 | 86840 | 101c |
| pair bot: bid and 2c under | 34607 | $171409.00 | -$13309.00 | 149920 | 103c |
| pair bot: tight balance | 17071 | $86221.50 | -$6281.50 | 75870 | 104c |
| pair bot: all window, no balancing | 108974 | $471156.00 | -$41776.00 | 416350 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 12 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$9.77 | 184 | +$3.06 | 141 | +$6.71 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$9.58 | 183 | +$2.27 | 140 | +$7.31 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$9.26 | 183 | +$2.47 | 140 | +$6.79 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$8.88 | 137 | +$5.12 | 110 | +$3.77 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$6.13 | 183 | +$0.44 | 140 | +$5.70 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$4.17 | 183 | +$1.61 | 140 | +$2.56 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$3.31 | 183 | +$1.00 | 140 | +$2.32 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.09 | 19 | +$1.23 | 24 | +$1.86 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.64 | 70 | +$0.34 | 71 | +$2.31 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$2.20 | 180 | +$2.62 | 212 | -$0.42 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$2.20 | 70 | -$0.80 | 71 | +$2.99 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$2.17 | 71 | -$0.33 | 71 | +$2.50 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.06 | 70 | +$0.15 | 71 | +$1.90 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.90 | 70 | -$0.26 | 71 | +$2.16 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.71 | 70 | -$0.92 | 71 | +$2.63 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.51 | 183 | +$1.14 | 140 | +$0.37 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.51 | 183 | +$1.14 | 140 | +$0.37 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.31 | 23 | -$0.29 | 12 | +$1.60 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.18 | 180 | +$1.25 | 212 | -$0.07 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.18 | 180 | +$1.25 | 212 | -$0.07 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$0.90 | 180 | +$1.52 | 212 | -$0.62 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.61 | 180 | -$1.20 | 212 | +$1.81 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.52 | 70 | -$0.08 | 71 | +$0.60 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.52 | 70 | -$0.08 | 71 | +$0.60 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$0.35 | 180 | -$1.55 | 214 | +$1.90 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.33 | 34 | +$2.85 | 36 | -$2.52 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.13 | 180 | +$0.31 | 212 | -$0.18 | watch: only one half is positive |
| JUMP, hold to end [No] | +$0.03 | 316 | -$0.78 | 338 | +$0.81 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.18 | 49 | +$0.62 | 72 | -$0.80 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.18 | 49 | +$0.62 | 72 | -$0.80 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$0.69 | 180 | -$0.92 | 212 | +$0.23 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.87 | 49 | +$1.76 | 72 | -$2.63 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.15 | 28 | +$2.27 | 25 | -$3.43 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$1.23 | 49 | -$0.12 | 72 | -$1.11 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.74 | 49 | -$0.01 | 72 | -$1.73 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.00 | 49 | +$0.17 | 72 | -$2.17 | losing |
| 5m underdog, 2 min left, 25-40c | -$2.04 | 69 | +$3.69 | 62 | -$5.73 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.15 | 49 | +$1.63 | 72 | -$3.78 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.13 | 49 | +$1.58 | 72 | -$4.71 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$3.65 | 57 | -$3.74 | 49 | +$0.08 | losing |
| JUMP, sell +50% / -50% [No] | -$4.41 | 315 | -$7.51 | 336 | +$3.10 | losing |
| near close underdog 5m | -$6.40 | 4 | -$4.27 | 2 | -$2.13 | unproven: under 30 trades |
| 15m momentum, 11 min left | -$6.89 | 273 | +$1.34 | 265 | -$8.24 | losing |
| JUMP, sell when bid beats model [No] | -$8.53 | 315 | -$5.22 | 336 | -$3.31 | losing |
| stream copy: lock at 92%+ | -$21.45 | 1077 | -$18.04 | 1046 | -$3.41 | losing |
| JUMP, sell +50% / -50% [Both] | -$22.75 | 554 | -$24.14 | 572 | +$1.39 | losing |
| JUMP, sell when bid beats model [Both] | -$25.63 | 554 | -$20.90 | 572 | -$4.73 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$26.15 | 48 | -$20.93 | 57 | -$5.22 | losing |
| 15m fade, 1 min left | -$27.04 | 21 | -$14.10 | 26 | -$12.94 | losing |
| JUMP, sell when bid beats model [Up] | -$28.23 | 309 | -$23.11 | 298 | -$5.12 | losing |
| JUMP, hold to end [Both] | -$28.50 | 555 | -$18.61 | 577 | -$9.90 | losing |
| JUMP, sell +50% / -50% [Up] | -$29.15 | 309 | -$23.18 | 298 | -$5.97 | losing |
| stream copy: 92%+ or call at 1:00 | -$30.59 | 1244 | -$20.07 | 1237 | -$10.52 | losing |
| JUMP, hold to end [Up] | -$42.31 | 309 | -$25.02 | 302 | -$17.29 | losing |
| JUMP any second, sell when bid beats model [No] | -$51.65 | 834 | -$22.64 | 812 | -$29.00 | losing |
| JUMP any second, sell when bid beats model [Up] | -$84.12 | 830 | -$45.97 | 827 | -$38.15 | losing |
| JUMP any second, sell when bid beats model [Both] | -$89.39 | 1184 | -$46.62 | 1187 | -$42.77 | losing |
| 5m buy the 15c dip, sell +10% | -$348.16 | 976 | -$195.74 | 985 | -$152.43 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 504 | 334 | +$24.83 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 370 | 248 | +$8.14 | -$18.76 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 495 | 331 | +$23.48 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 363 | 248 | +$13.07 | -$17.71 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 459 | 326 | +$39.73 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 339 | 243 | +$23.15 | -$12.52 | -$1.62 |
