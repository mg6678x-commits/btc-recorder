# Paper results

Updated 2026-12-29 08:47 UTC. 5841 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 149 | 137 | -$0.31 | 127 | -$0.28 |  | +$0.55 | -$1.76 |
| 15m, 3 min left, 90-95c, BTC $50+ | 99 | 91 | -$0.47 | 81 | -$1.07 |  | +$1.12 | -$2.79 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 83 | 76 | +$2.87 | 62 | +$0.41 |  | +$9.01 | +$12.30 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 282 | 191 | +$0.33 | 188 | -$6.24 |  | +$11.86 | +$4.92 |
| 5m underdog, 2 min left, 25-40c | 341 | 105 | +$5.23 | 224 | -$6.70 |  | -$10.31 | +$16.83 |
| 5m volatility gap 3 sigma, 4 min left | 98 | 92 | +$5.30 | 76 | +$3.59 |  | +$27.45 | +$28.72 |
| 15m momentum, 11 min left | 1096 | 670 | +$1.75 | 926 | -$23.53 |  | -$19.07 | -$43.16 |
| 15m fade, 1 min left | 102 | 41 | +$6.57 | 76 | +$9.85 |  | -$30.21 | -$61.10 |
| 15m BTC-only model, 2 min left, 12c edge | 243 | 67 | +$16.33 | 177 | -$22.39 |  | +$34.18 | +$25.74 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 507 | 451 | +$19.05 | 405 | +$12.44 |  | +$74.93 | +$93.51 |
| 5m buy the 15c dip, sell +10% | 4005 | 2906 | -$447.63 | 3426 | -$676.85 |  | -$1280.98 | -$1936.87 |
| JUMP, sell when bid beats model [Up] | 1547 | 1069 | -$25.11 | 1102 | -$30.71 | -$70.33 | -$94.54 | -$114.25 |
| JUMP, sell when bid beats model [No] | 1542 | 973 | -$1.14 | 1138 | -$17.49 | +$13.75 | +$3.12 | +$16.42 |
| JUMP, sell when bid beats model [Both] | 2681 | 1801 | -$24.15 | 2016 | -$37.42 | -$47.79 | -$69.20 | -$98.05 |
| JUMP, sell +50% / -50% [Up] | 1547 | 1115 | -$21.27 | 1102 | -$40.90 | -$67.54 | -$45.03 | -$81.11 |
| JUMP, sell +50% / -50% [No] | 1542 | 1127 | -$5.90 | 1138 | -$8.97 | -$0.50 | +$4.06 | -$5.15 |
| JUMP, sell +50% / -50% [Both] | 2681 | 1975 | -$19.52 | 2016 | -$37.04 | -$52.44 | +$0.37 | -$82.53 |
| JUMP, hold to end [Up] | 1553 | 1216 | -$52.37 | 1107 | -$52.60 | -$151.27 | -$221.27 | -$234.68 |
| JUMP, hold to end [No] | 1551 | 1239 | -$4.63 | 1142 | -$1.98 | +$26.65 | +$41.78 | -$17.06 |
| JUMP, hold to end [Both] | 2693 | 2163 | -$46.39 | 2024 | -$51.08 | -$113.49 | -$122.28 | -$213.99 |
| JUMP any second, sell when bid beats model [Up] | 2888 | 1591 | -$43.79 | 2875 | -$104.56 | -$44.59 | -$106.78 | -$164.99 |
| JUMP any second, sell when bid beats model [No] | 2837 | 1316 | -$36.95 | 2819 | -$105.43 | -$35.43 | -$86.08 | -$84.87 |
| JUMP any second, sell when bid beats model [Both] | 4136 | 2271 | -$52.26 | 4120 | -$126.96 | -$42.82 | -$177.29 | -$184.48 |
| stream copy: lock at 92%+ | 3700 | 3427 | -$9.38 | 3676 | -$14.13 |  | -$36.23 | -$42.15 |
| stream copy: 92%+ or call at 1:00 | 4356 | 3892 | -$29.12 | 4312 | -$25.75 |  | -$80.05 | -$123.85 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 810 | 759 | +$2.59 | 648 | +$0.99 |  | -$3.21 | +$10.22 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 805 | 568 | +$0.67 | 644 | -$2.34 |  | -$2.55 | +$4.32 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 805 | 659 | +$2.90 | 644 | -$1.63 |  | +$9.54 | +$11.79 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 805 | 750 | +$1.33 | 644 | -$0.61 |  | -$12.52 | +$3.46 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 805 | 679 | +$7.28 | 644 | +$1.98 |  | +$25.73 | +$33.17 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 805 | 728 | +$6.88 | 644 | +$1.93 |  | +$17.75 | +$31.22 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 805 | 753 | +$2.05 | 644 | +$0.22 |  | -$7.24 | +$7.49 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 805 | 568 | +$0.64 | 644 | -$2.34 |  | -$2.72 | +$4.15 |
| SL 5m, 3 min left, fav 90-97c, no stop | 654 | 620 | +$12.71 | 576 | +$12.82 |  | +$52.53 | +$60.35 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 650 | 460 | +$5.13 | 574 | +$4.25 |  | +$14.58 | +$21.02 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 650 | 545 | +$11.35 | 574 | +$8.42 |  | +$35.76 | +$51.93 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 650 | 611 | +$11.05 | 574 | +$12.51 |  | +$45.80 | +$52.35 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 650 | 533 | +$10.93 | 574 | +$9.61 |  | +$38.21 | +$50.79 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 650 | 584 | +$11.52 | 574 | +$10.67 |  | +$36.85 | +$53.65 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 650 | 614 | +$12.03 | 574 | +$12.01 |  | +$47.67 | +$56.83 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 650 | 460 | +$5.13 | 574 | +$4.25 |  | +$14.58 | +$21.02 |
| SL 15m, 3 min left, fav 90-97c, no stop | 250 | 230 | -$3.20 | 217 | -$2.86 |  | -$20.66 | -$17.42 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 249 | 164 | -$1.22 | 217 | -$0.65 |  | -$5.35 | -$6.05 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 249 | 194 | -$1.80 | 217 | -$2.55 |  | -$7.08 | -$11.44 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 249 | 227 | -$1.10 | 217 | -$0.56 |  | -$9.79 | -$7.20 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 249 | 189 | -$4.42 | 217 | -$4.88 |  | -$20.96 | -$24.00 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 249 | 212 | -$2.70 | 217 | -$2.04 |  | -$12.07 | -$15.61 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 249 | 228 | -$1.99 | 217 | -$1.93 |  | -$15.49 | -$11.48 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 249 | 164 | -$1.22 | 217 | -$0.65 |  | -$5.35 | -$6.05 |
| SL 15m, 5 min left, fav 90-97c, no stop | 272 | 263 | +$9.56 | 248 | +$8.45 |  | +$40.08 | +$46.40 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 270 | 191 | +$3.24 | 246 | +$2.07 |  | +$8.80 | +$13.05 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 270 | 228 | +$5.19 | 246 | +$4.74 |  | +$17.41 | +$25.67 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 270 | 257 | +$8.28 | 246 | +$7.07 |  | +$31.30 | +$39.60 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 270 | 214 | +$3.05 | 246 | +$2.87 |  | +$6.63 | +$12.69 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 270 | 244 | +$6.62 | 246 | +$5.82 |  | +$22.15 | +$30.75 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 270 | 257 | +$8.38 | 246 | +$6.72 |  | +$31.70 | +$40.09 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 270 | 191 | +$3.24 | 246 | +$2.07 |  | +$8.80 | +$13.05 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 8535 | 4161 | -$729.31 |
| rest: favorite 70-90c | 4605 | 3272 | -$237.51 |
| rest: 3c under model | 8353 | 3978 | -$760.31 |
| rest: 15m at best bid | 2922 | 1460 | -$150.97 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 35864 | $173883.90 | -$13523.90 | 149390 | 101c |
| pair bot: bid and 2c under | 59716 | $295733.60 | -$22583.60 | 258710 | 103c |
| pair bot: tight balance | 29503 | $148965.20 | -$10725.20 | 131060 | 104c |
| pair bot: all window, no balancing | 187571 | $808858.70 | -$75188.70 | 711510 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 17 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$12.82 | 292 | +$7.29 | 284 | +$5.53 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$12.51 | 290 | +$7.10 | 284 | +$5.41 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$12.44 | 219 | +$7.45 | 186 | +$4.99 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$12.01 | 290 | +$6.78 | 284 | +$5.22 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$10.67 | 290 | +$4.57 | 284 | +$6.10 | holding up |
| 15m fade, 1 min left | +$9.85 | 40 | -$26.46 | 36 | +$36.31 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$9.61 | 290 | +$2.64 | 284 | +$6.96 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$8.45 | 124 | +$2.21 | 124 | +$6.25 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$8.42 | 290 | +$1.75 | 284 | +$6.66 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.07 | 123 | +$1.74 | 123 | +$5.33 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$6.72 | 123 | +$1.62 | 123 | +$5.10 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$5.82 | 123 | +$2.23 | 123 | +$3.59 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.74 | 123 | +$1.53 | 123 | +$3.21 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$4.25 | 290 | +$0.76 | 284 | +$3.49 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$4.25 | 290 | +$0.76 | 284 | +$3.49 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.59 | 39 | +$3.63 | 37 | -$0.04 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.87 | 123 | +$1.70 | 123 | +$1.17 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.07 | 123 | +$0.17 | 123 | +$1.90 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.07 | 123 | +$0.17 | 123 | +$1.90 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$1.98 | 332 | +$3.63 | 312 | -$1.65 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$1.93 | 332 | +$3.10 | 312 | -$1.17 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$0.99 | 333 | +$1.77 | 315 | -$0.78 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.41 | 34 | +$1.19 | 28 | -$0.79 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.22 | 332 | +$2.10 | 312 | -$1.89 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | -$0.28 | 61 | +$0.60 | 66 | -$0.88 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.56 | 102 | -$0.21 | 115 | -$0.35 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$0.61 | 332 | +$1.34 | 312 | -$1.94 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.65 | 102 | -$0.50 | 115 | -$0.15 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.65 | 102 | -$0.50 | 115 | -$0.15 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.07 | 45 | -$0.81 | 36 | -$0.25 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$1.63 | 332 | +$1.03 | 312 | -$2.66 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.93 | 102 | -$1.42 | 115 | -$0.51 | losing |
| JUMP, hold to end [No] | -$1.98 | 565 | +$0.66 | 577 | -$2.63 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.04 | 102 | -$1.99 | 115 | -$0.05 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$2.34 | 332 | +$1.57 | 312 | -$3.90 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$2.34 | 332 | +$1.57 | 312 | -$3.90 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.55 | 102 | -$0.97 | 115 | -$1.58 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.86 | 102 | -$2.41 | 115 | -$0.45 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$4.88 | 102 | -$1.43 | 115 | -$3.44 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$6.24 | 92 | -$2.97 | 96 | -$3.26 | losing |
| 5m underdog, 2 min left, 25-40c | -$6.70 | 105 | -$2.87 | 119 | -$3.83 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$8.97 | 563 | -$1.72 | 575 | -$7.25 | losing |
| stream copy: lock at 92%+ | -$14.13 | 1837 | -$18.53 | 1839 | +$4.40 | losing |
| JUMP, sell when bid beats model [No] | -$17.49 | 563 | -$5.25 | 575 | -$12.24 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$22.39 | 92 | -$29.30 | 85 | +$6.91 | losing |
| 15m momentum, 11 min left | -$23.53 | 462 | -$2.74 | 464 | -$20.79 | losing |
| stream copy: 92%+ or call at 1:00 | -$25.75 | 2149 | -$31.39 | 2163 | +$5.64 | losing |
| JUMP, sell when bid beats model [Up] | -$30.71 | 531 | -$27.28 | 571 | -$3.44 | losing |
| JUMP, sell +50% / -50% [Both] | -$37.04 | 977 | -$19.24 | 1039 | -$17.80 | losing |
| JUMP, sell when bid beats model [Both] | -$37.42 | 977 | -$21.18 | 1039 | -$16.24 | losing |
| JUMP, sell +50% / -50% [Up] | -$40.90 | 531 | -$28.76 | 571 | -$12.14 | losing |
| JUMP, hold to end [Both] | -$51.08 | 982 | -$18.74 | 1042 | -$32.34 | losing |
| JUMP, hold to end [Up] | -$52.60 | 535 | -$33.96 | 572 | -$18.64 | losing |
| JUMP any second, sell when bid beats model [Up] | -$104.56 | 1429 | -$85.65 | 1446 | -$18.90 | losing |
| JUMP any second, sell when bid beats model [No] | -$105.43 | 1430 | -$41.96 | 1389 | -$63.47 | losing |
| JUMP any second, sell when bid beats model [Both] | -$126.96 | 2052 | -$81.59 | 2068 | -$45.37 | losing |
| 5m buy the 15c dip, sell +10% | -$676.85 | 1702 | -$313.43 | 1724 | -$363.42 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 820 | 538 | +$28.54 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 612 | 406 | +$8.34 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 809 | 534 | +$26.95 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 604 | 406 | +$14.33 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 754 | 525 | +$48.35 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 567 | 399 | +$29.81 | -$14.90 | -$1.62 |
