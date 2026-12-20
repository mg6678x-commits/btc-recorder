# Paper results

Updated 2026-12-20 13:37 UTC. 2492 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 7 | 0 | -$7.14 | 5 | -$5.33 |  | -$7.14 | -$7.14 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 62 | 60 | +$3.15 | 49 | +$1.92 |  | +$14.10 | +$14.53 |
| 15m, 3 min left, 90-95c, BTC $50+ | 49 | 47 | +$1.97 | 37 | +$0.81 |  | +$11.11 | +$8.84 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 44 | 41 | +$2.11 | 31 | +$0.72 |  | +$8.35 | +$8.95 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 112 | 76 | +$1.36 | 76 | -$0.28 |  | -$4.59 | +$4.44 |
| 5m underdog, 2 min left, 25-40c | 147 | 48 | +$18.54 | 89 | +$10.23 |  | +$23.51 | +$49.58 |
| 5m volatility gap 3 sigma, 4 min left | 44 | 42 | +$2.68 | 33 | +$2.71 |  | +$14.83 | +$15.99 |
| 15m momentum, 11 min left | 483 | 292 | +$3.25 | 402 | -$12.51 |  | +$12.86 | +$3.45 |
| 15m fade, 1 min left | 48 | 19 | -$19.74 | 37 | -$24.99 |  | -$33.67 | -$47.12 |
| 15m BTC-only model, 2 min left, 12c edge | 100 | 26 | -$15.03 | 71 | -$26.03 |  | -$27.36 | -$38.66 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 253 | 227 | +$11.26 | 195 | +$6.72 |  | +$42.92 | +$55.90 |
| 5m buy the 15c dip, sell +10% | 1694 | 1223 | -$209.78 | 1452 | -$257.12 |  | -$601.85 | -$890.67 |
| JUMP, sell when bid beats model [Up] | 641 | 415 | -$28.88 | 456 | -$26.43 | -$83.99 | -$74.64 | -$114.70 |
| JUMP, sell when bid beats model [No] | 677 | 432 | +$7.60 | 477 | -$4.23 | +$25.78 | +$26.10 | +$44.35 |
| JUMP, sell when bid beats model [Both] | 1126 | 735 | -$18.29 | 832 | -$21.90 | -$52.53 | -$69.84 | -$68.13 |
| JUMP, sell +50% / -50% [Up] | 641 | 441 | -$18.22 | 456 | -$22.71 | -$65.09 | -$28.46 | -$64.18 |
| JUMP, sell +50% / -50% [No] | 677 | 500 | +$3.50 | 477 | -$2.40 | +$14.26 | +$28.34 | +$18.77 |
| JUMP, sell +50% / -50% [Both] | 1126 | 817 | -$9.57 | 832 | -$16.80 | -$48.14 | +$3.29 | -$31.73 |
| JUMP, hold to end [Up] | 644 | 485 | -$39.62 | 458 | -$32.38 | -$120.73 | -$125.89 | -$172.07 |
| JUMP, hold to end [No] | 679 | 546 | -$0.75 | 478 | -$1.59 | +$33.83 | +$26.16 | -$8.19 |
| JUMP, hold to end [Both] | 1130 | 902 | -$19.33 | 835 | -$19.85 | -$53.19 | -$44.80 | -$82.56 |
| JUMP any second, sell when bid beats model [Up] | 1244 | 662 | -$42.76 | 1237 | -$67.54 | -$74.10 | -$108.91 | -$161.60 |
| JUMP any second, sell when bid beats model [No] | 1224 | 572 | +$2.39 | 1217 | -$32.49 | +$18.43 | -$9.90 | +$5.76 |
| JUMP any second, sell when bid beats model [Both] | 1758 | 952 | -$39.17 | 1750 | -$72.42 | -$45.76 | -$132.44 | -$159.26 |
| stream copy: lock at 92%+ | 1592 | 1468 | -$10.60 | 1584 | -$13.66 |  | -$31.70 | -$49.52 |
| stream copy: 92%+ or call at 1:00 | 1852 | 1654 | -$13.26 | 1835 | -$17.74 |  | -$19.04 | -$52.33 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 345 | 326 | +$3.89 | 276 | +$2.08 |  | +$14.21 | +$18.12 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 344 | 247 | +$1.18 | 275 | +$1.15 |  | -$4.13 | +$2.06 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 344 | 289 | +$3.41 | 275 | +$1.31 |  | +$11.90 | +$15.22 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 344 | 324 | +$3.66 | 275 | +$2.39 |  | +$11.46 | +$16.75 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 344 | 303 | +$6.79 | 275 | +$4.17 |  | +$25.55 | +$32.07 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 344 | 318 | +$6.58 | 275 | +$3.42 |  | +$23.01 | +$30.86 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 344 | 325 | +$4.32 | 275 | +$2.41 |  | +$16.01 | +$20.29 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 344 | 247 | +$1.15 | 275 | +$1.15 |  | -$4.30 | +$1.90 |
| SL 5m, 3 min left, fav 90-97c, no stop | 307 | 292 | +$6.87 | 267 | +$7.51 |  | +$30.15 | +$32.77 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 303 | 206 | +$0.13 | 265 | +$0.90 |  | -$1.11 | -$0.08 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 303 | 246 | +$2.42 | 265 | +$2.32 |  | -$0.57 | +$9.39 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 303 | 285 | +$5.36 | 265 | +$7.22 |  | +$24.53 | +$25.71 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 303 | 239 | +$2.03 | 265 | +$2.23 |  | +$3.64 | +$7.96 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 303 | 267 | +$2.38 | 265 | +$3.80 |  | -$0.19 | +$8.91 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 303 | 287 | +$6.43 | 265 | +$7.00 |  | +$27.12 | +$30.47 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 303 | 206 | +$0.13 | 265 | +$0.90 |  | -$1.11 | -$0.08 |
| SL 15m, 3 min left, fav 90-97c, no stop | 99 | 93 | +$0.80 | 84 | -$0.50 |  | -$0.05 | +$2.88 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 99 | 71 | +$1.27 | 84 | +$0.64 |  | +$2.50 | +$4.36 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 99 | 83 | +$1.61 | 84 | +$0.38 |  | +$5.78 | +$7.20 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 99 | 93 | +$1.32 | 84 | +$0.06 |  | +$2.50 | +$5.43 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 99 | 79 | +$0.90 | 84 | -$0.24 |  | +$0.82 | +$2.88 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 99 | 87 | +$0.83 | 84 | -$0.11 |  | +$5.36 | +$3.61 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 99 | 93 | +$1.17 | 84 | -$0.25 |  | +$1.78 | +$4.70 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 99 | 71 | +$1.27 | 84 | +$0.64 |  | +$2.50 | +$4.36 |
| SL 15m, 5 min left, fav 90-97c, no stop | 116 | 110 | +$2.02 | 107 | +$1.19 |  | +$4.42 | +$8.83 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 115 | 77 | +$0.84 | 106 | +$0.54 |  | +$3.23 | +$3.03 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 115 | 93 | +$1.55 | 106 | +$1.35 |  | +$5.18 | +$8.39 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 115 | 107 | +$1.63 | 106 | +$0.73 |  | +$1.78 | +$6.72 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 115 | 88 | +$2.16 | 106 | +$1.33 |  | +$6.92 | +$9.71 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 115 | 103 | +$2.83 | 106 | +$2.05 |  | +$8.46 | +$12.43 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 115 | 107 | +$1.58 | 106 | +$0.60 |  | +$1.44 | +$6.46 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 115 | 77 | +$0.84 | 106 | +$0.54 |  | +$3.23 | +$3.03 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 3618 | 1753 | -$370.16 |
| rest: favorite 70-90c | 1998 | 1408 | -$119.00 |
| rest: 3c under model | 3538 | 1673 | -$366.77 |
| rest: 15m at best bid | 1246 | 622 | -$56.59 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 15245 | $73848.30 | -$5918.30 | 63520 | 101c |
| pair bot: bid and 2c under | 25318 | $125324.10 | -$9984.10 | 109410 | 103c |
| pair bot: tight balance | 12458 | $62916.40 | -$4666.40 | 55210 | 104c |
| pair bot: all window, no balancing | 79983 | $345779.80 | -$30429.80 | 305180 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 11 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$10.23 | 55 | +$11.20 | 34 | -$0.97 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, no stop | +$7.51 | 137 | -$0.52 | 130 | +$8.03 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$7.22 | 137 | -$1.25 | 128 | +$8.47 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.00 | 137 | -$1.05 | 128 | +$8.04 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$6.72 | 93 | +$4.96 | 102 | +$1.76 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.17 | 130 | +$0.65 | 145 | +$3.51 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$3.80 | 137 | -$1.26 | 128 | +$5.05 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.42 | 130 | +$0.40 | 145 | +$3.02 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$2.71 | 13 | +$0.47 | 20 | +$2.24 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.41 | 130 | -$1.89 | 145 | +$4.31 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$2.39 | 130 | -$1.62 | 145 | +$4.00 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$2.32 | 137 | -$0.10 | 128 | +$2.43 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$2.23 | 137 | +$0.82 | 128 | +$1.41 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$2.08 | 130 | -$2.25 | 146 | +$4.33 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.05 | 56 | +$0.11 | 50 | +$1.94 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.92 | 28 | +$2.37 | 21 | -$0.45 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.35 | 56 | -$0.48 | 50 | +$1.83 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.33 | 56 | -$0.30 | 50 | +$1.63 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.31 | 130 | -$0.60 | 145 | +$1.91 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$1.19 | 57 | -$0.13 | 50 | +$1.32 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.15 | 130 | +$0.21 | 145 | +$0.95 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.15 | 130 | +$0.21 | 145 | +$0.95 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.90 | 137 | +$0.83 | 128 | +$0.07 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.90 | 137 | +$0.83 | 128 | +$0.07 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$0.81 | 23 | +$1.90 | 14 | -$1.09 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$0.73 | 56 | -$0.59 | 50 | +$1.32 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.72 | 11 | +$0.60 | 20 | +$0.12 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.64 | 37 | +$0.74 | 47 | -$0.10 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.64 | 37 | +$0.74 | 47 | -$0.10 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.60 | 56 | -$0.72 | 50 | +$1.32 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.54 | 56 | -$0.54 | 50 | +$1.08 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.54 | 56 | -$0.54 | 50 | +$1.08 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | +$0.38 | 37 | +$0.40 | 47 | -$0.02 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.06 | 37 | +$1.94 | 47 | -$1.88 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.11 | 37 | +$1.01 | 47 | -$1.12 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.24 | 37 | +$0.64 | 47 | -$0.87 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.25 | 37 | +$1.87 | 47 | -$2.13 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$0.28 | 44 | -$1.32 | 32 | +$1.03 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.50 | 37 | +$1.83 | 47 | -$2.34 | losing |
| JUMP, hold to end [No] | -$1.59 | 225 | -$0.88 | 253 | -$0.71 | losing |
| JUMP, sell +50% / -50% [No] | -$2.40 | 224 | -$4.02 | 253 | +$1.61 | losing |
| JUMP, sell when bid beats model [No] | -$4.23 | 224 | -$3.04 | 253 | -$1.19 | losing |
| near close underdog 5m | -$5.33 | 4 | -$4.27 | 1 | -$1.07 | unproven: under 30 trades |
| 15m momentum, 11 min left | -$12.51 | 191 | +$0.96 | 211 | -$13.47 | losing |
| stream copy: lock at 92%+ | -$13.66 | 796 | -$12.96 | 788 | -$0.71 | losing |
| JUMP, sell +50% / -50% [Both] | -$16.80 | 391 | -$15.63 | 441 | -$1.17 | losing |
| stream copy: 92%+ or call at 1:00 | -$17.74 | 911 | -$14.79 | 924 | -$2.96 | losing |
| JUMP, hold to end [Both] | -$19.85 | 392 | -$12.84 | 443 | -$7.00 | losing |
| JUMP, sell when bid beats model [Both] | -$21.90 | 391 | -$11.04 | 441 | -$10.86 | losing |
| JUMP, sell +50% / -50% [Up] | -$22.71 | 218 | -$16.80 | 238 | -$5.91 | losing |
| 15m fade, 1 min left | -$24.99 | 11 | -$5.79 | 26 | -$19.21 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$26.03 | 36 | -$18.06 | 35 | -$7.97 | losing |
| JUMP, sell when bid beats model [Up] | -$26.43 | 218 | -$14.11 | 238 | -$12.33 | losing |
| JUMP, hold to end [Up] | -$32.38 | 218 | -$17.69 | 240 | -$14.70 | losing |
| JUMP any second, sell when bid beats model [No] | -$32.49 | 614 | -$11.86 | 603 | -$20.63 | losing |
| JUMP any second, sell when bid beats model [Up] | -$67.54 | 603 | -$35.00 | 634 | -$32.55 | losing |
| JUMP any second, sell when bid beats model [Both] | -$72.42 | 866 | -$32.29 | 884 | -$40.13 | losing |
| 5m buy the 15c dip, sell +10% | -$257.12 | 716 | -$147.55 | 736 | -$109.57 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 383 | 265 | +$33.12 | -$16.54 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 277 | 194 | +$18.40 | -$12.33 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 378 | 264 | +$33.07 | -$13.18 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 272 | 195 | +$24.94 | -$9.20 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 355 | 261 | +$42.65 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 259 | 192 | +$28.86 | -$12.23 | -$1.62 |
