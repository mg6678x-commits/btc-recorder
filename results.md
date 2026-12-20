# Paper results

Updated 2026-12-20 01:34 UTC. 2297 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 55 | 53 | +$2.52 | 44 | +$1.46 |  | +$11.96 | +$11.55 |
| 15m, 3 min left, 90-95c, BTC $50+ | 47 | 45 | +$1.80 | 36 | +$0.74 |  | +$10.84 | +$8.06 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 43 | 40 | +$1.93 | 30 | +$0.54 |  | +$7.48 | +$8.08 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 99 | 66 | -$0.17 | 65 | -$2.24 |  | -$4.55 | -$1.84 |
| 5m underdog, 2 min left, 25-40c | 140 | 46 | +$18.23 | 83 | +$8.97 |  | +$22.54 | +$49.63 |
| 5m volatility gap 3 sigma, 4 min left | 39 | 38 | +$3.18 | 30 | +$2.29 |  | +$18.73 | +$18.73 |
| 15m momentum, 11 min left | 446 | 268 | +$4.51 | 370 | -$10.12 |  | +$22.06 | +$12.30 |
| 15m fade, 1 min left | 42 | 17 | -$15.77 | 33 | -$21.87 |  | -$27.72 | -$40.16 |
| 15m BTC-only model, 2 min left, 12c edge | 94 | 25 | -$10.60 | 65 | -$21.50 |  | -$21.91 | -$33.21 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 238 | 214 | +$10.54 | 185 | +$5.85 |  | +$40.66 | +$52.75 |
| 5m buy the 15c dip, sell +10% | 1556 | 1124 | -$196.25 | 1331 | -$243.48 |  | -$556.76 | -$828.37 |
| JUMP, sell when bid beats model [Up] | 594 | 380 | -$32.44 | 425 | -$27.33 | -$91.04 | -$81.33 | -$129.44 |
| JUMP, sell when bid beats model [No] | 619 | 391 | +$5.27 | 434 | -$6.00 | +$15.89 | +$20.28 | +$34.22 |
| JUMP, sell when bid beats model [Both] | 1032 | 667 | -$22.74 | 764 | -$25.40 | -$66.35 | -$80.54 | -$89.00 |
| JUMP, sell +50% / -50% [Up] | 594 | 404 | -$22.73 | 425 | -$25.13 | -$74.44 | -$42.08 | -$84.31 |
| JUMP, sell +50% / -50% [No] | 619 | 453 | -$1.55 | 434 | -$6.13 | -$1.71 | +$12.97 | -$4.39 |
| JUMP, sell +50% / -50% [Both] | 1032 | 741 | -$18.74 | 764 | -$23.70 | -$71.95 | -$23.42 | -$74.54 |
| JUMP, hold to end [Up] | 596 | 445 | -$43.86 | 426 | -$34.96 | -$126.79 | -$135.24 | -$191.12 |
| JUMP, hold to end [No] | 621 | 499 | -$3.51 | 435 | -$3.65 | +$22.19 | +$18.04 | -$20.41 |
| JUMP, hold to end [Both] | 1035 | 823 | -$26.75 | 766 | -$26.62 | -$71.41 | -$66.73 | -$116.99 |
| JUMP any second, sell when bid beats model [Up] | 1147 | 613 | -$40.42 | 1140 | -$62.72 | -$69.24 | -$107.71 | -$156.11 |
| JUMP any second, sell when bid beats model [No] | 1125 | 528 | +$2.52 | 1119 | -$27.56 | +$17.65 | -$4.60 | +$6.85 |
| JUMP any second, sell when bid beats model [Both] | 1621 | 887 | -$30.70 | 1614 | -$59.32 | -$35.18 | -$115.52 | -$125.32 |
| stream copy: lock at 92%+ | 1468 | 1351 | -$12.32 | 1461 | -$14.89 |  | -$46.58 | -$59.50 |
| stream copy: 92%+ or call at 1:00 | 1706 | 1522 | -$14.23 | 1690 | -$17.12 |  | -$39.79 | -$61.72 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 319 | 302 | +$4.21 | 255 | +$2.71 |  | +$17.18 | +$19.85 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 318 | 227 | +$1.33 | 254 | +$1.68 |  | -$2.40 | +$3.18 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 318 | 267 | +$3.33 | 254 | +$1.60 |  | +$12.64 | +$15.07 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 318 | 300 | +$3.95 | 254 | +$2.99 |  | +$14.28 | +$18.33 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 318 | 280 | +$6.74 | 254 | +$4.55 |  | +$25.95 | +$32.03 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 318 | 294 | +$6.25 | 254 | +$3.66 |  | +$22.77 | +$29.37 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 318 | 301 | +$4.62 | 254 | +$3.02 |  | +$18.88 | +$21.92 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 318 | 227 | +$1.30 | 254 | +$1.68 |  | -$2.56 | +$3.02 |
| SL 5m, 3 min left, fav 90-97c, no stop | 286 | 272 | +$6.34 | 251 | +$7.31 |  | +$28.29 | +$30.19 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 283 | 189 | -$0.20 | 250 | +$0.79 |  | -$2.51 | -$1.61 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 283 | 228 | +$1.97 | 250 | +$2.32 |  | -$1.81 | +$7.35 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 283 | 266 | +$4.70 | 250 | +$6.94 |  | +$22.02 | +$22.48 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 283 | 221 | +$1.74 | 250 | +$2.31 |  | +$3.24 | +$6.74 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 283 | 248 | +$1.59 | 250 | +$3.46 |  | -$3.30 | +$5.07 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 283 | 268 | +$5.83 | 250 | +$6.74 |  | +$24.95 | +$27.57 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 283 | 189 | -$0.20 | 250 | +$0.79 |  | -$2.51 | -$1.61 |
| SL 15m, 3 min left, fav 90-97c, no stop | 86 | 80 | -$0.14 | 74 | -$1.24 |  | -$4.19 | -$1.87 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 86 | 64 | +$1.52 | 74 | +$0.78 |  | +$3.43 | +$5.80 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 86 | 71 | +$0.92 | 74 | -$0.36 |  | +$3.34 | +$3.86 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 86 | 80 | +$0.37 | 74 | -$0.68 |  | -$1.64 | +$0.68 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 86 | 68 | +$0.43 | 74 | -$0.82 |  | +$0.35 | +$0.72 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 86 | 74 | -$0.12 | 74 | -$0.85 |  | +$1.22 | -$1.14 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 86 | 80 | +$0.22 | 74 | -$0.99 |  | -$2.37 | -$0.05 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 86 | 64 | +$1.52 | 74 | +$0.78 |  | +$3.43 | +$5.80 |
| SL 15m, 5 min left, fav 90-97c, no stop | 108 | 102 | +$1.54 | 100 | +$0.77 |  | +$2.02 | +$6.44 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 107 | 71 | +$0.75 | 99 | +$0.33 |  | +$2.93 | +$2.64 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 107 | 85 | +$1.07 | 99 | +$0.93 |  | +$2.78 | +$5.99 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 107 | 99 | +$1.15 | 99 | +$0.31 |  | -$0.62 | +$4.32 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 107 | 80 | +$1.68 | 99 | +$0.91 |  | +$5.12 | +$7.37 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 107 | 95 | +$2.35 | 99 | +$1.63 |  | +$6.07 | +$10.03 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 107 | 99 | +$1.10 | 99 | +$0.18 |  | -$0.96 | +$4.06 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 107 | 71 | +$0.75 | 99 | +$0.33 |  | +$2.93 | +$2.64 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 3334 | 1615 | -$354.00 |
| rest: favorite 70-90c | 1844 | 1308 | -$99.15 |
| rest: 3c under model | 3263 | 1544 | -$360.23 |
| rest: 15m at best bid | 1148 | 573 | -$53.22 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 14069 | $68154.00 | -$5364.00 | 58700 | 101c |
| pair bot: bid and 2c under | 23375 | $115642.60 | -$8992.60 | 101130 | 103c |
| pair bot: tight balance | 11498 | $58024.50 | -$4154.50 | 50970 | 104c |
| pair bot: all window, no balancing | 73754 | $318861.10 | -$27381.10 | 281870 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 12 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$8.97 | 49 | +$7.69 | 34 | +$1.29 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$7.31 | 122 | -$0.47 | 129 | +$7.77 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$6.94 | 122 | -$1.19 | 128 | +$8.13 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$6.74 | 122 | -$0.99 | 128 | +$7.73 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$5.85 | 87 | +$4.16 | 98 | +$1.69 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.55 | 118 | +$0.66 | 136 | +$3.89 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.66 | 118 | +$1.12 | 136 | +$2.54 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$3.46 | 122 | -$0.60 | 128 | +$4.06 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.02 | 118 | -$1.80 | 136 | +$4.82 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$2.99 | 118 | -$1.52 | 136 | +$4.51 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$2.71 | 118 | -$2.15 | 137 | +$4.86 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$2.32 | 122 | +$0.72 | 128 | +$1.60 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$2.31 | 122 | +$0.71 | 128 | +$1.60 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$2.29 | 11 | +$0.22 | 19 | +$2.07 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.68 | 118 | +$0.82 | 136 | +$0.85 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.68 | 118 | +$0.82 | 136 | +$0.85 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$1.63 | 50 | -$0.25 | 49 | +$1.88 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.60 | 118 | +$0.93 | 136 | +$0.67 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.46 | 26 | +$2.22 | 18 | -$0.76 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$0.93 | 50 | -$0.84 | 49 | +$1.77 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$0.91 | 50 | -$0.50 | 49 | +$1.41 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.79 | 122 | +$1.31 | 128 | -$0.51 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.79 | 122 | +$1.31 | 128 | -$0.51 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.78 | 35 | +$0.59 | 39 | +$0.19 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.78 | 35 | +$0.59 | 39 | +$0.19 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$0.77 | 51 | -$0.49 | 49 | +$1.26 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $50+ | +$0.74 | 21 | +$1.74 | 15 | -$1.01 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.54 | 11 | +$0.60 | 19 | -$0.06 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.33 | 50 | -$0.35 | 49 | +$0.68 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.33 | 50 | -$0.35 | 49 | +$0.68 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$0.31 | 50 | -$0.96 | 49 | +$1.26 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.18 | 50 | -$1.08 | 49 | +$1.26 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.36 | 35 | +$0.24 | 39 | -$0.61 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.68 | 35 | +$1.79 | 39 | -$2.47 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.82 | 35 | +$0.48 | 39 | -$1.30 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.85 | 35 | +$0.86 | 39 | -$1.71 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.99 | 35 | +$1.72 | 39 | -$2.71 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.24 | 35 | +$1.68 | 39 | -$2.92 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$2.24 | 36 | -$2.51 | 29 | +$0.26 | losing |
| JUMP, hold to end [No] | -$3.65 | 210 | -$2.44 | 225 | -$1.22 | losing |
| near close underdog 5m | -$4.27 | 4 | -$4.27 | 0 | +$0.00 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$6.00 | 209 | -$2.69 | 225 | -$3.31 | losing |
| JUMP, sell +50% / -50% [No] | -$6.13 | 209 | -$2.32 | 225 | -$3.81 | losing |
| 15m momentum, 11 min left | -$10.12 | 178 | +$4.75 | 192 | -$14.87 | losing |
| stream copy: lock at 92%+ | -$14.89 | 738 | -$13.70 | 723 | -$1.19 | losing |
| stream copy: 92%+ or call at 1:00 | -$17.12 | 839 | -$17.04 | 851 | -$0.08 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$21.50 | 32 | -$13.82 | 33 | -$7.68 | losing |
| 15m fade, 1 min left | -$21.87 | 11 | -$5.79 | 22 | -$16.08 | losing |
| JUMP, sell +50% / -50% [Both] | -$23.70 | 362 | -$10.77 | 402 | -$12.92 | losing |
| JUMP, sell +50% / -50% [Up] | -$25.13 | 198 | -$13.09 | 227 | -$12.04 | losing |
| JUMP, sell when bid beats model [Both] | -$25.40 | 362 | -$7.93 | 402 | -$17.47 | losing |
| JUMP, hold to end [Both] | -$26.62 | 363 | -$7.86 | 403 | -$18.76 | losing |
| JUMP, sell when bid beats model [Up] | -$27.33 | 198 | -$10.70 | 227 | -$16.63 | losing |
| JUMP any second, sell when bid beats model [No] | -$27.56 | 573 | -$10.46 | 546 | -$17.10 | losing |
| JUMP, hold to end [Up] | -$34.96 | 198 | -$12.65 | 228 | -$22.31 | losing |
| JUMP any second, sell when bid beats model [Both] | -$59.32 | 798 | -$26.25 | 816 | -$33.07 | losing |
| JUMP any second, sell when bid beats model [Up] | -$62.72 | 551 | -$31.41 | 589 | -$31.31 | losing |
| 5m buy the 15c dip, sell +10% | -$243.48 | 657 | -$140.02 | 674 | -$103.46 | losing |
