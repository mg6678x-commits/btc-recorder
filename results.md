# Paper results

Updated 2026-12-29 22:52 UTC. 6066 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 155 | 142 | -$0.91 | 131 | -$1.05 |  | -$2.99 | -$4.80 |
| 15m, 3 min left, 90-95c, BTC $50+ | 104 | 96 | -$0.06 | 84 | -$0.83 |  | +$3.15 | -$0.76 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 83 | 76 | +$2.87 | 62 | +$0.41 |  | +$9.01 | +$12.30 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 282 | 191 | +$0.33 | 188 | -$6.24 |  | +$11.86 | +$4.92 |
| 5m underdog, 2 min left, 25-40c | 353 | 108 | +$2.80 | 232 | -$7.65 |  | -$15.79 | +$11.35 |
| 5m volatility gap 3 sigma, 4 min left | 99 | 93 | +$5.37 | 77 | +$3.67 |  | +$27.82 | +$29.09 |
| 15m momentum, 11 min left | 1132 | 690 | -$1.08 | 953 | -$23.87 |  | -$32.46 | -$62.29 |
| 15m fade, 1 min left | 104 | 42 | +$5.67 | 77 | +$8.80 |  | -$32.12 | -$63.91 |
| 15m BTC-only model, 2 min left, 12c edge | 251 | 69 | +$12.54 | 183 | -$24.36 |  | +$29.11 | +$19.66 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 521 | 462 | +$18.24 | 417 | +$11.61 |  | +$71.92 | +$89.67 |
| 5m buy the 15c dip, sell +10% | 4161 | 3026 | -$452.22 | 3553 | -$696.76 |  | -$1292.01 | -$1949.65 |
| JUMP, sell when bid beats model [Up] | 1613 | 1108 | -$28.63 | 1149 | -$31.70 | -$86.09 | -$99.22 | -$124.05 |
| JUMP, sell when bid beats model [No] | 1601 | 1008 | -$3.87 | 1188 | -$19.12 | +$13.89 | +$2.27 | +$10.65 |
| JUMP, sell when bid beats model [Both] | 2790 | 1868 | -$26.64 | 2101 | -$37.78 | -$53.25 | -$69.56 | -$100.10 |
| JUMP, sell +50% / -50% [Up] | 1613 | 1153 | -$29.40 | 1149 | -$45.89 | -$93.36 | -$64.18 | -$112.35 |
| JUMP, sell +50% / -50% [No] | 1601 | 1168 | -$9.05 | 1188 | -$10.82 | -$1.02 | -$1.86 | -$16.79 |
| JUMP, sell +50% / -50% [Both] | 2790 | 2047 | -$27.16 | 2101 | -$42.39 | -$67.76 | -$12.11 | -$102.55 |
| JUMP, hold to end [Up] | 1620 | 1267 | -$54.03 | 1155 | -$54.72 | -$163.72 | -$209.28 | -$233.53 |
| JUMP, hold to end [No] | 1611 | 1290 | +$0.21 | 1193 | +$3.25 | +$44.97 | +$53.73 | +$4.77 |
| JUMP, hold to end [Both] | 2803 | 2252 | -$44.68 | 2110 | -$49.13 | -$109.39 | -$99.09 | -$202.19 |
| JUMP any second, sell when bid beats model [Up] | 3000 | 1644 | -$50.36 | 2987 | -$114.85 | -$58.28 | -$118.08 | -$181.12 |
| JUMP any second, sell when bid beats model [No] | 2952 | 1360 | -$47.23 | 2934 | -$115.16 | -$45.79 | -$99.40 | -$102.10 |
| JUMP any second, sell when bid beats model [Both] | 4297 | 2349 | -$62.27 | 4281 | -$139.74 | -$56.38 | -$191.73 | -$209.93 |
| stream copy: lock at 92%+ | 3837 | 3554 | -$9.59 | 3812 | -$14.67 |  | -$38.05 | -$43.40 |
| stream copy: 92%+ or call at 1:00 | 4524 | 4037 | -$34.21 | 4479 | -$30.11 |  | -$100.20 | -$148.78 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 836 | 785 | +$4.73 | 671 | +$2.91 |  | +$7.52 | +$20.95 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 831 | 585 | +$0.81 | 667 | -$2.12 |  | -$1.79 | +$4.39 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 831 | 681 | +$3.79 | 667 | -$0.91 |  | +$12.65 | +$15.92 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 831 | 775 | +$2.84 | 667 | +$1.23 |  | -$5.86 | +$10.88 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 831 | 702 | +$8.37 | 667 | +$2.82 |  | +$29.18 | +$38.38 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 831 | 752 | +$7.86 | 667 | +$2.64 |  | +$21.27 | +$35.92 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 831 | 779 | +$4.20 | 667 | +$2.14 |  | +$3.50 | +$18.23 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 831 | 585 | +$0.78 | 667 | -$2.12 |  | -$1.95 | +$4.23 |
| SL 5m, 3 min left, fav 90-97c, no stop | 682 | 646 | +$12.60 | 600 | +$12.48 |  | +$50.77 | +$59.71 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 678 | 479 | +$5.27 | 598 | +$4.77 |  | +$15.71 | +$22.16 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 678 | 567 | +$11.03 | 598 | +$7.72 |  | +$35.25 | +$51.09 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 678 | 637 | +$11.05 | 598 | +$12.33 |  | +$44.57 | +$52.24 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 678 | 556 | +$10.56 | 598 | +$8.89 |  | +$37.47 | +$49.47 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 678 | 607 | +$10.90 | 598 | +$10.12 |  | +$36.96 | +$51.61 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 678 | 640 | +$11.92 | 598 | +$11.66 |  | +$45.91 | +$56.18 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 678 | 479 | +$5.27 | 598 | +$4.77 |  | +$15.71 | +$22.16 |
| SL 15m, 3 min left, fav 90-97c, no stop | 261 | 240 | -$3.58 | 226 | -$3.41 |  | -$23.16 | -$19.39 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 260 | 170 | -$1.59 | 226 | -$0.94 |  | -$6.33 | -$7.21 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 260 | 202 | -$2.20 | 226 | -$2.72 |  | -$9.30 | -$13.61 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 260 | 237 | -$1.46 | 226 | -$1.09 |  | -$12.18 | -$9.06 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 260 | 197 | -$5.31 | 226 | -$5.34 |  | -$24.73 | -$28.69 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 260 | 221 | -$3.01 | 226 | -$2.52 |  | -$13.49 | -$17.28 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 260 | 238 | -$2.36 | 226 | -$2.47 |  | -$17.93 | -$13.40 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 260 | 170 | -$1.59 | 226 | -$0.94 |  | -$6.33 | -$7.21 |
| SL 15m, 5 min left, fav 90-97c, no stop | 283 | 274 | +$10.26 | 259 | +$9.11 |  | +$43.55 | +$49.87 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 281 | 199 | +$3.37 | 257 | +$2.24 |  | +$8.48 | +$13.41 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 281 | 238 | +$5.58 | 257 | +$5.02 |  | +$18.75 | +$27.57 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 281 | 268 | +$8.97 | 257 | +$7.73 |  | +$34.76 | +$43.07 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 281 | 223 | +$3.08 | 257 | +$2.86 |  | +$5.97 | +$12.79 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 281 | 255 | +$7.31 | 257 | +$6.48 |  | +$25.62 | +$34.21 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 281 | 268 | +$9.07 | 257 | +$7.38 |  | +$35.17 | +$43.56 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 281 | 199 | +$3.37 | 257 | +$2.24 |  | +$8.48 | +$13.41 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 8863 | 4320 | -$761.93 |
| rest: favorite 70-90c | 4798 | 3405 | -$253.94 |
| rest: 3c under model | 8676 | 4132 | -$797.12 |
| rest: 15m at best bid | 3034 | 1516 | -$157.36 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 37279 | $180658.80 | -$13888.80 | 155270 | 101c |
| pair bot: bid and 2c under | 62181 | $307807.40 | -$23267.40 | 269440 | 102c |
| pair bot: tight balance | 30686 | $154859.30 | -$11049.30 | 136310 | 104c |
| pair bot: all window, no balancing | 195238 | $842390.20 | -$77570.20 | 741510 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 21 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$12.48 | 300 | +$7.90 | 300 | +$4.58 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$12.33 | 298 | +$7.70 | 300 | +$4.63 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$11.66 | 298 | +$7.38 | 300 | +$4.28 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$11.61 | 229 | +$7.15 | 188 | +$4.46 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$10.12 | 298 | +$5.18 | 300 | +$4.94 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$9.11 | 126 | +$2.31 | 133 | +$6.80 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$8.89 | 298 | +$3.25 | 300 | +$5.64 | holding up |
| 15m fade, 1 min left | +$8.80 | 42 | -$27.47 | 35 | +$36.27 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.73 | 125 | +$1.85 | 132 | +$5.88 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$7.72 | 298 | +$2.36 | 300 | +$5.37 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.38 | 125 | +$1.72 | 132 | +$5.66 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$6.48 | 125 | +$2.34 | 132 | +$4.14 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$5.02 | 125 | +$1.64 | 132 | +$3.38 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$4.77 | 298 | +$1.00 | 300 | +$3.78 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$4.77 | 298 | +$1.00 | 300 | +$3.78 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.67 | 39 | +$3.63 | 38 | +$0.04 | holding up |
| JUMP, hold to end [No] | +$3.25 | 585 | +$0.19 | 608 | +$3.06 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$2.91 | 350 | +$1.82 | 321 | +$1.10 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.86 | 125 | +$1.81 | 132 | +$1.04 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$2.82 | 349 | +$3.01 | 318 | -$0.19 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.64 | 349 | +$2.54 | 318 | +$0.10 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.24 | 125 | +$0.13 | 132 | +$2.10 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.24 | 125 | +$0.13 | 132 | +$2.10 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.14 | 349 | +$2.15 | 318 | -$0.01 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$1.23 | 349 | +$1.38 | 318 | -$0.15 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.41 | 34 | +$1.19 | 28 | -$0.79 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.83 | 46 | -$0.71 | 38 | -$0.13 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.91 | 349 | +$0.43 | 318 | -$1.34 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.94 | 107 | -$0.59 | 119 | -$0.35 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.94 | 107 | -$0.59 | 119 | -$0.35 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$1.05 | 63 | +$0.78 | 68 | -$1.83 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$1.09 | 107 | +$0.17 | 119 | -$1.26 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$2.12 | 349 | +$0.69 | 318 | -$2.81 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$2.12 | 349 | +$0.69 | 318 | -$2.81 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.47 | 107 | -$1.04 | 119 | -$1.43 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.52 | 107 | -$1.60 | 119 | -$0.92 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.72 | 107 | -$1.42 | 119 | -$1.30 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.41 | 107 | -$2.02 | 119 | -$1.39 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.34 | 107 | -$1.84 | 119 | -$3.51 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$6.24 | 92 | -$2.97 | 96 | -$3.26 | losing |
| 5m underdog, 2 min left, 25-40c | -$7.65 | 110 | -$0.43 | 122 | -$7.22 | losing |
| near close underdog 5m | -$9.59 | 6 | -$6.40 | 3 | -$3.20 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$10.82 | 583 | -$2.19 | 605 | -$8.64 | losing |
| stream copy: lock at 92%+ | -$14.67 | 1907 | -$23.13 | 1905 | +$8.46 | losing |
| JUMP, sell when bid beats model [No] | -$19.12 | 583 | -$5.11 | 605 | -$14.01 | losing |
| 15m momentum, 11 min left | -$23.87 | 479 | -$2.67 | 474 | -$21.20 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$24.36 | 96 | -$26.13 | 87 | +$1.78 | losing |
| stream copy: 92%+ or call at 1:00 | -$30.11 | 2232 | -$38.13 | 2247 | +$8.02 | losing |
| JUMP, sell when bid beats model [Up] | -$31.70 | 560 | -$28.02 | 589 | -$3.69 | losing |
| JUMP, sell when bid beats model [Both] | -$37.78 | 1019 | -$22.00 | 1082 | -$15.78 | losing |
| JUMP, sell +50% / -50% [Both] | -$42.39 | 1019 | -$19.97 | 1082 | -$22.42 | losing |
| JUMP, sell +50% / -50% [Up] | -$45.89 | 560 | -$29.53 | 589 | -$16.36 | losing |
| JUMP, hold to end [Both] | -$49.13 | 1024 | -$21.56 | 1086 | -$27.57 | losing |
| JUMP, hold to end [Up] | -$54.72 | 564 | -$37.73 | 591 | -$16.99 | losing |
| JUMP any second, sell when bid beats model [Up] | -$114.85 | 1492 | -$85.44 | 1495 | -$29.41 | losing |
| JUMP any second, sell when bid beats model [No] | -$115.16 | 1486 | -$47.99 | 1448 | -$67.17 | losing |
| JUMP any second, sell when bid beats model [Both] | -$139.74 | 2133 | -$86.06 | 2148 | -$53.68 | losing |
| 5m buy the 15c dip, sell +10% | -$696.76 | 1766 | -$322.39 | 1787 | -$374.37 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 845 | 551 | +$25.19 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 631 | 416 | +$6.44 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 834 | 547 | +$23.59 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 623 | 416 | +$12.43 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 777 | 538 | +$47.02 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 585 | 409 | +$28.95 | -$14.90 | -$1.62 |
