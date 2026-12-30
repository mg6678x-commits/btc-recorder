# Paper results

Updated 2026-12-30 02:54 UTC. 6130 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 156 | 143 | -$0.84 | 131 | -$1.05 |  | -$2.86 | -$4.49 |
| 15m, 3 min left, 90-95c, BTC $50+ | 104 | 96 | -$0.06 | 84 | -$0.83 |  | +$3.15 | -$0.76 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 83 | 76 | +$2.87 | 62 | +$0.41 |  | +$9.01 | +$12.30 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 282 | 191 | +$0.33 | 188 | -$6.24 |  | +$11.86 | +$4.92 |
| 5m underdog, 2 min left, 25-40c | 356 | 108 | -$0.25 | 235 | -$10.81 |  | -$18.83 | +$8.30 |
| 5m volatility gap 3 sigma, 4 min left | 102 | 96 | +$5.65 | 80 | +$3.94 |  | +$29.25 | +$30.51 |
| 15m momentum, 11 min left | 1143 | 697 | -$2.59 | 963 | -$25.67 |  | -$35.63 | -$69.98 |
| 15m fade, 1 min left | 105 | 43 | +$5.79 | 78 | +$8.92 |  | -$32.00 | -$63.67 |
| 15m BTC-only model, 2 min left, 12c edge | 253 | 70 | +$12.75 | 185 | -$24.20 |  | +$28.31 | +$18.86 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 528 | 469 | +$19.11 | 424 | +$12.46 |  | +$76.27 | +$94.02 |
| 5m buy the 15c dip, sell +10% | 4203 | 3052 | -$462.95 | 3594 | -$711.33 |  | -$1319.77 | -$1991.49 |
| JUMP, sell when bid beats model [Up] | 1631 | 1123 | -$27.22 | 1166 | -$30.78 | -$81.10 | -$95.42 | -$117.33 |
| JUMP, sell when bid beats model [No] | 1612 | 1013 | -$5.30 | 1198 | -$20.68 | +$11.45 | -$1.80 | +$4.50 |
| JUMP, sell when bid beats model [Both] | 2815 | 1886 | -$27.15 | 2125 | -$38.29 | -$52.43 | -$71.86 | -$103.30 |
| JUMP, sell +50% / -50% [Up] | 1631 | 1170 | -$26.42 | 1166 | -$43.19 | -$87.05 | -$51.82 | -$97.52 |
| JUMP, sell +50% / -50% [No] | 1612 | 1174 | -$11.84 | 1198 | -$12.92 | -$4.41 | -$8.86 | -$27.96 |
| JUMP, sell +50% / -50% [Both] | 2815 | 2068 | -$26.31 | 2125 | -$41.28 | -$64.75 | -$6.00 | -$98.65 |
| JUMP, hold to end [Up] | 1638 | 1284 | -$51.63 | 1172 | -$53.46 | -$157.04 | -$200.87 | -$222.19 |
| JUMP, hold to end [No] | 1622 | 1296 | -$4.13 | 1203 | -$0.22 | +$39.70 | +$43.86 | -$16.50 |
| JUMP, hold to end [Both] | 2828 | 2273 | -$45.50 | 2134 | -$50.42 | -$107.47 | -$103.13 | -$207.20 |
| JUMP any second, sell when bid beats model [Up] | 3029 | 1663 | -$50.72 | 3016 | -$116.08 | -$57.37 | -$114.27 | -$181.45 |
| JUMP any second, sell when bid beats model [No] | 2977 | 1371 | -$49.07 | 2959 | -$117.64 | -$50.49 | -$105.08 | -$110.78 |
| JUMP any second, sell when bid beats model [Both] | 4339 | 2376 | -$60.93 | 4323 | -$139.43 | -$55.31 | -$189.11 | -$205.99 |
| stream copy: lock at 92%+ | 3877 | 3592 | -$9.10 | 3852 | -$14.24 |  | -$36.99 | -$41.13 |
| stream copy: 92%+ or call at 1:00 | 4572 | 4081 | -$32.59 | 4527 | -$29.26 |  | -$91.40 | -$140.97 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 840 | 789 | +$4.95 | 674 | +$3.11 |  | +$8.63 | +$22.06 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 835 | 589 | +$1.03 | 670 | -$1.92 |  | -$0.68 | +$5.50 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 835 | 685 | +$4.01 | 670 | -$0.72 |  | +$13.76 | +$17.03 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 835 | 779 | +$3.06 | 670 | +$1.43 |  | -$4.75 | +$11.98 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 835 | 706 | +$8.59 | 670 | +$3.02 |  | +$30.29 | +$39.49 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 835 | 756 | +$8.08 | 670 | +$2.83 |  | +$22.38 | +$37.03 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 835 | 783 | +$4.42 | 670 | +$2.33 |  | +$4.60 | +$19.34 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 835 | 589 | +$1.00 | 670 | -$1.92 |  | -$0.84 | +$5.34 |
| SL 5m, 3 min left, fav 90-97c, no stop | 689 | 653 | +$13.02 | 606 | +$12.82 |  | +$52.86 | +$61.79 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 685 | 485 | +$5.50 | 604 | +$4.92 |  | +$16.43 | +$23.25 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 685 | 574 | +$11.44 | 604 | +$8.06 |  | +$37.34 | +$53.18 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 685 | 644 | +$11.46 | 604 | +$12.67 |  | +$46.66 | +$54.33 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 685 | 563 | +$10.98 | 604 | +$9.23 |  | +$39.56 | +$51.56 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 685 | 614 | +$11.32 | 604 | +$10.46 |  | +$39.05 | +$53.70 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 685 | 647 | +$12.34 | 604 | +$12.00 |  | +$48.00 | +$58.27 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 685 | 485 | +$5.50 | 604 | +$4.92 |  | +$16.43 | +$23.25 |
| SL 15m, 3 min left, fav 90-97c, no stop | 264 | 243 | -$3.44 | 228 | -$3.34 |  | -$22.60 | -$18.66 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 263 | 173 | -$1.45 | 228 | -$0.87 |  | -$5.77 | -$6.55 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 263 | 205 | -$2.06 | 228 | -$2.65 |  | -$8.74 | -$12.89 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 263 | 240 | -$1.32 | 228 | -$1.02 |  | -$11.63 | -$8.34 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 263 | 200 | -$5.17 | 228 | -$5.27 |  | -$24.17 | -$27.97 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 263 | 224 | -$2.87 | 228 | -$2.45 |  | -$12.93 | -$16.55 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 263 | 241 | -$2.21 | 228 | -$2.40 |  | -$17.38 | -$12.67 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 263 | 173 | -$1.45 | 228 | -$0.87 |  | -$5.77 | -$6.55 |
| SL 15m, 5 min left, fav 90-97c, no stop | 284 | 275 | +$10.30 | 260 | +$9.14 |  | +$43.75 | +$50.07 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 282 | 200 | +$3.41 | 258 | +$2.26 |  | +$8.56 | +$13.61 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 282 | 239 | +$5.62 | 258 | +$5.05 |  | +$18.95 | +$27.77 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 282 | 269 | +$9.01 | 258 | +$7.76 |  | +$34.97 | +$43.27 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 282 | 224 | +$3.12 | 258 | +$2.88 |  | +$6.06 | +$13.00 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 282 | 256 | +$7.35 | 258 | +$6.51 |  | +$25.82 | +$34.42 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 282 | 269 | +$9.11 | 258 | +$7.41 |  | +$35.37 | +$43.76 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 282 | 200 | +$3.41 | 258 | +$2.26 |  | +$8.56 | +$13.61 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 8953 | 4362 | -$780.86 |
| rest: favorite 70-90c | 4839 | 3435 | -$256.34 |
| rest: 3c under model | 8763 | 4171 | -$814.97 |
| rest: 15m at best bid | 3066 | 1532 | -$160.95 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 37660 | $182511.70 | -$14081.70 | 156820 | 101c |
| pair bot: bid and 2c under | 62754 | $310675.90 | -$23565.90 | 271840 | 103c |
| pair bot: tight balance | 31002 | $156467.70 | -$11227.70 | 137680 | 104c |
| pair bot: all window, no balancing | 197163 | $850561.10 | -$78711.10 | 748240 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 22 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$12.82 | 304 | +$8.21 | 302 | +$4.60 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$12.67 | 302 | +$8.02 | 302 | +$4.65 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$12.46 | 231 | +$7.58 | 193 | +$4.88 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$12.00 | 302 | +$7.70 | 302 | +$4.30 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$10.46 | 302 | +$5.49 | 302 | +$4.97 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$9.23 | 302 | +$3.34 | 302 | +$5.89 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$9.14 | 128 | +$2.42 | 132 | +$6.72 | holding up |
| 15m fade, 1 min left | +$8.92 | 42 | -$27.47 | 36 | +$36.39 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$8.06 | 302 | +$2.67 | 302 | +$5.39 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.76 | 127 | +$1.96 | 131 | +$5.80 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.41 | 127 | +$1.83 | 131 | +$5.58 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$6.51 | 127 | +$2.45 | 131 | +$4.06 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$5.05 | 127 | +$1.75 | 131 | +$3.30 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$4.92 | 302 | +$1.07 | 302 | +$3.86 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$4.92 | 302 | +$1.07 | 302 | +$3.86 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.94 | 39 | +$3.63 | 41 | +$0.31 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$3.11 | 355 | +$1.22 | 319 | +$1.89 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.02 | 354 | +$3.35 | 316 | -$0.34 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.88 | 127 | +$1.92 | 131 | +$0.96 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.83 | 354 | +$2.25 | 316 | +$0.58 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.33 | 354 | +$1.55 | 316 | +$0.78 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.26 | 127 | +$0.24 | 131 | +$2.02 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.26 | 127 | +$0.24 | 131 | +$2.02 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$1.43 | 354 | +$0.79 | 316 | +$0.64 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.41 | 34 | +$1.19 | 28 | -$0.79 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| JUMP, hold to end [No] | -$0.22 | 589 | +$0.27 | 614 | -$0.49 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.72 | 354 | +$0.42 | 316 | -$1.13 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.83 | 47 | -$1.71 | 37 | +$0.88 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.87 | 109 | -$0.72 | 119 | -$0.16 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.87 | 109 | -$0.72 | 119 | -$0.16 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$1.02 | 109 | -$0.78 | 119 | -$0.23 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$1.05 | 64 | -$0.23 | 67 | -$0.82 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$1.92 | 354 | +$0.64 | 316 | -$2.57 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$1.92 | 354 | +$0.64 | 316 | -$2.57 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.40 | 109 | -$1.99 | 119 | -$0.41 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.45 | 109 | -$2.41 | 119 | -$0.04 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.65 | 109 | -$1.72 | 119 | -$0.93 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.34 | 109 | -$2.98 | 119 | -$0.36 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.27 | 109 | -$2.13 | 119 | -$3.14 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$6.24 | 92 | -$2.97 | 96 | -$3.26 | losing |
| near close underdog 5m | -$9.59 | 6 | -$6.40 | 3 | -$3.20 | unproven: under 30 trades |
| 5m underdog, 2 min left, 25-40c | -$10.81 | 111 | -$1.49 | 124 | -$9.31 | losing |
| JUMP, sell +50% / -50% [No] | -$12.92 | 587 | -$1.74 | 611 | -$11.19 | losing |
| stream copy: lock at 92%+ | -$14.24 | 1928 | -$22.65 | 1924 | +$8.41 | losing |
| JUMP, sell when bid beats model [No] | -$20.68 | 587 | -$4.35 | 611 | -$16.33 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$24.20 | 97 | -$27.18 | 88 | +$2.97 | losing |
| 15m momentum, 11 min left | -$25.67 | 485 | -$1.54 | 478 | -$24.13 | losing |
| stream copy: 92%+ or call at 1:00 | -$29.26 | 2254 | -$37.49 | 2273 | +$8.22 | losing |
| JUMP, sell when bid beats model [Up] | -$30.78 | 563 | -$28.25 | 603 | -$2.53 | losing |
| JUMP, sell when bid beats model [Both] | -$38.29 | 1025 | -$21.49 | 1100 | -$16.80 | losing |
| JUMP, sell +50% / -50% [Both] | -$41.28 | 1025 | -$19.78 | 1100 | -$21.50 | losing |
| JUMP, sell +50% / -50% [Up] | -$43.19 | 563 | -$29.76 | 603 | -$13.43 | losing |
| JUMP, hold to end [Both] | -$50.42 | 1030 | -$22.26 | 1104 | -$28.16 | losing |
| JUMP, hold to end [Up] | -$53.46 | 567 | -$38.47 | 605 | -$14.99 | losing |
| JUMP any second, sell when bid beats model [Up] | -$116.08 | 1506 | -$84.65 | 1510 | -$31.43 | losing |
| JUMP any second, sell when bid beats model [No] | -$117.64 | 1499 | -$48.25 | 1460 | -$69.39 | losing |
| JUMP any second, sell when bid beats model [Both] | -$139.43 | 2153 | -$86.38 | 2170 | -$53.05 | losing |
| 5m buy the 15c dip, sell +10% | -$711.33 | 1781 | -$326.97 | 1813 | -$384.35 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 855 | 558 | +$23.01 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 641 | 423 | +$4.14 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 844 | 554 | +$21.42 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 633 | 423 | +$10.13 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 787 | 545 | +$44.84 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 595 | 416 | +$26.65 | -$14.90 | -$1.62 |
