# Paper results

Updated 2026-12-30 04:55 UTC. 6163 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 157 | 144 | -$0.78 | 132 | -$0.99 |  | -$2.67 | -$4.18 |
| 15m, 3 min left, 90-95c, BTC $50+ | 105 | 97 | +$0.00 | 85 | -$0.77 |  | +$3.46 | -$0.45 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 83 | 76 | +$2.87 | 62 | +$0.41 |  | +$9.01 | +$12.30 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 283 | 192 | +$0.93 | 189 | -$5.65 |  | +$13.07 | +$6.13 |
| 5m underdog, 2 min left, 25-40c | 359 | 108 | -$3.29 | 236 | -$11.86 |  | -$21.88 | +$5.26 |
| 5m volatility gap 3 sigma, 4 min left | 102 | 96 | +$5.65 | 80 | +$3.94 |  | +$29.25 | +$30.51 |
| 15m momentum, 11 min left | 1148 | 701 | -$2.51 | 968 | -$25.65 |  | -$37.81 | -$69.75 |
| 15m fade, 1 min left | 105 | 43 | +$5.79 | 78 | +$8.92 |  | -$32.00 | -$63.67 |
| 15m BTC-only model, 2 min left, 12c edge | 253 | 70 | +$12.75 | 185 | -$24.20 |  | +$28.31 | +$18.86 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 529 | 470 | +$19.28 | 424 | +$12.46 |  | +$77.13 | +$94.88 |
| 5m buy the 15c dip, sell +10% | 4224 | 3067 | -$463.77 | 3613 | -$714.38 |  | -$1320.83 | -$1994.60 |
| JUMP, sell when bid beats model [Up] | 1637 | 1126 | -$28.47 | 1171 | -$32.18 | -$88.08 | -$97.41 | -$122.43 |
| JUMP, sell when bid beats model [No] | 1619 | 1018 | -$4.34 | 1201 | -$20.36 | +$13.69 | -$0.36 | +$8.17 |
| JUMP, sell when bid beats model [Both] | 2827 | 1894 | -$27.31 | 2132 | -$39.18 | -$56.91 | -$71.53 | -$103.75 |
| JUMP, sell +50% / -50% [Up] | 1637 | 1173 | -$27.77 | 1171 | -$44.70 | -$94.42 | -$54.30 | -$103.12 |
| JUMP, sell +50% / -50% [No] | 1619 | 1180 | -$10.83 | 1201 | -$13.18 | -$2.72 | -$6.91 | -$23.18 |
| JUMP, sell +50% / -50% [Both] | 2827 | 2077 | -$25.93 | 2132 | -$42.28 | -$68.99 | -$2.20 | -$96.41 |
| JUMP, hold to end [Up] | 1645 | 1289 | -$52.74 | 1178 | -$54.68 | -$163.51 | -$203.99 | -$227.39 |
| JUMP, hold to end [No] | 1629 | 1301 | -$4.92 | 1206 | -$0.76 | +$39.29 | +$38.29 | -$20.76 |
| JUMP, hold to end [Both] | 2841 | 2283 | -$46.40 | 2142 | -$51.12 | -$112.32 | -$107.76 | -$212.13 |
| JUMP any second, sell when bid beats model [Up] | 3044 | 1671 | -$52.63 | 3031 | -$118.63 | -$60.51 | -$116.13 | -$186.52 |
| JUMP any second, sell when bid beats model [No] | 2991 | 1379 | -$47.80 | 2972 | -$116.01 | -$47.61 | -$103.18 | -$108.63 |
| JUMP any second, sell when bid beats model [Both] | 4363 | 2391 | -$61.69 | 4346 | -$141.20 | -$55.38 | -$190.45 | -$208.38 |
| stream copy: lock at 92%+ | 3895 | 3609 | -$8.97 | 3870 | -$14.16 |  | -$37.05 | -$40.56 |
| stream copy: 92%+ or call at 1:00 | 4596 | 4101 | -$34.04 | 4551 | -$31.03 |  | -$96.40 | -$147.51 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 842 | 791 | +$5.17 | 676 | +$3.32 |  | +$9.72 | +$23.15 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 837 | 590 | +$0.98 | 672 | -$2.07 |  | -$0.94 | +$5.24 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 837 | 686 | +$3.89 | 672 | -$0.95 |  | +$13.16 | +$16.43 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 837 | 781 | +$3.28 | 672 | +$1.63 |  | -$3.66 | +$13.07 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 837 | 707 | +$8.35 | 672 | +$2.87 |  | +$29.07 | +$38.27 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 837 | 757 | +$7.82 | 672 | +$2.57 |  | +$21.11 | +$35.76 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 837 | 785 | +$4.64 | 672 | +$2.54 |  | +$5.70 | +$20.43 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 837 | 590 | +$0.95 | 672 | -$2.07 |  | -$1.11 | +$5.07 |
| SL 5m, 3 min left, fav 90-97c, no stop | 695 | 659 | +$13.49 | 611 | +$13.29 |  | +$55.22 | +$64.15 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 690 | 488 | +$5.36 | 608 | +$4.95 |  | +$15.66 | +$22.48 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 690 | 577 | +$10.91 | 608 | +$7.79 |  | +$34.88 | +$50.44 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 690 | 649 | +$11.81 | 608 | +$13.03 |  | +$48.41 | +$56.08 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 690 | 566 | +$10.68 | 608 | +$9.09 |  | +$38.52 | +$50.05 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 690 | 617 | +$10.65 | 608 | +$10.19 |  | +$36.20 | +$50.32 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 690 | 652 | +$12.69 | 608 | +$12.36 |  | +$49.75 | +$60.02 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 690 | 488 | +$5.36 | 608 | +$4.95 |  | +$15.66 | +$22.48 |
| SL 15m, 3 min left, fav 90-97c, no stop | 265 | 244 | -$3.37 | 229 | -$3.28 |  | -$22.29 | -$18.35 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 264 | 174 | -$1.38 | 229 | -$0.81 |  | -$5.46 | -$6.24 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 264 | 206 | -$1.99 | 229 | -$2.59 |  | -$8.43 | -$12.58 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 264 | 241 | -$1.25 | 229 | -$0.96 |  | -$11.32 | -$8.03 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 264 | 201 | -$5.11 | 229 | -$5.21 |  | -$23.86 | -$27.65 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 264 | 225 | -$2.80 | 229 | -$2.39 |  | -$12.62 | -$16.24 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 264 | 242 | -$2.15 | 229 | -$2.34 |  | -$17.07 | -$12.36 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 264 | 174 | -$1.38 | 229 | -$0.81 |  | -$5.46 | -$6.24 |
| SL 15m, 5 min left, fav 90-97c, no stop | 286 | 277 | +$10.39 | 262 | +$9.23 |  | +$44.22 | +$50.53 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 284 | 202 | +$3.51 | 260 | +$2.35 |  | +$8.88 | +$14.07 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 284 | 241 | +$5.71 | 260 | +$5.14 |  | +$19.41 | +$28.23 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 284 | 271 | +$9.10 | 260 | +$7.85 |  | +$35.43 | +$43.73 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 284 | 226 | +$3.22 | 260 | +$2.97 |  | +$6.37 | +$13.46 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 284 | 258 | +$7.44 | 260 | +$6.60 |  | +$26.29 | +$34.88 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 284 | 271 | +$9.20 | 260 | +$7.50 |  | +$35.84 | +$44.22 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 284 | 202 | +$3.51 | 260 | +$2.35 |  | +$8.88 | +$14.07 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 9001 | 4385 | -$787.44 |
| rest: favorite 70-90c | 4866 | 3454 | -$257.54 |
| rest: 3c under model | 8808 | 4191 | -$822.32 |
| rest: 15m at best bid | 3082 | 1540 | -$162.17 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 37853 | $183408.70 | -$14148.70 | 157590 | 101c |
| pair bot: bid and 2c under | 63054 | $312148.00 | -$23678.00 | 273110 | 103c |
| pair bot: tight balance | 31150 | $157199.40 | -$11279.40 | 138320 | 104c |
| pair bot: all window, no balancing | 198215 | $855037.80 | -$79497.80 | 751930 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 22 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$13.29 | 305 | +$8.35 | 306 | +$4.94 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$13.03 | 303 | +$8.16 | 305 | +$4.87 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$12.46 | 233 | +$7.88 | 191 | +$4.58 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$12.36 | 303 | +$7.84 | 305 | +$4.52 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$10.19 | 303 | +$5.03 | 305 | +$5.17 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$9.23 | 128 | +$2.42 | 134 | +$6.81 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$9.09 | 303 | +$3.02 | 305 | +$6.07 | holding up |
| 15m fade, 1 min left | +$8.92 | 42 | -$27.47 | 36 | +$36.39 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.85 | 127 | +$1.96 | 133 | +$5.89 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$7.79 | 303 | +$2.21 | 305 | +$5.59 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.50 | 127 | +$1.83 | 133 | +$5.67 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$6.60 | 127 | +$2.45 | 133 | +$4.15 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$5.14 | 127 | +$1.75 | 133 | +$3.39 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$4.95 | 303 | +$0.60 | 305 | +$4.35 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$4.95 | 303 | +$0.60 | 305 | +$4.35 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.94 | 39 | +$3.63 | 41 | +$0.31 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$3.32 | 358 | +$1.39 | 318 | +$1.93 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.97 | 127 | +$1.92 | 133 | +$1.05 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$2.87 | 357 | +$3.52 | 315 | -$0.65 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.57 | 357 | +$2.42 | 315 | +$0.15 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.54 | 357 | +$1.72 | 315 | +$0.82 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.35 | 127 | +$0.24 | 133 | +$2.11 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.35 | 127 | +$0.24 | 133 | +$2.11 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$1.63 | 357 | +$0.96 | 315 | +$0.68 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.41 | 34 | +$1.19 | 28 | -$0.79 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| JUMP, hold to end [No] | -$0.76 | 591 | -$0.70 | 615 | -$0.06 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.77 | 47 | -$1.71 | 38 | +$0.94 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.81 | 109 | -$0.72 | 120 | -$0.10 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.81 | 109 | -$0.72 | 120 | -$0.10 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.95 | 357 | +$0.59 | 315 | -$1.54 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.96 | 109 | -$0.78 | 120 | -$0.18 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$0.99 | 64 | -$0.23 | 68 | -$0.76 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$2.07 | 357 | +$0.81 | 315 | -$2.88 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$2.07 | 357 | +$0.81 | 315 | -$2.88 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.34 | 109 | -$1.99 | 120 | -$0.35 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.39 | 109 | -$2.41 | 120 | +$0.02 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.59 | 109 | -$1.72 | 120 | -$0.87 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.28 | 109 | -$2.98 | 120 | -$0.30 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.21 | 109 | -$2.13 | 120 | -$3.08 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$5.65 | 92 | -$2.97 | 97 | -$2.68 | losing |
| near close underdog 5m | -$9.59 | 6 | -$6.40 | 3 | -$3.20 | unproven: under 30 trades |
| 5m underdog, 2 min left, 25-40c | -$11.86 | 112 | -$2.54 | 124 | -$9.32 | losing |
| JUMP, sell +50% / -50% [No] | -$13.18 | 589 | -$2.24 | 612 | -$10.94 | losing |
| stream copy: lock at 92%+ | -$14.16 | 1936 | -$22.03 | 1934 | +$7.87 | losing |
| JUMP, sell when bid beats model [No] | -$20.36 | 589 | -$4.39 | 612 | -$15.97 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$24.20 | 97 | -$27.18 | 88 | +$2.97 | losing |
| 15m momentum, 11 min left | -$25.65 | 487 | -$2.28 | 481 | -$23.38 | losing |
| stream copy: 92%+ or call at 1:00 | -$31.03 | 2265 | -$37.38 | 2286 | +$6.35 | losing |
| JUMP, sell when bid beats model [Up] | -$32.18 | 567 | -$29.62 | 604 | -$2.56 | losing |
| JUMP, sell when bid beats model [Both] | -$39.18 | 1031 | -$22.90 | 1101 | -$16.28 | losing |
| JUMP, sell +50% / -50% [Both] | -$42.28 | 1031 | -$19.93 | 1101 | -$22.34 | losing |
| JUMP, sell +50% / -50% [Up] | -$44.70 | 567 | -$29.42 | 604 | -$15.28 | losing |
| JUMP, hold to end [Both] | -$51.12 | 1036 | -$23.63 | 1106 | -$27.49 | losing |
| JUMP, hold to end [Up] | -$54.68 | 571 | -$38.88 | 607 | -$15.80 | losing |
| JUMP any second, sell when bid beats model [No] | -$116.01 | 1508 | -$48.75 | 1464 | -$67.26 | losing |
| JUMP any second, sell when bid beats model [Up] | -$118.63 | 1512 | -$87.07 | 1519 | -$31.56 | losing |
| JUMP any second, sell when bid beats model [Both] | -$141.20 | 2162 | -$88.27 | 2184 | -$52.93 | losing |
| 5m buy the 15c dip, sell +10% | -$714.38 | 1791 | -$327.42 | 1822 | -$386.96 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 859 | 559 | +$20.14 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 642 | 423 | +$3.09 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 847 | 555 | +$19.56 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 634 | 423 | +$9.07 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 791 | 546 | +$41.97 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 596 | 416 | +$25.60 | -$14.90 | -$1.62 |
