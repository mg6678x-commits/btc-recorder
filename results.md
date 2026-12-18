# Paper results

Updated 2026-12-18 03:18 UTC. 1559 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 5 | 0 | -$5.10 | 4 | -$4.27 |  | -$5.10 | -$5.10 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 41 | 41 | +$3.64 | 32 | +$2.70 |  | +$17.20 | +$17.20 |
| 15m, 3 min left, 90-95c, BTC $50+ | 36 | 36 | +$3.15 | 27 | +$2.22 |  | +$14.87 | +$14.87 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 29 | 28 | +$2.56 | 18 | +$1.36 |  | +$10.59 | +$11.44 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 73 | 48 | -$1.38 | 48 | -$0.78 |  | -$5.60 | -$4.12 |
| 5m underdog, 2 min left, 25-40c | 109 | 37 | +$19.19 | 63 | +$9.97 |  | +$26.85 | +$54.25 |
| 5m volatility gap 3 sigma, 4 min left | 26 | 25 | +$1.87 | 17 | +$0.99 |  | +$12.19 | +$12.19 |
| 15m momentum, 11 min left | 301 | 185 | -$1.37 | 247 | +$7.58 |  | +$24.25 | +$9.38 |
| 15m fade, 1 min left | 23 | 12 | -$2.35 | 17 | -$9.83 |  | -$9.22 | -$20.64 |
| 15m BTC-only model, 2 min left, 12c edge | 64 | 16 | -$12.00 | 44 | -$23.92 |  | -$19.15 | -$26.66 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 159 | 146 | +$9.72 | 121 | +$5.66 |  | +$42.53 | +$49.16 |
| 5m buy the 15c dip, sell +10% | 1053 | 746 | -$154.30 | 903 | -$180.47 |  | -$416.50 | -$629.44 |
| JUMP, sell when bid beats model [Up] | 393 | 248 | -$24.15 | 280 | -$20.25 | -$72.10 | -$59.03 | -$94.24 |
| JUMP, sell when bid beats model [No] | 410 | 263 | +$6.46 | 283 | -$4.82 | +$19.09 | +$16.64 | +$32.81 |
| JUMP, sell when bid beats model [Both] | 686 | 445 | -$12.53 | 500 | -$17.33 | -$43.90 | -$50.10 | -$43.89 |
| JUMP, sell +50% / -50% [Up] | 393 | 265 | -$15.73 | 280 | -$19.71 | -$61.30 | -$29.12 | -$56.78 |
| JUMP, sell +50% / -50% [No] | 410 | 301 | -$0.66 | 283 | -$5.94 | +$6.22 | +$7.65 | +$3.44 |
| JUMP, sell +50% / -50% [Both] | 686 | 493 | -$11.13 | 500 | -$19.63 | -$50.64 | -$29.72 | -$51.59 |
| JUMP, hold to end [Up] | 393 | 292 | -$28.21 | 280 | -$22.79 | -$95.90 | -$84.01 | -$114.64 |
| JUMP, hold to end [No] | 411 | 334 | +$3.24 | 284 | +$0.34 | +$22.22 | +$28.00 | +$11.16 |
| JUMP, hold to end [Both] | 687 | 549 | -$11.43 | 501 | -$14.93 | -$49.40 | -$24.72 | -$51.57 |
| JUMP any second, sell when bid beats model [Up] | 767 | 397 | -$33.02 | 761 | -$48.57 | -$57.80 | -$79.16 | -$119.21 |
| JUMP any second, sell when bid beats model [No] | 771 | 370 | +$3.56 | 768 | -$16.28 | +$14.44 | -$0.70 | +$12.51 |
| JUMP any second, sell when bid beats model [Both] | 1096 | 595 | -$24.76 | 1091 | -$42.46 | -$25.68 | -$82.95 | -$83.25 |
| stream copy: lock at 92%+ | 995 | 907 | -$18.25 | 994 | -$19.54 |  | -$69.93 | -$89.70 |
| stream copy: 92%+ or call at 1:00 | 1153 | 1017 | -$23.91 | 1145 | -$21.27 |  | -$75.02 | -$110.84 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 206 | 191 | -$1.43 | 167 | -$2.83 |  | -$9.29 | -$8.15 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 206 | 148 | +$2.41 | 167 | +$0.45 |  | +$5.39 | +$9.61 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 206 | 174 | +$3.19 | 167 | +$0.09 |  | +$13.31 | +$14.69 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 206 | 191 | -$0.80 | 167 | -$2.20 |  | -$6.40 | -$4.98 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 206 | 180 | +$3.82 | 167 | +$1.85 |  | +$16.47 | +$18.15 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 206 | 189 | +$3.09 | 167 | +$0.60 |  | +$8.74 | +$13.91 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 206 | 191 | -$0.98 | 167 | -$2.47 |  | -$7.39 | -$5.88 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 206 | 148 | +$2.41 | 167 | +$0.45 |  | +$5.39 | +$9.61 |
| SL 5m, 3 min left, fav 90-97c, no stop | 195 | 182 | +$0.30 | 169 | +$1.86 |  | -$1.18 | +$0.09 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 194 | 133 | +$0.57 | 169 | +$1.26 |  | +$0.14 | +$2.58 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 194 | 156 | +$1.01 | 169 | +$0.92 |  | -$2.90 | +$3.13 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 194 | 179 | -$0.53 | 169 | +$1.14 |  | -$2.73 | -$3.47 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 194 | 153 | +$0.95 | 169 | +$1.41 |  | +$0.03 | +$3.03 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 194 | 167 | -$1.45 | 169 | -$0.25 |  | -$12.30 | -$9.44 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 194 | 180 | -$0.09 | 169 | +$1.34 |  | -$3.95 | -$1.95 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 194 | 133 | +$0.57 | 169 | +$1.26 |  | +$0.14 | +$2.58 |
| SL 15m, 3 min left, fav 90-97c, no stop | 55 | 54 | +$3.31 | 45 | +$2.39 |  | +$14.99 | +$15.79 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 55 | 42 | +$1.37 | 45 | +$1.07 |  | +$3.78 | +$5.34 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 55 | 47 | +$1.58 | 45 | +$0.96 |  | +$7.51 | +$7.27 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 55 | 54 | +$3.43 | 45 | +$2.50 |  | +$15.55 | +$16.35 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 55 | 44 | +$1.33 | 45 | +$0.96 |  | +$4.81 | +$5.47 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 55 | 50 | +$1.97 | 45 | +$1.57 |  | +$10.48 | +$9.02 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 55 | 54 | +$3.38 | 45 | +$2.43 |  | +$15.34 | +$16.15 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 55 | 42 | +$1.37 | 45 | +$1.07 |  | +$3.78 | +$5.34 |
| SL 15m, 5 min left, fav 90-97c, no stop | 68 | 63 | -$0.46 | 65 | -$0.71 |  | -$6.73 | -$3.45 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 67 | 41 | -$0.33 | 64 | -$0.46 |  | -$0.39 | -$2.21 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 67 | 51 | -$0.15 | 64 | -$0.64 |  | -$0.70 | +$0.19 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 67 | 60 | -$0.85 | 64 | -$1.17 |  | -$9.36 | -$5.56 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 67 | 48 | +$0.53 | 64 | -$0.22 |  | +$1.44 | +$1.93 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 67 | 57 | +$0.32 | 64 | -$0.04 |  | -$2.10 | +$0.05 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 67 | 60 | -$0.90 | 64 | -$1.30 |  | -$9.71 | -$5.82 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 67 | 41 | -$0.33 | 64 | -$0.46 |  | -$0.39 | -$2.21 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 2255 | 1090 | -$234.58 |
| rest: favorite 70-90c | 1260 | 891 | -$68.17 |
| rest: 3c under model | 2208 | 1043 | -$239.18 |
| rest: 15m at best bid | 780 | 389 | -$35.86 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 9487 | $45870.80 | -$3400.80 | 39560 | 101c |
| pair bot: bid and 2c under | 15922 | $78368.60 | -$5658.60 | 68980 | 102c |
| pair bot: tight balance | 7799 | $39238.60 | -$2598.60 | 34600 | 103c |
| pair bot: all window, no balancing | 49911 | $216336.80 | -$17676.80 | 192210 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 11 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$9.97 | 27 | +$7.52 | 36 | +$2.45 | holding up |
| 15m momentum, 11 min left | +$7.58 | 120 | -$1.41 | 127 | +$8.99 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$5.66 | 66 | +$1.07 | 55 | +$4.59 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.70 | 16 | +$1.39 | 16 | +$1.31 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$2.50 | 22 | +$0.72 | 23 | +$1.78 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.43 | 22 | +$0.65 | 23 | +$1.78 | holding up |
| SL 15m, 3 min left, fav 90-97c, no stop | +$2.39 | 22 | +$0.61 | 23 | +$1.78 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$2.22 | 12 | +$1.04 | 15 | +$1.19 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, no stop | +$1.86 | 91 | +$0.32 | 78 | +$1.54 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$1.85 | 75 | -$0.80 | 92 | +$2.65 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | +$1.57 | 22 | -$0.21 | 23 | +$1.78 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$1.41 | 91 | +$0.04 | 78 | +$1.37 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.36 | 8 | +$0.05 | 10 | +$1.31 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.34 | 91 | -$0.23 | 78 | +$1.57 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.26 | 91 | +$0.70 | 78 | +$0.56 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.26 | 91 | +$0.70 | 78 | +$0.56 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.14 | 91 | -$0.46 | 78 | +$1.60 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.07 | 22 | -$0.00 | 23 | +$1.07 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$1.07 | 22 | -$0.00 | 23 | +$1.07 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$0.99 | 11 | +$0.22 | 6 | +$0.78 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.96 | 22 | -$0.03 | 23 | +$0.99 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | +$0.96 | 22 | -$0.24 | 23 | +$1.20 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$0.92 | 91 | +$0.38 | 78 | +$0.54 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$0.60 | 75 | -$0.97 | 92 | +$1.57 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.45 | 75 | -$0.23 | 92 | +$0.67 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.45 | 75 | -$0.23 | 92 | +$0.67 | watch: only one half is positive |
| JUMP, hold to end [No] | +$0.34 | 142 | +$2.32 | 142 | -$1.98 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.09 | 75 | -$0.59 | 92 | +$0.68 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | -$0.04 | 39 | -$0.57 | 25 | +$0.53 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.22 | 39 | -$0.61 | 25 | +$0.39 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.25 | 91 | -$0.42 | 78 | +$0.17 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.46 | 39 | -$0.57 | 25 | +$0.12 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.46 | 39 | -$0.57 | 25 | +$0.12 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$0.64 | 39 | -$1.14 | 25 | +$0.50 | losing |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.71 | 40 | -$1.39 | 25 | +$0.68 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$0.78 | 22 | +$0.93 | 26 | -$1.71 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$1.17 | 39 | -$1.22 | 25 | +$0.05 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.30 | 39 | -$1.22 | 25 | -$0.07 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$2.20 | 75 | -$2.55 | 92 | +$0.36 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.47 | 75 | -$2.81 | 92 | +$0.34 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$2.83 | 75 | -$3.16 | 92 | +$0.34 | losing |
| near close underdog 5m | -$4.27 | 2 | -$2.13 | 2 | -$2.14 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$4.82 | 142 | +$3.98 | 141 | -$8.80 | losing |
| JUMP, sell +50% / -50% [No] | -$5.94 | 142 | +$3.74 | 141 | -$9.68 | losing |
| 15m fade, 1 min left | -$9.83 | 8 | -$3.68 | 9 | -$6.15 | unproven: under 30 trades |
| JUMP, hold to end [Both] | -$14.93 | 249 | +$1.50 | 252 | -$16.43 | losing |
| JUMP any second, sell when bid beats model [No] | -$16.28 | 381 | -$4.05 | 387 | -$12.23 | losing |
| JUMP, sell when bid beats model [Both] | -$17.33 | 249 | -$0.09 | 251 | -$17.24 | losing |
| stream copy: lock at 92%+ | -$19.54 | 502 | -$8.10 | 492 | -$11.44 | losing |
| JUMP, sell +50% / -50% [Both] | -$19.63 | 249 | -$2.29 | 251 | -$17.34 | losing |
| JUMP, sell +50% / -50% [Up] | -$19.71 | 130 | -$9.30 | 150 | -$10.41 | losing |
| JUMP, sell when bid beats model [Up] | -$20.25 | 130 | -$6.12 | 150 | -$14.13 | losing |
| stream copy: 92%+ or call at 1:00 | -$21.27 | 570 | -$14.59 | 575 | -$6.68 | losing |
| JUMP, hold to end [Up] | -$22.79 | 130 | -$7.42 | 150 | -$15.38 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$23.92 | 21 | -$13.44 | 23 | -$10.48 | losing |
| JUMP any second, sell when bid beats model [Both] | -$42.46 | 541 | -$14.56 | 550 | -$27.90 | losing |
| JUMP any second, sell when bid beats model [Up] | -$48.57 | 371 | -$26.25 | 390 | -$22.32 | losing |
| 5m buy the 15c dip, sell +10% | -$180.47 | 446 | -$83.37 | 457 | -$97.10 | losing |
