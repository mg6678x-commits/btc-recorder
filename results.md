# Paper results

Updated 2026-12-15 21:05 UTC. 723 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 18 | 18 | +$1.51 | 14 | +$1.17 |  | +$6.55 | +$6.55 |
| 15m, 3 min left, 90-95c, BTC $50+ | 15 | 15 | +$1.26 | 11 | +$0.91 |  | +$5.44 | +$5.44 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 14 | 13 | +$0.75 | 8 | +$0.05 |  | +$1.55 | +$2.39 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 34 | 23 | +$0.44 | 22 | +$0.93 |  | +$10.62 | +$7.79 |
| 5m underdog, 2 min left, 25-40c | 48 | 19 | +$15.32 | 26 | +$8.58 |  | +$19.93 | +$32.89 |
| 5m volatility gap 3 sigma, 4 min left | 12 | 11 | +$0.19 | 10 | +$0.10 |  | +$3.75 | +$3.75 |
| 15m momentum, 11 min left | 139 | 86 | -$8.04 | 111 | -$3.87 |  | -$15.87 | -$37.25 |
| 15m fade, 1 min left | 12 | 7 | +$2.91 | 8 | -$3.68 |  | -$1.01 | +$0.79 |
| 15m BTC-only model, 2 min left, 12c edge | 25 | 4 | -$12.48 | 18 | -$10.25 |  | -$9.99 | -$12.02 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 78 | 69 | +$2.77 | 61 | +$1.25 |  | +$10.13 | +$14.32 |
| 5m buy the 15c dip, sell +10% | 478 | 343 | -$69.34 | 412 | -$77.88 |  | -$196.92 | -$296.89 |
| JUMP, sell when bid beats model [Up] | 183 | 113 | -$12.59 | 122 | -$6.58 | -$42.69 | -$27.63 | -$49.13 |
| JUMP, sell when bid beats model [No] | 187 | 127 | +$9.90 | 125 | +$3.99 | +$28.68 | +$21.85 | +$34.73 |
| JUMP, sell when bid beats model [Both] | 316 | 209 | -$1.70 | 224 | -$0.53 | -$8.75 | -$24.02 | -$15.99 |
| JUMP, sell +50% / -50% [Up] | 183 | 120 | -$10.33 | 122 | -$9.31 | -$41.40 | -$22.04 | -$39.91 |
| JUMP, sell +50% / -50% [No] | 187 | 147 | +$9.53 | 125 | +$5.05 | +$29.86 | +$29.23 | +$39.45 |
| JUMP, sell +50% / -50% [Both] | 316 | 234 | +$2.90 | 224 | -$0.98 | -$2.93 | +$9.53 | +$11.56 |
| JUMP, hold to end [Up] | 183 | 134 | -$15.12 | 122 | -$7.07 | -$57.98 | -$43.74 | -$58.72 |
| JUMP, hold to end [No] | 187 | 155 | +$4.98 | 125 | +$0.90 | +$16.49 | +$27.84 | +$20.09 |
| JUMP, hold to end [Both] | 316 | 254 | -$2.49 | 224 | +$0.43 | -$23.19 | -$11.08 | -$17.29 |
| JUMP any second, sell when bid beats model [Up] | 349 | 178 | -$19.83 | 346 | -$22.26 | -$40.49 | -$51.33 | -$95.43 |
| JUMP any second, sell when bid beats model [No] | 352 | 175 | +$9.09 | 350 | -$1.89 | +$17.16 | +$6.54 | +$15.24 |
| JUMP any second, sell when bid beats model [Both] | 501 | 278 | -$5.37 | 499 | -$9.92 | -$2.97 | -$28.11 | -$41.65 |
| stream copy: lock at 92%+ | 462 | 422 | -$6.66 | 465 | -$7.79 |  | -$33.86 | -$34.36 |
| stream copy: 92%+ or call at 1:00 | 528 | 468 | -$8.89 | 525 | -$11.98 |  | -$41.76 | -$42.71 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 89 | 81 | -$2.13 | 69 | -$3.52 |  | -$10.30 | -$11.27 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 89 | 65 | +$1.42 | 69 | -$0.26 |  | +$5.41 | +$5.97 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 89 | 76 | +$1.89 | 69 | -$0.56 |  | +$8.54 | +$8.81 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 89 | 81 | -$1.51 | 69 | -$2.92 |  | -$7.52 | -$8.19 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 89 | 77 | +$0.37 | 69 | -$0.77 |  | +$3.52 | +$1.47 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 89 | 81 | +$1.22 | 69 | -$0.65 |  | +$3.63 | +$5.03 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 89 | 81 | -$1.67 | 69 | -$3.17 |  | -$8.40 | -$9.00 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 89 | 65 | +$1.42 | 69 | -$0.26 |  | +$5.41 | +$5.97 |
| SL 5m, 3 min left, fav 90-97c, no stop | 98 | 92 | +$0.69 | 85 | +$0.88 |  | +$2.66 | +$2.57 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 97 | 69 | +$1.06 | 85 | +$1.09 |  | +$2.88 | +$3.84 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 97 | 79 | +$0.89 | 85 | +$0.95 |  | -$0.13 | +$3.23 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 97 | 89 | -$0.54 | 85 | -$0.12 |  | -$0.85 | -$3.00 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 97 | 78 | +$1.06 | 85 | +$0.53 |  | +$0.57 | +$3.88 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 97 | 84 | -$0.02 | 85 | +$0.16 |  | -$2.77 | -$1.28 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 97 | 90 | +$0.03 | 85 | +$0.18 |  | -$1.40 | -$0.84 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 97 | 69 | +$1.06 | 85 | +$1.09 |  | +$2.88 | +$3.84 |
| SL 15m, 3 min left, fav 90-97c, no stop | 24 | 23 | +$0.72 | 20 | +$0.39 |  | +$2.03 | +$2.83 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 24 | 16 | -$0.22 | 20 | -$0.22 |  | -$1.69 | -$2.17 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 24 | 18 | -$0.36 | 20 | -$0.46 |  | -$0.39 | -$2.28 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 24 | 23 | +$0.83 | 20 | +$0.50 |  | +$2.59 | +$3.39 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 24 | 16 | -$0.51 | 20 | -$0.25 |  | -$1.96 | -$3.45 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 24 | 19 | -$0.62 | 20 | -$0.44 |  | -$1.82 | -$3.94 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 24 | 23 | +$0.79 | 20 | +$0.43 |  | +$2.38 | +$3.19 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 24 | 16 | -$0.22 | 20 | -$0.22 |  | -$1.69 | -$2.17 |
| SL 15m, 5 min left, fav 90-97c, no stop | 36 | 33 | -$0.60 | 35 | -$0.68 |  | -$6.23 | -$3.98 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 35 | 22 | -$0.15 | 34 | -$0.44 |  | -$0.47 | -$1.08 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 35 | 24 | -$0.92 | 34 | -$1.08 |  | -$1.64 | -$3.29 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 35 | 31 | -$0.35 | 34 | -$0.51 |  | -$5.14 | -$2.89 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 35 | 23 | -$0.23 | 34 | -$0.77 |  | -$0.07 | -$1.48 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 35 | 29 | -$0.06 | 34 | -$0.21 |  | -$2.22 | -$1.56 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 35 | 31 | -$0.24 | 34 | -$0.51 |  | -$4.65 | -$2.31 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 35 | 22 | -$0.15 | 34 | -$0.44 |  | -$0.47 | -$1.08 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 1041 | 503 | -$93.06 |
| rest: favorite 70-90c | 572 | 407 | -$24.33 |
| rest: 3c under model | 1021 | 483 | -$99.44 |
| rest: 15m at best bid | 362 | 180 | -$21.07 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 4367 | $21016.80 | -$1486.80 | 18260 | 101c |
| pair bot: bid and 2c under | 7402 | $36317.50 | -$2527.50 | 32160 | 102c |
| pair bot: tight balance | 3596 | $18044.00 | -$1194.00 | 15900 | 103c |
| pair bot: all window, no balancing | 22957 | $99790.40 | -$9080.40 | 87820 | 95c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 6 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$8.58 | 9 | +$13.04 | 17 | -$4.46 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | +$5.05 | 65 | +$0.40 | 60 | +$4.65 | holding up |
| JUMP, sell when bid beats model [No] | +$3.99 | 65 | +$1.52 | 60 | +$2.47 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$1.25 | 31 | +$1.30 | 30 | -$0.05 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.17 | 7 | +$0.57 | 7 | +$0.59 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.09 | 45 | +$0.71 | 40 | +$0.38 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.09 | 45 | +$0.71 | 40 | +$0.38 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$0.95 | 45 | +$0.46 | 40 | +$0.49 | holding up |
| 5m, 4 min left, 60-75c, 04-08 UTC | +$0.93 | 12 | +$5.22 | 10 | -$4.28 | unproven: under 30 trades |
| 15m, 3 min left, 90-95c, BTC $50+ | +$0.91 | 4 | +$0.32 | 7 | +$0.59 | unproven: under 30 trades |
| JUMP, hold to end [No] | +$0.90 | 65 | -$4.25 | 60 | +$5.15 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, no stop | +$0.88 | 45 | +$2.26 | 40 | -$1.38 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.53 | 45 | +$0.38 | 40 | +$0.16 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.50 | 11 | -$0.18 | 9 | +$0.67 | unproven: under 30 trades |
| JUMP, hold to end [Both] | +$0.43 | 108 | -$6.59 | 116 | +$7.02 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.43 | 11 | -$0.24 | 9 | +$0.67 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, no stop | +$0.39 | 11 | -$0.28 | 9 | +$0.67 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.18 | 45 | +$1.49 | 40 | -$1.31 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$0.16 | 45 | +$0.58 | 40 | -$0.42 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$0.10 | 7 | -$0.31 | 3 | +$0.42 | unproven: under 30 trades |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.05 | 4 | +$0.57 | 4 | -$0.51 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.12 | 45 | +$1.05 | 40 | -$1.17 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | -$0.21 | 16 | -$0.24 | 18 | +$0.03 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.22 | 11 | +$0.16 | 9 | -$0.38 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.22 | 11 | +$0.16 | 9 | -$0.38 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.25 | 11 | +$0.17 | 9 | -$0.42 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$0.26 | 35 | -$0.38 | 34 | +$0.12 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$0.26 | 35 | -$0.38 | 34 | +$0.12 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.44 | 11 | +$0.28 | 9 | -$0.72 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.44 | 16 | -$0.15 | 18 | -$0.29 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.44 | 16 | -$0.15 | 18 | -$0.29 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.46 | 11 | +$0.51 | 9 | -$0.97 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.51 | 16 | -$0.39 | 18 | -$0.11 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.51 | 16 | -$0.40 | 18 | -$0.11 | losing |
| JUMP, sell when bid beats model [Both] | -$0.53 | 108 | +$0.24 | 116 | -$0.77 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.56 | 35 | -$0.21 | 34 | -$0.35 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | -$0.65 | 35 | +$0.13 | 34 | -$0.78 | losing |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.68 | 16 | +$0.03 | 19 | -$0.71 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.77 | 16 | -$0.66 | 18 | -$0.11 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | -$0.77 | 35 | -$0.37 | 34 | -$0.40 | losing |
| JUMP, sell +50% / -50% [Both] | -$0.98 | 108 | -$0.75 | 116 | -$0.23 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$1.08 | 16 | -$0.54 | 18 | -$0.54 | losing |
| JUMP any second, sell when bid beats model [No] | -$1.89 | 177 | +$0.16 | 173 | -$2.06 | losing |
| near close underdog 5m | -$2.13 | 1 | -$1.06 | 1 | -$1.07 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$2.92 | 35 | -$0.54 | 34 | -$2.37 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$3.17 | 35 | -$0.66 | 34 | -$2.51 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$3.52 | 35 | -$1.00 | 34 | -$2.52 | losing |
| 15m fade, 1 min left | -$3.68 | 4 | -$4.24 | 4 | +$0.56 | unproven: under 30 trades |
| 15m momentum, 11 min left | -$3.87 | 55 | -$7.74 | 56 | +$3.86 | losing |
| JUMP, sell when bid beats model [Up] | -$6.58 | 56 | -$3.37 | 66 | -$3.21 | losing |
| JUMP, hold to end [Up] | -$7.07 | 56 | -$6.92 | 66 | -$0.15 | losing |
| stream copy: lock at 92%+ | -$7.79 | 237 | -$1.14 | 228 | -$6.65 | losing |
| JUMP, sell +50% / -50% [Up] | -$9.31 | 56 | -$3.88 | 66 | -$5.42 | losing |
| JUMP any second, sell when bid beats model [Both] | -$9.92 | 246 | -$5.04 | 253 | -$4.88 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$10.25 | 7 | -$0.28 | 11 | -$9.97 | unproven: under 30 trades |
| stream copy: 92%+ or call at 1:00 | -$11.98 | 265 | -$5.77 | 260 | -$6.21 | losing |
| JUMP any second, sell when bid beats model [Up] | -$22.26 | 166 | -$11.04 | 180 | -$11.22 | losing |
| 5m buy the 15c dip, sell +10% | -$77.88 | 202 | -$21.08 | 210 | -$56.80 | losing |
