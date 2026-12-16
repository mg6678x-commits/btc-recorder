# Paper results

Updated 2026-12-16 09:07 UTC. 916 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 2 | 0 | -$2.04 | 2 | -$2.13 |  | -$2.04 | -$2.04 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 27 | 27 | +$2.41 | 21 | +$1.83 |  | +$11.08 | +$11.08 |
| 15m, 3 min left, 90-95c, BTC $50+ | 22 | 22 | +$1.92 | 16 | +$1.35 |  | +$8.75 | +$8.75 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 15 | 14 | +$0.95 | 9 | +$0.29 |  | +$2.55 | +$3.40 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 54 | 35 | -$1.67 | 36 | -$2.51 |  | +$1.50 | -$3.43 |
| 5m underdog, 2 min left, 25-40c | 62 | 25 | +$21.96 | 34 | +$13.00 |  | +$27.03 | +$58.49 |
| 5m volatility gap 3 sigma, 4 min left | 13 | 12 | +$0.30 | 11 | +$0.22 |  | +$4.29 | +$4.29 |
| 15m momentum, 11 min left | 174 | 109 | -$4.42 | 139 | -$0.81 |  | -$7.97 | -$27.78 |
| 15m fade, 1 min left | 15 | 9 | +$1.97 | 10 | -$4.72 |  | -$2.97 | -$3.98 |
| 15m BTC-only model, 2 min left, 12c edge | 35 | 6 | -$16.57 | 25 | -$11.81 |  | -$15.09 | -$17.13 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 96 | 86 | +$4.38 | 77 | +$2.53 |  | +$19.42 | +$22.83 |
| 5m buy the 15c dip, sell +10% | 614 | 431 | -$98.68 | 528 | -$116.44 |  | -$252.63 | -$390.60 |
| JUMP, sell when bid beats model [Up] | 229 | 144 | -$13.74 | 157 | -$4.82 | -$47.48 | -$37.88 | -$57.76 |
| JUMP, sell when bid beats model [No] | 239 | 163 | +$11.31 | 161 | +$3.78 | +$32.25 | +$25.18 | +$39.86 |
| JUMP, sell when bid beats model [Both] | 404 | 271 | -$0.82 | 289 | +$0.86 | -$10.07 | -$32.07 | -$16.52 |
| JUMP, sell +50% / -50% [Up] | 229 | 153 | -$10.58 | 157 | -$9.25 | -$41.22 | -$21.83 | -$41.88 |
| JUMP, sell +50% / -50% [No] | 239 | 187 | +$10.26 | 161 | +$4.37 | +$33.03 | +$31.96 | +$42.79 |
| JUMP, sell +50% / -50% [Both] | 404 | 300 | +$2.24 | 289 | -$2.42 | -$7.76 | -$3.76 | +$6.17 |
| JUMP, hold to end [Up] | 229 | 169 | -$18.16 | 157 | -$7.65 | -$64.49 | -$63.91 | -$75.32 |
| JUMP, hold to end [No] | 239 | 201 | +$10.41 | 161 | +$4.76 | +$32.98 | +$41.60 | +$44.34 |
| JUMP, hold to end [Both] | 404 | 328 | -$0.90 | 289 | +$0.47 | -$17.03 | -$13.32 | -$11.57 |
| JUMP any second, sell when bid beats model [Up] | 436 | 226 | -$21.07 | 432 | -$24.62 | -$41.71 | -$60.78 | -$103.62 |
| JUMP any second, sell when bid beats model [No] | 450 | 228 | +$11.24 | 448 | -$2.82 | +$20.77 | +$13.99 | +$29.12 |
| JUMP any second, sell when bid beats model [Both] | 641 | 360 | -$3.66 | 638 | -$11.30 | +$1.43 | -$33.54 | -$35.22 |
| stream copy: lock at 92%+ | 591 | 542 | -$6.61 | 593 | -$7.94 |  | -$34.78 | -$34.81 |
| stream copy: 92%+ or call at 1:00 | 673 | 597 | -$12.68 | 669 | -$12.87 |  | -$56.29 | -$62.02 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 121 | 113 | +$0.06 | 94 | -$1.76 |  | +$0.40 | -$0.32 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 121 | 91 | +$2.45 | 94 | +$0.82 |  | +$7.24 | +$10.65 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 121 | 106 | +$3.27 | 94 | +$0.61 |  | +$13.72 | +$15.57 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 121 | 113 | +$0.68 | 94 | -$1.15 |  | +$3.18 | +$2.75 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 121 | 107 | +$1.89 | 94 | +$0.45 |  | +$9.48 | +$9.01 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 121 | 112 | +$2.84 | 94 | +$0.44 |  | +$10.81 | +$13.06 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 121 | 113 | +$0.52 | 94 | -$1.40 |  | +$2.30 | +$1.94 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 121 | 91 | +$2.45 | 94 | +$0.82 |  | +$7.24 | +$10.65 |
| SL 5m, 3 min left, fav 90-97c, no stop | 123 | 116 | +$1.51 | 106 | +$1.52 |  | +$5.63 | +$6.58 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 122 | 86 | +$1.17 | 106 | +$1.28 |  | +$2.18 | +$4.36 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 122 | 99 | +$1.02 | 106 | +$1.15 |  | +$0.13 | +$3.85 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 122 | 113 | +$0.54 | 106 | +$0.73 |  | +$3.44 | +$2.32 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 122 | 98 | +$1.27 | 106 | +$0.99 |  | +$0.57 | +$4.74 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 122 | 106 | +$0.34 | 106 | +$0.78 |  | -$2.28 | +$0.33 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 122 | 114 | +$0.97 | 106 | +$0.97 |  | +$2.20 | +$3.79 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 122 | 86 | +$1.17 | 106 | +$1.28 |  | +$2.18 | +$4.36 |
| SL 15m, 3 min left, fav 90-97c, no stop | 34 | 33 | +$1.72 | 28 | +$1.20 |  | +$7.04 | +$7.84 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 34 | 24 | +$0.37 | 28 | +$0.40 |  | +$0.66 | +$0.70 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 34 | 27 | +$0.31 | 28 | +$0.09 |  | +$1.89 | +$0.94 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 34 | 33 | +$1.84 | 28 | +$1.30 |  | +$7.60 | +$8.41 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 34 | 25 | +$0.24 | 28 | +$0.31 |  | +$0.75 | +$0.20 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 34 | 29 | +$0.39 | 28 | +$0.37 |  | +$2.53 | +$1.07 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 34 | 33 | +$1.80 | 28 | +$1.23 |  | +$7.40 | +$8.20 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 34 | 24 | +$0.37 | 28 | +$0.40 |  | +$0.66 | +$0.70 |
| SL 15m, 5 min left, fav 90-97c, no stop | 46 | 42 | -$0.85 | 44 | -$1.02 |  | -$8.51 | -$5.35 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 45 | 27 | -$0.33 | 43 | -$0.53 |  | -$0.84 | -$1.80 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 45 | 32 | -$0.65 | 43 | -$1.04 |  | -$1.37 | -$2.06 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 45 | 40 | -$0.60 | 43 | -$0.85 |  | -$7.42 | -$4.26 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 45 | 30 | +$0.02 | 43 | -$0.64 |  | +$0.48 | -$0.21 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 45 | 38 | +$0.09 | 43 | -$0.21 |  | -$2.19 | -$0.92 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 45 | 40 | -$0.49 | 43 | -$0.86 |  | -$6.93 | -$3.68 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 45 | 27 | -$0.33 | 43 | -$0.53 |  | -$0.84 | -$1.80 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 1319 | 636 | -$126.26 |
| rest: favorite 70-90c | 723 | 516 | -$30.07 |
| rest: 3c under model | 1298 | 615 | -$127.83 |
| rest: 15m at best bid | 458 | 228 | -$25.12 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 5516 | $26459.20 | -$1999.20 | 22950 | 101c |
| pair bot: bid and 2c under | 9283 | $45437.50 | -$3307.50 | 40140 | 102c |
| pair bot: tight balance | 4534 | $22713.00 | -$1563.00 | 20020 | 103c |
| pair bot: all window, no balancing | 28842 | $124868.00 | -$11108.00 | 110320 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 9 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$13.00 | 13 | +$8.84 | 21 | +$4.15 | holding up |
| JUMP, hold to end [No] | +$4.76 | 81 | -$5.07 | 80 | +$9.83 | watch: only one half is positive |
| JUMP, sell +50% / -50% [No] | +$4.37 | 81 | +$1.81 | 80 | +$2.56 | holding up |
| JUMP, sell when bid beats model [No] | +$3.78 | 81 | +$1.21 | 80 | +$2.57 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$2.53 | 38 | +$2.30 | 39 | +$0.23 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.83 | 10 | +$0.82 | 11 | +$1.02 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, no stop | +$1.52 | 57 | +$3.12 | 49 | -$1.60 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $50+ | +$1.35 | 7 | +$0.56 | 9 | +$0.79 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.30 | 15 | +$0.12 | 13 | +$1.18 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.28 | 57 | +$0.92 | 49 | +$0.36 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.28 | 57 | +$0.92 | 49 | +$0.36 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.23 | 15 | +$0.05 | 13 | +$1.18 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, no stop | +$1.20 | 15 | +$0.01 | 13 | +$1.18 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$1.15 | 57 | +$0.97 | 49 | +$0.18 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.99 | 57 | +$1.01 | 49 | -$0.01 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.97 | 57 | +$2.35 | 49 | -$1.38 | watch: only one half is positive |
| JUMP, sell when bid beats model [Both] | +$0.86 | 139 | -$1.81 | 150 | +$2.67 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.82 | 44 | -$0.19 | 50 | +$1.01 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.82 | 44 | -$0.19 | 50 | +$1.01 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$0.78 | 57 | +$1.44 | 49 | -$0.66 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.73 | 57 | +$1.91 | 49 | -$1.17 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.61 | 44 | +$0.20 | 50 | +$0.41 | holding up |
| JUMP, hold to end [Both] | +$0.47 | 139 | -$7.03 | 150 | +$7.50 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$0.45 | 44 | -$0.13 | 50 | +$0.58 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$0.44 | 44 | +$0.38 | 50 | +$0.06 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.40 | 15 | -$0.01 | 13 | +$0.41 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.40 | 15 | -$0.01 | 13 | +$0.41 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | +$0.37 | 15 | +$0.14 | 13 | +$0.23 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.31 | 15 | -$0.06 | 13 | +$0.37 | unproven: under 30 trades |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.29 | 4 | +$0.57 | 5 | -$0.28 | unproven: under 30 trades |
| 5m volatility gap 3 sigma, 4 min left | +$0.22 | 7 | -$0.31 | 4 | +$0.53 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -20c | +$0.09 | 15 | -$0.15 | 13 | +$0.23 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | -$0.21 | 20 | -$0.49 | 23 | +$0.28 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.53 | 20 | -$0.62 | 23 | +$0.10 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.53 | 20 | -$0.62 | 23 | +$0.10 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.64 | 20 | -$1.17 | 23 | +$0.54 | losing |
| 15m momentum, 11 min left | -$0.81 | 70 | -$7.25 | 69 | +$6.44 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.85 | 20 | -$0.62 | 23 | -$0.24 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.86 | 20 | -$0.67 | 23 | -$0.19 | losing |
| SL 15m, 5 min left, fav 90-97c, no stop | -$1.02 | 21 | -$0.64 | 23 | -$0.38 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$1.04 | 20 | -$1.60 | 23 | +$0.56 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$1.15 | 44 | -$0.73 | 50 | -$0.41 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.40 | 44 | -$0.95 | 50 | -$0.45 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$1.76 | 44 | -$1.30 | 50 | -$0.45 | losing |
| near close underdog 5m | -$2.13 | 1 | -$1.06 | 1 | -$1.07 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [Both] | -$2.42 | 139 | -$2.76 | 150 | +$0.34 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$2.51 | 16 | +$2.55 | 20 | -$5.05 | losing |
| JUMP any second, sell when bid beats model [No] | -$2.82 | 221 | +$1.28 | 227 | -$4.10 | losing |
| 15m fade, 1 min left | -$4.72 | 7 | -$2.63 | 3 | -$2.09 | unproven: under 30 trades |
| JUMP, sell when bid beats model [Up] | -$4.82 | 75 | -$5.64 | 82 | +$0.82 | losing |
| JUMP, hold to end [Up] | -$7.65 | 75 | -$8.24 | 82 | +$0.59 | losing |
| stream copy: lock at 92%+ | -$7.94 | 302 | -$0.83 | 291 | -$7.10 | losing |
| JUMP, sell +50% / -50% [Up] | -$9.25 | 75 | -$7.84 | 82 | -$1.40 | losing |
| JUMP any second, sell when bid beats model [Both] | -$11.30 | 314 | -$5.85 | 324 | -$5.45 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$11.81 | 12 | -$3.86 | 13 | -$7.94 | unproven: under 30 trades |
| stream copy: 92%+ or call at 1:00 | -$12.87 | 338 | -$3.78 | 331 | -$9.09 | losing |
| JUMP any second, sell when bid beats model [Up] | -$24.62 | 216 | -$13.02 | 216 | -$11.61 | losing |
| 5m buy the 15c dip, sell +10% | -$116.44 | 261 | -$40.47 | 267 | -$75.98 | losing |
