# Paper results

Updated 2026-12-30 06:56 UTC. 6195 windows traded. No real money.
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
| 5m, 4 min left, 60-75c, 04-08 UTC | 292 | 197 | -$0.85 | 196 | -$7.08 |  | +$10.81 | +$2.23 |
| 5m underdog, 2 min left, 25-40c | 361 | 110 | +$0.85 | 236 | -$11.86 |  | -$15.81 | +$11.33 |
| 5m volatility gap 3 sigma, 4 min left | 102 | 96 | +$5.65 | 80 | +$3.94 |  | +$29.25 | +$30.51 |
| 15m momentum, 11 min left | 1153 | 704 | -$3.93 | 973 | -$27.19 |  | -$44.02 | -$77.16 |
| 15m fade, 1 min left | 105 | 43 | +$5.79 | 78 | +$8.92 |  | -$32.00 | -$63.67 |
| 15m BTC-only model, 2 min left, 12c edge | 255 | 70 | +$10.71 | 186 | -$25.26 |  | +$26.27 | +$16.82 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 531 | 471 | +$18.73 | 426 | +$12.09 |  | +$73.93 | +$92.00 |
| 5m buy the 15c dip, sell +10% | 4245 | 3084 | -$463.51 | 3633 | -$716.03 |  | -$1324.15 | -$1994.30 |
| JUMP, sell when bid beats model [Up] | 1648 | 1136 | -$26.92 | 1176 | -$32.06 | -$82.78 | -$89.75 | -$114.70 |
| JUMP, sell when bid beats model [No] | 1628 | 1022 | -$5.22 | 1208 | -$21.77 | +$12.44 | -$2.21 | +$4.58 |
| JUMP, sell when bid beats model [Both] | 2844 | 1906 | -$27.19 | 2144 | -$40.48 | -$53.79 | -$72.78 | -$103.59 |
| JUMP, sell +50% / -50% [Up] | 1648 | 1183 | -$26.36 | 1176 | -$44.74 | -$89.27 | -$47.37 | -$96.12 |
| JUMP, sell +50% / -50% [No] | 1628 | 1184 | -$12.86 | 1208 | -$15.17 | -$6.33 | -$13.03 | -$32.87 |
| JUMP, sell +50% / -50% [Both] | 2844 | 2089 | -$26.70 | 2144 | -$44.32 | -$67.62 | -$6.62 | -$100.42 |
| JUMP, hold to end [Up] | 1656 | 1299 | -$51.78 | 1183 | -$55.15 | -$158.80 | -$199.26 | -$222.55 |
| JUMP, hold to end [No] | 1638 | 1307 | -$6.20 | 1213 | -$3.06 | +$36.03 | +$35.79 | -$27.91 |
| JUMP, hold to end [Both] | 2858 | 2296 | -$48.26 | 2154 | -$53.90 | -$113.80 | -$119.16 | -$222.03 |
| JUMP any second, sell when bid beats model [Up] | 3059 | 1683 | -$49.26 | 3045 | -$116.45 | -$55.01 | -$108.80 | -$170.60 |
| JUMP any second, sell when bid beats model [No] | 3005 | 1385 | -$47.75 | 2986 | -$115.97 | -$46.83 | -$103.91 | -$110.02 |
| JUMP any second, sell when bid beats model [Both] | 4386 | 2406 | -$58.73 | 4369 | -$139.46 | -$50.96 | -$184.45 | -$198.74 |
| stream copy: lock at 92%+ | 3915 | 3628 | -$8.38 | 3890 | -$13.73 |  | -$34.99 | -$37.66 |
| stream copy: 92%+ or call at 1:00 | 4620 | 4124 | -$31.83 | 4575 | -$28.74 |  | -$87.82 | -$136.69 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 848 | 797 | +$5.61 | 681 | +$3.74 |  | +$11.89 | +$25.32 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 843 | 594 | +$0.87 | 677 | -$1.64 |  | -$1.22 | +$4.65 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 843 | 691 | +$3.95 | 677 | -$0.52 |  | +$14.06 | +$16.83 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 843 | 787 | +$3.71 | 677 | +$2.06 |  | -$1.48 | +$15.25 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 843 | 712 | +$8.42 | 677 | +$3.30 |  | +$29.98 | +$38.72 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 843 | 763 | +$8.26 | 677 | +$2.99 |  | +$22.64 | +$37.88 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 843 | 791 | +$5.07 | 677 | +$2.97 |  | +$7.87 | +$22.60 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 843 | 594 | +$0.84 | 677 | -$1.64 |  | -$1.38 | +$4.49 |
| SL 5m, 3 min left, fav 90-97c, no stop | 696 | 660 | +$13.53 | 611 | +$13.29 |  | +$55.42 | +$64.36 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 691 | 489 | +$5.40 | 608 | +$4.95 |  | +$15.70 | +$22.65 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 691 | 578 | +$10.95 | 608 | +$7.79 |  | +$34.92 | +$50.60 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 691 | 650 | +$11.85 | 608 | +$13.03 |  | +$48.61 | +$56.28 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 691 | 567 | +$10.72 | 608 | +$9.09 |  | +$38.56 | +$50.21 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 691 | 618 | +$10.69 | 608 | +$10.19 |  | +$36.24 | +$50.49 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 691 | 653 | +$12.73 | 608 | +$12.36 |  | +$49.95 | +$60.23 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 691 | 489 | +$5.40 | 608 | +$4.95 |  | +$15.70 | +$22.65 |
| SL 15m, 3 min left, fav 90-97c, no stop | 265 | 244 | -$3.37 | 229 | -$3.28 |  | -$22.29 | -$18.35 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 264 | 174 | -$1.38 | 229 | -$0.81 |  | -$5.46 | -$6.24 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 264 | 206 | -$1.99 | 229 | -$2.59 |  | -$8.43 | -$12.58 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 264 | 241 | -$1.25 | 229 | -$0.96 |  | -$11.32 | -$8.03 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 264 | 201 | -$5.11 | 229 | -$5.21 |  | -$23.86 | -$27.65 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 264 | 225 | -$2.80 | 229 | -$2.39 |  | -$12.62 | -$16.24 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 264 | 242 | -$2.15 | 229 | -$2.34 |  | -$17.07 | -$12.36 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 264 | 174 | -$1.38 | 229 | -$0.81 |  | -$5.46 | -$6.24 |
| SL 15m, 5 min left, fav 90-97c, no stop | 289 | 280 | +$10.64 | 265 | +$9.48 |  | +$45.44 | +$51.76 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 287 | 203 | +$3.31 | 263 | +$2.34 |  | +$8.00 | +$13.01 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 287 | 244 | +$5.96 | 263 | +$5.39 |  | +$20.64 | +$29.46 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 287 | 274 | +$9.35 | 263 | +$8.09 |  | +$36.66 | +$44.96 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 287 | 228 | +$3.15 | 263 | +$2.88 |  | +$5.56 | +$13.06 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 287 | 261 | +$7.69 | 263 | +$6.85 |  | +$27.52 | +$36.11 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 287 | 274 | +$9.45 | 263 | +$7.75 |  | +$37.07 | +$45.45 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 287 | 203 | +$3.31 | 263 | +$2.34 |  | +$8.00 | +$13.01 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 9047 | 4407 | -$793.54 |
| rest: favorite 70-90c | 4892 | 3472 | -$259.35 |
| rest: 3c under model | 8853 | 4212 | -$827.60 |
| rest: 15m at best bid | 3098 | 1548 | -$164.83 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 38049 | $184355.50 | -$14235.50 | 158370 | 101c |
| pair bot: bid and 2c under | 63372 | $313698.20 | -$23798.20 | 274480 | 103c |
| pair bot: tight balance | 31314 | $158011.60 | -$11331.60 | 139050 | 104c |
| pair bot: all window, no balancing | 199236 | $859420.20 | -$79860.20 | 755870 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 23 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$13.29 | 307 | +$8.49 | 304 | +$4.80 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$13.03 | 305 | +$8.30 | 303 | +$4.73 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$12.36 | 305 | +$7.98 | 303 | +$4.38 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$12.09 | 234 | +$8.00 | 192 | +$4.09 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$10.19 | 305 | +$5.17 | 303 | +$5.03 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$9.48 | 128 | +$2.42 | 137 | +$7.05 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$9.09 | 305 | +$3.17 | 303 | +$5.93 | holding up |
| 15m fade, 1 min left | +$8.92 | 43 | -$27.09 | 35 | +$36.00 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$8.09 | 127 | +$1.96 | 136 | +$6.13 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$7.79 | 305 | +$2.35 | 303 | +$5.45 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.75 | 127 | +$1.83 | 136 | +$5.91 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$6.85 | 127 | +$2.45 | 136 | +$4.40 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$5.39 | 127 | +$1.75 | 136 | +$3.64 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$4.95 | 305 | +$0.74 | 303 | +$4.21 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$4.95 | 305 | +$0.74 | 303 | +$4.21 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.94 | 39 | +$3.63 | 41 | +$0.31 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$3.74 | 360 | +$0.57 | 321 | +$3.17 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.30 | 359 | +$3.14 | 318 | +$0.16 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.99 | 359 | +$1.83 | 318 | +$1.16 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.97 | 359 | +$0.90 | 318 | +$2.07 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.88 | 127 | +$1.92 | 136 | +$0.96 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.34 | 127 | +$0.24 | 136 | +$2.10 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.34 | 127 | +$0.24 | 136 | +$2.10 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$2.06 | 359 | +$0.13 | 318 | +$1.93 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.41 | 34 | +$1.19 | 28 | -$0.79 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.52 | 359 | +$0.45 | 318 | -$0.97 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.77 | 47 | -$1.71 | 38 | +$0.94 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.81 | 109 | -$0.72 | 120 | -$0.10 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.81 | 109 | -$0.72 | 120 | -$0.10 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.96 | 109 | -$0.78 | 120 | -$0.18 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$0.99 | 64 | -$0.23 | 68 | -$0.76 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$1.64 | 359 | +$0.81 | 318 | -$2.45 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$1.64 | 359 | +$0.81 | 318 | -$2.45 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.34 | 109 | -$1.99 | 120 | -$0.35 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.39 | 109 | -$2.41 | 120 | +$0.02 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.59 | 109 | -$1.72 | 120 | -$0.87 | losing |
| JUMP, hold to end [No] | -$3.06 | 594 | -$2.63 | 619 | -$0.44 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.28 | 109 | -$2.98 | 120 | -$0.30 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.21 | 109 | -$2.13 | 120 | -$3.08 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$7.08 | 92 | -$2.97 | 104 | -$4.11 | losing |
| near close underdog 5m | -$9.59 | 6 | -$6.40 | 3 | -$3.20 | unproven: under 30 trades |
| 5m underdog, 2 min left, 25-40c | -$11.86 | 113 | -$0.02 | 123 | -$11.84 | losing |
| stream copy: lock at 92%+ | -$13.73 | 1949 | -$23.13 | 1941 | +$9.40 | losing |
| JUMP, sell +50% / -50% [No] | -$15.17 | 592 | -$3.53 | 616 | -$11.64 | losing |
| JUMP, sell when bid beats model [No] | -$21.77 | 592 | -$5.69 | 616 | -$16.08 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$25.26 | 97 | -$27.18 | 89 | +$1.91 | losing |
| 15m momentum, 11 min left | -$27.19 | 490 | -$3.10 | 483 | -$24.09 | losing |
| stream copy: 92%+ or call at 1:00 | -$28.74 | 2278 | -$38.48 | 2297 | +$9.74 | losing |
| JUMP, sell when bid beats model [Up] | -$32.06 | 571 | -$29.47 | 605 | -$2.60 | losing |
| JUMP, sell when bid beats model [Both] | -$40.48 | 1037 | -$24.39 | 1107 | -$16.10 | losing |
| JUMP, sell +50% / -50% [Both] | -$44.32 | 1037 | -$21.58 | 1107 | -$22.73 | losing |
| JUMP, sell +50% / -50% [Up] | -$44.74 | 571 | -$29.44 | 605 | -$15.31 | losing |
| JUMP, hold to end [Both] | -$53.90 | 1042 | -$26.34 | 1112 | -$27.56 | losing |
| JUMP, hold to end [Up] | -$55.15 | 575 | -$39.32 | 608 | -$15.82 | losing |
| JUMP any second, sell when bid beats model [No] | -$115.97 | 1516 | -$51.06 | 1470 | -$64.91 | losing |
| JUMP any second, sell when bid beats model [Up] | -$116.45 | 1521 | -$86.17 | 1524 | -$30.28 | losing |
| JUMP any second, sell when bid beats model [Both] | -$139.46 | 2174 | -$90.07 | 2195 | -$49.39 | losing |
| 5m buy the 15c dip, sell +10% | -$716.03 | 1801 | -$330.10 | 1832 | -$385.93 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 863 | 562 | +$23.73 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 644 | 424 | +$2.71 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 851 | 558 | +$23.15 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 636 | 424 | +$8.70 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 795 | 549 | +$45.56 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 598 | 417 | +$25.23 | -$14.90 | -$1.62 |
