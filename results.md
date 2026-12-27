# Paper results

Updated 2026-12-27 08:30 UTC. 5069 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 123 | 116 | +$2.87 | 103 | +$2.08 |  | +$13.61 | +$13.76 |
| 15m, 3 min left, 90-95c, BTC $50+ | 87 | 80 | -$0.29 | 69 | -$0.87 |  | +$2.72 | -$1.84 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 74 | 68 | +$2.77 | 53 | +$0.36 |  | +$9.88 | +$11.91 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 248 | 169 | +$1.71 | 166 | -$4.36 |  | +$4.50 | +$2.12 |
| 5m underdog, 2 min left, 25-40c | 301 | 93 | +$6.40 | 196 | -$4.08 |  | -$0.83 | +$26.87 |
| 5m volatility gap 3 sigma, 4 min left | 88 | 83 | +$5.02 | 66 | +$3.33 |  | +$27.13 | +$27.51 |
| 15m momentum, 11 min left | 957 | 580 | -$4.19 | 808 | -$24.45 |  | -$50.62 | -$65.78 |
| 15m fade, 1 min left | 90 | 36 | +$11.41 | 67 | +$13.92 |  | -$19.32 | -$50.21 |
| 15m BTC-only model, 2 min left, 12c edge | 213 | 57 | -$12.98 | 156 | -$52.98 |  | -$21.13 | -$25.10 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 452 | 399 | +$14.74 | 357 | +$9.24 |  | +$57.54 | +$72.37 |
| 5m buy the 15c dip, sell +10% | 3472 | 2528 | -$383.57 | 2964 | -$562.44 |  | -$1107.17 | -$1661.21 |
| JUMP, sell when bid beats model [Up] | 1345 | 919 | -$27.33 | 952 | -$27.74 | -$74.54 | -$97.52 | -$123.05 |
| JUMP, sell when bid beats model [No] | 1334 | 835 | -$1.37 | 984 | -$14.63 | +$16.89 | +$6.53 | +$22.19 |
| JUMP, sell when bid beats model [Both] | 2313 | 1538 | -$26.25 | 1740 | -$32.38 | -$50.13 | -$87.62 | -$109.23 |
| JUMP, sell +50% / -50% [Up] | 1345 | 959 | -$23.80 | 952 | -$36.45 | -$75.07 | -$54.45 | -$91.28 |
| JUMP, sell +50% / -50% [No] | 1334 | 977 | -$0.93 | 984 | -$5.23 | +$13.90 | +$28.52 | +$21.89 |
| JUMP, sell +50% / -50% [Both] | 2313 | 1695 | -$18.54 | 1740 | -$31.15 | -$52.07 | -$7.55 | -$76.47 |
| JUMP, hold to end [Up] | 1351 | 1049 | -$53.96 | 957 | -$51.70 | -$153.96 | -$216.98 | -$239.27 |
| JUMP, hold to end [No] | 1342 | 1076 | +$4.38 | 987 | +$5.50 | +$41.33 | +$69.31 | +$24.99 |
| JUMP, hold to end [Both] | 2324 | 1863 | -$40.23 | 1747 | -$45.15 | -$100.70 | -$108.84 | -$182.91 |
| JUMP any second, sell when bid beats model [Up] | 2513 | 1382 | -$36.91 | 2501 | -$89.63 | -$37.72 | -$105.41 | -$150.86 |
| JUMP any second, sell when bid beats model [No] | 2473 | 1135 | -$31.15 | 2458 | -$93.66 | -$29.96 | -$85.64 | -$74.84 |
| JUMP any second, sell when bid beats model [Both] | 3590 | 1955 | -$52.69 | 3575 | -$118.92 | -$40.87 | -$186.62 | -$205.93 |
| stream copy: lock at 92%+ | 3209 | 2970 | -$9.58 | 3188 | -$15.68 |  | -$30.03 | -$43.46 |
| stream copy: 92%+ or call at 1:00 | 3778 | 3376 | -$27.41 | 3740 | -$27.09 |  | -$69.04 | -$116.26 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 712 | 670 | +$5.47 | 564 | +$4.79 |  | +$10.67 | +$24.42 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 707 | 502 | +$1.77 | 560 | +$0.41 |  | -$1.28 | +$5.94 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 707 | 583 | +$4.08 | 560 | +$0.23 |  | +$10.24 | +$17.25 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 707 | 661 | +$3.79 | 560 | +$2.77 |  | +$0.25 | +$15.53 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 707 | 600 | +$8.18 | 560 | +$3.81 |  | +$27.51 | +$37.43 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 707 | 642 | +$7.60 | 560 | +$3.90 |  | +$21.55 | +$35.33 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 707 | 664 | +$4.75 | 560 | +$3.93 |  | +$6.18 | +$20.77 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 707 | 502 | +$1.74 | 560 | +$0.41 |  | -$1.45 | +$5.77 |
| SL 5m, 3 min left, fav 90-97c, no stop | 567 | 537 | +$10.25 | 500 | +$10.02 |  | +$44.42 | +$48.33 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 563 | 399 | +$3.99 | 498 | +$3.46 |  | +$11.31 | +$15.95 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 563 | 472 | +$9.48 | 498 | +$7.18 |  | +$29.62 | +$43.58 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 563 | 529 | +$8.94 | 498 | +$10.11 |  | +$40.14 | +$42.17 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 563 | 461 | +$9.13 | 498 | +$7.40 |  | +$30.29 | +$41.65 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 563 | 504 | +$9.38 | 498 | +$8.91 |  | +$29.05 | +$43.16 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 563 | 532 | +$10.00 | 498 | +$9.70 |  | +$42.38 | +$47.01 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 563 | 399 | +$3.99 | 498 | +$3.46 |  | +$11.31 | +$15.95 |
| SL 15m, 3 min left, fav 90-97c, no stop | 214 | 199 | -$0.70 | 184 | -$1.05 |  | -$9.63 | -$4.41 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 213 | 147 | +$0.85 | 184 | +$1.03 |  | -$1.21 | +$0.92 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 213 | 171 | +$0.26 | 184 | -$0.24 |  | -$0.17 | -$0.61 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 213 | 196 | +$0.58 | 184 | +$0.63 |  | -$3.85 | +$1.72 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 213 | 167 | -$1.27 | 184 | -$1.65 |  | -$11.66 | -$9.47 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 213 | 184 | -$1.02 | 184 | -$1.30 |  | -$5.86 | -$6.51 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 213 | 197 | +$0.23 | 184 | -$0.40 |  | -$5.31 | +$0.12 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 213 | 147 | +$0.85 | 184 | +$1.03 |  | -$1.21 | +$0.92 |
| SL 15m, 5 min left, fav 90-97c, no stop | 235 | 226 | +$7.04 | 213 | +$6.11 |  | +$27.46 | +$33.78 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 233 | 165 | +$2.98 | 211 | +$1.51 |  | +$7.92 | +$11.81 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 233 | 195 | +$3.96 | 211 | +$3.32 |  | +$12.34 | +$19.70 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 233 | 220 | +$5.75 | 211 | +$4.73 |  | +$18.67 | +$26.98 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 233 | 186 | +$2.96 | 211 | +$2.56 |  | +$5.90 | +$12.43 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 233 | 210 | +$5.22 | 211 | +$4.18 |  | +$17.09 | +$24.04 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 233 | 220 | +$5.85 | 211 | +$4.38 |  | +$19.08 | +$27.47 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 233 | 165 | +$2.98 | 211 | +$1.51 |  | +$7.92 | +$11.81 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 7404 | 3609 | -$617.27 |
| rest: favorite 70-90c | 4017 | 2851 | -$209.92 |
| rest: 3c under model | 7247 | 3451 | -$642.99 |
| rest: 15m at best bid | 2536 | 1267 | -$131.59 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 31324 | $151867.60 | -$11567.60 | 130780 | 101c |
| pair bot: bid and 2c under | 52208 | $258510.30 | -$19480.30 | 226460 | 102c |
| pair bot: tight balance | 25778 | $130149.90 | -$9269.90 | 114630 | 104c |
| pair bot: all window, no balancing | 163792 | $707032.40 | -$65112.40 | 622800 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 26 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 15m fade, 1 min left | +$13.92 | 37 | -$24.99 | 30 | +$38.91 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$10.11 | 267 | +$7.41 | 231 | +$2.70 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$10.02 | 269 | +$7.70 | 231 | +$2.32 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$9.70 | 267 | +$7.18 | 231 | +$2.51 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$9.24 | 199 | +$6.45 | 158 | +$2.79 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.91 | 267 | +$3.98 | 231 | +$4.93 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$7.40 | 267 | +$2.41 | 231 | +$4.98 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$7.18 | 267 | +$2.51 | 231 | +$4.67 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$6.11 | 108 | +$1.23 | 105 | +$4.88 | holding up |
| JUMP, hold to end [No] | +$5.50 | 491 | -$2.17 | 496 | +$7.66 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$4.79 | 283 | +$1.40 | 281 | +$3.39 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$4.73 | 107 | +$0.77 | 104 | +$3.96 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.38 | 107 | +$0.64 | 104 | +$3.74 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$4.18 | 107 | +$2.09 | 104 | +$2.10 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.93 | 282 | +$1.73 | 278 | +$2.20 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.90 | 282 | +$3.35 | 278 | +$0.55 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.81 | 282 | +$3.98 | 278 | -$0.17 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.46 | 267 | +$1.08 | 231 | +$2.38 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.46 | 267 | +$1.08 | 231 | +$2.38 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.33 | 33 | +$2.71 | 33 | +$0.62 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$3.32 | 107 | +$1.39 | 104 | +$1.93 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$2.77 | 282 | +$1.71 | 278 | +$1.06 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.56 | 107 | +$1.37 | 104 | +$1.19 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.08 | 49 | +$1.92 | 54 | +$0.17 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$1.51 | 107 | +$0.58 | 104 | +$0.93 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$1.51 | 107 | +$0.58 | 104 | +$0.93 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.03 | 84 | +$0.64 | 100 | +$0.38 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$1.03 | 84 | +$0.64 | 100 | +$0.38 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.63 | 84 | +$0.06 | 100 | +$0.56 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.41 | 282 | +$1.29 | 278 | -$0.88 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.41 | 282 | +$1.29 | 278 | -$0.88 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.36 | 31 | +$0.72 | 22 | -$0.36 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.23 | 282 | +$1.46 | 278 | -$1.23 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.24 | 84 | +$0.38 | 100 | -$0.62 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.40 | 84 | -$0.25 | 100 | -$0.14 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.87 | 37 | +$0.81 | 32 | -$1.68 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.05 | 84 | -$0.50 | 100 | -$0.55 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.30 | 84 | -$0.11 | 100 | -$1.19 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.65 | 84 | -$0.24 | 100 | -$1.42 | losing |
| 5m underdog, 2 min left, 25-40c | -$4.08 | 91 | +$8.13 | 105 | -$12.21 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.36 | 76 | -$0.28 | 90 | -$4.07 | losing |
| JUMP, sell +50% / -50% [No] | -$5.23 | 490 | -$2.19 | 494 | -$3.04 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$14.63 | 490 | -$4.24 | 494 | -$10.39 | losing |
| stream copy: lock at 92%+ | -$15.68 | 1615 | -$13.47 | 1573 | -$2.21 | losing |
| 15m momentum, 11 min left | -$24.45 | 410 | -$15.22 | 398 | -$9.22 | losing |
| stream copy: 92%+ or call at 1:00 | -$27.09 | 1877 | -$18.44 | 1863 | -$8.64 | losing |
| JUMP, sell when bid beats model [Up] | -$27.74 | 465 | -$27.21 | 487 | -$0.53 | losing |
| JUMP, sell +50% / -50% [Both] | -$31.15 | 850 | -$17.75 | 890 | -$13.39 | losing |
| JUMP, sell when bid beats model [Both] | -$32.38 | 850 | -$21.44 | 890 | -$10.95 | losing |
| JUMP, sell +50% / -50% [Up] | -$36.45 | 465 | -$24.70 | 487 | -$11.75 | losing |
| JUMP, hold to end [Both] | -$45.15 | 853 | -$21.99 | 894 | -$23.16 | losing |
| JUMP, hold to end [Up] | -$51.70 | 467 | -$31.28 | 490 | -$20.42 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$52.98 | 74 | -$29.21 | 82 | -$23.78 | losing |
| JUMP any second, sell when bid beats model [Up] | -$89.63 | 1264 | -$69.56 | 1237 | -$20.07 | losing |
| JUMP any second, sell when bid beats model [No] | -$93.66 | 1246 | -$34.62 | 1212 | -$59.04 | losing |
| JUMP any second, sell when bid beats model [Both] | -$118.92 | 1790 | -$73.30 | 1785 | -$45.62 | losing |
| 5m buy the 15c dip, sell +10% | -$562.44 | 1484 | -$263.18 | 1480 | -$299.27 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 727 | 476 | +$25.65 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 538 | 355 | +$8.00 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 716 | 472 | +$24.05 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 530 | 355 | +$13.98 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 670 | 465 | +$43.00 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 500 | 349 | +$26.28 | -$14.90 | -$1.62 |
