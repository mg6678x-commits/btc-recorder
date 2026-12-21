# Paper results

Updated 2026-12-21 07:44 UTC. 2781 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 74 | 69 | +$0.79 | 58 | +$0.41 |  | +$5.34 | +$3.55 |
| 15m, 3 min left, 90-95c, BTC $50+ | 58 | 53 | -$0.64 | 43 | -$0.93 |  | +$3.15 | -$3.37 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 44 | 41 | +$2.11 | 31 | +$0.72 |  | +$8.35 | +$8.95 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 135 | 89 | -$2.25 | 89 | -$2.67 |  | -$16.24 | -$12.67 |
| 5m underdog, 2 min left, 25-40c | 165 | 49 | +$3.51 | 101 | -$2.37 |  | +$7.46 | +$33.53 |
| 5m volatility gap 3 sigma, 4 min left | 48 | 46 | +$3.23 | 37 | +$3.27 |  | +$17.43 | +$18.74 |
| 15m momentum, 11 min left | 532 | 325 | +$5.43 | 446 | -$10.77 |  | +$17.20 | +$12.59 |
| 15m fade, 1 min left | 53 | 22 | -$20.58 | 39 | -$25.44 |  | -$35.44 | -$49.92 |
| 15m BTC-only model, 2 min left, 12c edge | 120 | 32 | -$18.74 | 88 | -$25.13 |  | -$29.94 | -$43.28 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 269 | 240 | +$10.78 | 208 | +$5.95 |  | +$39.97 | +$53.09 |
| 5m buy the 15c dip, sell +10% | 1898 | 1371 | -$231.63 | 1625 | -$293.48 |  | -$630.59 | -$963.24 |
| JUMP, sell when bid beats model [Up] | 710 | 461 | -$32.36 | 506 | -$28.36 | -$88.35 | -$86.81 | -$129.56 |
| JUMP, sell when bid beats model [No] | 753 | 477 | +$6.52 | 535 | -$5.69 | +$25.17 | +$16.22 | +$33.76 |
| JUMP, sell when bid beats model [Both] | 1255 | 818 | -$22.01 | 929 | -$23.13 | -$54.46 | -$80.89 | -$89.84 |
| JUMP, sell +50% / -50% [Up] | 710 | 488 | -$21.43 | 506 | -$27.40 | -$72.28 | -$31.73 | -$76.59 |
| JUMP, sell +50% / -50% [No] | 753 | 557 | +$4.06 | 535 | -$2.96 | +$12.65 | +$25.87 | +$18.07 |
| JUMP, sell +50% / -50% [Both] | 1255 | 911 | -$11.82 | 929 | -$19.88 | -$50.67 | +$5.45 | -$42.49 |
| JUMP, hold to end [Up] | 714 | 543 | -$38.41 | 509 | -$32.90 | -$116.96 | -$128.95 | -$168.18 |
| JUMP, hold to end [No] | 756 | 608 | +$0.35 | 537 | -$1.15 | +$32.60 | +$27.58 | -$6.17 |
| JUMP, hold to end [Both] | 1260 | 1010 | -$18.10 | 933 | -$21.29 | -$46.91 | -$36.64 | -$78.10 |
| JUMP any second, sell when bid beats model [Up] | 1378 | 730 | -$50.72 | 1370 | -$79.32 | -$87.10 | -$119.74 | -$186.26 |
| JUMP any second, sell when bid beats model [No] | 1371 | 639 | -$4.47 | 1364 | -$41.20 | +$8.41 | -$26.96 | -$18.90 |
| JUMP any second, sell when bid beats model [Both] | 1967 | 1062 | -$43.47 | 1958 | -$80.42 | -$53.49 | -$138.99 | -$172.84 |
| stream copy: lock at 92%+ | 1760 | 1621 | -$14.46 | 1750 | -$17.15 |  | -$51.08 | -$69.06 |
| stream copy: 92%+ or call at 1:00 | 2068 | 1836 | -$25.58 | 2051 | -$30.28 |  | -$50.85 | -$107.67 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 394 | 371 | +$2.79 | 313 | +$2.61 |  | +$7.69 | +$12.38 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 393 | 283 | +$1.42 | 312 | +$1.99 |  | -$5.84 | +$2.62 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 393 | 329 | +$3.17 | 312 | +$1.40 |  | +$7.54 | +$13.48 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 393 | 368 | +$2.44 | 312 | +$2.18 |  | +$3.84 | +$10.35 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 393 | 342 | +$5.95 | 312 | +$3.75 |  | +$19.91 | +$27.46 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 393 | 361 | +$5.92 | 312 | +$3.65 |  | +$17.11 | +$27.21 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 393 | 370 | +$3.22 | 312 | +$2.94 |  | +$9.49 | +$14.55 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 393 | 283 | +$1.39 | 312 | +$1.99 |  | -$6.01 | +$2.46 |
| SL 5m, 3 min left, fav 90-97c, no stop | 327 | 311 | +$7.57 | 287 | +$8.07 |  | +$32.59 | +$36.16 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 323 | 220 | +$0.41 | 285 | +$0.88 |  | -$0.65 | +$0.94 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 323 | 262 | +$2.46 | 285 | +$2.14 |  | -$1.38 | +$9.27 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 323 | 304 | +$6.09 | 285 | +$7.82 |  | +$27.13 | +$29.26 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 323 | 254 | +$2.49 | 285 | +$2.72 |  | +$4.43 | +$9.84 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 323 | 286 | +$3.61 | 285 | +$4.79 |  | +$4.95 | +$14.99 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 323 | 306 | +$7.13 | 285 | +$7.56 |  | +$29.56 | +$33.86 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 323 | 220 | +$0.41 | 285 | +$0.88 |  | -$0.65 | +$0.94 |
| SL 15m, 3 min left, fav 90-97c, no stop | 114 | 105 | -$1.30 | 96 | -$1.73 |  | -$7.69 | -$6.86 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 114 | 80 | +$0.95 | 96 | +$0.30 |  | +$1.75 | +$2.67 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 114 | 93 | +$1.00 | 96 | -$0.20 |  | +$3.94 | +$3.98 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 114 | 105 | +$0.51 | 96 | -$0.07 |  | +$1.02 | +$2.07 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 114 | 89 | +$0.25 | 96 | -$0.78 |  | -$2.03 | -$0.70 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 114 | 98 | -$0.44 | 96 | -$0.89 |  | -$0.92 | -$2.53 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 114 | 105 | -$0.74 | 96 | -$1.29 |  | -$4.89 | -$4.07 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 114 | 80 | +$0.95 | 96 | +$0.30 |  | +$1.75 | +$2.67 |
| SL 15m, 5 min left, fav 90-97c, no stop | 127 | 121 | +$2.62 | 117 | +$1.74 |  | +$7.43 | +$11.85 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 126 | 86 | +$1.08 | 116 | +$0.76 |  | +$3.84 | +$4.15 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 126 | 104 | +$2.15 | 116 | +$1.89 |  | +$8.19 | +$11.40 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 126 | 118 | +$2.23 | 116 | +$1.27 |  | +$4.79 | +$9.73 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 126 | 99 | +$2.77 | 116 | +$1.88 |  | +$9.93 | +$12.72 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 126 | 114 | +$3.43 | 116 | +$2.59 |  | +$11.48 | +$15.45 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 126 | 118 | +$2.18 | 116 | +$1.15 |  | +$4.45 | +$9.47 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 126 | 86 | +$1.08 | 116 | +$0.76 |  | +$3.84 | +$4.15 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 4046 | 1964 | -$396.12 |
| rest: favorite 70-90c | 2227 | 1574 | -$125.02 |
| rest: 3c under model | 3959 | 1877 | -$392.36 |
| rest: 15m at best bid | 1390 | 694 | -$63.62 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 17070 | $82727.70 | -$6627.70 | 71160 | 101c |
| pair bot: bid and 2c under | 28333 | $140346.80 | -$11226.80 | 122480 | 103c |
| pair bot: tight balance | 13997 | $70705.30 | -$5225.30 | 62150 | 104c |
| pair bot: all window, no balancing | 89667 | $387927.90 | -$34607.90 | 341950 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 10 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$8.07 | 151 | +$0.51 | 136 | +$7.56 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$7.82 | 151 | -$0.22 | 134 | +$8.04 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.56 | 151 | -$0.02 | 134 | +$7.57 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$5.95 | 110 | +$4.33 | 98 | +$1.63 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$4.79 | 151 | -$0.68 | 134 | +$5.46 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.75 | 150 | +$1.07 | 162 | +$2.68 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.65 | 150 | +$0.18 | 162 | +$3.48 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.27 | 15 | +$0.76 | 22 | +$2.51 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.94 | 150 | -$2.69 | 162 | +$5.64 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$2.72 | 151 | +$1.40 | 134 | +$1.32 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$2.61 | 150 | -$3.05 | 163 | +$5.66 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.59 | 59 | -$0.04 | 57 | +$2.63 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$2.18 | 150 | -$2.42 | 162 | +$4.60 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$2.14 | 151 | +$0.58 | 134 | +$1.56 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.99 | 150 | +$0.48 | 162 | +$1.51 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.99 | 150 | +$0.48 | 162 | +$1.51 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.89 | 59 | -$0.64 | 57 | +$2.53 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.88 | 59 | -$0.36 | 57 | +$2.24 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$1.74 | 60 | +$0.05 | 57 | +$1.69 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.40 | 150 | -$0.21 | 162 | +$1.61 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$1.27 | 59 | -$0.41 | 57 | +$1.69 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.15 | 59 | -$0.54 | 57 | +$1.69 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.88 | 151 | +$1.10 | 134 | -$0.22 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.88 | 151 | +$1.10 | 134 | -$0.22 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.76 | 59 | -$0.56 | 57 | +$1.32 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.76 | 59 | -$0.56 | 57 | +$1.32 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.72 | 18 | +$1.36 | 13 | -$0.65 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.41 | 30 | +$2.49 | 28 | -$2.08 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.30 | 40 | +$0.89 | 56 | -$0.60 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.30 | 40 | +$0.89 | 56 | -$0.60 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.07 | 40 | +$2.09 | 56 | -$2.16 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.20 | 40 | +$0.55 | 56 | -$0.75 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.78 | 40 | +$0.78 | 56 | -$1.56 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.89 | 40 | +$1.16 | 56 | -$2.05 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.93 | 25 | +$2.01 | 18 | -$2.95 | losing |
| JUMP, hold to end [No] | -$1.15 | 253 | +$0.80 | 284 | -$1.95 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.29 | 40 | +$2.02 | 56 | -$3.31 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.73 | 40 | +$1.98 | 56 | -$3.71 | losing |
| 5m underdog, 2 min left, 25-40c | -$2.37 | 59 | +$10.33 | 42 | -$12.70 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$2.67 | 48 | -$0.78 | 41 | -$1.89 | losing |
| JUMP, sell +50% / -50% [No] | -$2.96 | 252 | -$3.28 | 283 | +$0.31 | losing |
| near close underdog 5m | -$5.33 | 4 | -$4.27 | 1 | -$1.07 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$5.69 | 252 | -$3.38 | 283 | -$2.31 | losing |
| 15m momentum, 11 min left | -$10.77 | 216 | -$4.79 | 230 | -$5.98 | losing |
| stream copy: lock at 92%+ | -$17.15 | 894 | -$17.05 | 856 | -$0.10 | losing |
| JUMP, sell +50% / -50% [Both] | -$19.88 | 441 | -$19.03 | 488 | -$0.85 | losing |
| JUMP, hold to end [Both] | -$21.29 | 442 | -$17.00 | 491 | -$4.29 | losing |
| JUMP, sell when bid beats model [Both] | -$23.13 | 441 | -$15.66 | 488 | -$7.47 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$25.13 | 42 | -$21.80 | 46 | -$3.33 | losing |
| 15m fade, 1 min left | -$25.44 | 16 | -$9.91 | 23 | -$15.53 | losing |
| JUMP, sell +50% / -50% [Up] | -$27.40 | 246 | -$21.19 | 260 | -$6.22 | losing |
| JUMP, sell when bid beats model [Up] | -$28.36 | 246 | -$18.81 | 260 | -$9.55 | losing |
| stream copy: 92%+ or call at 1:00 | -$30.28 | 1025 | -$21.46 | 1026 | -$8.82 | losing |
| JUMP, hold to end [Up] | -$32.90 | 246 | -$23.13 | 263 | -$9.78 | losing |
| JUMP any second, sell when bid beats model [No] | -$41.20 | 685 | -$13.98 | 679 | -$27.22 | losing |
| JUMP any second, sell when bid beats model [Up] | -$79.32 | 682 | -$44.68 | 688 | -$34.65 | losing |
| JUMP any second, sell when bid beats model [Both] | -$80.42 | 974 | -$40.65 | 984 | -$39.77 | losing |
| 5m buy the 15c dip, sell +10% | -$293.48 | 805 | -$162.03 | 820 | -$131.46 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 417 | 279 | +$17.60 | -$18.25 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 302 | 204 | +$5.03 | -$16.58 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 411 | 278 | +$18.57 | -$17.23 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 296 | 205 | +$12.62 | -$15.53 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 387 | 275 | +$29.16 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 282 | 202 | +$17.59 | -$12.52 | -$1.62 |
