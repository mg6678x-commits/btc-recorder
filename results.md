# Paper results

Updated 2026-12-26 08:23 UTC. 4682 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 115 | 108 | +$2.21 | 96 | +$1.51 |  | +$10.31 | +$10.46 |
| 15m, 3 min left, 90-95c, BTC $50+ | 84 | 77 | -$0.51 | 66 | -$1.08 |  | +$1.61 | -$2.95 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 68 | 63 | +$3.19 | 49 | +$0.94 |  | +$12.01 | +$14.03 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 232 | 154 | -$4.66 | 155 | -$8.83 |  | -$24.74 | -$29.20 |
| 5m underdog, 2 min left, 25-40c | 281 | 88 | +$12.37 | 180 | +$0.13 |  | +$7.44 | +$36.16 |
| 5m volatility gap 3 sigma, 4 min left | 77 | 72 | +$3.43 | 59 | +$2.44 |  | +$20.00 | +$19.60 |
| 15m momentum, 11 min left | 885 | 540 | -$2.95 | 748 | -$20.58 |  | -$33.23 | -$53.15 |
| 15m fade, 1 min left | 84 | 34 | +$12.85 | 62 | +$12.31 |  | -$16.86 | -$47.75 |
| 15m BTC-only model, 2 min left, 12c edge | 193 | 48 | -$38.04 | 145 | -$55.63 |  | -$63.23 | -$81.63 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 422 | 372 | +$13.24 | 333 | +$8.27 |  | +$51.71 | +$65.33 |
| 5m buy the 15c dip, sell +10% | 3204 | 2317 | -$386.29 | 2740 | -$534.62 |  | -$1108.39 | -$1671.09 |
| JUMP, sell when bid beats model [Up] | 1227 | 843 | -$21.65 | 861 | -$22.20 | -$57.89 | -$75.27 | -$99.59 |
| JUMP, sell when bid beats model [No] | 1228 | 779 | +$4.54 | 898 | -$11.55 | +$18.73 | +$18.31 | +$39.03 |
| JUMP, sell when bid beats model [Both] | 2127 | 1427 | -$16.57 | 1588 | -$24.09 | -$34.84 | -$56.79 | -$71.75 |
| JUMP, sell +50% / -50% [Up] | 1227 | 881 | -$15.47 | 861 | -$30.17 | -$55.14 | -$23.04 | -$56.25 |
| JUMP, sell +50% / -50% [No] | 1228 | 909 | +$7.31 | 898 | -$2.25 | +$17.29 | +$47.47 | +$44.62 |
| JUMP, sell +50% / -50% [Both] | 2127 | 1573 | -$3.99 | 1588 | -$22.97 | -$31.52 | +$32.19 | -$11.99 |
| JUMP, hold to end [Up] | 1233 | 963 | -$42.96 | 866 | -$41.82 | -$122.09 | -$175.00 | -$196.32 |
| JUMP, hold to end [No] | 1236 | 998 | +$10.29 | 901 | +$6.99 | +$48.32 | +$72.20 | +$47.03 |
| JUMP, hold to end [Both] | 2138 | 1727 | -$20.92 | 1595 | -$31.73 | -$61.28 | -$34.24 | -$87.24 |
| JUMP any second, sell when bid beats model [Up] | 2307 | 1275 | -$27.97 | 2296 | -$75.95 | -$33.79 | -$85.10 | -$112.63 |
| JUMP any second, sell when bid beats model [No] | 2282 | 1055 | -$23.02 | 2268 | -$81.30 | -$14.72 | -$81.38 | -$62.33 |
| JUMP any second, sell when bid beats model [Both] | 3317 | 1824 | -$33.94 | 3304 | -$95.54 | -$21.09 | -$154.41 | -$154.42 |
| stream copy: lock at 92%+ | 2982 | 2759 | -$9.71 | 2963 | -$15.78 |  | -$36.90 | -$46.56 |
| stream copy: 92%+ or call at 1:00 | 3489 | 3125 | -$17.72 | 3456 | -$17.99 |  | -$41.10 | -$73.15 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 656 | 618 | +$5.91 | 524 | +$6.22 |  | +$13.95 | +$26.84 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 653 | 461 | +$1.59 | 521 | +$0.92 |  | -$4.05 | +$4.00 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 653 | 540 | +$4.37 | 521 | +$1.31 |  | +$10.10 | +$18.89 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 653 | 611 | +$4.10 | 521 | +$4.08 |  | +$3.03 | +$17.27 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 653 | 557 | +$7.95 | 521 | +$4.66 |  | +$24.60 | +$36.11 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 653 | 592 | +$7.08 | 521 | +$4.39 |  | +$20.36 | +$32.94 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 653 | 614 | +$5.25 | 521 | +$5.41 |  | +$9.79 | +$23.49 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 653 | 461 | +$1.56 | 521 | +$0.92 |  | -$4.21 | +$3.84 |
| SL 5m, 3 min left, fav 90-97c, no stop | 536 | 507 | +$8.88 | 472 | +$8.70 |  | +$38.83 | +$41.58 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 532 | 376 | +$3.56 | 470 | +$3.08 |  | +$9.44 | +$13.87 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 532 | 444 | +$8.16 | 470 | +$6.14 |  | +$24.33 | +$37.25 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 532 | 500 | +$7.90 | 470 | +$8.79 |  | +$35.92 | +$37.23 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 532 | 434 | +$7.88 | 470 | +$6.83 |  | +$26.15 | +$35.73 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 532 | 475 | +$7.90 | 470 | +$7.55 |  | +$21.86 | +$36.02 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 532 | 502 | +$8.63 | 470 | +$8.38 |  | +$36.79 | +$40.27 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 532 | 376 | +$3.56 | 470 | +$3.08 |  | +$9.44 | +$13.87 |
| SL 15m, 3 min left, fav 90-97c, no stop | 194 | 180 | -$1.01 | 167 | -$1.21 |  | -$10.41 | -$5.92 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 194 | 134 | +$0.77 | 167 | +$0.96 |  | -$0.52 | +$0.63 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 194 | 155 | -$0.10 | 167 | -$0.57 |  | -$0.30 | -$2.18 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 194 | 179 | +$1.01 | 167 | +$0.94 |  | -$0.63 | +$3.98 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 194 | 151 | -$1.27 | 167 | -$1.67 |  | -$9.20 | -$9.23 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 194 | 167 | -$1.31 | 167 | -$1.40 |  | -$6.21 | -$7.82 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 194 | 179 | -$0.06 | 167 | -$0.56 |  | -$5.98 | -$1.29 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 194 | 134 | +$0.77 | 167 | +$0.96 |  | -$0.52 | +$0.63 |
| SL 15m, 5 min left, fav 90-97c, no stop | 218 | 209 | +$5.65 | 198 | +$4.88 |  | +$20.70 | +$26.84 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 216 | 150 | +$2.04 | 196 | +$0.52 |  | +$5.59 | +$7.71 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 216 | 179 | +$2.87 | 196 | +$2.08 |  | +$7.35 | +$14.32 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 216 | 203 | +$4.37 | 196 | +$3.50 |  | +$11.91 | +$20.04 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 216 | 170 | +$1.81 | 196 | +$1.32 |  | +$1.61 | +$6.95 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 216 | 193 | +$3.84 | 196 | +$2.95 |  | +$10.33 | +$17.11 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 216 | 203 | +$4.46 | 196 | +$3.15 |  | +$12.32 | +$20.53 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 216 | 150 | +$2.04 | 196 | +$0.52 |  | +$5.59 | +$7.71 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 6832 | 3327 | -$578.20 |
| rest: favorite 70-90c | 3705 | 2632 | -$189.30 |
| rest: 3c under model | 6682 | 3176 | -$601.72 |
| rest: 15m at best bid | 2342 | 1170 | -$118.76 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 28914 | $140138.20 | -$10768.20 | 120770 | 101c |
| pair bot: bid and 2c under | 48178 | $238443.70 | -$18113.70 | 208900 | 102c |
| pair bot: tight balance | 23744 | $119858.70 | -$8608.70 | 105550 | 104c |
| pair bot: all window, no balancing | 151263 | $653034.90 | -$59614.90 | 575580 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 22 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 15m fade, 1 min left | +$12.31 | 34 | -$22.92 | 28 | +$35.23 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$8.79 | 256 | +$7.39 | 214 | +$1.41 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$8.70 | 258 | +$7.87 | 214 | +$0.83 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$8.38 | 256 | +$7.19 | 214 | +$1.19 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$8.27 | 189 | +$5.74 | 144 | +$2.53 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$7.55 | 256 | +$3.90 | 214 | +$3.64 | holding up |
| JUMP, hold to end [No] | +$6.99 | 446 | -$0.88 | 455 | +$7.87 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$6.83 | 256 | +$2.76 | 214 | +$4.07 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$6.22 | 261 | +$2.01 | 263 | +$4.21 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$6.14 | 256 | +$2.77 | 214 | +$3.37 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.41 | 260 | +$2.34 | 261 | +$3.07 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$4.88 | 103 | +$0.97 | 95 | +$3.91 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.66 | 260 | +$3.88 | 261 | +$0.79 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$4.39 | 260 | +$3.04 | 261 | +$1.34 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$4.08 | 260 | +$2.31 | 261 | +$1.77 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$3.50 | 102 | +$0.51 | 94 | +$2.99 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.15 | 102 | +$0.38 | 94 | +$2.77 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.08 | 256 | +$1.24 | 214 | +$1.84 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.08 | 256 | +$1.24 | 214 | +$1.84 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.95 | 102 | +$1.83 | 94 | +$1.12 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$2.44 | 31 | +$2.50 | 28 | -$0.06 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$2.08 | 102 | +$1.13 | 94 | +$0.95 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.51 | 45 | +$1.61 | 51 | -$0.10 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.32 | 102 | +$1.11 | 94 | +$0.21 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.31 | 260 | +$0.99 | 261 | +$0.32 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.96 | 76 | +$0.98 | 91 | -$0.02 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.96 | 76 | +$0.98 | 91 | -$0.02 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.94 | 76 | -$0.47 | 91 | +$1.42 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.94 | 30 | +$0.54 | 19 | +$0.40 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.92 | 260 | +$1.06 | 261 | -$0.15 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.92 | 260 | +$1.06 | 261 | -$0.15 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.52 | 102 | +$0.53 | 94 | -$0.01 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.52 | 102 | +$0.53 | 94 | -$0.01 | watch: only one half is positive |
| 5m underdog, 2 min left, 25-40c | +$0.13 | 85 | +$14.42 | 95 | -$14.29 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.56 | 76 | -$0.79 | 91 | +$0.23 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.57 | 76 | -$0.16 | 91 | -$0.42 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.08 | 36 | +$0.74 | 30 | -$1.82 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.21 | 76 | -$1.04 | 91 | -$0.17 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.40 | 76 | -$0.64 | 91 | -$0.75 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.67 | 76 | -$0.62 | 91 | -$1.05 | losing |
| JUMP, sell +50% / -50% [No] | -$2.25 | 445 | -$4.65 | 453 | +$2.40 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$8.83 | 67 | -$1.40 | 88 | -$7.43 | losing |
| JUMP, sell when bid beats model [No] | -$11.55 | 445 | -$3.55 | 453 | -$8.00 | losing |
| stream copy: lock at 92%+ | -$15.78 | 1497 | -$16.47 | 1466 | +$0.70 | losing |
| stream copy: 92%+ or call at 1:00 | -$17.99 | 1732 | -$20.58 | 1724 | +$2.59 | losing |
| 15m momentum, 11 min left | -$20.58 | 379 | -$10.78 | 369 | -$9.79 | losing |
| JUMP, sell when bid beats model [Up] | -$22.20 | 433 | -$29.22 | 428 | +$7.03 | losing |
| JUMP, sell +50% / -50% [Both] | -$22.97 | 781 | -$24.17 | 807 | +$1.20 | losing |
| JUMP, sell when bid beats model [Both] | -$24.09 | 781 | -$24.69 | 807 | +$0.59 | losing |
| JUMP, sell +50% / -50% [Up] | -$30.17 | 433 | -$27.07 | 428 | -$3.10 | losing |
| JUMP, hold to end [Both] | -$31.73 | 784 | -$25.20 | 811 | -$6.53 | losing |
| JUMP, hold to end [Up] | -$41.82 | 435 | -$36.86 | 431 | -$4.96 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$55.63 | 67 | -$23.62 | 78 | -$32.01 | losing |
| JUMP any second, sell when bid beats model [Up] | -$75.95 | 1165 | -$66.90 | 1131 | -$9.05 | losing |
| JUMP any second, sell when bid beats model [No] | -$81.30 | 1148 | -$25.44 | 1120 | -$55.86 | losing |
| JUMP any second, sell when bid beats model [Both] | -$95.54 | 1652 | -$63.20 | 1652 | -$32.34 | losing |
| 5m buy the 15c dip, sell +10% | -$534.62 | 1365 | -$251.40 | 1375 | -$283.22 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 681 | 447 | +$29.87 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 502 | 333 | +$11.00 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 671 | 444 | +$29.53 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 494 | 333 | +$16.98 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 627 | 436 | +$45.54 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 466 | 327 | +$28.62 | -$14.90 | -$1.62 |
