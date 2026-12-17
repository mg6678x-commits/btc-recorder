# Paper results

Updated 2026-12-17 21:16 UTC. 1463 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 40 | 40 | +$3.52 | 31 | +$2.58 |  | +$16.59 | +$16.59 |
| 15m, 3 min left, 90-95c, BTC $50+ | 35 | 35 | +$3.03 | 26 | +$2.11 |  | +$14.26 | +$14.26 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 29 | 28 | +$2.56 | 18 | +$1.36 |  | +$10.59 | +$11.44 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 73 | 48 | -$1.38 | 48 | -$0.78 |  | -$5.60 | -$4.12 |
| 5m underdog, 2 min left, 25-40c | 108 | 36 | +$16.97 | 63 | +$9.97 |  | +$24.64 | +$52.04 |
| 5m volatility gap 3 sigma, 4 min left | 24 | 23 | +$1.58 | 16 | +$0.84 |  | +$10.72 | +$10.72 |
| 15m momentum, 11 min left | 281 | 169 | -$12.05 | 228 | -$4.79 |  | -$9.74 | -$40.04 |
| 15m fade, 1 min left | 23 | 12 | -$2.35 | 17 | -$9.83 |  | -$9.22 | -$20.64 |
| 15m BTC-only model, 2 min left, 12c edge | 62 | 16 | -$9.97 | 43 | -$22.85 |  | -$17.12 | -$21.58 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 148 | 135 | +$8.32 | 113 | +$4.57 |  | +$35.53 | +$42.15 |
| 5m buy the 15c dip, sell +10% | 986 | 702 | -$139.67 | 842 | -$168.06 |  | -$377.08 | -$568.84 |
| JUMP, sell when bid beats model [Up] | 370 | 232 | -$24.01 | 262 | -$19.95 | -$68.97 | -$62.05 | -$97.18 |
| JUMP, sell when bid beats model [No] | 386 | 248 | +$6.82 | 266 | -$3.21 | +$19.87 | +$14.84 | +$33.42 |
| JUMP, sell when bid beats model [Both] | 642 | 416 | -$11.91 | 466 | -$15.14 | -$40.06 | -$51.08 | -$42.02 |
| JUMP, sell +50% / -50% [Up] | 370 | 248 | -$16.24 | 262 | -$20.06 | -$59.49 | -$33.66 | -$63.01 |
| JUMP, sell +50% / -50% [No] | 386 | 283 | -$0.10 | 266 | -$4.13 | +$6.97 | +$6.18 | +$5.09 |
| JUMP, sell +50% / -50% [Both] | 642 | 460 | -$11.14 | 466 | -$17.90 | -$48.55 | -$32.23 | -$50.08 |
| JUMP, hold to end [Up] | 370 | 273 | -$29.12 | 262 | -$23.53 | -$96.46 | -$88.46 | -$119.37 |
| JUMP, hold to end [No] | 387 | 314 | +$3.86 | 267 | +$1.30 | +$21.46 | +$30.05 | +$14.48 |
| JUMP, hold to end [Both] | 643 | 512 | -$12.27 | 467 | -$14.44 | -$52.17 | -$34.99 | -$57.47 |
| JUMP any second, sell when bid beats model [Up] | 720 | 369 | -$34.05 | 715 | -$47.48 | -$59.14 | -$90.76 | -$130.80 |
| JUMP any second, sell when bid beats model [No] | 722 | 346 | +$4.77 | 719 | -$13.43 | +$15.33 | +$2.11 | +$15.55 |
| JUMP any second, sell when bid beats model [Both] | 1025 | 552 | -$25.76 | 1020 | -$42.17 | -$27.51 | -$81.42 | -$83.00 |
| stream copy: lock at 92%+ | 934 | 851 | -$17.41 | 933 | -$18.38 |  | -$69.95 | -$86.01 |
| stream copy: 92%+ or call at 1:00 | 1081 | 953 | -$25.46 | 1073 | -$22.40 |  | -$84.14 | -$117.35 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 195 | 180 | -$2.20 | 158 | -$3.47 |  | -$12.47 | -$11.94 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 195 | 141 | +$2.65 | 158 | +$0.78 |  | +$5.45 | +$10.55 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 195 | 165 | +$3.18 | 158 | -$0.01 |  | +$13.45 | +$14.74 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 195 | 180 | -$1.57 | 158 | -$2.84 |  | -$9.59 | -$8.76 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 195 | 169 | +$3.05 | 158 | +$1.21 |  | +$13.28 | +$14.36 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 195 | 178 | +$2.32 | 158 | -$0.05 |  | +$5.55 | +$10.12 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 195 | 180 | -$1.75 | 158 | -$3.12 |  | -$10.57 | -$9.67 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 195 | 141 | +$2.65 | 158 | +$0.78 |  | +$5.45 | +$10.55 |
| SL 5m, 3 min left, fav 90-97c, no stop | 180 | 168 | +$0.22 | 156 | +$0.90 |  | -$1.01 | -$0.24 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 179 | 123 | +$0.90 | 156 | +$1.31 |  | +$1.32 | +$4.17 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 179 | 145 | +$1.28 | 156 | +$0.76 |  | -$1.83 | +$4.28 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 179 | 165 | -$0.61 | 156 | +$0.17 |  | -$2.56 | -$3.79 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 179 | 143 | +$1.77 | 156 | +$1.57 |  | +$1.83 | +$6.49 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 179 | 154 | -$1.54 | 156 | -$0.74 |  | -$13.57 | -$9.83 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 179 | 166 | -$0.17 | 156 | +$0.37 |  | -$3.77 | -$2.28 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 179 | 123 | +$0.90 | 156 | +$1.31 |  | +$1.32 | +$4.17 |
| SL 15m, 3 min left, fav 90-97c, no stop | 53 | 52 | +$3.15 | 43 | +$2.23 |  | +$14.18 | +$14.98 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 53 | 40 | +$1.21 | 43 | +$0.91 |  | +$3.57 | +$4.65 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 53 | 45 | +$1.42 | 43 | +$0.79 |  | +$6.70 | +$6.46 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 53 | 52 | +$3.26 | 43 | +$2.33 |  | +$14.74 | +$15.54 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 53 | 42 | +$1.16 | 43 | +$0.80 |  | +$4.61 | +$4.78 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 53 | 48 | +$1.81 | 43 | +$1.40 |  | +$9.67 | +$8.21 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 53 | 52 | +$3.22 | 43 | +$2.27 |  | +$14.53 | +$15.34 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 53 | 40 | +$1.21 | 43 | +$0.91 |  | +$3.57 | +$4.65 |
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
| rest: at best bid | 2114 | 1021 | -$218.93 |
| rest: favorite 70-90c | 1186 | 835 | -$67.90 |
| rest: 3c under model | 2072 | 979 | -$221.33 |
| rest: 15m at best bid | 732 | 365 | -$32.00 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 8951 | $43348.80 | -$3248.80 | 37400 | 101c |
| pair bot: bid and 2c under | 14995 | $73912.60 | -$5322.60 | 65050 | 102c |
| pair bot: tight balance | 7371 | $37135.90 | -$2435.90 | 32760 | 103c |
| pair bot: all window, no balancing | 47096 | $204326.30 | -$16706.30 | 181670 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 11 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$9.97 | 26 | +$8.58 | 37 | +$1.39 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$4.57 | 63 | +$0.67 | 50 | +$3.90 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.58 | 14 | +$1.17 | 17 | +$1.42 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$2.33 | 20 | +$0.50 | 23 | +$1.84 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.27 | 20 | +$0.43 | 23 | +$1.84 | holding up |
| SL 15m, 3 min left, fav 90-97c, no stop | +$2.23 | 20 | +$0.39 | 23 | +$1.84 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$2.11 | 11 | +$0.91 | 15 | +$1.20 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$1.57 | 85 | +$0.53 | 71 | +$1.04 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | +$1.40 | 20 | -$0.44 | 23 | +$1.84 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.36 | 8 | +$0.05 | 10 | +$1.31 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.31 | 85 | +$1.09 | 71 | +$0.22 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.31 | 85 | +$1.09 | 71 | +$0.22 | holding up |
| JUMP, hold to end [No] | +$1.30 | 131 | +$2.15 | 136 | -$0.85 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$1.21 | 70 | -$0.73 | 88 | +$1.94 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.91 | 20 | -$0.22 | 23 | +$1.13 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.91 | 20 | -$0.22 | 23 | +$1.13 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, no stop | +$0.90 | 85 | +$0.88 | 71 | +$0.02 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$0.84 | 10 | +$0.10 | 6 | +$0.74 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.80 | 20 | -$0.25 | 23 | +$1.04 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | +$0.79 | 20 | -$0.46 | 23 | +$1.25 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.78 | 70 | -$0.22 | 88 | +$1.00 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.78 | 70 | -$0.22 | 88 | +$1.00 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$0.76 | 85 | +$0.95 | 71 | -$0.20 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.37 | 85 | +$0.18 | 71 | +$0.19 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.17 | 85 | -$0.12 | 71 | +$0.29 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$0.05 | 35 | -$0.68 | 25 | +$0.72 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.01 | 70 | -$0.52 | 88 | +$0.51 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | -$0.04 | 34 | -$0.21 | 25 | +$0.17 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | -$0.05 | 70 | -$0.61 | 88 | +$0.56 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.36 | 34 | -$0.77 | 25 | +$0.41 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.41 | 34 | -$0.51 | 25 | +$0.09 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.54 | 34 | -$0.51 | 25 | -$0.03 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.56 | 34 | -$0.44 | 25 | -$0.12 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.56 | 34 | -$0.44 | 25 | -$0.12 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$0.64 | 34 | -$1.08 | 25 | +$0.44 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.74 | 85 | +$0.16 | 71 | -$0.90 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$0.78 | 22 | +$0.93 | 26 | -$1.71 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$2.84 | 70 | -$2.88 | 88 | +$0.03 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$3.12 | 70 | -$3.13 | 88 | +$0.01 | losing |
| JUMP, sell when bid beats model [No] | -$3.21 | 131 | +$4.26 | 135 | -$7.46 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$3.47 | 70 | -$3.48 | 88 | +$0.01 | losing |
| JUMP, sell +50% / -50% [No] | -$4.13 | 131 | +$3.92 | 135 | -$8.05 | losing |
| near close underdog 5m | -$4.27 | 2 | -$2.13 | 2 | -$2.14 | unproven: under 30 trades |
| 15m momentum, 11 min left | -$4.79 | 114 | -$1.22 | 114 | -$3.56 | losing |
| 15m fade, 1 min left | -$9.83 | 8 | -$3.68 | 9 | -$6.15 | unproven: under 30 trades |
| JUMP any second, sell when bid beats model [No] | -$13.43 | 358 | -$2.82 | 361 | -$10.61 | losing |
| JUMP, hold to end [Both] | -$14.44 | 231 | +$2.50 | 236 | -$16.94 | losing |
| JUMP, sell when bid beats model [Both] | -$15.14 | 231 | +$0.56 | 235 | -$15.70 | losing |
| JUMP, sell +50% / -50% [Both] | -$17.90 | 231 | -$1.69 | 235 | -$16.21 | losing |
| stream copy: lock at 92%+ | -$18.38 | 472 | -$8.04 | 461 | -$10.34 | losing |
| JUMP, sell when bid beats model [Up] | -$19.95 | 123 | -$5.76 | 139 | -$14.20 | losing |
| JUMP, sell +50% / -50% [Up] | -$20.06 | 123 | -$8.88 | 139 | -$11.18 | losing |
| stream copy: 92%+ or call at 1:00 | -$22.40 | 535 | -$14.21 | 538 | -$8.19 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$22.85 | 19 | -$11.31 | 24 | -$11.54 | losing |
| JUMP, hold to end [Up] | -$23.53 | 123 | -$6.25 | 139 | -$17.29 | losing |
| JUMP any second, sell when bid beats model [Both] | -$42.17 | 508 | -$11.30 | 512 | -$30.88 | losing |
| JUMP any second, sell when bid beats model [Up] | -$47.48 | 352 | -$22.50 | 363 | -$24.98 | losing |
| 5m buy the 15c dip, sell +10% | -$168.06 | 420 | -$79.11 | 422 | -$88.94 | losing |
