# Paper results

Updated 2026-12-19 01:25 UTC. 1913 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 6 | 0 | -$6.12 | 4 | -$4.27 |  | -$6.12 | -$6.12 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 49 | 49 | +$4.22 | 38 | +$3.18 |  | +$20.11 | +$20.11 |
| 15m, 3 min left, 90-95c, BTC $50+ | 43 | 43 | +$3.64 | 32 | +$2.60 |  | +$17.35 | +$17.35 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 35 | 32 | +$1.03 | 23 | -$0.29 |  | +$3.30 | +$3.57 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 88 | 57 | -$2.95 | 57 | -$3.74 |  | -$13.03 | -$15.38 |
| 5m underdog, 2 min left, 25-40c | 125 | 41 | +$16.12 | 73 | +$6.89 |  | +$22.96 | +$48.33 |
| 5m volatility gap 3 sigma, 4 min left | 33 | 32 | +$2.61 | 24 | +$1.71 |  | +$15.87 | +$15.87 |
| 15m momentum, 11 min left | 372 | 221 | -$2.48 | 304 | -$9.56 |  | +$5.89 | -$26.88 |
| 15m fade, 1 min left | 29 | 13 | -$7.39 | 22 | -$15.16 |  | -$17.33 | -$29.76 |
| 15m BTC-only model, 2 min left, 12c edge | 75 | 22 | -$1.84 | 53 | -$12.85 |  | -$8.08 | -$18.37 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 197 | 178 | +$9.62 | 154 | +$5.31 |  | +$37.93 | +$48.09 |
| 5m buy the 15c dip, sell +10% | 1291 | 923 | -$179.96 | 1098 | -$211.62 |  | -$487.72 | -$745.66 |
| JUMP, sell when bid beats model [Up] | 481 | 306 | -$28.46 | 338 | -$24.26 | -$89.18 | -$72.26 | -$110.88 |
| JUMP, sell when bid beats model [No] | 502 | 318 | +$6.43 | 353 | -$4.29 | +$17.30 | +$14.43 | +$29.63 |
| JUMP, sell when bid beats model [Both] | 838 | 541 | -$18.02 | 616 | -$20.64 | -$62.66 | -$69.96 | -$67.28 |
| JUMP, sell +50% / -50% [Up] | 481 | 325 | -$19.19 | 338 | -$24.29 | -$74.69 | -$39.05 | -$69.36 |
| JUMP, sell +50% / -50% [No] | 502 | 365 | -$3.33 | 353 | -$8.32 | -$2.05 | +$0.26 | -$10.81 |
| JUMP, sell +50% / -50% [Both] | 838 | 598 | -$18.21 | 616 | -$25.54 | -$73.53 | -$45.90 | -$79.32 |
| JUMP, hold to end [Up] | 482 | 359 | -$35.44 | 338 | -$27.48 | -$114.73 | -$116.67 | -$153.14 |
| JUMP, hold to end [No] | 503 | 404 | -$1.81 | 354 | -$2.27 | +$12.95 | +$16.70 | -$12.98 |
| JUMP, hold to end [Both] | 840 | 666 | -$22.72 | 617 | -$21.73 | -$78.11 | -$63.19 | -$105.72 |
| JUMP any second, sell when bid beats model [Up] | 942 | 499 | -$31.84 | 936 | -$47.90 | -$55.70 | -$79.56 | -$122.83 |
| JUMP any second, sell when bid beats model [No] | 937 | 446 | +$2.60 | 934 | -$23.02 | +$11.15 | -$4.77 | +$4.46 |
| JUMP any second, sell when bid beats model [Both] | 1342 | 731 | -$27.04 | 1337 | -$48.28 | -$31.75 | -$98.68 | -$98.38 |
| stream copy: lock at 92%+ | 1230 | 1131 | -$11.07 | 1226 | -$13.11 |  | -$42.95 | -$54.68 |
| stream copy: 92%+ or call at 1:00 | 1418 | 1265 | -$14.34 | 1406 | -$14.37 |  | -$34.98 | -$63.33 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 260 | 245 | +$2.12 | 206 | +$0.16 |  | +$8.46 | +$9.59 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 259 | 187 | +$2.67 | 205 | +$1.67 |  | +$3.93 | +$9.97 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 259 | 220 | +$4.06 | 205 | +$1.55 |  | +$16.74 | +$18.56 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 259 | 244 | +$2.71 | 205 | +$0.75 |  | +$11.14 | +$12.57 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 259 | 229 | +$5.93 | 205 | +$3.75 |  | +$25.12 | +$28.49 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 259 | 241 | +$6.05 | 205 | +$3.19 |  | +$22.89 | +$28.67 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 259 | 244 | +$2.53 | 205 | +$0.48 |  | +$10.16 | +$11.66 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 259 | 187 | +$2.67 | 205 | +$1.67 |  | +$3.93 | +$9.97 |
| SL 5m, 3 min left, fav 90-97c, no stop | 241 | 227 | +$2.73 | 209 | +$3.72 |  | +$10.22 | +$12.12 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 238 | 159 | -$0.11 | 208 | +$0.76 |  | -$1.61 | -$0.46 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 238 | 192 | +$1.66 | 208 | +$1.51 |  | -$1.48 | +$6.21 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 238 | 221 | +$1.08 | 208 | +$3.35 |  | +$3.95 | +$4.40 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 238 | 186 | +$1.39 | 208 | +$1.95 |  | +$2.87 | +$5.57 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 238 | 207 | +$0.05 | 208 | +$1.56 |  | -$7.92 | -$2.36 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 238 | 223 | +$2.22 | 208 | +$3.15 |  | +$6.87 | +$9.50 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 238 | 159 | -$0.11 | 208 | +$0.76 |  | -$1.61 | -$0.46 |
| SL 15m, 3 min left, fav 90-97c, no stop | 70 | 66 | +$1.07 | 58 | +$0.03 |  | +$2.86 | +$4.34 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 70 | 51 | +$1.22 | 58 | +$0.62 |  | +$2.76 | +$4.41 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 70 | 57 | +$0.77 | 58 | -$0.38 |  | +$3.60 | +$3.28 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 70 | 66 | +$1.49 | 58 | +$0.46 |  | +$4.98 | +$6.46 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 70 | 54 | +$0.38 | 58 | -$0.84 |  | +$1.14 | +$0.66 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 70 | 60 | +$0.11 | 58 | -$0.53 |  | +$3.36 | +$0.16 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 70 | 66 | +$1.35 | 58 | +$0.22 |  | +$4.31 | +$5.78 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 70 | 51 | +$1.22 | 58 | +$0.62 |  | +$2.76 | +$4.41 |
| SL 15m, 5 min left, fav 90-97c, no stop | 86 | 80 | -$0.15 | 80 | -$0.73 |  | -$6.25 | -$2.02 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 85 | 55 | +$0.28 | 79 | -$0.14 |  | +$1.99 | +$0.60 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 85 | 66 | +$0.28 | 79 | -$0.25 |  | +$0.63 | +$2.29 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 85 | 77 | -$0.54 | 79 | -$1.19 |  | -$8.89 | -$4.14 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 85 | 62 | +$0.84 | 79 | -$0.09 |  | +$2.79 | +$3.44 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 85 | 73 | +$0.66 | 79 | +$0.13 |  | -$2.20 | +$1.58 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 85 | 77 | -$0.59 | 79 | -$1.32 |  | -$9.23 | -$4.40 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 85 | 55 | +$0.28 | 79 | -$0.14 |  | +$1.99 | +$0.60 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 2775 | 1344 | -$294.59 |
| rest: favorite 70-90c | 1536 | 1094 | -$73.63 |
| rest: 3c under model | 2719 | 1288 | -$301.68 |
| rest: 15m at best bid | 956 | 477 | -$44.09 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 11735 | $56758.60 | -$4368.60 | 48930 | 101c |
| pair bot: bid and 2c under | 19548 | $96423.50 | -$7223.50 | 84660 | 102c |
| pair bot: tight balance | 9604 | $48338.80 | -$3308.80 | 42590 | 104c |
| pair bot: all window, no balancing | 61450 | $266047.40 | -$22127.40 | 235850 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 17 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$6.89 | 35 | +$14.81 | 38 | -$7.92 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$5.31 | 79 | +$2.83 | 75 | +$2.48 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.75 | 102 | +$0.45 | 103 | +$3.30 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$3.72 | 110 | +$1.88 | 99 | +$1.84 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$3.35 | 110 | +$1.09 | 98 | +$2.26 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.19 | 102 | +$0.57 | 103 | +$2.62 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$3.18 | 23 | +$2.01 | 15 | +$1.17 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.15 | 110 | +$1.32 | 98 | +$1.83 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$2.60 | 18 | +$1.53 | 14 | +$1.07 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$1.95 | 110 | +$1.35 | 98 | +$0.60 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$1.71 | 11 | +$0.22 | 13 | +$1.49 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.67 | 102 | +$0.76 | 103 | +$0.91 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.67 | 102 | +$0.76 | 103 | +$0.91 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$1.56 | 110 | +$1.13 | 98 | +$0.43 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.55 | 102 | +$0.72 | 103 | +$0.83 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$1.51 | 110 | +$1.50 | 98 | +$0.01 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.76 | 110 | +$1.51 | 98 | -$0.75 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.76 | 110 | +$1.51 | 98 | -$0.75 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$0.75 | 102 | -$1.71 | 103 | +$2.46 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.62 | 30 | +$0.58 | 28 | +$0.04 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.62 | 30 | +$0.58 | 28 | +$0.04 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.48 | 102 | -$1.98 | 103 | +$2.46 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.46 | 30 | +$1.48 | 28 | -$1.02 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.22 | 30 | +$1.41 | 28 | -$1.19 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$0.16 | 102 | -$2.34 | 104 | +$2.50 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$0.13 | 46 | +$0.01 | 33 | +$0.13 | holding up |
| SL 15m, 3 min left, fav 90-97c, no stop | +$0.03 | 30 | +$1.37 | 28 | -$1.34 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.09 | 46 | -$0.42 | 33 | +$0.33 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.14 | 46 | -$0.43 | 33 | +$0.29 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.14 | 46 | -$0.43 | 33 | +$0.29 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$0.25 | 46 | -$0.83 | 33 | +$0.58 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.29 | 11 | +$0.60 | 12 | -$0.89 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.38 | 30 | +$0.26 | 28 | -$0.64 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.53 | 30 | +$0.55 | 28 | -$1.07 | losing |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.73 | 47 | -$0.81 | 33 | +$0.08 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.84 | 30 | +$0.49 | 28 | -$1.33 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$1.19 | 46 | -$0.64 | 33 | -$0.55 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.32 | 46 | -$0.64 | 33 | -$0.67 | losing |
| JUMP, hold to end [No] | -$2.27 | 173 | +$0.76 | 181 | -$3.04 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$3.74 | 36 | -$2.51 | 21 | -$1.23 | losing |
| near close underdog 5m | -$4.27 | 2 | -$2.13 | 2 | -$2.14 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$4.29 | 173 | +$2.85 | 180 | -$7.14 | losing |
| JUMP, sell +50% / -50% [No] | -$8.32 | 173 | +$1.32 | 180 | -$9.64 | losing |
| 15m momentum, 11 min left | -$9.56 | 147 | +$1.11 | 157 | -$10.67 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$12.85 | 26 | -$12.87 | 27 | +$0.02 | losing |
| stream copy: lock at 92%+ | -$13.11 | 621 | -$8.05 | 605 | -$5.07 | losing |
| stream copy: 92%+ or call at 1:00 | -$14.37 | 704 | -$12.24 | 702 | -$2.14 | losing |
| 15m fade, 1 min left | -$15.16 | 10 | -$4.72 | 12 | -$10.44 | unproven: under 30 trades |
| JUMP, sell when bid beats model [Both] | -$20.64 | 307 | +$0.02 | 309 | -$20.67 | losing |
| JUMP, hold to end [Both] | -$21.73 | 307 | -$1.52 | 310 | -$20.21 | losing |
| JUMP any second, sell when bid beats model [No] | -$23.02 | 474 | -$3.94 | 460 | -$19.08 | losing |
| JUMP, sell when bid beats model [Up] | -$24.26 | 168 | -$5.51 | 170 | -$18.75 | losing |
| JUMP, sell +50% / -50% [Up] | -$24.29 | 168 | -$10.68 | 170 | -$13.61 | losing |
| JUMP, sell +50% / -50% [Both] | -$25.54 | 307 | -$5.49 | 309 | -$20.05 | losing |
| JUMP, hold to end [Up] | -$27.48 | 168 | -$7.12 | 170 | -$20.36 | losing |
| JUMP any second, sell when bid beats model [Up] | -$47.90 | 456 | -$21.11 | 480 | -$26.79 | losing |
| JUMP any second, sell when bid beats model [Both] | -$48.28 | 672 | -$11.95 | 665 | -$36.33 | losing |
| 5m buy the 15c dip, sell +10% | -$211.62 | 558 | -$125.86 | 540 | -$85.76 | losing |
