# Paper results

Updated 2026-12-20 23:41 UTC. 2648 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 66 | 63 | +$2.38 | 52 | +$1.06 |  | +$9.56 | +$10.61 |
| 15m, 3 min left, 90-95c, BTC $50+ | 51 | 48 | +$1.04 | 38 | -$0.20 |  | +$8.18 | +$4.12 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 44 | 41 | +$2.11 | 31 | +$0.72 |  | +$8.35 | +$8.95 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 112 | 76 | +$1.36 | 76 | -$0.28 |  | -$4.59 | +$4.44 |
| 5m underdog, 2 min left, 25-40c | 154 | 48 | +$11.44 | 93 | +$6.03 |  | +$16.41 | +$42.48 |
| 5m volatility gap 3 sigma, 4 min left | 44 | 42 | +$2.68 | 33 | +$2.71 |  | +$14.83 | +$15.99 |
| 15m momentum, 11 min left | 508 | 307 | +$0.24 | 425 | -$15.30 |  | +$10.28 | -$9.12 |
| 15m fade, 1 min left | 52 | 21 | -$21.11 | 39 | -$25.44 |  | -$37.04 | -$51.51 |
| 15m BTC-only model, 2 min left, 12c edge | 111 | 28 | -$23.21 | 80 | -$32.15 |  | -$37.19 | -$48.50 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 262 | 235 | +$11.52 | 202 | +$6.81 |  | +$43.02 | +$57.07 |
| 5m buy the 15c dip, sell +10% | 1805 | 1300 | -$226.10 | 1547 | -$281.63 |  | -$625.69 | -$941.19 |
| JUMP, sell when bid beats model [Up] | 681 | 440 | -$31.99 | 485 | -$26.82 | -$91.88 | -$83.40 | -$126.97 |
| JUMP, sell when bid beats model [No] | 719 | 460 | +$7.82 | 512 | -$3.58 | +$27.07 | +$21.59 | +$43.06 |
| JUMP, sell when bid beats model [Both] | 1197 | 783 | -$19.58 | 888 | -$20.53 | -$52.82 | -$77.04 | -$77.78 |
| JUMP, sell +50% / -50% [Up] | 681 | 468 | -$20.21 | 485 | -$24.87 | -$72.05 | -$27.46 | -$70.13 |
| JUMP, sell +50% / -50% [No] | 719 | 532 | +$3.75 | 512 | -$1.89 | +$11.72 | +$28.55 | +$18.31 |
| JUMP, sell +50% / -50% [Both] | 1197 | 869 | -$10.81 | 888 | -$17.35 | -$49.68 | +$0.92 | -$38.52 |
| JUMP, hold to end [Up] | 685 | 519 | -$38.48 | 488 | -$31.78 | -$121.80 | -$122.47 | -$167.80 |
| JUMP, hold to end [No] | 722 | 582 | +$0.84 | 514 | -$1.62 | +$34.30 | +$28.02 | -$2.63 |
| JUMP, hold to end [Both] | 1202 | 963 | -$17.83 | 892 | -$22.39 | -$49.28 | -$39.42 | -$78.39 |
| JUMP any second, sell when bid beats model [Up] | 1314 | 700 | -$45.15 | 1307 | -$71.23 | -$77.25 | -$112.43 | -$178.47 |
| JUMP any second, sell when bid beats model [No] | 1303 | 610 | -$0.55 | 1296 | -$36.17 | +$13.46 | -$19.73 | -$8.12 |
| JUMP any second, sell when bid beats model [Both] | 1870 | 1016 | -$38.11 | 1862 | -$72.87 | -$44.54 | -$132.68 | -$160.25 |
| stream copy: lock at 92%+ | 1680 | 1553 | -$7.50 | 1671 | -$10.93 |  | -$18.69 | -$34.32 |
| stream copy: 92%+ or call at 1:00 | 1968 | 1755 | -$15.47 | 1951 | -$19.09 |  | -$17.54 | -$60.11 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 375 | 355 | +$4.63 | 299 | +$2.59 |  | +$17.25 | +$21.83 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 374 | 269 | +$1.31 | 298 | +$1.28 |  | -$4.34 | +$2.41 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 374 | 313 | +$2.97 | 298 | +$0.81 |  | +$8.33 | +$12.68 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 374 | 352 | +$4.04 | 298 | +$2.13 |  | +$12.17 | +$18.57 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 374 | 326 | +$6.06 | 298 | +$3.49 |  | +$22.29 | +$28.23 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 374 | 345 | +$6.55 | 298 | +$3.24 |  | +$21.52 | +$30.59 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 374 | 354 | +$5.07 | 298 | +$2.93 |  | +$19.05 | +$24.00 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 374 | 269 | +$1.28 | 298 | +$1.28 |  | -$4.50 | +$2.25 |
| SL 5m, 3 min left, fav 90-97c, no stop | 317 | 302 | +$7.72 | 277 | +$8.32 |  | +$34.37 | +$37.00 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 313 | 213 | +$0.21 | 275 | +$0.92 |  | -$1.17 | +$0.10 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 313 | 254 | +$2.50 | 275 | +$2.35 |  | -$0.53 | +$9.64 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 313 | 295 | +$6.20 | 275 | +$8.03 |  | +$28.75 | +$29.94 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 313 | 246 | +$2.03 | 275 | +$2.34 |  | +$3.18 | +$7.75 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 313 | 277 | +$3.22 | 275 | +$4.60 |  | +$4.04 | +$13.14 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 313 | 297 | +$7.28 | 275 | +$7.80 |  | +$31.35 | +$34.70 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 313 | 213 | +$0.21 | 275 | +$0.92 |  | -$1.17 | +$0.10 |
| SL 15m, 3 min left, fav 90-97c, no stop | 104 | 97 | +$0.09 | 88 | -$1.30 |  | -$4.38 | -$0.78 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 104 | 75 | +$1.42 | 88 | +$0.71 |  | +$2.91 | +$4.92 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 104 | 87 | +$1.62 | 88 | +$0.17 |  | +$5.91 | +$7.17 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 104 | 97 | +$1.26 | 88 | -$0.19 |  | +$1.47 | +$5.08 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 104 | 83 | +$1.00 | 88 | -$0.23 |  | +$1.11 | +$3.29 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 104 | 91 | +$0.44 | 88 | -$0.40 |  | +$2.67 | +$1.59 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 104 | 97 | +$0.45 | 88 | -$1.05 |  | -$2.56 | +$1.04 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 104 | 75 | +$1.42 | 88 | +$0.71 |  | +$2.91 | +$4.92 |
| SL 15m, 5 min left, fav 90-97c, no stop | 120 | 114 | +$2.22 | 110 | +$1.34 |  | +$5.40 | +$9.82 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 119 | 81 | +$1.04 | 109 | +$0.69 |  | +$4.21 | +$4.02 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 119 | 97 | +$1.75 | 109 | +$1.50 |  | +$6.16 | +$9.37 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 119 | 111 | +$1.82 | 109 | +$0.88 |  | +$2.76 | +$7.70 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 119 | 92 | +$2.36 | 109 | +$1.48 |  | +$7.90 | +$10.69 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 119 | 107 | +$3.03 | 109 | +$2.20 |  | +$9.44 | +$13.41 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 119 | 111 | +$1.77 | 109 | +$0.75 |  | +$2.42 | +$7.44 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 119 | 81 | +$1.04 | 109 | +$0.69 |  | +$4.21 | +$4.02 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 3847 | 1865 | -$392.29 |
| rest: favorite 70-90c | 2125 | 1499 | -$124.62 |
| rest: 3c under model | 3763 | 1781 | -$388.48 |
| rest: 15m at best bid | 1324 | 661 | -$61.61 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 16211 | $78524.60 | -$6374.60 | 67540 | 101c |
| pair bot: bid and 2c under | 26903 | $133213.60 | -$10703.60 | 116240 | 103c |
| pair bot: tight balance | 13265 | $67020.60 | -$5020.60 | 58820 | 104c |
| pair bot: all window, no balancing | 85139 | $368009.40 | -$32949.40 | 324230 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 10 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$8.32 | 146 | +$0.18 | 131 | +$8.14 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$8.03 | 146 | -$0.54 | 129 | +$8.57 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.80 | 146 | -$0.34 | 129 | +$8.15 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$6.81 | 106 | +$4.73 | 96 | +$2.08 | holding up |
| 5m underdog, 2 min left, 25-40c | +$6.03 | 56 | +$10.15 | 37 | -$4.12 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$4.60 | 146 | -$1.00 | 129 | +$5.60 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.49 | 145 | +$0.92 | 153 | +$2.57 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.24 | 145 | +$0.46 | 153 | +$2.78 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.93 | 145 | -$2.08 | 153 | +$5.00 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$2.71 | 14 | +$0.69 | 19 | +$2.02 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$2.59 | 145 | -$2.43 | 154 | +$5.02 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$2.35 | 146 | +$0.25 | 129 | +$2.09 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$2.34 | 146 | +$1.08 | 129 | +$1.26 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.20 | 56 | +$0.11 | 53 | +$2.09 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$2.13 | 145 | -$1.80 | 153 | +$3.93 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.50 | 56 | -$0.48 | 53 | +$1.98 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.48 | 56 | -$0.30 | 53 | +$1.78 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$1.34 | 57 | -$0.13 | 53 | +$1.47 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.28 | 145 | +$0.47 | 153 | +$0.81 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.28 | 145 | +$0.47 | 153 | +$0.81 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.06 | 29 | +$2.44 | 23 | -$1.38 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.92 | 146 | +$1.02 | 129 | -$0.11 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.92 | 146 | +$1.02 | 129 | -$0.11 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$0.88 | 56 | -$0.59 | 53 | +$1.47 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.81 | 145 | -$0.33 | 153 | +$1.14 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.75 | 56 | -$0.72 | 53 | +$1.47 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.72 | 18 | +$1.36 | 13 | -$0.65 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.71 | 39 | +$0.84 | 49 | -$0.14 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.71 | 39 | +$0.84 | 49 | -$0.14 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.69 | 56 | -$0.54 | 53 | +$1.23 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.69 | 56 | -$0.54 | 53 | +$1.23 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | +$0.17 | 39 | +$0.50 | 49 | -$0.33 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.19 | 39 | +$2.04 | 49 | -$2.23 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.20 | 24 | +$1.97 | 14 | -$2.16 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.23 | 39 | +$0.73 | 49 | -$0.96 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$0.28 | 48 | -$0.78 | 28 | +$0.49 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.40 | 39 | +$1.11 | 49 | -$1.51 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.05 | 39 | +$1.97 | 49 | -$3.02 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.30 | 39 | +$1.93 | 49 | -$3.23 | losing |
| JUMP, hold to end [No] | -$1.62 | 246 | +$1.69 | 268 | -$3.31 | losing |
| JUMP, sell +50% / -50% [No] | -$1.89 | 245 | -$2.87 | 267 | +$0.97 | losing |
| JUMP, sell when bid beats model [No] | -$3.58 | 245 | -$3.14 | 267 | -$0.44 | losing |
| near close underdog 5m | -$5.33 | 4 | -$4.27 | 1 | -$1.07 | unproven: under 30 trades |
| stream copy: lock at 92%+ | -$10.93 | 854 | -$12.57 | 817 | +$1.64 | losing |
| 15m momentum, 11 min left | -$15.30 | 205 | -$1.91 | 220 | -$13.38 | losing |
| JUMP, sell +50% / -50% [Both] | -$17.35 | 424 | -$15.71 | 464 | -$1.64 | losing |
| stream copy: 92%+ or call at 1:00 | -$19.09 | 974 | -$15.49 | 977 | -$3.60 | losing |
| JUMP, sell when bid beats model [Both] | -$20.53 | 424 | -$12.47 | 464 | -$8.06 | losing |
| JUMP, hold to end [Both] | -$22.39 | 425 | -$13.89 | 467 | -$8.50 | losing |
| JUMP, sell +50% / -50% [Up] | -$24.87 | 234 | -$18.74 | 251 | -$6.12 | losing |
| 15m fade, 1 min left | -$25.44 | 15 | -$10.04 | 24 | -$15.40 | losing |
| JUMP, sell when bid beats model [Up] | -$26.82 | 234 | -$16.32 | 251 | -$10.49 | losing |
| JUMP, hold to end [Up] | -$31.78 | 234 | -$21.37 | 254 | -$10.41 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$32.15 | 40 | -$22.24 | 40 | -$9.91 | losing |
| JUMP any second, sell when bid beats model [No] | -$36.17 | 650 | -$11.92 | 646 | -$24.25 | losing |
| JUMP any second, sell when bid beats model [Up] | -$71.23 | 645 | -$38.14 | 662 | -$33.09 | losing |
| JUMP any second, sell when bid beats model [Both] | -$72.87 | 924 | -$33.86 | 938 | -$39.01 | losing |
| 5m buy the 15c dip, sell +10% | -$281.63 | 772 | -$160.13 | 775 | -$121.51 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 399 | 273 | +$26.27 | -$16.54 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 288 | 200 | +$14.29 | -$12.33 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 394 | 272 | +$26.23 | -$13.18 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 283 | 201 | +$20.83 | -$9.20 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 371 | 269 | +$35.80 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 270 | 198 | +$24.75 | -$12.23 | -$1.62 |
