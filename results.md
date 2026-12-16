# Paper results

Updated 2026-12-16 15:09 UTC. 1012 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 3 | 0 | -$3.06 | 3 | -$3.20 |  | -$3.06 | -$3.06 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 31 | 31 | +$2.73 | 25 | +$2.15 |  | +$12.69 | +$12.69 |
| 15m, 3 min left, 90-95c, BTC $50+ | 26 | 26 | +$2.25 | 20 | +$1.67 |  | +$10.36 | +$10.36 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 18 | 17 | +$1.34 | 11 | +$0.60 |  | +$4.50 | +$5.35 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 54 | 35 | -$1.67 | 36 | -$2.51 |  | +$1.50 | -$3.43 |
| 5m underdog, 2 min left, 25-40c | 71 | 27 | +$18.80 | 40 | +$9.55 |  | +$21.84 | +$53.30 |
| 5m volatility gap 3 sigma, 4 min left | 14 | 13 | +$0.51 | 11 | +$0.22 |  | +$5.37 | +$5.37 |
| 15m momentum, 11 min left | 194 | 125 | +$6.66 | 156 | +$10.43 |  | +$30.32 | +$24.06 |
| 15m fade, 1 min left | 15 | 9 | +$1.97 | 10 | -$4.72 |  | -$2.97 | -$3.98 |
| 15m BTC-only model, 2 min left, 12c edge | 37 | 7 | -$15.38 | 27 | -$10.70 |  | -$14.92 | -$16.96 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 102 | 92 | +$5.17 | 81 | +$3.09 |  | +$23.38 | +$26.80 |
| 5m buy the 15c dip, sell +10% | 680 | 484 | -$100.02 | 588 | -$123.79 |  | -$272.73 | -$396.87 |
| JUMP, sell when bid beats model [Up] | 253 | 157 | -$16.39 | 174 | -$7.96 | -$57.40 | -$42.46 | -$62.72 |
| JUMP, sell when bid beats model [No] | 275 | 180 | +$9.25 | 184 | +$0.91 | +$30.82 | +$19.34 | +$32.31 |
| JUMP, sell when bid beats model [Both] | 451 | 293 | -$4.63 | 321 | -$2.98 | -$18.84 | -$37.32 | -$23.10 |
| JUMP, sell +50% / -50% [Up] | 253 | 166 | -$13.33 | 174 | -$12.32 | -$53.55 | -$29.41 | -$51.50 |
| JUMP, sell +50% / -50% [No] | 275 | 207 | +$5.05 | 184 | +$0.37 | +$25.73 | +$15.65 | +$20.14 |
| JUMP, sell +50% / -50% [Both] | 451 | 326 | -$4.04 | 321 | -$7.10 | -$21.32 | -$19.33 | -$17.26 |
| JUMP, hold to end [Up] | 253 | 185 | -$20.59 | 174 | -$9.31 | -$76.90 | -$64.48 | -$80.09 |
| JUMP, hold to end [No] | 275 | 225 | +$4.56 | 184 | +$2.44 | +$25.73 | +$22.38 | +$14.59 |
| JUMP, hold to end [Both] | 451 | 359 | -$7.42 | 321 | -$2.66 | -$31.45 | -$31.93 | -$36.42 |
| JUMP any second, sell when bid beats model [Up] | 486 | 246 | -$23.84 | 481 | -$29.16 | -$45.37 | -$64.86 | -$101.27 |
| JUMP any second, sell when bid beats model [No] | 505 | 250 | +$9.79 | 503 | -$5.33 | +$20.20 | +$11.87 | +$23.94 |
| JUMP any second, sell when bid beats model [Both] | 709 | 387 | -$10.20 | 705 | -$18.61 | -$7.83 | -$40.21 | -$40.99 |
| stream copy: lock at 92%+ | 649 | 593 | -$9.77 | 650 | -$11.30 |  | -$48.68 | -$51.14 |
| stream copy: 92%+ or call at 1:00 | 744 | 659 | -$14.07 | 737 | -$13.95 |  | -$59.90 | -$68.65 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 134 | 125 | -$0.08 | 105 | -$2.11 |  | -$0.87 | -$1.08 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 134 | 100 | +$2.57 | 105 | +$0.74 |  | +$6.99 | +$10.94 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 134 | 118 | +$3.84 | 105 | +$0.94 |  | +$16.03 | +$18.39 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 134 | 125 | +$0.55 | 105 | -$1.49 |  | +$2.01 | +$2.10 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 134 | 119 | +$2.59 | 105 | +$0.67 |  | +$12.42 | +$12.46 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 134 | 124 | +$3.27 | 105 | +$0.79 |  | +$12.43 | +$15.19 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 134 | 125 | +$0.37 | 105 | -$1.76 |  | +$1.03 | +$1.19 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 134 | 100 | +$2.57 | 105 | +$0.74 |  | +$6.99 | +$10.94 |
| SL 5m, 3 min left, fav 90-97c, no stop | 130 | 122 | +$1.00 | 112 | +$1.01 |  | +$3.08 | +$4.03 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 129 | 88 | +$0.79 | 112 | +$1.16 |  | +$1.67 | +$3.50 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 129 | 104 | +$0.90 | 112 | +$0.75 |  | -$0.76 | +$3.10 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 129 | 119 | +$0.11 | 112 | +$0.28 |  | +$1.33 | +$0.21 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 129 | 102 | +$0.75 | 112 | +$0.67 |  | -$0.76 | +$1.99 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 129 | 111 | -$0.09 | 112 | +$0.26 |  | -$3.26 | -$1.87 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 129 | 120 | +$0.52 | 112 | +$0.48 |  | -$0.02 | +$1.57 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 129 | 88 | +$0.79 | 112 | +$1.16 |  | +$1.67 | +$3.50 |
| SL 15m, 3 min left, fav 90-97c, no stop | 40 | 39 | +$2.13 | 33 | +$1.55 |  | +$9.06 | +$9.86 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 40 | 28 | +$0.40 | 33 | +$0.46 |  | +$0.36 | +$0.64 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 40 | 32 | +$0.40 | 33 | +$0.11 |  | +$1.65 | +$1.34 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 40 | 39 | +$2.24 | 33 | +$1.66 |  | +$9.62 | +$10.42 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 40 | 30 | +$0.35 | 33 | +$0.35 |  | +$0.60 | +$0.71 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 40 | 35 | +$0.79 | 33 | +$0.73 |  | +$4.55 | +$3.09 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 40 | 39 | +$2.20 | 33 | +$1.59 |  | +$9.41 | +$10.22 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 40 | 28 | +$0.40 | 33 | +$0.46 |  | +$0.36 | +$0.64 |
| SL 15m, 5 min left, fav 90-97c, no stop | 50 | 46 | -$0.56 | 48 | -$0.75 |  | -$7.09 | -$3.93 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 49 | 30 | -$0.22 | 47 | -$0.37 |  | -$0.50 | -$1.57 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 49 | 36 | -$0.37 | 47 | -$0.77 |  | -$0.62 | -$0.69 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 49 | 44 | -$0.32 | 47 | -$0.58 |  | -$6.00 | -$2.83 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 49 | 34 | +$0.31 | 47 | -$0.36 |  | +$1.23 | +$1.03 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 49 | 42 | +$0.38 | 47 | +$0.07 |  | -$0.77 | +$0.50 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 49 | 44 | -$0.20 | 47 | -$0.58 |  | -$5.51 | -$2.26 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 49 | 30 | -$0.22 | 47 | -$0.37 |  | -$0.50 | -$1.57 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 1462 | 707 | -$135.24 |
| rest: favorite 70-90c | 810 | 575 | -$38.04 |
| rest: 3c under model | 1438 | 683 | -$135.71 |
| rest: 15m at best bid | 506 | 252 | -$23.83 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 6133 | $29432.80 | -$2162.80 | 25560 | 101c |
| pair bot: bid and 2c under | 10339 | $50629.90 | -$3669.90 | 44770 | 102c |
| pair bot: tight balance | 5042 | $25270.40 | -$1720.40 | 22290 | 103c |
| pair bot: all window, no balancing | 32266 | $139966.40 | -$12186.40 | 124120 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 10 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 15m momentum, 11 min left | +$10.43 | 78 | -$4.83 | 78 | +$15.26 | watch: only one half is positive |
| 5m underdog, 2 min left, 25-40c | +$9.55 | 15 | +$6.74 | 25 | +$2.81 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$3.09 | 41 | +$2.71 | 40 | +$0.38 | holding up |
| JUMP, hold to end [No] | +$2.44 | 90 | -$1.99 | 94 | +$4.43 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.15 | 10 | +$0.82 | 15 | +$1.33 | unproven: under 30 trades |
| 15m, 3 min left, 90-95c, BTC $50+ | +$1.67 | 7 | +$0.56 | 13 | +$1.11 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.66 | 16 | +$0.15 | 17 | +$1.51 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.59 | 16 | +$0.08 | 17 | +$1.51 | holding up |
| SL 15m, 3 min left, fav 90-97c, no stop | +$1.55 | 16 | +$0.04 | 17 | +$1.51 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.16 | 60 | +$1.15 | 52 | +$0.01 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.16 | 60 | +$1.15 | 52 | +$0.01 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$1.01 | 60 | +$3.36 | 52 | -$2.35 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.94 | 48 | -$0.49 | 57 | +$1.43 | watch: only one half is positive |
| JUMP, sell when bid beats model [No] | +$0.91 | 90 | +$2.62 | 94 | -$1.71 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$0.79 | 48 | -$0.31 | 57 | +$1.10 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$0.75 | 60 | +$1.21 | 52 | -$0.46 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.74 | 48 | -$0.11 | 57 | +$0.85 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.74 | 48 | -$0.11 | 57 | +$0.85 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | +$0.73 | 16 | +$0.17 | 17 | +$0.56 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$0.67 | 48 | -$0.87 | 57 | +$1.54 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.67 | 60 | +$1.24 | 52 | -$0.57 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.60 | 4 | +$0.57 | 7 | +$0.03 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.48 | 60 | +$2.59 | 52 | -$2.10 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.46 | 16 | +$0.02 | 17 | +$0.44 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.46 | 16 | +$0.02 | 17 | +$0.44 | holding up |
| JUMP, sell +50% / -50% [No] | +$0.37 | 90 | +$3.17 | 94 | -$2.79 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.35 | 16 | -$0.03 | 17 | +$0.38 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.28 | 60 | +$2.14 | 52 | -$1.86 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$0.26 | 60 | +$1.68 | 52 | -$1.42 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$0.22 | 7 | -$0.31 | 4 | +$0.53 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -20c | +$0.11 | 16 | -$0.12 | 17 | +$0.23 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$0.07 | 24 | -$0.18 | 23 | +$0.25 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.36 | 24 | -$0.87 | 23 | +$0.51 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.37 | 24 | -$0.32 | 23 | -$0.05 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.37 | 24 | -$0.32 | 23 | -$0.05 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.58 | 24 | -$0.31 | 23 | -$0.27 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.58 | 24 | -$0.37 | 23 | -$0.22 | losing |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.75 | 25 | -$0.34 | 23 | -$0.42 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$0.77 | 24 | -$1.30 | 23 | +$0.53 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$1.49 | 48 | -$1.49 | 57 | +$0.01 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.76 | 48 | -$1.71 | 57 | -$0.05 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$2.11 | 48 | -$2.06 | 57 | -$0.05 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$2.51 | 22 | +$0.93 | 14 | -$3.44 | losing |
| JUMP, hold to end [Both] | -$2.66 | 155 | -$4.01 | 166 | +$1.35 | losing |
| JUMP, sell when bid beats model [Both] | -$2.98 | 155 | -$1.22 | 166 | -$1.76 | losing |
| near close underdog 5m | -$3.20 | 2 | -$2.13 | 1 | -$1.07 | unproven: under 30 trades |
| 15m fade, 1 min left | -$4.72 | 7 | -$2.63 | 3 | -$2.09 | unproven: under 30 trades |
| JUMP any second, sell when bid beats model [No] | -$5.33 | 248 | +$0.55 | 255 | -$5.88 | losing |
| JUMP, sell +50% / -50% [Both] | -$7.10 | 155 | -$2.05 | 166 | -$5.05 | losing |
| JUMP, sell when bid beats model [Up] | -$7.96 | 83 | -$5.85 | 91 | -$2.11 | losing |
| JUMP, hold to end [Up] | -$9.31 | 83 | -$7.69 | 91 | -$1.62 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$10.70 | 12 | -$3.86 | 15 | -$6.83 | unproven: under 30 trades |
| stream copy: lock at 92%+ | -$11.30 | 335 | -$1.52 | 315 | -$9.78 | losing |
| JUMP, sell +50% / -50% [Up] | -$12.32 | 83 | -$8.00 | 91 | -$4.32 | losing |
| stream copy: 92%+ or call at 1:00 | -$13.95 | 375 | -$4.09 | 362 | -$9.86 | losing |
| JUMP any second, sell when bid beats model [Both] | -$18.61 | 351 | -$6.09 | 354 | -$12.52 | losing |
| JUMP any second, sell when bid beats model [Up] | -$29.16 | 237 | -$14.06 | 244 | -$15.10 | losing |
| 5m buy the 15c dip, sell +10% | -$123.79 | 291 | -$48.57 | 297 | -$75.22 | losing |
