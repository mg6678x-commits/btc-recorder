# Paper results

Updated 2026-12-17 15:15 UTC. 1365 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 38 | 38 | +$3.38 | 29 | +$2.44 |  | +$15.91 | +$15.91 |
| 15m, 3 min left, 90-95c, BTC $50+ | 33 | 33 | +$2.89 | 24 | +$1.97 |  | +$13.58 | +$13.58 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 29 | 28 | +$2.56 | 18 | +$1.36 |  | +$10.59 | +$11.44 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 73 | 48 | -$1.38 | 48 | -$0.78 |  | -$5.60 | -$4.12 |
| 5m underdog, 2 min left, 25-40c | 100 | 33 | +$15.08 | 58 | +$11.38 |  | +$25.79 | +$53.19 |
| 5m volatility gap 3 sigma, 4 min left | 21 | 20 | +$1.36 | 14 | +$0.69 |  | +$9.61 | +$9.61 |
| 15m momentum, 11 min left | 259 | 157 | -$10.27 | 209 | -$2.82 |  | -$1.22 | -$24.88 |
| 15m fade, 1 min left | 22 | 11 | -$2.44 | 16 | -$9.91 |  | -$9.42 | -$20.83 |
| 15m BTC-only model, 2 min left, 12c edge | 59 | 15 | -$8.25 | 41 | -$21.96 |  | -$11.35 | -$14.40 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 142 | 129 | +$7.79 | 109 | +$4.23 |  | +$33.14 | +$39.47 |
| 5m buy the 15c dip, sell +10% | 918 | 650 | -$131.94 | 787 | -$158.87 |  | -$345.27 | -$530.27 |
| JUMP, sell when bid beats model [Up] | 346 | 218 | -$22.82 | 241 | -$18.59 | -$69.56 | -$55.18 | -$89.72 |
| JUMP, sell when bid beats model [No] | 356 | 227 | +$5.65 | 247 | -$2.73 | +$17.77 | +$12.32 | +$28.95 |
| JUMP, sell when bid beats model [Both] | 597 | 386 | -$11.93 | 433 | -$14.33 | -$37.98 | -$48.96 | -$40.71 |
| JUMP, sell +50% / -50% [Up] | 346 | 231 | -$17.53 | 241 | -$20.64 | -$63.32 | -$35.93 | -$68.77 |
| JUMP, sell +50% / -50% [No] | 356 | 262 | +$1.03 | 247 | -$2.46 | +$11.98 | +$10.17 | +$11.38 |
| JUMP, sell +50% / -50% [Both] | 597 | 428 | -$11.10 | 433 | -$17.19 | -$43.75 | -$28.75 | -$48.57 |
| JUMP, hold to end [Up] | 346 | 255 | -$27.98 | 241 | -$21.78 | -$97.72 | -$82.32 | -$112.45 |
| JUMP, hold to end [No] | 357 | 290 | +$4.06 | 248 | +$2.10 | +$20.08 | +$30.06 | +$15.54 |
| JUMP, hold to end [Both] | 598 | 475 | -$13.37 | 434 | -$13.89 | -$54.68 | -$42.79 | -$64.40 |
| JUMP any second, sell when bid beats model [Up] | 671 | 345 | -$32.10 | 666 | -$43.28 | -$57.27 | -$86.24 | -$120.70 |
| JUMP any second, sell when bid beats model [No] | 672 | 321 | +$3.56 | 669 | -$13.21 | +$13.18 | +$2.38 | +$16.22 |
| JUMP any second, sell when bid beats model [Both] | 956 | 515 | -$24.40 | 951 | -$37.35 | -$26.87 | -$72.37 | -$70.02 |
| stream copy: lock at 92%+ | 875 | 800 | -$13.42 | 875 | -$14.26 |  | -$61.30 | -$69.96 |
| stream copy: 92%+ or call at 1:00 | 1008 | 891 | -$21.95 | 1001 | -$18.80 |  | -$75.56 | -$101.37 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 184 | 170 | -$1.95 | 148 | -$3.22 |  | -$11.01 | -$10.68 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 184 | 133 | +$2.36 | 148 | +$0.30 |  | +$5.16 | +$9.27 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 184 | 155 | +$2.77 | 148 | -$0.39 |  | +$11.56 | +$12.67 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 184 | 170 | -$1.31 | 148 | -$2.60 |  | -$8.13 | -$7.50 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 184 | 159 | +$2.72 | 148 | +$0.89 |  | +$11.83 | +$12.72 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 184 | 168 | +$2.17 | 148 | -$0.00 |  | +$4.97 | +$9.34 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 184 | 170 | -$1.49 | 148 | -$2.87 |  | -$9.11 | -$8.41 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 184 | 133 | +$2.36 | 148 | +$0.30 |  | +$5.16 | +$9.27 |
| SL 5m, 3 min left, fav 90-97c, no stop | 172 | 160 | -$0.36 | 149 | +$0.39 |  | -$3.94 | -$3.17 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 171 | 116 | +$0.48 | 149 | +$0.98 |  | +$0.71 | +$2.20 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 171 | 138 | +$0.97 | 149 | +$0.46 |  | -$2.45 | +$2.85 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 171 | 157 | -$1.19 | 149 | -$0.34 |  | -$5.49 | -$6.72 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 171 | 136 | +$1.35 | 149 | +$1.28 |  | +$0.68 | +$4.53 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 171 | 147 | -$1.48 | 149 | -$0.80 |  | -$12.31 | -$9.38 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 171 | 158 | -$0.76 | 149 | -$0.14 |  | -$6.70 | -$5.21 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 171 | 116 | +$0.48 | 149 | +$0.98 |  | +$0.71 | +$2.20 |
| SL 15m, 3 min left, fav 90-97c, no stop | 49 | 48 | +$2.86 | 39 | +$1.93 |  | +$12.74 | +$13.55 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 49 | 37 | +$1.13 | 39 | +$0.84 |  | +$3.19 | +$4.26 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 49 | 41 | +$1.13 | 39 | +$0.50 |  | +$5.27 | +$5.02 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 49 | 48 | +$2.98 | 39 | +$2.04 |  | +$13.30 | +$14.11 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 49 | 39 | +$1.09 | 39 | +$0.73 |  | +$4.23 | +$4.39 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 49 | 44 | +$1.53 | 39 | +$1.11 |  | +$8.24 | +$6.78 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 49 | 48 | +$2.94 | 39 | +$1.97 |  | +$13.10 | +$13.90 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 49 | 37 | +$1.13 | 39 | +$0.84 |  | +$3.19 | +$4.26 |
| SL 15m, 5 min left, fav 90-97c, no stop | 61 | 57 | +$0.15 | 58 | -$0.09 |  | -$3.50 | -$0.34 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 60 | 37 | -$0.25 | 57 | -$0.50 |  | -$0.04 | -$1.77 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 60 | 46 | -$0.00 | 57 | -$0.44 |  | +$0.65 | +$1.10 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 60 | 54 | -$0.24 | 57 | -$0.56 |  | -$6.14 | -$2.46 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 60 | 43 | +$0.49 | 57 | -$0.26 |  | +$1.93 | +$1.87 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 60 | 52 | +$0.57 | 57 | +$0.15 |  | -$0.34 | +$1.44 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 60 | 54 | -$0.29 | 57 | -$0.68 |  | -$6.48 | -$2.72 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 60 | 37 | -$0.25 | 57 | -$0.50 |  | -$0.04 | -$1.77 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 1974 | 954 | -$204.16 |
| rest: favorite 70-90c | 1104 | 779 | -$60.84 |
| rest: 3c under model | 1937 | 917 | -$205.67 |
| rest: 15m at best bid | 682 | 340 | -$28.94 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 8352 | $40402.10 | -$3002.10 | 34900 | 101c |
| pair bot: bid and 2c under | 13995 | $68920.90 | -$5000.90 | 60700 | 102c |
| pair bot: tight balance | 6877 | $34653.90 | -$2303.90 | 30560 | 103c |
| pair bot: all window, no balancing | 43868 | $190199.00 | -$16029.00 | 168700 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 8 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$11.38 | 24 | +$7.90 | 34 | +$3.49 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$4.23 | 58 | +$2.60 | 51 | +$1.64 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.44 | 13 | +$1.07 | 16 | +$1.37 | unproven: under 30 trades |
| JUMP, hold to end [No] | +$2.10 | 119 | +$0.09 | 129 | +$2.01 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$2.04 | 19 | +$0.40 | 20 | +$1.64 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.97 | 19 | +$0.34 | 20 | +$1.64 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$1.97 | 10 | +$0.82 | 14 | +$1.15 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, no stop | +$1.93 | 19 | +$0.30 | 20 | +$1.64 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.36 | 8 | +$0.05 | 10 | +$1.31 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$1.28 | 81 | +$0.65 | 68 | +$0.63 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | +$1.11 | 19 | -$0.53 | 20 | +$1.64 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.98 | 81 | +$1.26 | 68 | -$0.28 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.98 | 81 | +$1.26 | 68 | -$0.28 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$0.89 | 65 | -$0.59 | 83 | +$1.48 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.84 | 19 | -$0.32 | 20 | +$1.16 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.84 | 19 | -$0.32 | 20 | +$1.16 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.73 | 19 | -$0.34 | 20 | +$1.07 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$0.69 | 9 | -$0.08 | 5 | +$0.77 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -20c | +$0.50 | 19 | -$0.56 | 20 | +$1.05 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$0.46 | 81 | +$1.50 | 68 | -$1.04 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, no stop | +$0.39 | 81 | +$2.57 | 68 | -$2.18 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.30 | 65 | -$0.17 | 83 | +$0.47 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.30 | 65 | -$0.17 | 83 | +$0.47 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$0.15 | 31 | +$0.05 | 26 | +$0.09 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | -$0.00 | 65 | +$0.07 | 83 | -$0.08 | losing |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.09 | 32 | -$0.81 | 26 | +$0.72 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.14 | 81 | +$1.87 | 68 | -$2.01 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.26 | 31 | -$0.72 | 26 | +$0.46 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.34 | 81 | +$1.57 | 68 | -$1.91 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.39 | 65 | -$0.34 | 83 | -$0.05 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$0.44 | 31 | -$0.99 | 26 | +$0.55 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.50 | 31 | -$0.40 | 26 | -$0.10 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.50 | 31 | -$0.40 | 26 | -$0.10 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.56 | 31 | -$0.64 | 26 | +$0.09 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.68 | 31 | -$0.65 | 26 | -$0.04 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$0.78 | 22 | +$0.93 | 26 | -$1.71 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.80 | 81 | +$1.23 | 68 | -$2.03 | losing |
| JUMP, sell +50% / -50% [No] | -$2.46 | 119 | +$4.89 | 128 | -$7.35 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$2.60 | 65 | -$2.02 | 83 | -$0.58 | losing |
| JUMP, sell when bid beats model [No] | -$2.73 | 119 | +$5.00 | 128 | -$7.73 | losing |
| 15m momentum, 11 min left | -$2.82 | 105 | -$3.47 | 104 | +$0.65 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.87 | 65 | -$2.27 | 83 | -$0.60 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$3.22 | 65 | -$2.62 | 83 | -$0.60 | losing |
| near close underdog 5m | -$4.27 | 2 | -$2.13 | 2 | -$2.14 | unproven: under 30 trades |
| 15m fade, 1 min left | -$9.91 | 8 | -$3.68 | 8 | -$6.23 | unproven: under 30 trades |
| JUMP any second, sell when bid beats model [No] | -$13.21 | 333 | -$1.02 | 336 | -$12.19 | losing |
| JUMP, hold to end [Both] | -$13.89 | 217 | +$0.63 | 217 | -$14.52 | losing |
| stream copy: lock at 92%+ | -$14.26 | 444 | -$6.24 | 431 | -$8.02 | losing |
| JUMP, sell when bid beats model [Both] | -$14.33 | 217 | +$1.30 | 216 | -$15.63 | losing |
| JUMP, sell +50% / -50% [Both] | -$17.19 | 217 | -$0.41 | 216 | -$16.78 | losing |
| JUMP, sell when bid beats model [Up] | -$18.59 | 121 | -$5.76 | 120 | -$12.84 | losing |
| stream copy: 92%+ or call at 1:00 | -$18.80 | 503 | -$10.66 | 498 | -$8.14 | losing |
| JUMP, sell +50% / -50% [Up] | -$20.64 | 121 | -$8.58 | 120 | -$12.06 | losing |
| JUMP, hold to end [Up] | -$21.78 | 121 | -$6.05 | 120 | -$15.72 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$21.96 | 18 | -$10.25 | 23 | -$11.72 | losing |
| JUMP any second, sell when bid beats model [Both] | -$37.35 | 478 | -$9.66 | 473 | -$27.69 | losing |
| JUMP any second, sell when bid beats model [Up] | -$43.28 | 333 | -$23.47 | 333 | -$19.82 | losing |
| 5m buy the 15c dip, sell +10% | -$158.87 | 394 | -$74.70 | 393 | -$84.17 | losing |
