# Paper results

Updated 2026-12-31 01:06 UTC. 6486 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 12 | 0 | -$12.23 | 9 | -$9.59 |  | -$12.23 | -$12.23 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 162 | 148 | -$1.48 | 135 | -$1.85 |  | -$5.96 | -$7.75 |
| 15m, 3 min left, 90-95c, BTC $50+ | 109 | 100 | -$0.80 | 88 | -$1.63 |  | -$1.16 | -$4.50 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 92 | 83 | +$1.71 | 69 | -$0.99 |  | +$3.56 | +$6.22 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 296 | 200 | -$0.41 | 198 | -$6.10 |  | +$13.02 | +$4.44 |
| 5m underdog, 2 min left, 25-40c | 372 | 114 | +$1.61 | 242 | -$15.40 |  | -$12.77 | +$11.33 |
| 5m volatility gap 3 sigma, 4 min left | 107 | 100 | +$5.22 | 85 | +$3.62 |  | +$25.49 | +$28.08 |
| 15m momentum, 11 min left | 1215 | 745 | +$4.36 | 1029 | -$17.91 |  | +$2.83 | -$37.86 |
| 15m fade, 1 min left | 111 | 45 | +$3.43 | 83 | +$7.27 |  | -$36.40 | -$70.11 |
| 15m BTC-only model, 2 min left, 12c edge | 264 | 71 | +$3.26 | 192 | -$31.63 |  | +$17.80 | +$8.35 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 559 | 494 | +$18.16 | 449 | +$11.80 |  | +$73.10 | +$89.38 |
| 5m buy the 15c dip, sell +10% | 4442 | 3220 | -$492.73 | 3806 | -$771.18 |  | -$1394.61 | -$2120.92 |
| JUMP, sell when bid beats model [Up] | 1722 | 1187 | -$29.41 | 1230 | -$32.72 | -$95.17 | -$97.17 | -$120.74 |
| JUMP, sell when bid beats model [No] | 1708 | 1074 | +$0.13 | 1267 | -$20.13 | +$33.61 | +$3.97 | +$23.88 |
| JUMP, sell when bid beats model [Both] | 2976 | 1995 | -$24.58 | 2249 | -$38.83 | -$36.61 | -$68.47 | -$92.77 |
| JUMP, sell +50% / -50% [Up] | 1722 | 1236 | -$29.07 | 1230 | -$47.62 | -$102.97 | -$54.33 | -$108.88 |
| JUMP, sell +50% / -50% [No] | 1708 | 1242 | -$12.58 | 1267 | -$16.32 | +$3.53 | -$16.64 | -$31.05 |
| JUMP, sell +50% / -50% [Both] | 2976 | 2186 | -$27.41 | 2249 | -$47.43 | -$60.30 | -$15.98 | -$108.06 |
| JUMP, hold to end [Up] | 1730 | 1358 | -$53.74 | 1237 | -$57.15 | -$164.15 | -$203.41 | -$232.86 |
| JUMP, hold to end [No] | 1720 | 1373 | -$4.72 | 1273 | -$1.43 | +$43.64 | +$27.47 | -$23.19 |
| JUMP, hold to end [Both] | 2992 | 2404 | -$49.78 | 2260 | -$54.06 | -$110.17 | -$144.82 | -$234.27 |
| JUMP any second, sell when bid beats model [Up] | 3207 | 1759 | -$59.26 | 3191 | -$129.22 | -$58.41 | -$134.29 | -$209.01 |
| JUMP any second, sell when bid beats model [No] | 3148 | 1455 | -$39.46 | 3128 | -$113.93 | -$33.60 | -$87.11 | -$91.83 |
| JUMP any second, sell when bid beats model [Both] | 4594 | 2516 | -$65.10 | 4576 | -$149.73 | -$49.32 | -$203.19 | -$221.45 |
| stream copy: lock at 92%+ | 4101 | 3798 | -$11.85 | 4076 | -$17.70 |  | -$59.60 | -$56.40 |
| stream copy: 92%+ or call at 1:00 | 4838 | 4318 | -$30.09 | 4792 | -$25.53 |  | -$84.21 | -$130.35 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 888 | 834 | +$5.35 | 713 | +$5.06 |  | +$11.72 | +$23.83 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 883 | 617 | -$0.47 | 709 | -$2.15 |  | -$4.14 | -$0.62 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 883 | 722 | +$3.19 | 709 | -$0.76 |  | +$9.18 | +$12.38 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 883 | 824 | +$3.50 | 709 | +$3.37 |  | -$1.48 | +$13.97 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 883 | 744 | +$7.75 | 709 | +$3.27 |  | +$24.62 | +$34.82 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 883 | 798 | +$8.30 | 709 | +$3.50 |  | +$21.66 | +$37.74 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 883 | 828 | +$4.82 | 709 | +$4.28 |  | +$7.70 | +$21.11 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 883 | 617 | -$0.50 | 709 | -$2.15 |  | -$4.30 | -$0.78 |
| SL 5m, 3 min left, fav 90-97c, no stop | 723 | 685 | +$13.34 | 633 | +$12.74 |  | +$52.97 | +$63.17 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 718 | 506 | +$5.38 | 630 | +$5.52 |  | +$15.23 | +$21.68 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 718 | 599 | +$11.04 | 630 | +$8.29 |  | +$33.95 | +$50.49 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 718 | 674 | +$11.13 | 630 | +$11.86 |  | +$42.66 | +$52.29 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 718 | 588 | +$10.81 | 630 | +$9.36 |  | +$37.36 | +$50.06 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 718 | 641 | +$10.06 | 630 | +$8.97 |  | +$31.56 | +$46.90 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 718 | 678 | +$12.67 | 630 | +$11.86 |  | +$48.13 | +$59.68 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 718 | 506 | +$5.38 | 630 | +$5.52 |  | +$15.23 | +$21.68 |
| SL 15m, 3 min left, fav 90-97c, no stop | 274 | 252 | -$3.85 | 236 | -$3.92 |  | -$25.34 | -$20.77 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 273 | 180 | -$1.43 | 236 | -$0.63 |  | -$6.42 | -$6.61 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 273 | 214 | -$1.69 | 236 | -$2.54 |  | -$7.60 | -$11.12 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 273 | 249 | -$1.73 | 236 | -$1.60 |  | -$14.37 | -$10.44 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 273 | 209 | -$4.73 | 236 | -$5.05 |  | -$22.65 | -$25.80 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 273 | 233 | -$3.05 | 236 | -$2.67 |  | -$14.53 | -$17.52 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 273 | 250 | -$2.62 | 236 | -$2.98 |  | -$20.12 | -$14.78 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 273 | 180 | -$1.43 | 236 | -$0.63 |  | -$6.42 | -$6.61 |
| SL 15m, 5 min left, fav 90-97c, no stop | 299 | 289 | +$10.19 | 274 | +$10.02 |  | +$43.00 | +$49.47 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 297 | 210 | +$3.37 | 272 | +$2.50 |  | +$7.80 | +$13.16 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 297 | 251 | +$5.58 | 272 | +$5.15 |  | +$17.99 | +$27.40 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 297 | 282 | +$8.30 | 272 | +$7.82 |  | +$30.51 | +$39.61 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 297 | 235 | +$2.74 | 272 | +$2.63 |  | +$3.65 | +$10.89 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 297 | 269 | +$7.09 | 272 | +$6.53 |  | +$23.62 | +$33.01 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 297 | 282 | +$8.56 | 272 | +$7.68 |  | +$31.72 | +$40.90 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 297 | 210 | +$3.37 | 272 | +$2.50 |  | +$7.80 | +$13.16 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 9477 | 4619 | -$830.40 |
| rest: favorite 70-90c | 5113 | 3623 | -$278.41 |
| rest: 3c under model | 9269 | 4410 | -$860.51 |
| rest: 15m at best bid | 3244 | 1621 | -$168.70 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 39829 | $193086.50 | -$14946.50 | 165760 | 101c |
| pair bot: bid and 2c under | 66407 | $329010.40 | -$25080.40 | 287580 | 103c |
| pair bot: tight balance | 32790 | $165503.10 | -$11933.10 | 145560 | 104c |
| pair bot: all window, no balancing | 208666 | $900714.20 | -$83514.20 | 791880 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 22 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$12.74 | 317 | +$9.19 | 316 | +$3.55 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$11.86 | 315 | +$8.68 | 315 | +$3.18 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$11.86 | 315 | +$9.00 | 315 | +$2.86 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$11.80 | 239 | +$8.66 | 210 | +$3.15 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$10.02 | 136 | +$2.83 | 138 | +$7.19 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$9.36 | 315 | +$3.59 | 315 | +$5.78 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.97 | 315 | +$5.56 | 315 | +$3.41 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$8.29 | 315 | +$2.74 | 315 | +$5.55 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.82 | 135 | +$2.37 | 137 | +$5.45 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.68 | 135 | +$2.24 | 137 | +$5.44 | holding up |
| 15m fade, 1 min left | +$7.27 | 45 | -$28.10 | 38 | +$35.37 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$6.53 | 135 | +$2.86 | 137 | +$3.67 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$5.52 | 315 | +$0.93 | 315 | +$4.59 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$5.52 | 315 | +$0.93 | 315 | +$4.59 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$5.15 | 135 | +$1.85 | 137 | +$3.30 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$5.06 | 378 | +$1.11 | 335 | +$3.95 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.28 | 377 | +$1.44 | 332 | +$2.84 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.62 | 41 | +$2.75 | 44 | +$0.87 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.50 | 377 | +$1.51 | 332 | +$1.99 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$3.37 | 377 | +$0.14 | 332 | +$3.24 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.27 | 377 | +$3.40 | 332 | -$0.13 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.63 | 135 | +$2.00 | 137 | +$0.63 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.50 | 135 | +$0.29 | 137 | +$2.22 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.50 | 135 | +$0.29 | 137 | +$2.22 | holding up |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.63 | 115 | -$0.27 | 121 | -$0.36 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.63 | 115 | -$0.27 | 121 | -$0.36 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.76 | 377 | +$1.10 | 332 | -$1.86 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.99 | 35 | +$1.31 | 34 | -$2.30 | losing |
| JUMP, hold to end [No] | -$1.43 | 633 | +$2.02 | 640 | -$3.44 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$1.60 | 115 | -$0.34 | 121 | -$1.26 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.63 | 51 | -$1.35 | 37 | -$0.28 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$1.85 | 68 | +$0.13 | 67 | -$1.98 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$2.15 | 377 | +$1.50 | 332 | -$3.65 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$2.15 | 377 | +$1.50 | 332 | -$3.65 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.54 | 115 | -$1.27 | 121 | -$1.27 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.67 | 115 | -$1.96 | 121 | -$0.70 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.98 | 115 | -$1.55 | 121 | -$1.43 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.92 | 115 | -$2.53 | 121 | -$1.39 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.05 | 115 | -$1.68 | 121 | -$3.36 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$6.10 | 106 | -$3.65 | 92 | -$2.45 | losing |
| near close underdog 5m | -$9.59 | 6 | -$6.40 | 3 | -$3.20 | unproven: under 30 trades |
| 5m underdog, 2 min left, 25-40c | -$15.40 | 126 | +$0.18 | 116 | -$15.58 | losing |
| JUMP, sell +50% / -50% [No] | -$16.32 | 631 | -$1.73 | 636 | -$14.59 | losing |
| stream copy: lock at 92%+ | -$17.70 | 2035 | -$18.30 | 2041 | +$0.60 | losing |
| 15m momentum, 11 min left | -$17.91 | 517 | -$6.75 | 512 | -$11.16 | losing |
| JUMP, sell when bid beats model [No] | -$20.13 | 631 | -$5.10 | 636 | -$15.03 | losing |
| stream copy: 92%+ or call at 1:00 | -$25.53 | 2380 | -$30.24 | 2412 | +$4.71 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$31.63 | 101 | -$23.25 | 91 | -$8.38 | losing |
| JUMP, sell when bid beats model [Up] | -$32.72 | 590 | -$30.25 | 640 | -$2.48 | losing |
| JUMP, sell when bid beats model [Both] | -$38.83 | 1090 | -$24.02 | 1159 | -$14.81 | losing |
| JUMP, sell +50% / -50% [Both] | -$47.43 | 1090 | -$21.79 | 1159 | -$25.64 | losing |
| JUMP, sell +50% / -50% [Up] | -$47.62 | 590 | -$31.08 | 640 | -$16.54 | losing |
| JUMP, hold to end [Both] | -$54.06 | 1095 | -$27.50 | 1165 | -$26.56 | losing |
| JUMP, hold to end [Up] | -$57.15 | 594 | -$43.50 | 643 | -$13.64 | losing |
| JUMP any second, sell when bid beats model [No] | -$113.93 | 1584 | -$46.63 | 1544 | -$67.30 | losing |
| JUMP any second, sell when bid beats model [Up] | -$129.22 | 1589 | -$84.81 | 1602 | -$44.41 | losing |
| JUMP any second, sell when bid beats model [Both] | -$149.73 | 2277 | -$84.44 | 2299 | -$65.29 | losing |
| 5m buy the 15c dip, sell +10% | -$771.18 | 1884 | -$347.11 | 1922 | -$424.07 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 901 | 588 | +$23.79 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 673 | 444 | -$1.11 | -$26.50 | -$4.88 |
| COMBO + pause underdog 1h after 6 losses | simple | 889 | 584 | +$23.21 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 665 | 444 | +$4.88 | -$27.06 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 831 | 575 | +$45.76 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 625 | 437 | +$23.51 | -$14.90 | -$1.62 |
