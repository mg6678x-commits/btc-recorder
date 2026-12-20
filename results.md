# Paper results

Updated 2026-12-20 15:38 UTC. 2524 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 62 | 60 | +$3.15 | 49 | +$1.92 |  | +$14.10 | +$14.53 |
| 15m, 3 min left, 90-95c, BTC $50+ | 49 | 47 | +$1.97 | 37 | +$0.81 |  | +$11.11 | +$8.84 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 44 | 41 | +$2.11 | 31 | +$0.72 |  | +$8.35 | +$8.95 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 112 | 76 | +$1.36 | 76 | -$0.28 |  | -$4.59 | +$4.44 |
| 5m underdog, 2 min left, 25-40c | 149 | 48 | +$16.51 | 91 | +$8.13 |  | +$21.48 | +$47.55 |
| 5m volatility gap 3 sigma, 4 min left | 44 | 42 | +$2.68 | 33 | +$2.71 |  | +$14.83 | +$15.99 |
| 15m momentum, 11 min left | 487 | 294 | +$1.93 | 406 | -$13.93 |  | +$10.53 | -$1.22 |
| 15m fade, 1 min left | 49 | 19 | -$20.76 | 37 | -$24.99 |  | -$36.73 | -$50.19 |
| 15m BTC-only model, 2 min left, 12c edge | 103 | 26 | -$18.07 | 72 | -$27.08 |  | -$30.40 | -$41.70 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 257 | 230 | +$10.91 | 197 | +$6.25 |  | +$40.25 | +$54.00 |
| 5m buy the 15c dip, sell +10% | 1716 | 1239 | -$212.40 | 1469 | -$260.90 |  | -$606.60 | -$901.64 |
| JUMP, sell when bid beats model [Up] | 650 | 420 | -$29.85 | 462 | -$26.21 | -$85.77 | -$75.88 | -$119.35 |
| JUMP, sell when bid beats model [No] | 686 | 438 | +$7.61 | 484 | -$3.92 | +$25.99 | +$26.28 | +$44.20 |
| JUMP, sell when bid beats model [Both] | 1142 | 745 | -$19.09 | 843 | -$21.26 | -$53.95 | -$72.11 | -$73.08 |
| JUMP, sell +50% / -50% [Up] | 650 | 447 | -$18.67 | 462 | -$23.35 | -$65.32 | -$27.43 | -$67.02 |
| JUMP, sell +50% / -50% [No] | 686 | 508 | +$4.68 | 484 | -$1.63 | +$14.66 | +$33.68 | +$24.51 |
| JUMP, sell +50% / -50% [Both] | 1142 | 829 | -$9.40 | 843 | -$17.34 | -$48.53 | +$4.84 | -$31.36 |
| JUMP, hold to end [Up] | 653 | 492 | -$39.63 | 464 | -$32.92 | -$120.86 | -$127.79 | -$173.54 |
| JUMP, hold to end [No] | 688 | 555 | +$1.85 | 485 | +$0.54 | +$38.35 | +$39.16 | +$4.81 |
| JUMP, hold to end [Both] | 1146 | 916 | -$17.74 | 846 | -$19.42 | -$49.80 | -$38.63 | -$75.28 |
| JUMP any second, sell when bid beats model [Up] | 1260 | 670 | -$43.31 | 1253 | -$67.60 | -$75.65 | -$110.08 | -$163.84 |
| JUMP any second, sell when bid beats model [No] | 1242 | 580 | +$1.52 | 1235 | -$33.38 | +$16.02 | -$12.95 | +$1.67 |
| JUMP any second, sell when bid beats model [Both] | 1782 | 965 | -$39.12 | 1774 | -$72.26 | -$47.45 | -$133.78 | -$162.46 |
| stream copy: lock at 92%+ | 1609 | 1485 | -$9.30 | 1601 | -$12.48 |  | -$25.18 | -$43.00 |
| stream copy: 92%+ or call at 1:00 | 1876 | 1674 | -$14.37 | 1859 | -$18.69 |  | -$21.34 | -$57.36 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 348 | 329 | +$4.04 | 279 | +$2.23 |  | +$14.98 | +$18.89 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 347 | 249 | +$1.19 | 278 | +$1.20 |  | -$4.28 | +$2.03 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 347 | 292 | +$3.57 | 278 | +$1.45 |  | +$12.34 | +$15.99 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 347 | 327 | +$3.82 | 278 | +$2.53 |  | +$12.24 | +$17.53 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 347 | 306 | +$6.94 | 278 | +$4.31 |  | +$26.33 | +$32.85 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 347 | 321 | +$6.73 | 278 | +$3.57 |  | +$23.79 | +$31.63 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 347 | 328 | +$4.48 | 278 | +$2.56 |  | +$16.78 | +$21.06 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 347 | 249 | +$1.15 | 278 | +$1.20 |  | -$4.45 | +$1.87 |
| SL 5m, 3 min left, fav 90-97c, no stop | 307 | 292 | +$6.87 | 267 | +$7.51 |  | +$30.15 | +$32.77 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 303 | 206 | +$0.13 | 265 | +$0.90 |  | -$1.11 | -$0.08 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 303 | 246 | +$2.42 | 265 | +$2.32 |  | -$0.57 | +$9.39 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 303 | 285 | +$5.36 | 265 | +$7.22 |  | +$24.53 | +$25.71 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 303 | 239 | +$2.03 | 265 | +$2.23 |  | +$3.64 | +$7.96 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 303 | 267 | +$2.38 | 265 | +$3.80 |  | -$0.19 | +$8.91 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 303 | 287 | +$6.43 | 265 | +$7.00 |  | +$27.12 | +$30.47 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 303 | 206 | +$0.13 | 265 | +$0.90 |  | -$1.11 | -$0.08 |
| SL 15m, 3 min left, fav 90-97c, no stop | 99 | 93 | +$0.80 | 84 | -$0.50 |  | -$0.05 | +$2.88 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 99 | 71 | +$1.27 | 84 | +$0.64 |  | +$2.50 | +$4.36 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 99 | 83 | +$1.61 | 84 | +$0.38 |  | +$5.78 | +$7.20 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 99 | 93 | +$1.32 | 84 | +$0.06 |  | +$2.50 | +$5.43 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 99 | 79 | +$0.90 | 84 | -$0.24 |  | +$0.82 | +$2.88 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 99 | 87 | +$0.83 | 84 | -$0.11 |  | +$5.36 | +$3.61 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 99 | 93 | +$1.17 | 84 | -$0.25 |  | +$1.78 | +$4.70 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 99 | 71 | +$1.27 | 84 | +$0.64 |  | +$2.50 | +$4.36 |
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
| rest: at best bid | 3664 | 1775 | -$375.65 |
| rest: favorite 70-90c | 2026 | 1427 | -$121.21 |
| rest: 3c under model | 3583 | 1694 | -$369.70 |
| rest: 15m at best bid | 1262 | 630 | -$57.85 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 15442 | $74794.40 | -$6004.40 | 64330 | 101c |
| pair bot: bid and 2c under | 25661 | $127011.70 | -$10121.70 | 110900 | 103c |
| pair bot: tight balance | 12640 | $63821.40 | -$4721.40 | 56030 | 104c |
| pair bot: all window, no balancing | 81113 | $350658.40 | -$30938.40 | 309460 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 11 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$8.13 | 55 | +$11.20 | 36 | -$3.07 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, no stop | +$7.51 | 138 | -$0.44 | 129 | +$7.95 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$7.22 | 138 | -$1.16 | 127 | +$8.39 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.00 | 138 | -$0.96 | 127 | +$7.96 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$6.25 | 97 | +$4.70 | 100 | +$1.55 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.31 | 134 | +$0.83 | 144 | +$3.49 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$3.80 | 138 | -$1.18 | 127 | +$4.97 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.57 | 134 | +$0.58 | 144 | +$2.99 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$2.71 | 14 | +$0.69 | 19 | +$2.02 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.56 | 134 | -$1.72 | 144 | +$4.28 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$2.53 | 134 | -$1.44 | 144 | +$3.98 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$2.32 | 138 | -$0.02 | 127 | +$2.35 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$2.23 | 138 | +$0.90 | 127 | +$1.33 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$2.23 | 134 | -$2.07 | 145 | +$4.30 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.09 | 56 | +$0.11 | 51 | +$1.98 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.92 | 28 | +$2.37 | 21 | -$0.45 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.45 | 134 | -$0.43 | 144 | +$1.88 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.39 | 56 | -$0.48 | 51 | +$1.87 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.37 | 56 | -$0.30 | 51 | +$1.67 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$1.23 | 57 | -$0.13 | 51 | +$1.36 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.20 | 134 | +$0.16 | 144 | +$1.04 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.20 | 134 | +$0.16 | 144 | +$1.04 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.90 | 138 | +$0.68 | 127 | +$0.22 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.90 | 138 | +$0.68 | 127 | +$0.22 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$0.81 | 23 | +$1.90 | 14 | -$1.09 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$0.77 | 56 | -$0.59 | 51 | +$1.36 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.72 | 11 | +$0.60 | 20 | +$0.12 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.64 | 37 | +$0.74 | 47 | -$0.10 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.64 | 37 | +$0.74 | 47 | -$0.10 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.64 | 56 | -$0.72 | 51 | +$1.36 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.58 | 56 | -$0.54 | 51 | +$1.12 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.58 | 56 | -$0.54 | 51 | +$1.12 | watch: only one half is positive |
| JUMP, hold to end [No] | +$0.54 | 230 | -$1.18 | 255 | +$1.72 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | +$0.38 | 37 | +$0.40 | 47 | -$0.02 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.06 | 37 | +$1.94 | 47 | -$1.88 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.11 | 37 | +$1.01 | 47 | -$1.12 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.24 | 37 | +$0.64 | 47 | -$0.87 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.25 | 37 | +$1.87 | 47 | -$2.13 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$0.28 | 46 | -$0.39 | 30 | +$0.11 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.50 | 37 | +$1.83 | 47 | -$2.34 | losing |
| JUMP, sell +50% / -50% [No] | -$1.63 | 229 | -$4.50 | 255 | +$2.87 | losing |
| JUMP, sell when bid beats model [No] | -$3.92 | 229 | -$4.08 | 255 | +$0.15 | losing |
| near close underdog 5m | -$5.33 | 4 | -$4.27 | 1 | -$1.07 | unproven: under 30 trades |
| stream copy: lock at 92%+ | -$12.48 | 809 | -$11.91 | 792 | -$0.58 | losing |
| 15m momentum, 11 min left | -$13.93 | 196 | -$4.19 | 210 | -$9.74 | losing |
| JUMP, sell +50% / -50% [Both] | -$17.34 | 397 | -$16.05 | 446 | -$1.29 | losing |
| stream copy: 92%+ or call at 1:00 | -$18.69 | 925 | -$13.04 | 934 | -$5.65 | losing |
| JUMP, hold to end [Both] | -$19.42 | 398 | -$13.08 | 448 | -$6.34 | losing |
| JUMP, sell when bid beats model [Both] | -$21.26 | 397 | -$12.02 | 446 | -$9.23 | losing |
| JUMP, sell +50% / -50% [Up] | -$23.35 | 220 | -$17.38 | 242 | -$5.97 | losing |
| 15m fade, 1 min left | -$24.99 | 13 | -$7.91 | 24 | -$17.08 | losing |
| JUMP, sell when bid beats model [Up] | -$26.21 | 220 | -$14.62 | 242 | -$11.59 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$27.08 | 39 | -$21.19 | 33 | -$5.89 | losing |
| JUMP, hold to end [Up] | -$32.92 | 220 | -$18.66 | 244 | -$14.26 | losing |
| JUMP any second, sell when bid beats model [No] | -$33.38 | 620 | -$12.12 | 615 | -$21.25 | losing |
| JUMP any second, sell when bid beats model [Up] | -$67.60 | 612 | -$35.35 | 641 | -$32.25 | losing |
| JUMP any second, sell when bid beats model [Both] | -$72.26 | 877 | -$32.88 | 897 | -$39.38 | losing |
| 5m buy the 15c dip, sell +10% | -$260.90 | 729 | -$154.41 | 740 | -$106.49 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 389 | 268 | +$30.73 | -$16.54 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 281 | 195 | +$15.83 | -$12.33 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 384 | 267 | +$30.69 | -$13.18 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 276 | 196 | +$22.37 | -$9.20 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 361 | 264 | +$40.26 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 263 | 193 | +$26.29 | -$12.23 | -$1.62 |
