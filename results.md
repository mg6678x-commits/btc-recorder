# Paper results

Updated 2026-12-30 00:53 UTC. 6098 windows traded. No real money.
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
| 5m volatility gap 3 sigma, 4 min left | 101 | 95 | +$5.50 | 79 | +$3.79 |  | +$28.45 | +$29.71 |
| 15m momentum, 11 min left | 1138 | 693 | -$2.58 | 958 | -$25.61 |  | -$36.64 | -$69.97 |
| 15m fade, 1 min left | 105 | 43 | +$5.79 | 78 | +$8.92 |  | -$32.00 | -$63.67 |
| 15m BTC-only model, 2 min left, 12c edge | 252 | 70 | +$13.75 | 184 | -$23.18 |  | +$30.32 | +$20.87 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 524 | 465 | +$18.49 | 420 | +$11.87 |  | +$73.20 | +$90.95 |
| 5m buy the 15c dip, sell +10% | 4181 | 3037 | -$459.60 | 3572 | -$705.18 |  | -$1310.08 | -$1975.29 |
| JUMP, sell when bid beats model [Up] | 1619 | 1113 | -$27.86 | 1154 | -$31.28 | -$83.20 | -$98.35 | -$120.26 |
| JUMP, sell when bid beats model [No] | 1608 | 1011 | -$5.20 | 1194 | -$20.36 | +$11.76 | -$1.44 | +$5.02 |
| JUMP, sell when bid beats model [Both] | 2800 | 1874 | -$27.73 | 2110 | -$38.70 | -$54.27 | -$73.17 | -$105.93 |
| JUMP, sell +50% / -50% [Up] | 1619 | 1158 | -$28.80 | 1154 | -$45.46 | -$90.90 | -$63.74 | -$109.44 |
| JUMP, sell +50% / -50% [No] | 1608 | 1171 | -$11.67 | 1194 | -$12.69 | -$4.98 | -$9.20 | -$27.54 |
| JUMP, sell +50% / -50% [Both] | 2800 | 2053 | -$29.11 | 2110 | -$43.94 | -$69.75 | -$18.22 | -$112.64 |
| JUMP, hold to end [Up] | 1626 | 1273 | -$52.55 | 1160 | -$54.29 | -$159.43 | -$201.90 | -$226.15 |
| JUMP, hold to end [No] | 1618 | 1293 | -$3.53 | 1199 | +$0.43 | +$39.56 | +$43.95 | -$14.20 |
| JUMP, hold to end [Both] | 2813 | 2259 | -$46.83 | 2119 | -$51.64 | -$111.01 | -$106.09 | -$213.24 |
| JUMP any second, sell when bid beats model [Up] | 3014 | 1652 | -$51.99 | 3001 | -$116.94 | -$59.53 | -$120.31 | -$188.07 |
| JUMP any second, sell when bid beats model [No] | 2965 | 1367 | -$47.06 | 2947 | -$115.33 | -$46.10 | -$101.04 | -$104.57 |
| JUMP any second, sell when bid beats model [Both] | 4318 | 2364 | -$60.47 | 4302 | -$138.42 | -$53.64 | -$188.00 | -$203.08 |
| stream copy: lock at 92%+ | 3855 | 3572 | -$8.40 | 3830 | -$13.48 |  | -$32.12 | -$37.47 |
| stream copy: 92%+ or call at 1:00 | 4548 | 4059 | -$32.75 | 4503 | -$29.33 |  | -$90.83 | -$141.61 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 837 | 786 | +$4.75 | 671 | +$2.91 |  | +$7.62 | +$21.05 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 832 | 586 | +$0.83 | 667 | -$2.12 |  | -$1.69 | +$4.49 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 832 | 682 | +$3.81 | 667 | -$0.91 |  | +$12.75 | +$16.02 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 832 | 776 | +$2.86 | 667 | +$1.23 |  | -$5.76 | +$10.98 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 832 | 703 | +$8.39 | 667 | +$2.82 |  | +$29.28 | +$38.48 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 832 | 753 | +$7.88 | 667 | +$2.64 |  | +$21.37 | +$36.02 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 832 | 780 | +$4.22 | 667 | +$2.14 |  | +$3.60 | +$18.33 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 832 | 586 | +$0.80 | 667 | -$2.12 |  | -$1.85 | +$4.33 |
| SL 5m, 3 min left, fav 90-97c, no stop | 685 | 649 | +$12.77 | 602 | +$12.58 |  | +$51.60 | +$60.54 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 681 | 482 | +$5.43 | 600 | +$4.87 |  | +$16.54 | +$22.99 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 681 | 570 | +$11.19 | 600 | +$7.82 |  | +$36.08 | +$51.92 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 681 | 640 | +$11.21 | 600 | +$12.43 |  | +$45.40 | +$53.07 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 681 | 559 | +$10.73 | 600 | +$8.99 |  | +$38.30 | +$50.30 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 681 | 610 | +$11.07 | 600 | +$10.22 |  | +$37.79 | +$52.45 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 681 | 643 | +$12.08 | 600 | +$11.76 |  | +$46.74 | +$57.02 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 681 | 482 | +$5.43 | 600 | +$4.87 |  | +$16.54 | +$22.99 |
| SL 15m, 3 min left, fav 90-97c, no stop | 263 | 242 | -$3.48 | 227 | -$3.38 |  | -$22.81 | -$18.87 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 262 | 172 | -$1.49 | 227 | -$0.91 |  | -$5.98 | -$6.76 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 262 | 204 | -$2.10 | 227 | -$2.69 |  | -$8.95 | -$13.10 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 262 | 239 | -$1.36 | 227 | -$1.06 |  | -$11.83 | -$8.54 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 262 | 199 | -$5.21 | 227 | -$5.31 |  | -$24.38 | -$28.17 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 262 | 223 | -$2.91 | 227 | -$2.49 |  | -$13.13 | -$16.76 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 262 | 240 | -$2.25 | 227 | -$2.44 |  | -$17.58 | -$12.88 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 262 | 172 | -$1.49 | 227 | -$0.91 |  | -$5.98 | -$6.76 |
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
| rest: at best bid | 8908 | 4341 | -$769.03 |
| rest: favorite 70-90c | 4818 | 3418 | -$257.34 |
| rest: 3c under model | 8719 | 4151 | -$804.51 |
| rest: 15m at best bid | 3050 | 1524 | -$158.50 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 37449 | $181492.90 | -$13962.90 | 155950 | 101c |
| pair bot: bid and 2c under | 62446 | $309144.50 | -$23384.50 | 270540 | 103c |
| pair bot: tight balance | 30834 | $155606.10 | -$11116.10 | 136950 | 104c |
| pair bot: all window, no balancing | 196127 | $846137.70 | -$77967.70 | 744650 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 20 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$12.58 | 302 | +$8.05 | 300 | +$4.53 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$12.43 | 300 | +$7.85 | 300 | +$4.57 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$11.87 | 231 | +$7.58 | 189 | +$4.30 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$11.76 | 300 | +$7.54 | 300 | +$4.23 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$10.22 | 300 | +$5.33 | 300 | +$4.89 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$9.11 | 127 | +$2.35 | 132 | +$6.76 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$8.99 | 300 | +$3.40 | 300 | +$5.59 | holding up |
| 15m fade, 1 min left | +$8.92 | 42 | -$27.47 | 36 | +$36.39 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$7.82 | 300 | +$2.51 | 300 | +$5.31 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.73 | 126 | +$1.89 | 131 | +$5.84 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.38 | 126 | +$1.76 | 131 | +$5.62 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$6.48 | 126 | +$2.38 | 131 | +$4.11 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$5.02 | 126 | +$1.68 | 131 | +$3.34 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$4.87 | 300 | +$1.15 | 300 | +$3.72 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$4.87 | 300 | +$1.15 | 300 | +$3.72 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.79 | 39 | +$3.63 | 40 | +$0.16 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$2.91 | 352 | +$2.01 | 319 | +$0.90 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.86 | 126 | +$1.85 | 131 | +$1.01 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$2.82 | 351 | +$3.21 | 316 | -$0.38 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.64 | 351 | +$2.74 | 316 | -$0.10 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.24 | 126 | +$0.17 | 131 | +$2.06 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.24 | 126 | +$0.17 | 131 | +$2.06 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.14 | 351 | +$2.35 | 316 | -$0.21 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$1.23 | 351 | +$1.58 | 316 | -$0.35 | watch: only one half is positive |
| JUMP, hold to end [No] | +$0.43 | 585 | +$0.19 | 614 | +$0.23 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.41 | 34 | +$1.19 | 28 | -$0.79 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.83 | 46 | -$0.71 | 38 | -$0.13 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.91 | 351 | +$0.63 | 316 | -$1.54 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.91 | 108 | -$0.54 | 119 | -$0.37 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.91 | 108 | -$0.54 | 119 | -$0.37 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$1.05 | 63 | +$0.78 | 68 | -$1.83 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$1.06 | 108 | +$0.22 | 119 | -$1.28 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$2.12 | 351 | +$0.89 | 316 | -$3.00 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$2.12 | 351 | +$0.89 | 316 | -$3.00 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.44 | 108 | -$0.99 | 119 | -$1.45 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.49 | 108 | -$1.55 | 119 | -$0.94 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.69 | 108 | -$1.37 | 119 | -$1.32 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.38 | 108 | -$1.97 | 119 | -$1.41 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.31 | 108 | -$1.79 | 119 | -$3.53 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$6.24 | 92 | -$2.97 | 96 | -$3.26 | losing |
| near close underdog 5m | -$9.59 | 6 | -$6.40 | 3 | -$3.20 | unproven: under 30 trades |
| 5m underdog, 2 min left, 25-40c | -$10.81 | 111 | -$1.49 | 124 | -$9.31 | losing |
| JUMP, sell +50% / -50% [No] | -$12.69 | 583 | -$2.19 | 611 | -$10.50 | losing |
| stream copy: lock at 92%+ | -$13.48 | 1917 | -$22.43 | 1913 | +$8.95 | losing |
| JUMP, sell when bid beats model [No] | -$20.36 | 583 | -$5.11 | 611 | -$15.24 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$23.18 | 96 | -$26.13 | 88 | +$2.96 | losing |
| 15m momentum, 11 min left | -$25.61 | 482 | +$1.57 | 476 | -$27.18 | losing |
| stream copy: 92%+ or call at 1:00 | -$29.33 | 2243 | -$37.26 | 2260 | +$7.93 | losing |
| JUMP, sell when bid beats model [Up] | -$31.28 | 562 | -$28.28 | 592 | -$3.00 | losing |
| JUMP, sell when bid beats model [Both] | -$38.70 | 1021 | -$22.26 | 1089 | -$16.44 | losing |
| JUMP, sell +50% / -50% [Both] | -$43.94 | 1021 | -$20.23 | 1089 | -$23.71 | losing |
| JUMP, sell +50% / -50% [Up] | -$45.46 | 562 | -$29.79 | 592 | -$15.67 | losing |
| JUMP, hold to end [Both] | -$51.64 | 1026 | -$22.34 | 1093 | -$29.30 | losing |
| JUMP, hold to end [Up] | -$54.29 | 566 | -$38.50 | 594 | -$15.79 | losing |
| JUMP any second, sell when bid beats model [No] | -$115.33 | 1491 | -$48.17 | 1456 | -$67.16 | losing |
| JUMP any second, sell when bid beats model [Up] | -$116.94 | 1499 | -$85.63 | 1502 | -$31.31 | losing |
| JUMP any second, sell when bid beats model [Both] | -$138.42 | 2142 | -$86.58 | 2160 | -$51.84 | losing |
| 5m buy the 15c dip, sell +10% | -$705.18 | 1773 | -$325.08 | 1799 | -$380.10 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 851 | 554 | +$22.40 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 637 | 419 | +$3.56 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 840 | 550 | +$20.80 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 629 | 419 | +$9.54 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 783 | 541 | +$44.23 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 591 | 412 | +$26.07 | -$14.90 | -$1.62 |
