# Paper results

Updated 2026-12-19 05:27 UTC. 1977 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 50 | 50 | +$4.30 | 39 | +$3.26 |  | +$20.53 | +$20.53 |
| 15m, 3 min left, 90-95c, BTC $50+ | 44 | 44 | +$3.73 | 33 | +$2.68 |  | +$17.78 | +$17.78 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 35 | 32 | +$1.03 | 23 | -$0.29 |  | +$3.30 | +$3.57 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 91 | 59 | -$3.06 | 60 | -$3.87 |  | -$15.05 | -$16.26 |
| 5m underdog, 2 min left, 25-40c | 126 | 41 | +$15.11 | 74 | +$5.84 |  | +$21.94 | +$47.31 |
| 5m volatility gap 3 sigma, 4 min left | 35 | 34 | +$2.75 | 26 | +$1.85 |  | +$16.55 | +$16.55 |
| 15m momentum, 11 min left | 386 | 230 | +$0.99 | 317 | -$7.66 |  | +$12.62 | -$13.07 |
| 15m fade, 1 min left | 32 | 13 | -$10.45 | 25 | -$18.35 |  | -$20.38 | -$32.82 |
| 15m BTC-only model, 2 min left, 12c edge | 81 | 23 | -$6.45 | 57 | -$15.55 |  | -$15.74 | -$27.04 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 206 | 187 | +$10.77 | 162 | +$6.31 |  | +$42.50 | +$53.73 |
| 5m buy the 15c dip, sell +10% | 1333 | 956 | -$181.13 | 1134 | -$214.70 |  | -$493.47 | -$749.80 |
| JUMP, sell when bid beats model [Up] | 493 | 315 | -$27.75 | 348 | -$22.84 | -$86.64 | -$73.09 | -$108.43 |
| JUMP, sell when bid beats model [No] | 517 | 330 | +$7.12 | 363 | -$3.64 | +$18.03 | +$15.78 | +$32.79 |
| JUMP, sell when bid beats model [Both] | 862 | 560 | -$16.55 | 634 | -$18.56 | -$59.07 | -$68.78 | -$61.27 |
| JUMP, sell +50% / -50% [Up] | 493 | 335 | -$17.68 | 348 | -$22.40 | -$71.34 | -$36.70 | -$63.22 |
| JUMP, sell +50% / -50% [No] | 517 | 378 | -$2.56 | 363 | -$7.72 | -$0.21 | +$3.49 | -$6.74 |
| JUMP, sell +50% / -50% [Both] | 862 | 619 | -$15.64 | 634 | -$22.55 | -$67.40 | -$35.97 | -$67.34 |
| JUMP, hold to end [Up] | 494 | 369 | -$34.66 | 348 | -$25.74 | -$112.50 | -$117.39 | -$150.18 |
| JUMP, hold to end [No] | 518 | 417 | -$1.97 | 364 | -$2.10 | +$11.99 | +$16.75 | -$12.09 |
| JUMP, hold to end [Both] | 864 | 687 | -$21.38 | 635 | -$18.89 | -$74.57 | -$56.50 | -$100.04 |
| JUMP any second, sell when bid beats model [Up] | 977 | 522 | -$31.80 | 970 | -$48.85 | -$56.32 | -$84.01 | -$124.89 |
| JUMP any second, sell when bid beats model [No] | 965 | 464 | +$7.38 | 962 | -$19.78 | +$15.78 | +$7.82 | +$23.47 |
| JUMP any second, sell when bid beats model [Both] | 1389 | 763 | -$24.98 | 1383 | -$47.52 | -$31.21 | -$96.49 | -$94.41 |
| stream copy: lock at 92%+ | 1270 | 1170 | -$8.97 | 1266 | -$11.27 |  | -$33.39 | -$44.27 |
| stream copy: 92%+ or call at 1:00 | 1466 | 1312 | -$9.13 | 1454 | -$9.66 |  | -$10.13 | -$37.43 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 270 | 254 | +$1.67 | 216 | -$0.29 |  | +$5.83 | +$7.26 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 269 | 193 | +$2.15 | 215 | +$1.02 |  | +$3.12 | +$7.74 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 269 | 227 | +$3.62 | 215 | +$0.99 |  | +$15.22 | +$16.63 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 269 | 253 | +$2.28 | 215 | +$0.30 |  | +$8.57 | +$10.29 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 269 | 237 | +$5.86 | 215 | +$3.36 |  | +$23.82 | +$27.99 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 269 | 250 | +$5.97 | 215 | +$3.12 |  | +$22.09 | +$28.16 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 269 | 253 | +$2.08 | 215 | +$0.02 |  | +$7.53 | +$9.32 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 269 | 193 | +$2.15 | 215 | +$1.02 |  | +$3.12 | +$7.74 |
| SL 5m, 3 min left, fav 90-97c, no stop | 250 | 236 | +$3.41 | 217 | +$4.37 |  | +$13.61 | +$15.51 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 247 | 165 | -$0.27 | 216 | +$0.49 |  | -$1.80 | -$1.23 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 247 | 199 | +$1.60 | 216 | +$1.74 |  | -$1.27 | +$6.01 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 247 | 230 | +$1.76 | 216 | +$4.00 |  | +$7.34 | +$7.80 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 247 | 192 | +$1.23 | 216 | +$1.67 |  | +$2.23 | +$4.66 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 247 | 215 | +$0.30 | 216 | +$1.79 |  | -$7.62 | -$1.16 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 247 | 232 | +$2.90 | 216 | +$3.80 |  | +$10.27 | +$12.89 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 247 | 165 | -$0.27 | 216 | +$0.49 |  | -$1.80 | -$1.23 |
| SL 15m, 3 min left, fav 90-97c, no stop | 73 | 69 | +$1.23 | 61 | +$0.19 |  | +$3.61 | +$5.18 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 73 | 54 | +$1.38 | 61 | +$0.78 |  | +$3.05 | +$5.16 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 73 | 60 | +$0.94 | 61 | -$0.22 |  | +$4.35 | +$4.11 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 73 | 69 | +$1.66 | 61 | +$0.62 |  | +$5.73 | +$7.29 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 73 | 57 | +$0.55 | 61 | -$0.68 |  | +$1.89 | +$1.50 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 73 | 63 | +$0.28 | 61 | -$0.37 |  | +$4.11 | +$1.00 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 73 | 69 | +$1.52 | 61 | +$0.38 |  | +$5.05 | +$6.62 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 73 | 54 | +$1.38 | 61 | +$0.78 |  | +$3.05 | +$5.16 |
| SL 15m, 5 min left, fav 90-97c, no stop | 87 | 81 | -$0.09 | 81 | -$0.68 |  | -$6.06 | -$1.71 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 86 | 56 | +$0.34 | 80 | -$0.09 |  | +$2.11 | +$0.85 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 86 | 67 | +$0.35 | 80 | -$0.20 |  | +$0.81 | +$2.60 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 86 | 78 | -$0.48 | 80 | -$1.14 |  | -$8.70 | -$3.82 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 86 | 63 | +$0.90 | 80 | -$0.05 |  | +$2.92 | +$3.69 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 86 | 74 | +$0.72 | 80 | +$0.18 |  | -$2.02 | +$1.89 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 86 | 78 | -$0.53 | 80 | -$1.27 |  | -$9.04 | -$4.08 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 86 | 56 | +$0.34 | 80 | -$0.09 |  | +$2.11 | +$0.85 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 2867 | 1388 | -$311.91 |
| rest: favorite 70-90c | 1580 | 1129 | -$71.40 |
| rest: 3c under model | 2809 | 1330 | -$322.56 |
| rest: 15m at best bid | 988 | 493 | -$43.17 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 12109 | $58575.80 | -$4565.80 | 50480 | 101c |
| pair bot: bid and 2c under | 20162 | $99495.40 | -$7555.40 | 87240 | 102c |
| pair bot: tight balance | 9905 | $49886.40 | -$3476.40 | 43900 | 104c |
| pair bot: all window, no balancing | 63353 | $274045.40 | -$23215.40 | 242730 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 17 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m early exit, 4 min left, 85-95c, stop 30c | +$6.31 | 81 | +$3.09 | 81 | +$3.22 | holding up |
| 5m underdog, 2 min left, 25-40c | +$5.84 | 39 | +$10.61 | 35 | -$4.76 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, no stop | +$4.37 | 111 | +$2.02 | 106 | +$2.35 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$4.00 | 111 | +$1.23 | 105 | +$2.77 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.80 | 111 | +$1.46 | 105 | +$2.34 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.36 | 105 | +$0.67 | 110 | +$2.69 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$3.26 | 24 | +$2.08 | 15 | +$1.18 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.12 | 105 | +$0.79 | 110 | +$2.33 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$2.68 | 19 | +$1.60 | 14 | +$1.08 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$1.85 | 11 | +$0.22 | 15 | +$1.63 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$1.79 | 111 | +$0.73 | 105 | +$1.05 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$1.74 | 111 | +$1.12 | 105 | +$0.62 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$1.67 | 111 | +$1.13 | 105 | +$0.54 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.02 | 105 | +$0.74 | 110 | +$0.28 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.02 | 105 | +$0.74 | 110 | +$0.28 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.99 | 105 | +$0.94 | 110 | +$0.04 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.78 | 31 | +$0.48 | 30 | +$0.30 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.78 | 31 | +$0.48 | 30 | +$0.30 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.62 | 31 | +$1.55 | 30 | -$0.93 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.49 | 111 | +$1.37 | 105 | -$0.88 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.49 | 111 | +$1.37 | 105 | -$0.88 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.38 | 31 | +$1.48 | 30 | -$1.10 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$0.30 | 105 | -$1.49 | 110 | +$1.78 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, no stop | +$0.19 | 31 | +$1.44 | 30 | -$1.25 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$0.18 | 47 | +$0.07 | 33 | +$0.11 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.02 | 105 | -$1.76 | 110 | +$1.78 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.05 | 47 | -$0.36 | 33 | +$0.32 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.09 | 47 | -$0.37 | 33 | +$0.28 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.09 | 47 | -$0.37 | 33 | +$0.28 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$0.20 | 47 | -$0.77 | 33 | +$0.57 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.22 | 31 | +$0.01 | 30 | -$0.22 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$0.29 | 105 | -$2.11 | 111 | +$1.82 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.29 | 11 | +$0.60 | 12 | -$0.89 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.37 | 31 | +$0.62 | 30 | -$0.99 | losing |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.68 | 48 | -$0.75 | 33 | +$0.07 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.68 | 31 | +$0.24 | 30 | -$0.92 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$1.14 | 47 | -$0.58 | 33 | -$0.56 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.27 | 47 | -$0.58 | 33 | -$0.68 | losing |
| JUMP, hold to end [No] | -$2.10 | 180 | +$2.85 | 184 | -$4.95 | losing |
| JUMP, sell when bid beats model [No] | -$3.64 | 180 | +$1.71 | 183 | -$5.35 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$3.87 | 36 | -$2.51 | 24 | -$1.36 | losing |
| near close underdog 5m | -$4.27 | 2 | -$2.13 | 2 | -$2.14 | unproven: under 30 trades |
| 15m momentum, 11 min left | -$7.66 | 153 | +$8.80 | 164 | -$16.46 | losing |
| JUMP, sell +50% / -50% [No] | -$7.72 | 180 | +$1.61 | 183 | -$9.34 | losing |
| stream copy: 92%+ or call at 1:00 | -$9.66 | 723 | -$12.09 | 731 | +$2.43 | losing |
| stream copy: lock at 92%+ | -$11.27 | 638 | -$8.96 | 628 | -$2.31 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$15.55 | 26 | -$12.87 | 31 | -$2.68 | losing |
| 15m fade, 1 min left | -$18.35 | 10 | -$4.72 | 15 | -$13.63 | unproven: under 30 trades |
| JUMP, sell when bid beats model [Both] | -$18.56 | 316 | -$2.01 | 318 | -$16.55 | losing |
| JUMP, hold to end [Both] | -$18.89 | 316 | -$4.06 | 319 | -$14.82 | losing |
| JUMP any second, sell when bid beats model [No] | -$19.78 | 490 | -$4.94 | 472 | -$14.84 | losing |
| JUMP, sell +50% / -50% [Up] | -$22.40 | 172 | -$12.45 | 176 | -$9.94 | losing |
| JUMP, sell +50% / -50% [Both] | -$22.55 | 316 | -$7.01 | 318 | -$15.54 | losing |
| JUMP, sell when bid beats model [Up] | -$22.84 | 172 | -$7.54 | 176 | -$15.30 | losing |
| JUMP, hold to end [Up] | -$25.74 | 172 | -$10.09 | 176 | -$15.66 | losing |
| JUMP any second, sell when bid beats model [Both] | -$47.52 | 691 | -$15.79 | 692 | -$31.74 | losing |
| JUMP any second, sell when bid beats model [Up] | -$48.85 | 471 | -$24.62 | 499 | -$24.24 | losing |
| 5m buy the 15c dip, sell +10% | -$214.70 | 575 | -$127.60 | 559 | -$87.10 | losing |
