# Paper results

Updated 2026-12-15 17:03 UTC. 659 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 17 | 17 | +$1.41 | 13 | +$1.07 |  | +$6.07 | +$6.07 |
| 15m, 3 min left, 90-95c, BTC $50+ | 14 | 14 | +$1.16 | 10 | +$0.82 |  | +$4.96 | +$4.96 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 14 | 13 | +$0.75 | 8 | +$0.05 |  | +$1.55 | +$2.39 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 34 | 23 | +$0.44 | 22 | +$0.93 |  | +$10.62 | +$7.79 |
| 5m underdog, 2 min left, 25-40c | 43 | 15 | +$8.63 | 23 | +$6.24 |  | +$11.29 | +$20.71 |
| 5m volatility gap 3 sigma, 4 min left | 10 | 9 | -$0.01 | 9 | -$0.08 |  | +$2.76 | +$2.76 |
| 15m momentum, 11 min left | 127 | 81 | -$2.88 | 101 | +$0.68 |  | -$6.43 | -$18.68 |
| 15m fade, 1 min left | 12 | 7 | +$2.91 | 8 | -$3.68 |  | -$1.01 | +$0.79 |
| 15m BTC-only model, 2 min left, 12c edge | 22 | 4 | -$9.43 | 17 | -$9.18 |  | -$6.93 | -$8.97 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 72 | 65 | +$3.68 | 57 | +$2.49 |  | +$12.49 | +$18.14 |
| 5m buy the 15c dip, sell +10% | 436 | 311 | -$64.55 | 377 | -$71.39 |  | -$176.88 | -$272.81 |
| JUMP, sell when bid beats model [Up] | 171 | 106 | -$12.74 | 116 | -$5.81 | -$42.47 | -$25.14 | -$47.55 |
| JUMP, sell when bid beats model [No] | 170 | 115 | +$8.85 | 115 | +$4.29 | +$25.29 | +$18.28 | +$31.24 |
| JUMP, sell when bid beats model [Both] | 289 | 192 | -$2.59 | 208 | +$0.54 | -$10.35 | -$22.96 | -$15.85 |
| JUMP, sell +50% / -50% [Up] | 171 | 113 | -$9.84 | 116 | -$8.49 | -$39.92 | -$19.14 | -$36.40 |
| JUMP, sell +50% / -50% [No] | 170 | 133 | +$7.74 | 115 | +$4.18 | +$25.71 | +$21.15 | +$31.47 |
| JUMP, sell +50% / -50% [Both] | 289 | 215 | +$1.91 | 208 | -$1.04 | -$4.03 | +$6.50 | +$8.52 |
| JUMP, hold to end [Up] | 171 | 126 | -$13.98 | 116 | -$5.10 | -$55.45 | -$35.37 | -$52.85 |
| JUMP, hold to end [No] | 170 | 140 | +$2.77 | 115 | -$0.61 | +$13.83 | +$18.12 | +$9.41 |
| JUMP, hold to end [Both] | 289 | 233 | -$3.26 | 208 | +$0.88 | -$21.76 | -$10.97 | -$20.11 |
| JUMP any second, sell when bid beats model [Up] | 320 | 167 | -$17.48 | 317 | -$19.08 | -$32.51 | -$47.26 | -$83.52 |
| JUMP any second, sell when bid beats model [No] | 317 | 158 | +$7.79 | 316 | -$1.53 | +$16.74 | +$6.08 | +$16.15 |
| JUMP any second, sell when bid beats model [Both] | 457 | 256 | -$4.48 | 455 | -$7.98 | +$1.02 | -$19.72 | -$28.75 |
| stream copy: lock at 92%+ | 421 | 386 | -$4.63 | 425 | -$5.50 |  | -$22.70 | -$23.85 |
| stream copy: 92%+ or call at 1:00 | 482 | 427 | -$8.29 | 481 | -$10.19 |  | -$34.15 | -$38.80 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 79 | 72 | -$1.76 | 61 | -$2.99 |  | -$8.31 | -$9.40 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 79 | 60 | +$1.79 | 61 | +$0.01 |  | +$6.28 | +$7.24 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 79 | 67 | +$1.48 | 61 | -$0.70 |  | +$7.13 | +$6.80 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 79 | 72 | -$1.15 | 61 | -$2.38 |  | -$5.52 | -$6.32 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 79 | 68 | +$0.04 | 61 | -$0.95 |  | +$2.07 | -$0.10 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 79 | 72 | +$1.29 | 61 | -$0.29 |  | +$4.11 | +$5.38 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 79 | 72 | -$1.31 | 61 | -$2.63 |  | -$6.41 | -$7.13 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 79 | 60 | +$1.79 | 61 | +$0.01 |  | +$6.28 | +$7.24 |
| SL 5m, 3 min left, fav 90-97c, no stop | 91 | 87 | +$2.11 | 79 | +$2.35 |  | +$7.50 | +$9.79 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 90 | 67 | +$1.49 | 79 | +$1.32 |  | +$3.56 | +$5.68 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 90 | 74 | +$1.04 | 79 | +$1.28 |  | +$1.45 | +$4.17 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 90 | 84 | +$0.87 | 79 | +$1.35 |  | +$3.99 | +$4.22 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 90 | 74 | +$0.98 | 79 | +$0.64 |  | +$0.78 | +$3.74 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 90 | 79 | +$0.63 | 79 | +$1.01 |  | -$0.21 | +$2.11 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 90 | 85 | +$1.44 | 79 | +$1.65 |  | +$3.44 | +$6.37 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 90 | 67 | +$1.49 | 79 | +$1.32 |  | +$3.56 | +$5.68 |
| SL 15m, 3 min left, fav 90-97c, no stop | 23 | 22 | +$0.62 | 19 | +$0.30 |  | +$1.54 | +$2.35 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 23 | 15 | -$0.31 | 19 | -$0.32 |  | -$1.79 | -$2.56 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 23 | 17 | -$0.45 | 19 | -$0.56 |  | -$0.49 | -$2.67 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 23 | 22 | +$0.74 | 19 | +$0.40 |  | +$2.10 | +$2.91 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 23 | 15 | -$0.61 | 19 | -$0.34 |  | -$2.05 | -$3.84 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 23 | 18 | -$0.71 | 19 | -$0.53 |  | -$1.92 | -$4.33 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 23 | 22 | +$0.70 | 19 | +$0.34 |  | +$1.90 | +$2.70 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 23 | 15 | -$0.31 | 19 | -$0.32 |  | -$1.79 | -$2.56 |
| SL 15m, 5 min left, fav 90-97c, no stop | 32 | 29 | -$0.81 | 31 | -$0.91 |  | -$7.12 | -$5.07 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 31 | 19 | -$0.20 | 30 | -$0.49 |  | -$0.36 | -$1.25 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 31 | 21 | -$0.87 | 30 | -$1.09 |  | -$1.03 | -$3.01 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 31 | 27 | -$0.57 | 30 | -$0.74 |  | -$6.03 | -$3.97 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 31 | 20 | -$0.27 | 30 | -$0.81 |  | +$0.11 | -$1.54 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 31 | 26 | +$0.07 | 30 | -$0.04 |  | -$1.24 | -$0.90 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 31 | 27 | -$0.45 | 30 | -$0.74 |  | -$5.54 | -$3.40 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 31 | 19 | -$0.20 | 30 | -$0.49 |  | -$0.36 | -$1.25 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 946 | 456 | -$95.45 |
| rest: favorite 70-90c | 521 | 373 | -$18.83 |
| rest: 3c under model | 929 | 439 | -$96.11 |
| rest: 15m at best bid | 330 | 164 | -$20.63 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 3971 | $19053.40 | -$1283.40 | 16570 | 101c |
| pair bot: bid and 2c under | 6710 | $32878.90 | -$2298.90 | 29130 | 102c |
| pair bot: tight balance | 3263 | $16353.10 | -$1083.10 | 14410 | 103c |
| pair bot: all window, no balancing | 20812 | $90326.40 | -$8306.40 | 79630 | 95c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 11 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$6.24 | 9 | +$13.04 | 14 | -$6.80 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | +$4.29 | 54 | +$0.83 | 61 | +$3.46 | holding up |
| JUMP, sell +50% / -50% [No] | +$4.18 | 54 | +$0.06 | 61 | +$4.13 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$2.49 | 26 | +$0.67 | 31 | +$1.83 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$2.35 | 42 | +$2.03 | 37 | +$0.32 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.65 | 42 | +$1.26 | 37 | +$0.39 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.35 | 42 | +$0.81 | 37 | +$0.54 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.32 | 42 | +$0.47 | 37 | +$0.84 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.32 | 42 | +$0.47 | 37 | +$0.84 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$1.28 | 42 | +$0.23 | 37 | +$1.06 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.07 | 6 | +$0.50 | 7 | +$0.57 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$1.01 | 42 | +$0.35 | 37 | +$0.66 | holding up |
| 5m, 4 min left, 60-75c, 04-08 UTC | +$0.93 | 12 | +$5.22 | 10 | -$4.28 | unproven: under 30 trades |
| JUMP, hold to end [Both] | +$0.88 | 93 | -$4.31 | 115 | +$5.19 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $50+ | +$0.82 | 3 | +$0.24 | 7 | +$0.57 | unproven: under 30 trades |
| 15m momentum, 11 min left | +$0.68 | 52 | -$5.74 | 49 | +$6.42 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.64 | 42 | +$0.14 | 37 | +$0.50 | holding up |
| JUMP, sell when bid beats model [Both] | +$0.54 | 93 | +$1.14 | 115 | -$0.59 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.40 | 9 | +$0.65 | 10 | -$0.25 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.34 | 9 | +$0.65 | 10 | -$0.31 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, no stop | +$0.30 | 9 | +$0.65 | 10 | -$0.35 | unproven: under 30 trades |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.05 | 4 | +$0.57 | 4 | -$0.51 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.01 | 33 | -$0.49 | 28 | +$0.49 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.01 | 33 | -$0.49 | 28 | +$0.49 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | -$0.04 | 16 | -$0.24 | 14 | +$0.20 | losing |
| 5m volatility gap 3 sigma, 4 min left | -$0.08 | 5 | -$0.57 | 4 | +$0.49 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | -$0.29 | 33 | +$0.02 | 28 | -$0.31 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.32 | 9 | +$0.22 | 10 | -$0.54 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.32 | 9 | +$0.22 | 10 | -$0.54 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.34 | 9 | +$0.29 | 10 | -$0.63 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.49 | 16 | -$0.15 | 14 | -$0.34 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.49 | 16 | -$0.15 | 14 | -$0.34 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.53 | 9 | +$0.65 | 10 | -$1.18 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.56 | 9 | +$0.65 | 10 | -$1.21 | unproven: under 30 trades |
| JUMP, hold to end [No] | -$0.61 | 54 | -$3.74 | 61 | +$3.12 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.70 | 33 | -$0.32 | 28 | -$0.38 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.74 | 16 | -$0.39 | 14 | -$0.34 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.74 | 16 | -$0.40 | 14 | -$0.34 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.81 | 16 | -$0.66 | 14 | -$0.15 | losing |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.91 | 16 | +$0.03 | 15 | -$0.94 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | -$0.95 | 33 | -$0.48 | 28 | -$0.47 | losing |
| JUMP, sell +50% / -50% [Both] | -$1.04 | 93 | +$0.94 | 115 | -$1.98 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$1.09 | 16 | -$0.54 | 14 | -$0.55 | losing |
| JUMP any second, sell when bid beats model [No] | -$1.53 | 159 | -$0.81 | 157 | -$0.73 | losing |
| near close underdog 5m | -$2.13 | 1 | -$1.06 | 1 | -$1.07 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$2.38 | 33 | -$0.65 | 28 | -$1.73 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.63 | 33 | -$0.77 | 28 | -$1.87 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$2.99 | 33 | -$1.11 | 28 | -$1.88 | losing |
| 15m fade, 1 min left | -$3.68 | 3 | -$3.17 | 5 | -$0.51 | unproven: under 30 trades |
| JUMP, hold to end [Up] | -$5.10 | 50 | -$4.15 | 66 | -$0.94 | losing |
| stream copy: lock at 92%+ | -$5.50 | 220 | -$2.42 | 205 | -$3.08 | losing |
| JUMP, sell when bid beats model [Up] | -$5.81 | 50 | -$1.29 | 66 | -$4.51 | losing |
| JUMP any second, sell when bid beats model [Both] | -$7.98 | 226 | -$2.57 | 229 | -$5.41 | losing |
| JUMP, sell +50% / -50% [Up] | -$8.49 | 50 | -$1.34 | 66 | -$7.15 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$9.18 | 6 | +$0.79 | 11 | -$9.97 | unproven: under 30 trades |
| stream copy: 92%+ or call at 1:00 | -$10.19 | 243 | -$3.57 | 238 | -$6.63 | losing |
| JUMP any second, sell when bid beats model [Up] | -$19.08 | 152 | -$8.92 | 165 | -$10.16 | losing |
| 5m buy the 15c dip, sell +10% | -$71.39 | 186 | -$19.52 | 191 | -$51.88 | losing |
