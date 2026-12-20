# Paper results

Updated 2026-12-20 19:39 UTC. 2588 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 64 | 61 | +$2.22 | 51 | +$0.98 |  | +$9.17 | +$9.82 |
| 15m, 3 min left, 90-95c, BTC $50+ | 50 | 47 | +$0.97 | 38 | -$0.20 |  | +$8.10 | +$3.83 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 44 | 41 | +$2.11 | 31 | +$0.72 |  | +$8.35 | +$8.95 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 112 | 76 | +$1.36 | 76 | -$0.28 |  | -$4.59 | +$4.44 |
| 5m underdog, 2 min left, 25-40c | 151 | 48 | +$14.48 | 91 | +$8.13 |  | +$19.45 | +$45.52 |
| 5m volatility gap 3 sigma, 4 min left | 44 | 42 | +$2.68 | 33 | +$2.71 |  | +$14.83 | +$15.99 |
| 15m momentum, 11 min left | 501 | 302 | +$0.52 | 418 | -$14.90 |  | +$10.85 | -$7.27 |
| 15m fade, 1 min left | 49 | 19 | -$20.76 | 37 | -$24.99 |  | -$36.73 | -$50.19 |
| 15m BTC-only model, 2 min left, 12c edge | 106 | 26 | -$21.12 | 74 | -$29.21 |  | -$33.45 | -$44.75 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 260 | 233 | +$11.30 | 200 | +$6.60 |  | +$41.93 | +$55.98 |
| 5m buy the 15c dip, sell +10% | 1763 | 1277 | -$212.77 | 1510 | -$268.00 |  | -$613.52 | -$905.00 |
| JUMP, sell when bid beats model [Up] | 666 | 427 | -$33.39 | 474 | -$28.16 | -$96.38 | -$85.08 | -$132.54 |
| JUMP, sell when bid beats model [No] | 704 | 449 | +$7.76 | 501 | -$4.00 | +$25.24 | +$23.70 | +$43.45 |
| JUMP, sell when bid beats model [Both] | 1169 | 760 | -$21.37 | 866 | -$22.29 | -$59.48 | -$81.04 | -$85.10 |
| JUMP, sell +50% / -50% [Up] | 666 | 454 | -$22.80 | 474 | -$26.30 | -$77.74 | -$37.37 | -$81.97 |
| JUMP, sell +50% / -50% [No] | 704 | 519 | +$2.81 | 501 | -$3.07 | +$9.04 | +$25.30 | +$13.68 |
| JUMP, sell +50% / -50% [Both] | 1169 | 844 | -$13.33 | 866 | -$19.96 | -$57.04 | -$7.76 | -$50.06 |
| JUMP, hold to end [Up] | 669 | 505 | -$39.38 | 476 | -$31.63 | -$124.79 | -$121.88 | -$171.49 |
| JUMP, hold to end [No] | 706 | 567 | -$1.56 | 502 | -$3.32 | +$30.13 | +$23.22 | -$13.49 |
| JUMP, hold to end [Both] | 1173 | 936 | -$20.94 | 869 | -$23.09 | -$56.25 | -$51.99 | -$93.09 |
| JUMP any second, sell when bid beats model [Up] | 1291 | 685 | -$45.13 | 1284 | -$70.80 | -$78.00 | -$115.59 | -$176.99 |
| JUMP any second, sell when bid beats model [No] | 1274 | 595 | +$0.14 | 1267 | -$34.95 | +$12.48 | -$16.93 | -$4.66 |
| JUMP any second, sell when bid beats model [Both] | 1828 | 990 | -$39.14 | 1820 | -$73.06 | -$47.30 | -$136.69 | -$163.31 |
| stream copy: lock at 92%+ | 1645 | 1519 | -$8.83 | 1636 | -$12.17 |  | -$24.60 | -$40.85 |
| stream copy: 92%+ or call at 1:00 | 1923 | 1715 | -$14.36 | 1906 | -$17.86 |  | -$20.58 | -$56.99 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 362 | 342 | +$3.83 | 290 | +$1.83 |  | +$13.22 | +$17.79 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 361 | 258 | +$1.05 | 289 | +$1.08 |  | -$5.15 | +$1.21 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 361 | 302 | +$2.99 | 289 | +$0.81 |  | +$8.71 | +$12.86 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 361 | 339 | +$3.24 | 289 | +$1.37 |  | +$8.26 | +$14.53 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 361 | 315 | +$5.95 | 289 | +$3.41 |  | +$22.06 | +$27.76 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 361 | 333 | +$6.35 | 289 | +$3.10 |  | +$20.80 | +$29.62 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 361 | 341 | +$4.26 | 289 | +$2.17 |  | +$15.02 | +$19.96 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 361 | 258 | +$1.02 | 289 | +$1.08 |  | -$5.31 | +$1.05 |
| SL 5m, 3 min left, fav 90-97c, no stop | 311 | 296 | +$7.27 | 271 | +$7.89 |  | +$32.15 | +$34.77 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 307 | 209 | +$0.31 | 269 | +$1.05 |  | -$0.66 | +$0.69 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 307 | 249 | +$2.39 | 269 | +$2.27 |  | -$1.12 | +$9.17 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 307 | 289 | +$5.76 | 269 | +$7.61 |  | +$26.53 | +$27.71 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 307 | 242 | +$2.15 | 269 | +$2.48 |  | +$3.81 | +$8.46 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 307 | 271 | +$2.78 | 269 | +$4.18 |  | +$1.81 | +$10.91 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 307 | 291 | +$6.83 | 269 | +$7.38 |  | +$29.12 | +$32.47 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 307 | 209 | +$0.31 | 269 | +$1.05 |  | -$0.66 | +$0.69 |
| SL 15m, 3 min left, fav 90-97c, no stop | 101 | 94 | -$0.12 | 86 | -$1.44 |  | -$4.98 | -$1.83 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 101 | 72 | +$1.21 | 86 | +$0.57 |  | +$2.31 | +$4.11 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 101 | 84 | +$1.41 | 86 | +$0.03 |  | +$5.31 | +$6.12 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 101 | 94 | +$1.05 | 86 | -$0.33 |  | +$0.88 | +$4.02 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 101 | 80 | +$0.79 | 86 | -$0.37 |  | +$0.51 | +$2.23 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 101 | 88 | +$0.23 | 86 | -$0.55 |  | +$2.07 | +$0.54 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 101 | 94 | +$0.24 | 86 | -$1.19 |  | -$3.16 | -$0.01 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 101 | 72 | +$1.21 | 86 | +$0.57 |  | +$2.31 | +$4.11 |
| SL 15m, 5 min left, fav 90-97c, no stop | 118 | 112 | +$2.10 | 108 | +$1.23 |  | +$4.83 | +$9.24 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 117 | 79 | +$0.93 | 107 | +$0.58 |  | +$3.64 | +$3.44 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 117 | 95 | +$1.63 | 107 | +$1.39 |  | +$5.58 | +$8.80 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 117 | 109 | +$1.71 | 107 | +$0.77 |  | +$2.19 | +$7.12 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 117 | 90 | +$2.25 | 107 | +$1.37 |  | +$7.32 | +$10.11 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 117 | 105 | +$2.91 | 107 | +$2.09 |  | +$8.87 | +$12.84 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 117 | 109 | +$1.66 | 107 | +$0.64 |  | +$1.85 | +$6.86 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 117 | 79 | +$0.93 | 107 | +$0.58 |  | +$3.64 | +$3.44 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 3758 | 1821 | -$380.90 |
| rest: favorite 70-90c | 2076 | 1465 | -$120.31 |
| rest: 3c under model | 3677 | 1740 | -$377.20 |
| rest: 15m at best bid | 1294 | 646 | -$58.40 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 15860 | $76853.70 | -$6193.70 | 66100 | 101c |
| pair bot: bid and 2c under | 26355 | $130494.00 | -$10374.00 | 113910 | 103c |
| pair bot: tight balance | 12987 | $65599.80 | -$4849.80 | 57600 | 104c |
| pair bot: all window, no balancing | 83347 | $360410.50 | -$31830.50 | 317920 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 10 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$8.13 | 56 | +$10.15 | 35 | -$2.02 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, no stop | +$7.89 | 142 | -$0.15 | 129 | +$8.04 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$7.61 | 142 | -$0.87 | 127 | +$8.48 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.38 | 142 | -$0.67 | 127 | +$8.05 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$6.60 | 102 | +$4.30 | 98 | +$2.30 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$4.18 | 142 | -$1.33 | 127 | +$5.51 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.41 | 140 | +$1.08 | 149 | +$2.33 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.10 | 140 | +$0.24 | 149 | +$2.85 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$2.71 | 14 | +$0.69 | 19 | +$2.02 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$2.48 | 142 | +$0.75 | 127 | +$1.74 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$2.27 | 142 | -$0.07 | 127 | +$2.34 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.17 | 140 | -$2.29 | 149 | +$4.46 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.09 | 56 | +$0.11 | 51 | +$1.98 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$1.83 | 140 | -$2.65 | 150 | +$4.48 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.39 | 56 | -$0.48 | 51 | +$1.87 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.37 | 56 | -$0.30 | 51 | +$1.67 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$1.37 | 140 | -$2.02 | 149 | +$3.39 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$1.23 | 57 | -$0.13 | 51 | +$1.36 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.08 | 140 | +$0.43 | 149 | +$0.65 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.08 | 140 | +$0.43 | 149 | +$0.65 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.05 | 142 | +$0.82 | 127 | +$0.23 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.05 | 142 | +$0.82 | 127 | +$0.23 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.98 | 29 | +$2.44 | 22 | -$1.46 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.81 | 140 | -$0.22 | 149 | +$1.03 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$0.77 | 56 | -$0.59 | 51 | +$1.36 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.72 | 14 | +$0.93 | 17 | -$0.21 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.64 | 56 | -$0.72 | 51 | +$1.36 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.58 | 56 | -$0.54 | 51 | +$1.12 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.58 | 56 | -$0.54 | 51 | +$1.12 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.57 | 38 | +$0.81 | 48 | -$0.25 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.57 | 38 | +$0.81 | 48 | -$0.25 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | +$0.03 | 38 | +$0.47 | 48 | -$0.44 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.20 | 24 | +$1.97 | 14 | -$2.16 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$0.28 | 48 | -$0.78 | 28 | +$0.49 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.33 | 38 | +$2.01 | 48 | -$2.34 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.37 | 38 | +$0.71 | 48 | -$1.07 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.55 | 38 | +$1.08 | 48 | -$1.63 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.19 | 38 | +$1.94 | 48 | -$3.13 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.44 | 38 | +$1.90 | 48 | -$3.34 | losing |
| JUMP, sell +50% / -50% [No] | -$3.07 | 238 | -$4.13 | 263 | +$1.07 | losing |
| JUMP, hold to end [No] | -$3.32 | 239 | +$0.23 | 263 | -$3.55 | losing |
| JUMP, sell when bid beats model [No] | -$4.00 | 238 | -$3.85 | 263 | -$0.15 | losing |
| near close underdog 5m | -$5.33 | 4 | -$4.27 | 1 | -$1.07 | unproven: under 30 trades |
| stream copy: lock at 92%+ | -$12.17 | 831 | -$14.41 | 805 | +$2.23 | losing |
| 15m momentum, 11 min left | -$14.90 | 202 | -$2.63 | 216 | -$12.27 | losing |
| stream copy: 92%+ or call at 1:00 | -$17.86 | 950 | -$17.47 | 956 | -$0.39 | losing |
| JUMP, sell +50% / -50% [Both] | -$19.96 | 410 | -$17.78 | 456 | -$2.18 | losing |
| JUMP, sell when bid beats model [Both] | -$22.29 | 410 | -$13.36 | 456 | -$8.93 | losing |
| JUMP, hold to end [Both] | -$23.09 | 411 | -$16.16 | 458 | -$6.93 | losing |
| 15m fade, 1 min left | -$24.99 | 15 | -$10.04 | 22 | -$14.95 | losing |
| JUMP, sell +50% / -50% [Up] | -$26.30 | 227 | -$19.55 | 247 | -$6.75 | losing |
| JUMP, sell when bid beats model [Up] | -$28.16 | 227 | -$16.51 | 247 | -$11.65 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$29.21 | 40 | -$22.24 | 34 | -$6.96 | losing |
| JUMP, hold to end [Up] | -$31.63 | 227 | -$22.18 | 249 | -$9.45 | losing |
| JUMP any second, sell when bid beats model [No] | -$34.95 | 636 | -$11.83 | 631 | -$23.12 | losing |
| JUMP any second, sell when bid beats model [Up] | -$70.80 | 630 | -$39.57 | 654 | -$31.23 | losing |
| JUMP any second, sell when bid beats model [Both] | -$73.06 | 901 | -$35.36 | 919 | -$37.70 | losing |
| 5m buy the 15c dip, sell +10% | -$268.00 | 751 | -$153.90 | 759 | -$114.10 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 394 | 271 | +$29.10 | -$16.54 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 284 | 198 | +$16.18 | -$12.33 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 389 | 270 | +$29.05 | -$13.18 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 279 | 199 | +$22.72 | -$9.20 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 366 | 267 | +$38.63 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 266 | 196 | +$26.64 | -$12.23 | -$1.62 |
