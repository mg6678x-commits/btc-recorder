# Paper results

Updated 2026-12-27 14:33 UTC. 5165 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 126 | 118 | +$2.00 | 106 | +$1.23 |  | +$8.81 | +$9.37 |
| 15m, 3 min left, 90-95c, BTC $50+ | 90 | 82 | -$1.15 | 72 | -$1.72 |  | -$2.08 | -$6.24 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 77 | 71 | +$3.16 | 56 | +$0.73 |  | +$10.65 | +$13.74 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 248 | 169 | +$1.71 | 166 | -$4.36 |  | +$4.50 | +$2.12 |
| 5m underdog, 2 min left, 25-40c | 308 | 96 | +$9.99 | 203 | -$0.92 |  | +$2.28 | +$31.74 |
| 5m volatility gap 3 sigma, 4 min left | 90 | 85 | +$5.63 | 68 | +$3.96 |  | +$30.17 | +$30.54 |
| 15m momentum, 11 min left | 979 | 593 | -$6.97 | 825 | -$25.49 |  | -$59.46 | -$74.30 |
| 15m fade, 1 min left | 91 | 36 | +$10.41 | 68 | +$12.92 |  | -$21.32 | -$52.21 |
| 15m BTC-only model, 2 min left, 12c edge | 215 | 57 | -$15.00 | 158 | -$55.07 |  | -$23.15 | -$28.13 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 457 | 404 | +$15.39 | 362 | +$9.87 |  | +$59.51 | +$75.54 |
| 5m buy the 15c dip, sell +10% | 3539 | 2573 | -$394.10 | 3015 | -$575.97 |  | -$1134.79 | -$1705.96 |
| JUMP, sell when bid beats model [Up] | 1370 | 936 | -$27.52 | 969 | -$26.96 | -$77.31 | -$99.43 | -$124.21 |
| JUMP, sell when bid beats model [No] | 1360 | 853 | +$0.95 | 1007 | -$13.76 | +$20.50 | +$10.89 | +$27.89 |
| JUMP, sell when bid beats model [Both] | 2359 | 1570 | -$24.83 | 1778 | -$30.86 | -$48.65 | -$88.24 | -$104.38 |
| JUMP, sell +50% / -50% [Up] | 1370 | 978 | -$23.76 | 969 | -$36.09 | -$75.60 | -$51.65 | -$90.78 |
| JUMP, sell +50% / -50% [No] | 1360 | 996 | -$0.50 | 1007 | -$6.00 | +$15.10 | +$29.87 | +$21.68 |
| JUMP, sell +50% / -50% [Both] | 2359 | 1730 | -$18.06 | 1778 | -$31.35 | -$49.85 | -$4.30 | -$74.91 |
| JUMP, hold to end [Up] | 1376 | 1070 | -$52.52 | 974 | -$49.75 | -$154.32 | -$217.29 | -$232.76 |
| JUMP, hold to end [No] | 1368 | 1096 | +$3.90 | 1010 | +$3.01 | +$40.80 | +$71.23 | +$21.30 |
| JUMP, hold to end [Both] | 2370 | 1900 | -$40.67 | 1785 | -$45.46 | -$101.87 | -$111.40 | -$185.71 |
| JUMP any second, sell when bid beats model [Up] | 2563 | 1410 | -$36.95 | 2551 | -$90.76 | -$41.91 | -$97.21 | -$154.71 |
| JUMP any second, sell when bid beats model [No] | 2513 | 1157 | -$29.18 | 2498 | -$92.12 | -$26.44 | -$83.36 | -$68.49 |
| JUMP any second, sell when bid beats model [Both] | 3658 | 1996 | -$49.52 | 3643 | -$116.69 | -$40.82 | -$177.36 | -$198.78 |
| stream copy: lock at 92%+ | 3268 | 3025 | -$9.43 | 3246 | -$15.53 |  | -$32.83 | -$43.00 |
| stream copy: 92%+ or call at 1:00 | 3850 | 3440 | -$26.92 | 3811 | -$26.85 |  | -$70.02 | -$113.54 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 727 | 685 | +$6.50 | 574 | +$5.47 |  | +$15.18 | +$29.50 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 722 | 513 | +$1.80 | 570 | +$0.15 |  | -$1.29 | +$5.99 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 722 | 596 | +$4.48 | 570 | +$0.66 |  | +$11.98 | +$19.14 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 722 | 676 | +$4.82 | 570 | +$3.45 |  | +$4.76 | +$20.61 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 722 | 614 | +$8.91 | 570 | +$4.28 |  | +$30.39 | +$41.00 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 722 | 657 | +$8.62 | 570 | +$4.58 |  | +$26.06 | +$40.41 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 722 | 679 | +$5.77 | 570 | +$4.61 |  | +$10.69 | +$25.85 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 722 | 513 | +$1.77 | 570 | +$0.15 |  | -$1.45 | +$5.83 |
| SL 5m, 3 min left, fav 90-97c, no stop | 581 | 549 | +$9.54 | 513 | +$9.27 |  | +$37.97 | +$44.61 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 577 | 407 | +$4.11 | 511 | +$3.21 |  | +$11.10 | +$16.10 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 577 | 481 | +$9.06 | 511 | +$6.50 |  | +$26.95 | +$40.90 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 577 | 541 | +$8.41 | 511 | +$9.50 |  | +$34.59 | +$39.34 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 577 | 470 | +$9.31 | 511 | +$7.91 |  | +$29.99 | +$41.85 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 577 | 515 | +$8.55 | 511 | +$7.97 |  | +$24.62 | +$39.06 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 577 | 544 | +$9.40 | 511 | +$9.02 |  | +$36.51 | +$43.87 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 577 | 407 | +$4.11 | 511 | +$3.21 |  | +$11.10 | +$16.10 |
| SL 15m, 3 min left, fav 90-97c, no stop | 217 | 201 | -$1.56 | 187 | -$1.90 |  | -$14.43 | -$8.80 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 216 | 148 | +$0.10 | 187 | +$0.89 |  | -$1.97 | -$1.35 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 216 | 173 | -$0.29 | 187 | -$0.26 |  | -$1.35 | -$3.45 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 216 | 198 | -$0.28 | 187 | -$0.23 |  | -$5.64 | -$2.68 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 216 | 169 | -$2.12 | 187 | -$2.51 |  | -$13.43 | -$13.80 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 216 | 186 | -$1.58 | 187 | -$1.32 |  | -$7.03 | -$9.36 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 216 | 199 | -$0.63 | 187 | -$1.25 |  | -$10.11 | -$4.28 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 216 | 148 | +$0.10 | 187 | +$0.89 |  | -$1.97 | -$1.35 |
| SL 15m, 5 min left, fav 90-97c, no stop | 242 | 233 | +$7.56 | 219 | +$6.55 |  | +$30.06 | +$36.38 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 240 | 171 | +$3.33 | 217 | +$1.77 |  | +$8.88 | +$13.48 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 240 | 202 | +$4.48 | 217 | +$3.76 |  | +$14.42 | +$22.30 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 240 | 227 | +$6.27 | 217 | +$5.17 |  | +$21.27 | +$29.57 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 240 | 192 | +$3.26 | 217 | +$2.78 |  | +$6.73 | +$13.89 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 240 | 217 | +$5.74 | 217 | +$4.62 |  | +$19.69 | +$26.64 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 240 | 227 | +$6.37 | 217 | +$4.82 |  | +$21.68 | +$30.07 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 240 | 171 | +$3.33 | 217 | +$1.77 |  | +$8.88 | +$13.48 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 7545 | 3678 | -$629.30 |
| rest: favorite 70-90c | 4086 | 2903 | -$209.17 |
| rest: 3c under model | 7385 | 3517 | -$650.73 |
| rest: 15m at best bid | 2584 | 1291 | -$132.58 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 31888 | $154599.90 | -$11809.90 | 133100 | 101c |
| pair bot: bid and 2c under | 53159 | $263269.60 | -$19909.60 | 230570 | 102c |
| pair bot: tight balance | 26219 | $132383.00 | -$9453.00 | 116560 | 104c |
| pair bot: all window, no balancing | 166700 | $719352.20 | -$66372.20 | 633470 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 27 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 15m fade, 1 min left | +$12.92 | 37 | -$24.99 | 31 | +$37.91 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$9.87 | 200 | +$6.60 | 162 | +$3.27 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$9.50 | 269 | +$7.61 | 242 | +$1.89 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$9.27 | 271 | +$7.89 | 242 | +$1.38 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$9.02 | 269 | +$7.38 | 242 | +$1.64 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$7.97 | 269 | +$4.18 | 242 | +$3.79 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$7.91 | 269 | +$2.48 | 242 | +$5.43 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$6.55 | 108 | +$1.23 | 111 | +$5.32 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$6.50 | 269 | +$2.27 | 242 | +$4.23 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$5.47 | 290 | +$1.83 | 284 | +$3.64 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$5.17 | 107 | +$0.77 | 110 | +$4.40 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.82 | 107 | +$0.64 | 110 | +$4.18 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$4.62 | 107 | +$2.09 | 110 | +$2.53 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.61 | 289 | +$2.17 | 281 | +$2.45 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$4.58 | 289 | +$3.10 | 281 | +$1.49 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.28 | 289 | +$3.41 | 281 | +$0.87 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.96 | 33 | +$2.71 | 35 | +$1.25 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$3.76 | 107 | +$1.39 | 110 | +$2.37 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$3.45 | 289 | +$1.37 | 281 | +$2.09 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.21 | 269 | +$1.05 | 242 | +$2.16 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.21 | 269 | +$1.05 | 242 | +$2.16 | holding up |
| JUMP, hold to end [No] | +$3.01 | 503 | -$2.46 | 507 | +$5.48 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.78 | 107 | +$1.37 | 110 | +$1.41 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$1.77 | 107 | +$0.58 | 110 | +$1.18 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$1.77 | 107 | +$0.58 | 110 | +$1.18 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.23 | 51 | +$0.98 | 55 | +$0.25 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.89 | 86 | +$0.57 | 101 | +$0.32 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.89 | 86 | +$0.57 | 101 | +$0.32 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.73 | 31 | +$0.72 | 25 | +$0.02 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.66 | 289 | +$0.81 | 281 | -$0.15 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.15 | 289 | +$1.08 | 281 | -$0.93 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.15 | 289 | +$1.08 | 281 | -$0.93 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.23 | 86 | -$0.33 | 101 | +$0.10 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.26 | 86 | +$0.03 | 101 | -$0.29 | losing |
| 5m underdog, 2 min left, 25-40c | -$0.92 | 91 | +$8.13 | 112 | -$9.05 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.25 | 86 | -$1.19 | 101 | -$0.06 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.32 | 86 | -$0.55 | 101 | -$0.77 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.72 | 38 | -$0.20 | 34 | -$1.53 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.90 | 86 | -$1.44 | 101 | -$0.47 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$2.51 | 86 | -$0.37 | 101 | -$2.14 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.36 | 76 | -$0.28 | 90 | -$4.07 | losing |
| JUMP, sell +50% / -50% [No] | -$6.00 | 501 | -$3.07 | 506 | -$2.93 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$13.76 | 501 | -$4.00 | 506 | -$9.76 | losing |
| stream copy: lock at 92%+ | -$15.53 | 1638 | -$13.10 | 1608 | -$2.44 | losing |
| 15m momentum, 11 min left | -$25.49 | 418 | -$14.90 | 407 | -$10.59 | losing |
| stream copy: 92%+ or call at 1:00 | -$26.85 | 1909 | -$18.06 | 1902 | -$8.79 | losing |
| JUMP, sell when bid beats model [Up] | -$26.96 | 474 | -$28.16 | 495 | +$1.20 | losing |
| JUMP, sell when bid beats model [Both] | -$30.86 | 866 | -$22.29 | 912 | -$8.57 | losing |
| JUMP, sell +50% / -50% [Both] | -$31.35 | 866 | -$19.96 | 912 | -$11.40 | losing |
| JUMP, sell +50% / -50% [Up] | -$36.09 | 474 | -$26.30 | 495 | -$9.79 | losing |
| JUMP, hold to end [Both] | -$45.46 | 870 | -$24.11 | 915 | -$21.35 | losing |
| JUMP, hold to end [Up] | -$49.75 | 477 | -$32.65 | 497 | -$17.10 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$55.07 | 75 | -$30.26 | 83 | -$24.81 | losing |
| JUMP any second, sell when bid beats model [Up] | -$90.76 | 1285 | -$70.58 | 1266 | -$20.18 | losing |
| JUMP any second, sell when bid beats model [No] | -$92.12 | 1268 | -$35.30 | 1230 | -$56.81 | losing |
| JUMP any second, sell when bid beats model [Both] | -$116.69 | 1822 | -$73.19 | 1821 | -$43.50 | losing |
| 5m buy the 15c dip, sell +10% | -$575.97 | 1512 | -$267.97 | 1503 | -$308.00 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 739 | 484 | +$29.90 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 550 | 363 | +$11.79 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 728 | 480 | +$28.31 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 542 | 363 | +$17.78 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 678 | 472 | +$46.96 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 508 | 356 | +$30.12 | -$14.90 | -$1.62 |
