# Paper results

Updated 2026-12-16 05:06 UTC. 852 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 25 | 25 | +$2.23 | 20 | +$1.77 |  | +$10.16 | +$10.16 |
| 15m, 3 min left, 90-95c, BTC $50+ | 20 | 20 | +$1.74 | 15 | +$1.30 |  | +$7.84 | +$7.84 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 14 | 13 | +$0.75 | 8 | +$0.05 |  | +$1.55 | +$2.39 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 38 | 24 | -$2.14 | 25 | -$2.14 |  | +$6.03 | +$0.62 |
| 5m underdog, 2 min left, 25-40c | 57 | 24 | +$24.01 | 31 | +$16.15 |  | +$30.09 | +$66.64 |
| 5m volatility gap 3 sigma, 4 min left | 13 | 12 | +$0.30 | 11 | +$0.22 |  | +$4.29 | +$4.29 |
| 15m momentum, 11 min left | 163 | 101 | -$5.60 | 129 | -$3.00 |  | -$14.20 | -$32.89 |
| 15m fade, 1 min left | 14 | 8 | +$1.92 | 10 | -$4.72 |  | -$3.02 | -$4.19 |
| 15m BTC-only model, 2 min left, 12c edge | 31 | 5 | -$13.83 | 23 | -$9.68 |  | -$12.35 | -$14.39 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 92 | 82 | +$3.70 | 73 | +$1.84 |  | +$16.01 | +$19.42 |
| 5m buy the 15c dip, sell +10% | 571 | 404 | -$86.86 | 491 | -$101.47 |  | -$223.71 | -$344.63 |
| JUMP, sell when bid beats model [Up] | 216 | 136 | -$12.72 | 147 | -$4.47 | -$46.56 | -$33.01 | -$51.79 |
| JUMP, sell when bid beats model [No] | 227 | 153 | +$10.18 | 154 | +$4.36 | +$29.49 | +$20.35 | +$34.44 |
| JUMP, sell when bid beats model [Both] | 381 | 255 | -$0.35 | 273 | +$1.87 | -$9.01 | -$26.85 | -$13.07 |
| JUMP, sell +50% / -50% [Up] | 216 | 144 | -$10.35 | 147 | -$9.76 | -$42.08 | -$18.72 | -$39.88 |
| JUMP, sell +50% / -50% [No] | 227 | 176 | +$8.79 | 154 | +$4.62 | +$30.06 | +$24.40 | +$35.49 |
| JUMP, sell +50% / -50% [Both] | 381 | 282 | +$1.57 | 273 | -$2.60 | -$8.75 | +$0.32 | +$3.80 |
| JUMP, hold to end [Up] | 216 | 158 | -$18.49 | 147 | -$8.62 | -$67.55 | -$62.10 | -$76.40 |
| JUMP, hold to end [No] | 227 | 190 | +$9.42 | 154 | +$5.16 | +$31.42 | +$37.44 | +$39.43 |
| JUMP, hold to end [Both] | 381 | 308 | -$1.64 | 273 | -$0.02 | -$18.74 | -$10.17 | -$14.53 |
| JUMP any second, sell when bid beats model [Up] | 411 | 212 | -$20.75 | 407 | -$24.30 | -$42.14 | -$56.11 | -$101.36 |
| JUMP any second, sell when bid beats model [No] | 415 | 203 | +$7.44 | 413 | -$5.59 | +$14.56 | +$2.20 | +$12.29 |
| JUMP any second, sell when bid beats model [Both] | 593 | 328 | -$7.20 | 590 | -$14.12 | -$4.49 | -$37.38 | -$49.91 |
| stream copy: lock at 92%+ | 545 | 499 | -$6.79 | 548 | -$8.07 |  | -$36.82 | -$35.47 |
| stream copy: 92%+ or call at 1:00 | 625 | 552 | -$13.37 | 621 | -$14.12 |  | -$60.92 | -$65.26 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 106 | 98 | -$0.96 | 83 | -$2.58 |  | -$4.71 | -$5.43 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 106 | 78 | +$1.84 | 83 | +$0.36 |  | +$5.78 | +$7.77 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 106 | 92 | +$2.75 | 83 | -$0.01 |  | +$11.95 | +$13.07 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 106 | 98 | -$0.35 | 83 | -$1.97 |  | -$1.93 | -$2.36 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 106 | 93 | +$1.14 | 83 | -$0.22 |  | +$6.50 | +$5.30 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 106 | 97 | +$1.82 | 83 | -$0.39 |  | +$5.70 | +$7.95 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 106 | 98 | -$0.51 | 83 | -$2.22 |  | -$2.81 | -$3.16 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 106 | 78 | +$1.84 | 83 | +$0.36 |  | +$5.78 | +$7.77 |
| SL 5m, 3 min left, fav 90-97c, no stop | 113 | 106 | +$0.78 | 98 | +$0.90 |  | +$1.97 | +$2.92 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 112 | 79 | +$1.06 | 98 | +$1.03 |  | +$2.27 | +$3.86 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 112 | 91 | +$0.97 | 98 | +$0.96 |  | +$0.34 | +$3.62 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 112 | 103 | -$0.20 | 98 | +$0.11 |  | -$0.22 | -$1.34 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 112 | 90 | +$1.27 | 98 | +$0.61 |  | +$1.05 | +$4.78 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 112 | 97 | +$0.23 | 98 | +$0.15 |  | -$2.33 | -$0.17 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 112 | 104 | +$0.23 | 98 | +$0.34 |  | -$1.46 | +$0.13 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 112 | 79 | +$1.06 | 98 | +$1.03 |  | +$2.27 | +$3.86 |
| SL 15m, 3 min left, fav 90-97c, no stop | 31 | 30 | +$1.44 | 26 | +$1.00 |  | +$5.64 | +$6.44 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 31 | 23 | +$0.51 | 26 | +$0.38 |  | +$1.26 | +$1.44 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 31 | 25 | +$0.37 | 26 | +$0.14 |  | +$2.56 | +$1.33 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 31 | 30 | +$1.56 | 26 | +$1.10 |  | +$6.20 | +$7.01 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 31 | 23 | +$0.21 | 26 | +$0.36 |  | +$1.00 | +$0.16 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 31 | 26 | +$0.11 | 26 | +$0.17 |  | +$1.13 | -$0.33 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 31 | 30 | +$1.52 | 26 | +$1.03 |  | +$6.00 | +$6.80 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 31 | 23 | +$0.51 | 26 | +$0.38 |  | +$1.26 | +$1.44 |
| SL 15m, 5 min left, fav 90-97c, no stop | 45 | 41 | -$0.89 | 43 | -$1.06 |  | -$8.71 | -$5.56 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 44 | 27 | -$0.22 | 42 | -$0.42 |  | -$0.74 | -$1.48 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 44 | 32 | -$0.44 | 42 | -$0.81 |  | -$0.31 | -$0.99 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 44 | 39 | -$0.64 | 42 | -$0.89 |  | -$7.63 | -$4.46 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 44 | 30 | +$0.14 | 42 | -$0.49 |  | +$0.60 | +$0.26 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 44 | 37 | +$0.05 | 42 | -$0.25 |  | -$2.39 | -$1.13 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 44 | 39 | -$0.53 | 42 | -$0.90 |  | -$7.13 | -$3.88 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 44 | 27 | -$0.22 | 42 | -$0.42 |  | -$0.74 | -$1.48 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 1227 | 592 | -$116.69 |
| rest: favorite 70-90c | 672 | 476 | -$32.87 |
| rest: 3c under model | 1206 | 571 | -$118.64 |
| rest: 15m at best bid | 426 | 212 | -$24.03 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 5132 | $24689.50 | -$1839.50 | 21420 | 101c |
| pair bot: bid and 2c under | 8675 | $42546.90 | -$3026.90 | 37610 | 102c |
| pair bot: tight balance | 4220 | $21173.50 | -$1433.50 | 18650 | 103c |
| pair bot: all window, no balancing | 26957 | $116869.20 | -$10389.20 | 103170 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 6 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$16.15 | 13 | +$8.84 | 18 | +$7.31 | holding up |
| JUMP, hold to end [No] | +$5.16 | 76 | -$4.93 | 78 | +$10.10 | watch: only one half is positive |
| JUMP, sell +50% / -50% [No] | +$4.62 | 76 | +$1.54 | 78 | +$3.08 | holding up |
| JUMP, sell when bid beats model [No] | +$4.36 | 76 | +$0.55 | 78 | +$3.81 | holding up |
| JUMP, sell when bid beats model [Both] | +$1.87 | 130 | -$2.23 | 143 | +$4.10 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$1.84 | 36 | +$2.05 | 37 | -$0.21 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.77 | 10 | +$0.82 | 10 | +$0.96 | unproven: under 30 trades |
| 15m, 3 min left, 90-95c, BTC $50+ | +$1.30 | 7 | +$0.56 | 8 | +$0.73 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.10 | 15 | +$0.12 | 11 | +$0.98 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.03 | 15 | +$0.05 | 11 | +$0.98 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.03 | 52 | +$0.60 | 46 | +$0.44 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.03 | 52 | +$0.60 | 46 | +$0.44 | holding up |
| SL 15m, 3 min left, fav 90-97c, no stop | +$1.00 | 15 | +$0.01 | 11 | +$0.98 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$0.96 | 52 | +$0.65 | 46 | +$0.31 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$0.90 | 52 | +$2.80 | 46 | -$1.90 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.61 | 52 | +$0.69 | 46 | -$0.07 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.38 | 15 | -$0.01 | 11 | +$0.39 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.38 | 15 | -$0.01 | 11 | +$0.39 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.36 | 42 | -$0.28 | 41 | +$0.64 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.36 | 42 | -$0.28 | 41 | +$0.64 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.36 | 15 | -$0.06 | 11 | +$0.41 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.34 | 52 | +$2.03 | 46 | -$1.69 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$0.22 | 7 | -$0.31 | 4 | +$0.53 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | +$0.17 | 15 | +$0.14 | 11 | +$0.03 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$0.15 | 52 | +$1.12 | 46 | -$0.97 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | +$0.14 | 15 | -$0.15 | 11 | +$0.29 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.11 | 52 | +$1.59 | 46 | -$1.48 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.05 | 4 | +$0.57 | 4 | -$0.51 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.01 | 42 | +$0.11 | 41 | -$0.12 | losing |
| JUMP, hold to end [Both] | -$0.02 | 130 | -$6.08 | 143 | +$6.07 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | -$0.22 | 42 | -$0.22 | 41 | +$0.00 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | -$0.25 | 19 | -$0.58 | 23 | +$0.33 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | -$0.39 | 42 | +$0.29 | 41 | -$0.67 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.42 | 19 | -$0.72 | 23 | +$0.29 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.42 | 19 | -$0.72 | 23 | +$0.29 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.49 | 19 | -$1.26 | 23 | +$0.78 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$0.81 | 19 | -$1.69 | 23 | +$0.88 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.89 | 19 | -$0.71 | 23 | -$0.18 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.90 | 19 | -$0.76 | 23 | -$0.13 | losing |
| SL 15m, 5 min left, fav 90-97c, no stop | -$1.06 | 19 | -$0.80 | 24 | -$0.26 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$1.97 | 42 | -$0.82 | 41 | -$1.15 | losing |
| near close underdog 5m | -$2.13 | 1 | -$1.06 | 1 | -$1.07 | unproven: under 30 trades |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$2.14 | 12 | +$5.22 | 13 | -$7.36 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.22 | 42 | -$1.04 | 41 | -$1.19 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$2.58 | 42 | -$1.39 | 41 | -$1.19 | losing |
| JUMP, sell +50% / -50% [Both] | -$2.60 | 130 | -$2.65 | 143 | +$0.05 | losing |
| 15m momentum, 11 min left | -$3.00 | 64 | -$9.22 | 65 | +$6.22 | losing |
| JUMP, sell when bid beats model [Up] | -$4.47 | 70 | -$5.75 | 77 | +$1.28 | losing |
| 15m fade, 1 min left | -$4.72 | 7 | -$2.63 | 3 | -$2.09 | unproven: under 30 trades |
| JUMP any second, sell when bid beats model [No] | -$5.59 | 208 | -$0.44 | 205 | -$5.14 | losing |
| stream copy: lock at 92%+ | -$8.07 | 280 | -$0.25 | 268 | -$7.82 | losing |
| JUMP, hold to end [Up] | -$8.62 | 70 | -$7.79 | 77 | -$0.84 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$9.68 | 10 | -$1.74 | 13 | -$7.94 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [Up] | -$9.76 | 70 | -$6.99 | 77 | -$2.76 | losing |
| stream copy: 92%+ or call at 1:00 | -$14.12 | 313 | -$5.03 | 308 | -$9.09 | losing |
| JUMP any second, sell when bid beats model [Both] | -$14.12 | 294 | -$4.07 | 296 | -$10.04 | losing |
| JUMP any second, sell when bid beats model [Up] | -$24.30 | 200 | -$11.45 | 207 | -$12.85 | losing |
| 5m buy the 15c dip, sell +10% | -$101.47 | 242 | -$28.42 | 249 | -$73.05 | losing |
