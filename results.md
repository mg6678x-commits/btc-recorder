# Paper results

Updated 2026-12-16 23:11 UTC. 1141 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 32 | 32 | +$2.84 | 26 | +$2.22 |  | +$13.23 | +$13.23 |
| 15m, 3 min left, 90-95c, BTC $50+ | 27 | 27 | +$2.35 | 21 | +$1.74 |  | +$10.90 | +$10.90 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 18 | 17 | +$1.34 | 11 | +$0.60 |  | +$4.50 | +$5.35 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 54 | 35 | -$1.67 | 36 | -$2.51 |  | +$1.50 | -$3.43 |
| 5m underdog, 2 min left, 25-40c | 88 | 30 | +$13.59 | 49 | +$7.69 |  | +$22.11 | +$51.54 |
| 5m volatility gap 3 sigma, 4 min left | 15 | 14 | +$0.66 | 11 | +$0.22 |  | +$6.11 | +$6.11 |
| 15m momentum, 11 min left | 217 | 135 | -$1.91 | 176 | +$3.33 |  | +$16.73 | +$2.45 |
| 15m fade, 1 min left | 17 | 10 | +$1.56 | 11 | -$5.79 |  | -$4.40 | -$6.65 |
| 15m BTC-only model, 2 min left, 12c edge | 46 | 11 | -$9.20 | 32 | -$13.82 |  | -$11.81 | -$14.86 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 111 | 101 | +$6.53 | 87 | +$4.16 |  | +$30.19 | +$33.60 |
| 5m buy the 15c dip, sell +10% | 765 | 546 | -$111.01 | 654 | -$139.76 |  | -$288.12 | -$431.81 |
| JUMP, sell when bid beats model [Up] | 283 | 174 | -$19.14 | 196 | -$11.32 | -$60.96 | -$49.23 | -$75.60 |
| JUMP, sell when bid beats model [No] | 308 | 194 | +$5.44 | 208 | -$3.10 | +$23.86 | +$13.48 | +$28.03 |
| JUMP, sell when bid beats model [Both] | 499 | 316 | -$10.00 | 359 | -$8.96 | -$29.77 | -$45.89 | -$33.54 |
| JUMP, sell +50% / -50% [Up] | 283 | 186 | -$13.84 | 196 | -$13.71 | -$55.54 | -$31.72 | -$55.44 |
| JUMP, sell +50% / -50% [No] | 308 | 226 | +$1.49 | 208 | -$2.73 | +$17.18 | +$13.41 | +$13.92 |
| JUMP, sell +50% / -50% [Both] | 499 | 355 | -$8.47 | 359 | -$11.80 | -$33.81 | -$29.93 | -$39.85 |
| JUMP, hold to end [Up] | 283 | 206 | -$23.03 | 196 | -$13.27 | -$81.66 | -$76.21 | -$94.93 |
| JUMP, hold to end [No] | 309 | 249 | +$0.23 | 209 | -$2.85 | +$13.90 | +$18.16 | -$3.18 |
| JUMP, hold to end [Both] | 500 | 395 | -$11.32 | 360 | -$8.88 | -$43.07 | -$50.29 | -$58.49 |
| JUMP any second, sell when bid beats model [Up] | 554 | 282 | -$25.12 | 549 | -$32.12 | -$46.21 | -$69.97 | -$107.26 |
| JUMP any second, sell when bid beats model [No] | 572 | 270 | +$4.44 | 570 | -$11.04 | +$11.21 | +$4.58 | +$14.83 |
| JUMP any second, sell when bid beats model [Both] | 798 | 424 | -$17.47 | 794 | -$27.10 | -$18.45 | -$51.97 | -$55.89 |
| stream copy: lock at 92%+ | 733 | 668 | -$13.23 | 733 | -$14.12 |  | -$65.02 | -$68.13 |
| stream copy: 92%+ or call at 1:00 | 841 | 744 | -$17.35 | 834 | -$17.46 |  | -$64.50 | -$80.28 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 146 | 135 | -$1.26 | 115 | -$2.37 |  | -$5.94 | -$7.12 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 146 | 106 | +$2.15 | 115 | +$0.60 |  | +$5.91 | +$8.68 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 146 | 126 | +$3.42 | 115 | +$0.71 |  | +$14.08 | +$16.05 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 146 | 135 | -$0.63 | 115 | -$1.74 |  | -$3.05 | -$3.94 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 146 | 128 | +$2.12 | 115 | +$0.44 |  | +$9.73 | +$9.90 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 146 | 134 | +$2.88 | 115 | +$0.90 |  | +$10.64 | +$13.10 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 146 | 135 | -$0.81 | 115 | -$2.02 |  | -$4.04 | -$4.85 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 146 | 106 | +$2.15 | 115 | +$0.60 |  | +$5.91 | +$8.68 |
| SL 5m, 3 min left, fav 90-97c, no stop | 141 | 131 | -$0.41 | 121 | -$0.55 |  | -$3.71 | -$3.30 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 140 | 97 | +$1.14 | 121 | +$1.37 |  | +$1.95 | +$4.30 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 140 | 113 | +$0.98 | 121 | +$0.64 |  | -$1.62 | +$3.21 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 140 | 128 | -$1.29 | 121 | -$1.27 |  | -$5.43 | -$7.07 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 140 | 111 | +$1.00 | 121 | +$0.63 |  | -$0.93 | +$2.96 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 140 | 120 | -$0.72 | 121 | -$0.68 |  | -$7.07 | -$5.34 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 140 | 129 | -$0.89 | 121 | -$1.07 |  | -$6.82 | -$5.76 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 140 | 97 | +$1.14 | 121 | +$1.37 |  | +$1.95 | +$4.30 |
| SL 15m, 3 min left, fav 90-97c, no stop | 42 | 41 | +$2.30 | 35 | +$1.68 |  | +$9.91 | +$10.72 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 42 | 30 | +$0.57 | 35 | +$0.59 |  | +$0.64 | +$1.44 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 42 | 34 | +$0.57 | 35 | +$0.24 |  | +$2.44 | +$2.20 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 42 | 41 | +$2.41 | 35 | +$1.79 |  | +$10.48 | +$11.28 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 42 | 32 | +$0.52 | 35 | +$0.48 |  | +$1.40 | +$1.57 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 42 | 37 | +$0.96 | 35 | +$0.86 |  | +$5.41 | +$3.95 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 42 | 41 | +$2.37 | 35 | +$1.72 |  | +$10.27 | +$11.08 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 42 | 30 | +$0.57 | 35 | +$0.59 |  | +$0.64 | +$1.44 |
| SL 15m, 5 min left, fav 90-97c, no stop | 53 | 49 | -$0.32 | 51 | -$0.49 |  | -$5.85 | -$2.70 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 52 | 32 | -$0.21 | 50 | -$0.35 |  | -$0.52 | -$1.59 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 52 | 38 | -$0.47 | 50 | -$0.84 |  | -$1.16 | -$1.22 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 52 | 46 | -$0.71 | 50 | -$0.96 |  | -$7.94 | -$4.77 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 52 | 36 | +$0.18 | 50 | -$0.50 |  | +$0.58 | +$0.39 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 52 | 44 | +$0.10 | 50 | -$0.25 |  | -$2.15 | -$0.88 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 52 | 46 | -$0.76 | 50 | -$1.08 |  | -$8.29 | -$5.03 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 52 | 32 | -$0.21 | 50 | -$0.35 |  | -$0.52 | -$1.59 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 1652 | 800 | -$157.43 |
| rest: favorite 70-90c | 918 | 649 | -$46.95 |
| rest: 3c under model | 1625 | 773 | -$158.01 |
| rest: 15m at best bid | 570 | 284 | -$21.96 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 7005 | $33732.20 | -$2382.20 | 29300 | 101c |
| pair bot: bid and 2c under | 11801 | $58005.10 | -$4105.10 | 51270 | 102c |
| pair bot: tight balance | 5770 | $29009.60 | -$1919.60 | 25610 | 103c |
| pair bot: all window, no balancing | 36863 | $160227.20 | -$13357.20 | 142650 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 11 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$7.69 | 18 | +$6.24 | 31 | +$1.45 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$4.16 | 45 | +$2.47 | 42 | +$1.70 | holding up |
| 15m momentum, 11 min left | +$3.33 | 87 | -$1.63 | 89 | +$4.96 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.22 | 12 | +$0.97 | 14 | +$1.25 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.79 | 18 | +$0.30 | 17 | +$1.49 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$1.74 | 9 | +$0.71 | 12 | +$1.03 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.72 | 18 | +$0.23 | 17 | +$1.49 | holding up |
| SL 15m, 3 min left, fav 90-97c, no stop | +$1.68 | 18 | +$0.19 | 17 | +$1.49 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.37 | 69 | +$1.31 | 52 | +$0.07 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.37 | 69 | +$1.31 | 52 | +$0.07 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$0.90 | 54 | +$0.19 | 61 | +$0.71 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | +$0.86 | 18 | -$0.25 | 17 | +$1.11 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.71 | 54 | +$0.01 | 61 | +$0.70 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$0.64 | 69 | +$1.50 | 52 | -$0.86 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.63 | 69 | +$1.57 | 52 | -$0.93 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.60 | 54 | +$0.21 | 61 | +$0.39 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.60 | 54 | +$0.21 | 61 | +$0.39 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.60 | 8 | +$0.05 | 3 | +$0.54 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.59 | 18 | -$0.16 | 17 | +$0.76 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.59 | 18 | -$0.16 | 17 | +$0.76 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.48 | 18 | -$0.11 | 17 | +$0.59 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$0.44 | 54 | -$0.37 | 61 | +$0.81 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | +$0.24 | 18 | -$0.30 | 17 | +$0.54 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$0.22 | 7 | -$0.31 | 4 | +$0.53 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | -$0.25 | 27 | +$0.05 | 23 | -$0.30 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.35 | 27 | -$0.32 | 23 | -$0.03 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.35 | 27 | -$0.32 | 23 | -$0.03 | losing |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.49 | 28 | -$0.10 | 23 | -$0.39 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.50 | 27 | -$0.63 | 23 | +$0.14 | losing |
| SL 5m, 3 min left, fav 90-97c, no stop | -$0.55 | 69 | +$3.90 | 52 | -$4.45 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.68 | 69 | +$2.22 | 52 | -$2.90 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$0.84 | 27 | -$1.06 | 23 | +$0.22 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.96 | 27 | -$0.08 | 23 | -$0.88 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.07 | 69 | +$3.13 | 52 | -$4.20 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.08 | 27 | -$0.13 | 23 | -$0.95 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$1.27 | 69 | +$2.69 | 52 | -$3.96 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$1.74 | 54 | -$1.00 | 61 | -$0.75 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.02 | 54 | -$1.21 | 61 | -$0.81 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$2.37 | 54 | -$1.56 | 61 | -$0.81 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$2.51 | 22 | +$0.93 | 14 | -$3.44 | losing |
| JUMP, sell +50% / -50% [No] | -$2.73 | 100 | +$4.25 | 108 | -$6.98 | losing |
| JUMP, hold to end [No] | -$2.85 | 100 | +$0.81 | 109 | -$3.66 | losing |
| JUMP, sell when bid beats model [No] | -$3.10 | 100 | +$4.18 | 108 | -$7.28 | losing |
| near close underdog 5m | -$4.27 | 2 | -$2.13 | 2 | -$2.14 | unproven: under 30 trades |
| 15m fade, 1 min left | -$5.79 | 7 | -$2.63 | 4 | -$3.15 | unproven: under 30 trades |
| JUMP, hold to end [Both] | -$8.88 | 180 | -$0.39 | 180 | -$8.49 | losing |
| JUMP, sell when bid beats model [Both] | -$8.96 | 180 | -$0.01 | 179 | -$8.95 | losing |
| JUMP any second, sell when bid beats model [No] | -$11.04 | 277 | +$0.08 | 293 | -$11.12 | losing |
| JUMP, sell when bid beats model [Up] | -$11.32 | 100 | -$6.87 | 96 | -$4.45 | losing |
| JUMP, sell +50% / -50% [Both] | -$11.80 | 180 | -$1.43 | 179 | -$10.37 | losing |
| JUMP, hold to end [Up] | -$13.27 | 100 | -$7.67 | 96 | -$5.60 | losing |
| JUMP, sell +50% / -50% [Up] | -$13.71 | 100 | -$9.14 | 96 | -$4.57 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$13.82 | 15 | -$7.05 | 17 | -$6.77 | losing |
| stream copy: lock at 92%+ | -$14.12 | 374 | +$0.34 | 359 | -$14.46 | losing |
| stream copy: 92%+ or call at 1:00 | -$17.46 | 423 | -$5.09 | 411 | -$12.37 | losing |
| JUMP any second, sell when bid beats model [Both] | -$27.10 | 397 | -$7.89 | 397 | -$19.21 | losing |
| JUMP any second, sell when bid beats model [Up] | -$32.12 | 274 | -$18.40 | 275 | -$13.72 | losing |
| 5m buy the 15c dip, sell +10% | -$139.76 | 329 | -$55.57 | 325 | -$84.19 | losing |
