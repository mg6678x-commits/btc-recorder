# Paper results

Updated 2026-12-20 03:34 UTC. 2331 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 7 | 0 | -$7.14 | 5 | -$5.33 |  | -$7.14 | -$7.14 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 55 | 53 | +$2.52 | 44 | +$1.46 |  | +$11.96 | +$11.55 |
| 15m, 3 min left, 90-95c, BTC $50+ | 47 | 45 | +$1.80 | 36 | +$0.74 |  | +$10.84 | +$8.06 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 43 | 40 | +$1.93 | 30 | +$0.54 |  | +$7.48 | +$8.08 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 99 | 66 | -$0.17 | 65 | -$2.24 |  | -$4.55 | -$1.84 |
| 5m underdog, 2 min left, 25-40c | 141 | 46 | +$17.22 | 83 | +$8.97 |  | +$21.53 | +$48.62 |
| 5m volatility gap 3 sigma, 4 min left | 40 | 39 | +$3.24 | 30 | +$2.29 |  | +$19.04 | +$19.04 |
| 15m momentum, 11 min left | 452 | 272 | +$3.87 | 376 | -$10.88 |  | +$17.64 | +$7.98 |
| 15m fade, 1 min left | 42 | 17 | -$15.77 | 33 | -$21.87 |  | -$27.72 | -$40.16 |
| 15m BTC-only model, 2 min left, 12c edge | 95 | 25 | -$11.62 | 66 | -$22.56 |  | -$22.93 | -$34.23 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 244 | 219 | +$10.60 | 189 | +$5.74 |  | +$38.96 | +$52.78 |
| 5m buy the 15c dip, sell +10% | 1581 | 1142 | -$199.83 | 1352 | -$248.20 |  | -$572.00 | -$845.67 |
| JUMP, sell when bid beats model [Up] | 601 | 385 | -$32.93 | 429 | -$28.65 | -$92.42 | -$84.89 | -$132.45 |
| JUMP, sell when bid beats model [No] | 633 | 401 | +$6.26 | 443 | -$4.66 | +$17.31 | +$21.12 | +$38.29 |
| JUMP, sell when bid beats model [Both] | 1051 | 681 | -$21.63 | 776 | -$24.75 | -$63.78 | -$78.96 | -$84.35 |
| JUMP, sell +50% / -50% [Up] | 601 | 409 | -$23.06 | 429 | -$26.27 | -$75.18 | -$44.84 | -$86.53 |
| JUMP, sell +50% / -50% [No] | 633 | 464 | -$0.53 | 443 | -$5.61 | +$1.25 | +$13.48 | +$0.08 |
| JUMP, sell +50% / -50% [Both] | 1051 | 756 | -$17.59 | 776 | -$23.87 | -$67.84 | -$21.79 | -$69.61 |
| JUMP, hold to end [Up] | 603 | 450 | -$44.93 | 430 | -$36.75 | -$129.68 | -$141.17 | -$197.08 |
| JUMP, hold to end [No] | 635 | 511 | -$1.09 | 444 | -$1.99 | +$28.63 | +$27.48 | -$8.73 |
| JUMP, hold to end [Both] | 1054 | 839 | -$24.48 | 778 | -$25.73 | -$64.10 | -$55.75 | -$106.27 |
| JUMP any second, sell when bid beats model [Up] | 1161 | 619 | -$41.38 | 1154 | -$63.68 | -$71.65 | -$110.90 | -$162.48 |
| JUMP any second, sell when bid beats model [No] | 1144 | 539 | +$4.26 | 1137 | -$26.26 | +$20.36 | -$4.14 | +$9.84 |
| JUMP any second, sell when bid beats model [Both] | 1645 | 900 | -$30.66 | 1637 | -$59.74 | -$36.05 | -$119.47 | -$130.54 |
| stream copy: lock at 92%+ | 1490 | 1371 | -$12.77 | 1483 | -$15.43 |  | -$48.49 | -$61.94 |
| stream copy: 92%+ or call at 1:00 | 1731 | 1543 | -$16.29 | 1715 | -$19.34 |  | -$48.54 | -$72.38 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 325 | 307 | +$3.51 | 261 | +$2.01 |  | +$13.48 | +$16.31 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 324 | 232 | +$0.92 | 260 | +$1.06 |  | -$5.28 | +$1.00 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 324 | 272 | +$2.92 | 260 | +$0.99 |  | +$10.35 | +$12.94 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 324 | 305 | +$3.28 | 260 | +$2.31 |  | +$10.73 | +$14.94 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 324 | 285 | +$6.07 | 260 | +$3.88 |  | +$22.41 | +$28.64 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 324 | 299 | +$5.84 | 260 | +$3.04 |  | +$20.48 | +$27.24 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 324 | 306 | +$3.94 | 260 | +$2.34 |  | +$15.28 | +$18.47 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 324 | 232 | +$0.89 | 260 | +$1.06 |  | -$5.44 | +$0.83 |
| SL 5m, 3 min left, fav 90-97c, no stop | 292 | 278 | +$6.72 | 256 | +$7.66 |  | +$30.18 | +$32.08 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 289 | 195 | +$0.18 | 255 | +$1.15 |  | -$0.84 | +$0.28 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 289 | 234 | +$2.34 | 255 | +$2.67 |  | -$0.13 | +$9.24 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 289 | 272 | +$5.07 | 255 | +$7.29 |  | +$23.91 | +$24.36 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 289 | 227 | +$2.12 | 255 | +$2.67 |  | +$4.92 | +$8.63 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 289 | 254 | +$1.97 | 255 | +$3.81 |  | -$1.41 | +$6.96 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 289 | 274 | +$6.21 | 255 | +$7.10 |  | +$26.83 | +$29.46 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 289 | 195 | +$0.18 | 255 | +$1.15 |  | -$0.84 | +$0.28 |
| SL 15m, 3 min left, fav 90-97c, no stop | 86 | 80 | -$0.14 | 74 | -$1.24 |  | -$4.19 | -$1.87 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 86 | 64 | +$1.52 | 74 | +$0.78 |  | +$3.43 | +$5.80 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 86 | 71 | +$0.92 | 74 | -$0.36 |  | +$3.34 | +$3.86 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 86 | 80 | +$0.37 | 74 | -$0.68 |  | -$1.64 | +$0.68 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 86 | 68 | +$0.43 | 74 | -$0.82 |  | +$0.35 | +$0.72 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 86 | 74 | -$0.12 | 74 | -$0.85 |  | +$1.22 | -$1.14 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 86 | 80 | +$0.22 | 74 | -$0.99 |  | -$2.37 | -$0.05 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 86 | 64 | +$1.52 | 74 | +$0.78 |  | +$3.43 | +$5.80 |
| SL 15m, 5 min left, fav 90-97c, no stop | 111 | 105 | +$1.72 | 103 | +$0.97 |  | +$2.90 | +$7.32 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 110 | 73 | +$0.74 | 102 | +$0.53 |  | +$2.98 | +$2.56 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 110 | 88 | +$1.25 | 102 | +$1.13 |  | +$3.66 | +$6.88 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 110 | 102 | +$1.33 | 102 | +$0.51 |  | +$0.27 | +$5.20 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 110 | 83 | +$1.86 | 102 | +$1.11 |  | +$5.48 | +$8.19 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 110 | 98 | +$2.53 | 102 | +$1.83 |  | +$6.95 | +$10.92 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 110 | 102 | +$1.27 | 102 | +$0.38 |  | -$0.08 | +$4.94 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 110 | 73 | +$0.74 | 102 | +$0.53 |  | +$2.98 | +$2.56 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 3383 | 1639 | -$357.91 |
| rest: favorite 70-90c | 1870 | 1324 | -$103.69 |
| rest: 3c under model | 3307 | 1563 | -$363.85 |
| rest: 15m at best bid | 1166 | 582 | -$55.65 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 14246 | $69030.40 | -$5500.40 | 59400 | 101c |
| pair bot: bid and 2c under | 23643 | $116963.60 | -$9153.60 | 102240 | 103c |
| pair bot: tight balance | 11639 | $58750.20 | -$4250.20 | 51580 | 104c |
| pair bot: all window, no balancing | 74729 | $322907.80 | -$27927.80 | 285150 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 13 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$8.97 | 49 | +$7.69 | 34 | +$1.29 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$7.66 | 124 | -$0.32 | 132 | +$7.99 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$7.29 | 124 | -$1.05 | 131 | +$8.34 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.10 | 124 | -$0.85 | 131 | +$7.95 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$5.74 | 88 | +$4.23 | 101 | +$1.51 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.88 | 121 | +$0.85 | 139 | +$3.03 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$3.81 | 124 | -$0.46 | 131 | +$4.27 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.04 | 121 | +$1.31 | 139 | +$1.73 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$2.67 | 124 | +$0.54 | 131 | +$2.13 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$2.67 | 124 | +$0.31 | 131 | +$2.35 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.34 | 121 | -$1.60 | 139 | +$3.95 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$2.31 | 121 | -$1.33 | 139 | +$3.64 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$2.29 | 12 | +$0.29 | 18 | +$2.00 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$2.01 | 121 | -$1.96 | 140 | +$3.96 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$1.83 | 51 | -$0.21 | 51 | +$2.04 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.46 | 26 | +$2.22 | 18 | -$0.76 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.15 | 124 | +$0.87 | 131 | +$0.28 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.15 | 124 | +$0.87 | 131 | +$0.28 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.13 | 51 | -$0.80 | 51 | +$1.93 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.11 | 51 | -$0.62 | 51 | +$1.74 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.06 | 121 | +$1.01 | 139 | +$0.05 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.06 | 121 | +$1.01 | 139 | +$0.05 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.99 | 121 | +$1.12 | 139 | -$0.13 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$0.97 | 52 | -$0.45 | 51 | +$1.43 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.78 | 35 | +$0.59 | 39 | +$0.19 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.78 | 35 | +$0.59 | 39 | +$0.19 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$0.74 | 21 | +$1.74 | 15 | -$1.01 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.54 | 11 | +$0.60 | 19 | -$0.06 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.53 | 51 | -$0.49 | 51 | +$1.02 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.53 | 51 | -$0.49 | 51 | +$1.02 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$0.51 | 51 | -$0.92 | 51 | +$1.43 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.38 | 51 | -$1.04 | 51 | +$1.43 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.36 | 35 | +$0.24 | 39 | -$0.61 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.68 | 35 | +$1.79 | 39 | -$2.47 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.82 | 35 | +$0.48 | 39 | -$1.30 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.85 | 35 | +$0.86 | 39 | -$1.71 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.99 | 35 | +$1.72 | 39 | -$2.71 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.24 | 35 | +$1.68 | 39 | -$2.92 | losing |
| JUMP, hold to end [No] | -$1.99 | 212 | -$1.67 | 232 | -$0.32 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$2.24 | 36 | -$2.51 | 29 | +$0.26 | losing |
| JUMP, sell when bid beats model [No] | -$4.66 | 211 | -$3.07 | 232 | -$1.59 | losing |
| near close underdog 5m | -$5.33 | 4 | -$4.27 | 1 | -$1.07 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$5.61 | 211 | -$2.84 | 232 | -$2.77 | losing |
| 15m momentum, 11 min left | -$10.88 | 181 | +$3.30 | 195 | -$14.18 | losing |
| stream copy: lock at 92%+ | -$15.43 | 747 | -$14.19 | 736 | -$1.25 | losing |
| stream copy: 92%+ or call at 1:00 | -$19.34 | 850 | -$16.49 | 865 | -$2.84 | losing |
| 15m fade, 1 min left | -$21.87 | 11 | -$5.79 | 22 | -$16.08 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$22.56 | 32 | -$13.82 | 34 | -$8.74 | losing |
| JUMP, sell +50% / -50% [Both] | -$23.87 | 366 | -$10.93 | 410 | -$12.94 | losing |
| JUMP, sell when bid beats model [Both] | -$24.75 | 366 | -$7.95 | 410 | -$16.80 | losing |
| JUMP, hold to end [Both] | -$25.73 | 367 | -$6.73 | 411 | -$19.00 | losing |
| JUMP any second, sell when bid beats model [No] | -$26.26 | 579 | -$10.77 | 558 | -$15.49 | losing |
| JUMP, sell +50% / -50% [Up] | -$26.27 | 200 | -$12.73 | 229 | -$13.54 | losing |
| JUMP, sell when bid beats model [Up] | -$28.65 | 200 | -$10.34 | 229 | -$18.31 | losing |
| JUMP, hold to end [Up] | -$36.75 | 200 | -$12.29 | 230 | -$24.46 | losing |
| JUMP any second, sell when bid beats model [Both] | -$59.74 | 808 | -$26.10 | 829 | -$33.64 | losing |
| JUMP any second, sell when bid beats model [Up] | -$63.68 | 558 | -$31.84 | 596 | -$31.84 | losing |
| 5m buy the 15c dip, sell +10% | -$248.20 | 666 | -$142.29 | 686 | -$105.91 | losing |
