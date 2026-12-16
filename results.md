# Paper results

Updated 2026-12-16 19:10 UTC. 1076 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 4 | 0 | -$4.08 | 4 | -$4.27 |  | -$4.08 | -$4.08 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 31 | 31 | +$2.73 | 25 | +$2.15 |  | +$12.69 | +$12.69 |
| 15m, 3 min left, 90-95c, BTC $50+ | 26 | 26 | +$2.25 | 20 | +$1.67 |  | +$10.36 | +$10.36 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 18 | 17 | +$1.34 | 11 | +$0.60 |  | +$4.50 | +$5.35 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 54 | 35 | -$1.67 | 36 | -$2.51 |  | +$1.50 | -$3.43 |
| 5m underdog, 2 min left, 25-40c | 80 | 27 | +$9.67 | 46 | +$3.23 |  | +$12.71 | +$44.17 |
| 5m volatility gap 3 sigma, 4 min left | 15 | 14 | +$0.66 | 11 | +$0.22 |  | +$6.11 | +$6.11 |
| 15m momentum, 11 min left | 205 | 128 | +$0.08 | 166 | +$4.76 |  | +$20.96 | +$7.69 |
| 15m fade, 1 min left | 16 | 9 | +$0.95 | 11 | -$5.79 |  | -$5.00 | -$9.07 |
| 15m BTC-only model, 2 min left, 12c edge | 41 | 8 | -$17.44 | 29 | -$12.80 |  | -$18.01 | -$21.06 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 107 | 97 | +$6.13 | 85 | +$3.95 |  | +$28.17 | +$31.58 |
| 5m buy the 15c dip, sell +10% | 721 | 517 | -$100.69 | 620 | -$129.89 |  | -$271.66 | -$400.98 |
| JUMP, sell when bid beats model [Up] | 268 | 166 | -$17.23 | 187 | -$9.45 | -$58.59 | -$44.84 | -$67.38 |
| JUMP, sell when bid beats model [No] | 293 | 184 | +$4.45 | 200 | -$3.21 | +$18.93 | +$12.56 | +$24.87 |
| JUMP, sell when bid beats model [Both] | 474 | 301 | -$8.77 | 343 | -$7.47 | -$28.50 | -$44.46 | -$31.12 |
| JUMP, sell +50% / -50% [Up] | 268 | 178 | -$11.34 | 187 | -$11.27 | -$52.25 | -$25.73 | -$44.88 |
| JUMP, sell +50% / -50% [No] | 293 | 213 | -$0.84 | 200 | -$4.03 | +$11.27 | +$6.49 | +$4.05 |
| JUMP, sell +50% / -50% [Both] | 474 | 338 | -$7.49 | 343 | -$10.15 | -$32.11 | -$28.57 | -$35.62 |
| JUMP, hold to end [Up] | 268 | 196 | -$20.40 | 187 | -$10.24 | -$79.63 | -$69.05 | -$83.56 |
| JUMP, hold to end [No] | 294 | 235 | -$2.79 | 201 | -$4.13 | +$7.12 | +$5.97 | -$17.88 |
| JUMP, hold to end [Both] | 475 | 375 | -$10.74 | 344 | -$6.32 | -$43.34 | -$48.18 | -$55.98 |
| JUMP any second, sell when bid beats model [Up] | 517 | 262 | -$24.79 | 512 | -$31.42 | -$46.72 | -$70.92 | -$105.13 |
| JUMP any second, sell when bid beats model [No] | 538 | 259 | +$5.76 | 536 | -$8.96 | +$14.28 | +$4.83 | +$16.04 |
| JUMP any second, sell when bid beats model [Both] | 752 | 404 | -$13.68 | 748 | -$22.36 | -$13.63 | -$47.65 | -$50.35 |
| stream copy: lock at 92%+ | 694 | 633 | -$11.73 | 694 | -$12.47 |  | -$58.02 | -$60.36 |
| stream copy: 92%+ or call at 1:00 | 792 | 701 | -$16.01 | 785 | -$16.64 |  | -$65.13 | -$76.01 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 140 | 129 | -$1.85 | 110 | -$2.89 |  | -$8.40 | -$10.07 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 140 | 103 | +$2.39 | 110 | +$0.66 |  | +$6.51 | +$10.00 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 140 | 122 | +$3.55 | 110 | +$0.61 |  | +$14.39 | +$16.80 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 140 | 129 | -$1.22 | 110 | -$2.26 |  | -$5.51 | -$6.90 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 140 | 123 | +$2.02 | 110 | +$0.44 |  | +$9.67 | +$9.47 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 140 | 128 | +$2.29 | 110 | +$0.38 |  | +$8.18 | +$10.15 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 140 | 129 | -$1.40 | 110 | -$2.54 |  | -$6.50 | -$7.80 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 140 | 103 | +$2.39 | 110 | +$0.66 |  | +$6.51 | +$10.00 |
| SL 5m, 3 min left, fav 90-97c, no stop | 138 | 129 | +$0.46 | 118 | +$0.34 |  | -$0.88 | +$1.16 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 137 | 95 | +$1.13 | 118 | +$1.38 |  | +$2.13 | +$4.33 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 137 | 111 | +$1.10 | 118 | +$0.76 |  | -$1.04 | +$3.90 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 137 | 126 | -$0.42 | 118 | -$0.39 |  | -$2.63 | -$2.66 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 137 | 109 | +$1.03 | 118 | +$0.70 |  | -$0.62 | +$3.21 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 137 | 118 | -$0.29 | 118 | -$0.22 |  | -$5.57 | -$3.10 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 137 | 127 | -$0.01 | 118 | -$0.19 |  | -$3.98 | -$1.30 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 137 | 95 | +$1.13 | 118 | +$1.38 |  | +$2.13 | +$4.33 |
| SL 15m, 3 min left, fav 90-97c, no stop | 41 | 40 | +$2.19 | 34 | +$1.61 |  | +$9.37 | +$10.17 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 41 | 29 | +$0.46 | 34 | +$0.52 |  | +$0.42 | +$0.89 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 41 | 33 | +$0.46 | 34 | +$0.17 |  | +$1.90 | +$1.65 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 41 | 40 | +$2.30 | 34 | +$1.72 |  | +$9.93 | +$10.74 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 41 | 31 | +$0.41 | 34 | +$0.41 |  | +$0.85 | +$1.02 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 41 | 36 | +$0.85 | 34 | +$0.79 |  | +$4.86 | +$3.40 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 41 | 40 | +$2.26 | 34 | +$1.65 |  | +$9.73 | +$10.53 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 41 | 29 | +$0.46 | 34 | +$0.52 |  | +$0.42 | +$0.89 |
| SL 15m, 5 min left, fav 90-97c, no stop | 51 | 47 | -$0.51 | 49 | -$0.70 |  | -$6.83 | -$3.67 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 50 | 31 | -$0.17 | 48 | -$0.32 |  | -$0.29 | -$1.37 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 50 | 37 | -$0.31 | 48 | -$0.72 |  | -$0.37 | -$0.43 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 50 | 45 | -$0.27 | 48 | -$0.53 |  | -$5.74 | -$2.58 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 50 | 35 | +$0.36 | 48 | -$0.31 |  | +$1.49 | +$1.29 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 50 | 43 | +$0.43 | 48 | +$0.11 |  | -$0.51 | +$0.76 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 50 | 45 | -$0.15 | 48 | -$0.54 |  | -$5.25 | -$2.00 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 50 | 31 | -$0.17 | 48 | -$0.32 |  | -$0.29 | -$1.37 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 1558 | 754 | -$145.07 |
| rest: favorite 70-90c | 867 | 613 | -$44.75 |
| rest: 3c under model | 1534 | 730 | -$145.95 |
| rest: 15m at best bid | 538 | 268 | -$23.07 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 6580 | $31613.80 | -$2233.80 | 27460 | 101c |
| pair bot: bid and 2c under | 11067 | $54270.40 | -$3820.40 | 48030 | 102c |
| pair bot: tight balance | 5419 | $27181.70 | -$1811.70 | 24020 | 103c |
| pair bot: all window, no balancing | 34575 | $150016.50 | -$12916.50 | 133240 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 12 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 15m momentum, 11 min left | +$4.76 | 83 | -$4.38 | 83 | +$9.13 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$3.95 | 43 | +$2.15 | 42 | +$1.81 | holding up |
| 5m underdog, 2 min left, 25-40c | +$3.23 | 18 | +$6.24 | 28 | -$3.01 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.15 | 10 | +$0.82 | 15 | +$1.33 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.72 | 16 | +$0.15 | 18 | +$1.57 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$1.67 | 7 | +$0.56 | 13 | +$1.11 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.65 | 16 | +$0.08 | 18 | +$1.57 | holding up |
| SL 15m, 3 min left, fav 90-97c, no stop | +$1.61 | 16 | +$0.04 | 18 | +$1.57 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.38 | 62 | +$1.31 | 56 | +$0.08 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.38 | 62 | +$1.31 | 56 | +$0.08 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | +$0.79 | 16 | +$0.17 | 18 | +$0.62 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$0.76 | 62 | +$1.36 | 56 | -$0.60 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.70 | 62 | +$1.40 | 56 | -$0.70 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.66 | 52 | +$0.19 | 58 | +$0.47 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.66 | 52 | +$0.19 | 58 | +$0.47 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.61 | 52 | -$0.19 | 58 | +$0.80 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.60 | 6 | -$0.27 | 5 | +$0.86 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.52 | 16 | +$0.02 | 18 | +$0.50 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.52 | 16 | +$0.02 | 18 | +$0.50 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$0.44 | 52 | -$0.57 | 58 | +$1.01 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.41 | 16 | -$0.03 | 18 | +$0.44 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$0.38 | 52 | -$0.01 | 58 | +$0.39 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, no stop | +$0.34 | 62 | +$3.51 | 56 | -$3.17 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$0.22 | 7 | -$0.31 | 4 | +$0.53 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -20c | +$0.17 | 16 | -$0.12 | 18 | +$0.29 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$0.11 | 27 | +$0.05 | 21 | +$0.06 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.19 | 62 | +$2.74 | 56 | -$2.93 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.22 | 62 | +$1.83 | 56 | -$2.05 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.31 | 27 | -$0.63 | 21 | +$0.32 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.32 | 27 | -$0.32 | 21 | +$0.00 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.32 | 27 | -$0.32 | 21 | +$0.00 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.39 | 62 | +$2.30 | 56 | -$2.68 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.53 | 27 | -$0.08 | 21 | -$0.45 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.54 | 27 | -$0.13 | 21 | -$0.40 | losing |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.70 | 28 | -$0.10 | 21 | -$0.60 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$0.72 | 27 | -$1.06 | 21 | +$0.34 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$2.26 | 52 | -$1.19 | 58 | -$1.07 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$2.51 | 22 | +$0.93 | 14 | -$3.44 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.54 | 52 | -$1.41 | 58 | -$1.13 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$2.89 | 52 | -$1.76 | 58 | -$1.13 | losing |
| JUMP, sell when bid beats model [No] | -$3.21 | 96 | +$2.71 | 104 | -$5.92 | losing |
| JUMP, sell +50% / -50% [No] | -$4.03 | 96 | +$3.35 | 104 | -$7.38 | losing |
| JUMP, hold to end [No] | -$4.13 | 96 | -$0.95 | 105 | -$3.18 | losing |
| near close underdog 5m | -$4.27 | 2 | -$2.13 | 2 | -$2.14 | unproven: under 30 trades |
| 15m fade, 1 min left | -$5.79 | 7 | -$2.63 | 4 | -$3.15 | unproven: under 30 trades |
| JUMP, hold to end [Both] | -$6.32 | 167 | -$3.25 | 177 | -$3.07 | losing |
| JUMP, sell when bid beats model [Both] | -$7.47 | 167 | -$2.49 | 176 | -$4.99 | losing |
| JUMP any second, sell when bid beats model [No] | -$8.96 | 264 | +$1.54 | 272 | -$10.50 | losing |
| JUMP, sell when bid beats model [Up] | -$9.45 | 91 | -$7.88 | 96 | -$1.57 | losing |
| JUMP, sell +50% / -50% [Both] | -$10.15 | 167 | -$3.83 | 176 | -$6.32 | losing |
| JUMP, hold to end [Up] | -$10.24 | 91 | -$8.76 | 96 | -$1.48 | losing |
| JUMP, sell +50% / -50% [Up] | -$11.27 | 91 | -$10.64 | 96 | -$0.63 | losing |
| stream copy: lock at 92%+ | -$12.47 | 356 | -$1.07 | 338 | -$11.40 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$12.80 | 14 | -$5.99 | 15 | -$6.81 | unproven: under 30 trades |
| stream copy: 92%+ or call at 1:00 | -$16.64 | 400 | -$4.43 | 385 | -$12.21 | losing |
| JUMP any second, sell when bid beats model [Both] | -$22.36 | 377 | -$7.93 | 371 | -$14.42 | losing |
| JUMP any second, sell when bid beats model [Up] | -$31.42 | 258 | -$16.94 | 254 | -$14.48 | losing |
| 5m buy the 15c dip, sell +10% | -$129.89 | 310 | -$54.10 | 310 | -$75.79 | losing |
