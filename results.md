# Paper results

Updated 2026-12-28 00:36 UTC. 5325 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 132 | 124 | +$2.45 | 112 | +$1.66 |  | +$10.78 | +$11.59 |
| 15m, 3 min left, 90-95c, BTC $50+ | 93 | 85 | -$0.94 | 75 | -$1.51 |  | -$1.27 | -$5.18 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 77 | 71 | +$3.16 | 56 | +$0.73 |  | +$10.65 | +$13.74 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 248 | 169 | +$1.71 | 166 | -$4.36 |  | +$4.50 | +$2.12 |
| 5m underdog, 2 min left, 25-40c | 317 | 97 | +$3.64 | 209 | -$4.09 |  | -$6.10 | +$22.08 |
| 5m volatility gap 3 sigma, 4 min left | 91 | 85 | +$4.62 | 69 | +$2.95 |  | +$25.15 | +$25.52 |
| 15m momentum, 11 min left | 999 | 610 | -$0.08 | 840 | -$21.67 |  | -$30.81 | -$41.11 |
| 15m fade, 1 min left | 91 | 36 | +$10.41 | 68 | +$12.92 |  | -$21.32 | -$52.21 |
| 15m BTC-only model, 2 min left, 12c edge | 220 | 59 | -$8.69 | 162 | -$47.90 |  | -$16.19 | -$22.18 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 461 | 408 | +$15.95 | 365 | +$10.30 |  | +$62.26 | +$78.29 |
| 5m buy the 15c dip, sell +10% | 3651 | 2649 | -$412.53 | 3114 | -$601.93 |  | -$1184.40 | -$1786.10 |
| JUMP, sell when bid beats model [Up] | 1407 | 963 | -$27.14 | 998 | -$28.31 | -$75.49 | -$99.50 | -$123.96 |
| JUMP, sell when bid beats model [No] | 1402 | 883 | +$1.47 | 1041 | -$14.33 | +$21.29 | +$14.66 | +$32.38 |
| JUMP, sell when bid beats model [Both] | 2428 | 1619 | -$25.40 | 1832 | -$34.06 | -$49.53 | -$79.94 | -$103.09 |
| JUMP, sell +50% / -50% [Up] | 1407 | 1006 | -$23.53 | 998 | -$37.35 | -$73.54 | -$52.55 | -$91.56 |
| JUMP, sell +50% / -50% [No] | 1402 | 1028 | -$0.16 | 1041 | -$6.55 | +$15.59 | +$30.67 | +$24.29 |
| JUMP, sell +50% / -50% [Both] | 2428 | 1782 | -$18.39 | 1832 | -$33.85 | -$49.26 | -$0.25 | -$74.44 |
| JUMP, hold to end [Up] | 1413 | 1100 | -$51.92 | 1003 | -$49.95 | -$151.88 | -$217.21 | -$231.34 |
| JUMP, hold to end [No] | 1410 | 1130 | +$4.86 | 1044 | +$4.10 | +$43.07 | +$65.21 | +$24.64 |
| JUMP, hold to end [Both] | 2439 | 1956 | -$39.34 | 1839 | -$44.67 | -$96.57 | -$113.20 | -$180.63 |
| JUMP any second, sell when bid beats model [Up] | 2640 | 1456 | -$32.34 | 2627 | -$87.41 | -$37.74 | -$93.89 | -$136.55 |
| JUMP any second, sell when bid beats model [No] | 2587 | 1193 | -$29.75 | 2571 | -$94.79 | -$29.36 | -$82.84 | -$63.84 |
| JUMP any second, sell when bid beats model [Both] | 3770 | 2061 | -$46.73 | 3755 | -$115.69 | -$40.22 | -$169.20 | -$180.27 |
| stream copy: lock at 92%+ | 3370 | 3120 | -$9.72 | 3347 | -$14.86 |  | -$30.13 | -$44.04 |
| stream copy: 92%+ or call at 1:00 | 3970 | 3549 | -$25.22 | 3930 | -$24.61 |  | -$52.79 | -$104.95 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 744 | 701 | +$6.54 | 590 | +$5.49 |  | +$14.57 | +$29.64 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 739 | 525 | +$1.72 | 586 | -$0.21 |  | -$0.88 | +$5.76 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 739 | 609 | +$3.93 | 586 | +$0.25 |  | +$12.88 | +$17.35 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 739 | 692 | +$4.86 | 586 | +$3.47 |  | +$4.15 | +$20.75 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 739 | 629 | +$8.86 | 586 | +$4.19 |  | +$30.88 | +$40.58 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 739 | 672 | +$8.30 | 586 | +$4.15 |  | +$25.23 | +$38.62 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 739 | 695 | +$5.82 | 586 | +$4.63 |  | +$10.08 | +$25.99 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 739 | 525 | +$1.69 | 586 | -$0.21 |  | -$1.05 | +$5.60 |
| SL 5m, 3 min left, fav 90-97c, no stop | 596 | 564 | +$10.84 | 528 | +$10.62 |  | +$44.43 | +$51.12 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 592 | 418 | +$4.24 | 526 | +$3.37 |  | +$11.99 | +$17.02 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 592 | 494 | +$9.60 | 526 | +$7.03 |  | +$29.56 | +$43.50 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 592 | 555 | +$9.18 | 526 | +$10.31 |  | +$37.70 | +$43.12 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 592 | 482 | +$9.25 | 526 | +$8.06 |  | +$31.83 | +$42.61 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 592 | 529 | +$9.20 | 526 | +$8.65 |  | +$27.13 | +$42.24 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 592 | 558 | +$10.16 | 526 | +$9.81 |  | +$39.57 | +$47.60 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 592 | 418 | +$4.24 | 526 | +$3.37 |  | +$11.99 | +$17.02 |
| SL 15m, 3 min left, fav 90-97c, no stop | 224 | 208 | -$1.08 | 194 | -$1.43 |  | -$12.26 | -$6.37 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 223 | 152 | -$0.15 | 194 | +$0.76 |  | -$2.47 | -$1.85 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 223 | 178 | -$0.39 | 194 | -$0.42 |  | -$2.04 | -$4.14 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 223 | 205 | +$0.20 | 194 | +$0.25 |  | -$3.47 | -$0.25 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 223 | 174 | -$2.17 | 194 | -$2.55 |  | -$14.09 | -$14.23 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 223 | 193 | -$1.09 | 194 | -$0.85 |  | -$4.86 | -$6.93 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 223 | 206 | -$0.15 | 194 | -$0.78 |  | -$7.94 | -$1.85 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 223 | 152 | -$0.15 | 194 | +$0.76 |  | -$2.47 | -$1.85 |
| SL 15m, 5 min left, fav 90-97c, no stop | 251 | 242 | +$8.02 | 228 | +$7.03 |  | +$32.38 | +$38.70 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 249 | 179 | +$3.62 | 226 | +$2.24 |  | +$10.05 | +$14.87 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 249 | 211 | +$4.94 | 226 | +$4.23 |  | +$16.75 | +$24.63 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 249 | 236 | +$6.74 | 226 | +$5.64 |  | +$23.60 | +$31.90 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 249 | 201 | +$3.73 | 226 | +$3.26 |  | +$9.05 | +$16.21 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 249 | 226 | +$6.21 | 226 | +$5.10 |  | +$22.01 | +$28.97 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 249 | 236 | +$6.84 | 226 | +$5.29 |  | +$24.01 | +$32.39 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 249 | 179 | +$3.62 | 226 | +$2.24 |  | +$10.05 | +$14.87 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 7781 | 3794 | -$655.26 |
| rest: favorite 70-90c | 4209 | 2995 | -$209.16 |
| rest: 3c under model | 7615 | 3627 | -$675.16 |
| rest: 15m at best bid | 2664 | 1331 | -$138.21 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 32842 | $159255.60 | -$12375.60 | 137000 | 101c |
| pair bot: bid and 2c under | 54706 | $271010.80 | -$20740.80 | 237100 | 103c |
| pair bot: tight balance | 27003 | $136391.20 | -$9851.20 | 120000 | 104c |
| pair bot: all window, no balancing | 171548 | $739988.70 | -$69078.70 | 650880 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 24 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 15m fade, 1 min left | +$12.92 | 39 | -$25.44 | 29 | +$38.36 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, no stop | +$10.62 | 279 | +$8.48 | 249 | +$2.14 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$10.31 | 277 | +$8.19 | 249 | +$2.12 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$10.30 | 204 | +$7.06 | 161 | +$3.24 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$9.81 | 277 | +$7.97 | 249 | +$1.84 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.65 | 277 | +$4.77 | 249 | +$3.88 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$8.06 | 277 | +$2.50 | 249 | +$5.56 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$7.03 | 277 | +$2.51 | 249 | +$4.52 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$7.03 | 112 | +$1.44 | 116 | +$5.59 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$5.64 | 111 | +$0.97 | 115 | +$4.67 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$5.49 | 301 | +$2.85 | 289 | +$2.63 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.29 | 111 | +$0.85 | 115 | +$4.45 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$5.10 | 111 | +$2.29 | 115 | +$2.80 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.63 | 300 | +$3.19 | 286 | +$1.44 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.23 | 111 | +$1.59 | 115 | +$2.64 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.19 | 300 | +$3.75 | 286 | +$0.44 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$4.15 | 300 | +$3.50 | 286 | +$0.65 | holding up |
| JUMP, hold to end [No] | +$4.10 | 520 | -$1.23 | 524 | +$5.34 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$3.47 | 300 | +$2.39 | 286 | +$1.08 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.37 | 277 | +$1.08 | 249 | +$2.29 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.37 | 277 | +$1.08 | 249 | +$2.29 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$3.26 | 111 | +$1.58 | 115 | +$1.68 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$2.95 | 35 | +$2.95 | 34 | -$0.00 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.24 | 111 | +$0.66 | 115 | +$1.59 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.24 | 111 | +$0.66 | 115 | +$1.59 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.66 | 53 | +$1.14 | 59 | +$0.53 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.76 | 89 | +$0.78 | 105 | -$0.02 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.76 | 89 | +$0.78 | 105 | -$0.02 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.73 | 31 | +$0.72 | 25 | +$0.02 | holding up |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.25 | 300 | +$1.07 | 286 | -$0.82 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.25 | 89 | -$0.12 | 105 | +$0.37 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$0.21 | 300 | +$1.54 | 286 | -$1.74 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$0.21 | 300 | +$1.54 | 286 | -$1.74 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.42 | 89 | +$0.24 | 105 | -$0.66 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.78 | 89 | -$0.98 | 105 | +$0.20 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.85 | 89 | -$0.33 | 105 | -$0.51 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.43 | 89 | -$1.23 | 105 | -$0.20 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.51 | 39 | -$0.13 | 36 | -$1.39 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$2.55 | 89 | -$0.16 | 105 | -$2.40 | losing |
| 5m underdog, 2 min left, 25-40c | -$4.09 | 94 | +$4.98 | 115 | -$9.06 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.36 | 76 | -$0.28 | 90 | -$4.07 | losing |
| JUMP, sell +50% / -50% [No] | -$6.55 | 518 | -$1.31 | 523 | -$5.24 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$14.33 | 518 | -$3.26 | 523 | -$11.07 | losing |
| stream copy: lock at 92%+ | -$14.86 | 1683 | -$12.25 | 1664 | -$2.61 | losing |
| 15m momentum, 11 min left | -$21.67 | 428 | -$13.67 | 412 | -$8.01 | losing |
| stream copy: 92%+ or call at 1:00 | -$24.61 | 1968 | -$21.33 | 1962 | -$3.28 | losing |
| JUMP, sell when bid beats model [Up] | -$28.31 | 488 | -$27.17 | 510 | -$1.14 | losing |
| JUMP, sell +50% / -50% [Both] | -$33.85 | 897 | -$17.11 | 935 | -$16.74 | losing |
| JUMP, sell when bid beats model [Both] | -$34.06 | 897 | -$20.56 | 935 | -$13.50 | losing |
| JUMP, sell +50% / -50% [Up] | -$37.35 | 488 | -$25.21 | 510 | -$12.14 | losing |
| JUMP, hold to end [Both] | -$44.67 | 901 | -$21.52 | 938 | -$23.15 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$47.90 | 82 | -$34.28 | 80 | -$13.62 | losing |
| JUMP, hold to end [Up] | -$49.95 | 491 | -$31.29 | 512 | -$18.66 | losing |
| JUMP any second, sell when bid beats model [Up] | -$87.41 | 1317 | -$73.92 | 1310 | -$13.49 | losing |
| JUMP any second, sell when bid beats model [No] | -$94.79 | 1310 | -$38.17 | 1261 | -$56.62 | losing |
| JUMP any second, sell when bid beats model [Both] | -$115.69 | 1879 | -$74.88 | 1876 | -$40.81 | losing |
| 5m buy the 15c dip, sell +10% | -$601.93 | 1561 | -$277.42 | 1553 | -$324.51 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 752 | 489 | +$24.10 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 559 | 367 | +$9.05 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 741 | 485 | +$22.51 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 551 | 367 | +$15.03 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 691 | 477 | +$41.16 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 517 | 360 | +$27.37 | -$14.90 | -$1.62 |
