# Paper results

Updated 2026-12-17 19:16 UTC. 1431 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 39 | 39 | +$3.43 | 30 | +$2.49 |  | +$16.17 | +$16.17 |
| 15m, 3 min left, 90-95c, BTC $50+ | 34 | 34 | +$2.94 | 25 | +$2.01 |  | +$13.84 | +$13.84 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 29 | 28 | +$2.56 | 18 | +$1.36 |  | +$10.59 | +$11.44 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 73 | 48 | -$1.38 | 48 | -$0.78 |  | -$5.60 | -$4.12 |
| 5m underdog, 2 min left, 25-40c | 105 | 36 | +$20.02 | 61 | +$12.07 |  | +$28.70 | +$56.09 |
| 5m volatility gap 3 sigma, 4 min left | 23 | 22 | +$1.50 | 15 | +$0.76 |  | +$10.29 | +$10.29 |
| 15m momentum, 11 min left | 275 | 166 | -$11.94 | 224 | -$5.02 |  | -$7.21 | -$36.59 |
| 15m fade, 1 min left | 22 | 11 | -$2.44 | 16 | -$9.91 |  | -$9.42 | -$20.83 |
| 15m BTC-only model, 2 min left, 12c edge | 62 | 16 | -$9.97 | 43 | -$22.85 |  | -$17.12 | -$21.58 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 146 | 133 | +$8.14 | 111 | +$4.40 |  | +$34.62 | +$41.24 |
| 5m buy the 15c dip, sell +10% | 964 | 686 | -$136.17 | 822 | -$162.89 |  | -$360.30 | -$550.37 |
| JUMP, sell when bid beats model [Up] | 360 | 226 | -$23.29 | 252 | -$19.59 | -$67.28 | -$58.68 | -$93.43 |
| JUMP, sell when bid beats model [No] | 377 | 241 | +$5.02 | 260 | -$3.87 | +$15.33 | +$11.20 | +$25.49 |
| JUMP, sell when bid beats model [Both] | 626 | 404 | -$13.87 | 453 | -$16.31 | -$43.82 | -$53.72 | -$50.60 |
| JUMP, sell +50% / -50% [Up] | 360 | 241 | -$16.71 | 252 | -$20.36 | -$58.84 | -$35.77 | -$65.60 |
| JUMP, sell +50% / -50% [No] | 377 | 276 | -$0.37 | 260 | -$3.74 | +$8.02 | +$6.68 | +$4.38 |
| JUMP, sell +50% / -50% [Both] | 626 | 448 | -$11.89 | 453 | -$18.05 | -$48.08 | -$31.06 | -$52.70 |
| JUMP, hold to end [Up] | 360 | 266 | -$27.77 | 252 | -$22.72 | -$93.75 | -$81.36 | -$112.04 |
| JUMP, hold to end [No] | 378 | 306 | +$2.31 | 261 | +$0.87 | +$16.55 | +$24.31 | +$6.80 |
| JUMP, hold to end [Both] | 627 | 498 | -$14.39 | 454 | -$15.78 | -$57.93 | -$41.01 | -$67.33 |
| JUMP any second, sell when bid beats model [Up] | 705 | 363 | -$32.39 | 700 | -$44.78 | -$57.07 | -$87.18 | -$125.85 |
| JUMP any second, sell when bid beats model [No] | 704 | 338 | +$5.01 | 701 | -$13.29 | +$15.45 | +$2.98 | +$16.25 |
| JUMP any second, sell when bid beats model [Both] | 1003 | 540 | -$25.79 | 998 | -$41.26 | -$27.38 | -$79.44 | -$80.32 |
| stream copy: lock at 92%+ | 917 | 837 | -$15.48 | 917 | -$16.34 |  | -$67.39 | -$78.83 |
| stream copy: 92%+ or call at 1:00 | 1057 | 933 | -$24.40 | 1050 | -$21.67 |  | -$81.25 | -$111.45 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 191 | 177 | -$1.37 | 154 | -$2.66 |  | -$8.29 | -$7.76 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 191 | 139 | +$2.76 | 154 | +$0.87 |  | +$5.92 | +$11.17 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 191 | 162 | +$3.35 | 154 | +$0.18 |  | +$14.28 | +$15.58 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 191 | 177 | -$0.73 | 154 | -$2.03 |  | -$5.41 | -$4.59 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 191 | 166 | +$3.30 | 154 | +$1.46 |  | +$14.55 | +$15.63 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 191 | 175 | +$2.75 | 154 | +$0.56 |  | +$7.69 | +$12.25 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 191 | 177 | -$0.91 | 154 | -$2.31 |  | -$6.39 | -$5.50 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 191 | 139 | +$2.76 | 154 | +$0.87 |  | +$5.92 | +$11.17 |
| SL 5m, 3 min left, fav 90-97c, no stop | 176 | 164 | -$0.11 | 152 | +$0.59 |  | -$2.68 | -$1.91 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 175 | 120 | +$0.73 | 152 | +$1.18 |  | +$1.39 | +$3.42 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 175 | 142 | +$1.22 | 152 | +$0.66 |  | -$1.19 | +$4.11 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 175 | 161 | -$0.94 | 152 | -$0.14 |  | -$4.23 | -$5.46 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 175 | 140 | +$1.60 | 152 | +$1.48 |  | +$1.95 | +$5.79 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 175 | 151 | -$1.22 | 152 | -$0.59 |  | -$11.05 | -$8.12 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 175 | 162 | -$0.50 | 152 | +$0.06 |  | -$5.44 | -$3.94 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 175 | 120 | +$0.73 | 152 | +$1.18 |  | +$1.39 | +$3.42 |
| SL 15m, 3 min left, fav 90-97c, no stop | 51 | 50 | +$2.96 | 41 | +$2.04 |  | +$13.20 | +$14.01 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 51 | 39 | +$1.23 | 41 | +$0.95 |  | +$3.65 | +$4.72 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 51 | 43 | +$1.22 | 41 | +$0.60 |  | +$5.73 | +$5.49 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 51 | 50 | +$3.07 | 41 | +$2.15 |  | +$13.77 | +$14.57 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 51 | 41 | +$1.18 | 41 | +$0.84 |  | +$4.69 | +$4.85 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 51 | 46 | +$1.62 | 41 | +$1.22 |  | +$8.70 | +$7.24 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 51 | 50 | +$3.03 | 41 | +$2.08 |  | +$13.56 | +$14.37 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 51 | 39 | +$1.23 | 41 | +$0.95 |  | +$3.65 | +$4.72 |
| SL 15m, 5 min left, fav 90-97c, no stop | 63 | 59 | +$0.29 | 60 | +$0.05 |  | -$2.81 | +$0.34 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 62 | 38 | -$0.27 | 59 | -$0.56 |  | -$0.16 | -$1.89 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 62 | 47 | -$0.16 | 59 | -$0.64 |  | -$0.16 | +$0.28 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 62 | 56 | -$0.10 | 59 | -$0.41 |  | -$5.45 | -$1.78 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 62 | 44 | +$0.41 | 59 | -$0.36 |  | +$1.55 | +$1.48 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 62 | 53 | +$0.39 | 59 | -$0.04 |  | -$1.26 | +$0.52 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 62 | 56 | -$0.15 | 59 | -$0.54 |  | -$5.80 | -$2.04 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 62 | 38 | -$0.27 | 59 | -$0.56 |  | -$0.16 | -$1.89 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 2068 | 999 | -$214.87 |
| rest: favorite 70-90c | 1162 | 818 | -$66.88 |
| rest: 3c under model | 2026 | 957 | -$215.76 |
| rest: 15m at best bid | 716 | 357 | -$31.77 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 8748 | $42333.30 | -$3213.30 | 36530 | 101c |
| pair bot: bid and 2c under | 14657 | $72196.10 | -$5246.10 | 63580 | 102c |
| pair bot: tight balance | 7200 | $36280.30 | -$2410.30 | 31990 | 103c |
| pair bot: all window, no balancing | 46025 | $199572.30 | -$16452.30 | 177380 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 9 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$12.07 | 26 | +$8.58 | 35 | +$3.50 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$4.40 | 61 | +$1.25 | 50 | +$3.15 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.49 | 14 | +$1.17 | 16 | +$1.33 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$2.15 | 20 | +$0.50 | 21 | +$1.65 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.08 | 20 | +$0.43 | 21 | +$1.65 | holding up |
| SL 15m, 3 min left, fav 90-97c, no stop | +$2.04 | 20 | +$0.39 | 21 | +$1.65 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$2.01 | 11 | +$0.91 | 14 | +$1.11 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$1.48 | 85 | +$0.53 | 67 | +$0.95 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$1.46 | 69 | -$0.77 | 85 | +$2.23 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.36 | 8 | +$0.05 | 10 | +$1.31 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | +$1.22 | 20 | -$0.44 | 21 | +$1.65 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.18 | 85 | +$1.09 | 67 | +$0.09 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.18 | 85 | +$1.09 | 67 | +$0.09 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.95 | 20 | -$0.22 | 21 | +$1.18 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.95 | 20 | -$0.22 | 21 | +$1.18 | watch: only one half is positive |
| JUMP, hold to end [No] | +$0.87 | 125 | +$0.90 | 136 | -$0.03 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.87 | 69 | -$0.26 | 85 | +$1.13 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.87 | 69 | -$0.26 | 85 | +$1.13 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.84 | 20 | -$0.25 | 21 | +$1.09 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$0.76 | 10 | +$0.10 | 5 | +$0.66 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$0.66 | 85 | +$0.95 | 67 | -$0.29 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | +$0.60 | 20 | -$0.46 | 21 | +$1.07 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, no stop | +$0.59 | 85 | +$0.88 | 67 | -$0.29 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$0.56 | 69 | -$0.65 | 85 | +$1.21 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.18 | 69 | -$0.56 | 85 | +$0.74 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.06 | 85 | +$0.18 | 67 | -$0.11 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$0.05 | 35 | -$0.68 | 25 | +$0.72 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | -$0.04 | 34 | -$0.21 | 25 | +$0.17 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.14 | 85 | -$0.12 | 67 | -$0.02 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.36 | 34 | -$0.77 | 25 | +$0.41 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.41 | 34 | -$0.51 | 25 | +$0.09 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.54 | 34 | -$0.51 | 25 | -$0.03 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.56 | 34 | -$0.44 | 25 | -$0.12 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.56 | 34 | -$0.44 | 25 | -$0.12 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.59 | 85 | +$0.16 | 67 | -$0.75 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$0.64 | 34 | -$1.08 | 25 | +$0.44 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$0.78 | 22 | +$0.93 | 26 | -$1.71 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$2.03 | 69 | -$2.92 | 85 | +$0.89 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.31 | 69 | -$3.17 | 85 | +$0.87 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$2.66 | 69 | -$3.52 | 85 | +$0.87 | losing |
| JUMP, sell +50% / -50% [No] | -$3.74 | 125 | +$5.05 | 135 | -$8.80 | losing |
| JUMP, sell when bid beats model [No] | -$3.87 | 125 | +$3.99 | 135 | -$7.86 | losing |
| near close underdog 5m | -$4.27 | 2 | -$2.13 | 2 | -$2.14 | unproven: under 30 trades |
| 15m momentum, 11 min left | -$5.02 | 111 | -$3.87 | 113 | -$1.15 | losing |
| 15m fade, 1 min left | -$9.91 | 8 | -$3.68 | 8 | -$6.23 | unproven: under 30 trades |
| JUMP any second, sell when bid beats model [No] | -$13.29 | 349 | -$2.09 | 352 | -$11.20 | losing |
| JUMP, hold to end [Both] | -$15.78 | 224 | +$0.43 | 230 | -$16.21 | losing |
| JUMP, sell when bid beats model [Both] | -$16.31 | 224 | -$0.53 | 229 | -$15.78 | losing |
| stream copy: lock at 92%+ | -$16.34 | 464 | -$7.86 | 453 | -$8.48 | losing |
| JUMP, sell +50% / -50% [Both] | -$18.05 | 224 | -$0.98 | 229 | -$17.07 | losing |
| JUMP, sell when bid beats model [Up] | -$19.59 | 122 | -$6.58 | 130 | -$13.01 | losing |
| JUMP, sell +50% / -50% [Up] | -$20.36 | 122 | -$9.31 | 130 | -$11.05 | losing |
| stream copy: 92%+ or call at 1:00 | -$21.67 | 524 | -$12.05 | 526 | -$9.63 | losing |
| JUMP, hold to end [Up] | -$22.72 | 122 | -$7.07 | 130 | -$15.65 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$22.85 | 18 | -$10.25 | 25 | -$12.61 | losing |
| JUMP any second, sell when bid beats model [Both] | -$41.26 | 498 | -$10.11 | 500 | -$31.15 | losing |
| JUMP any second, sell when bid beats model [Up] | -$44.78 | 346 | -$22.26 | 354 | -$22.52 | losing |
| 5m buy the 15c dip, sell +10% | -$162.89 | 411 | -$76.82 | 411 | -$86.07 | losing |
