# Paper results

Updated 2026-12-16 07:07 UTC. 883 windows traded. No real money.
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
| 5m, 4 min left, 85-95c, 08-12 UTC | 14 | 13 | +$0.75 | 8 | +$0.05 |  | +$1.55 | +$2.39 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 48 | 30 | -$2.89 | 33 | -$2.33 |  | +$1.26 | -$7.95 |
| 5m underdog, 2 min left, 25-40c | 59 | 24 | +$21.97 | 33 | +$14.04 |  | +$28.05 | +$59.53 |
| 5m volatility gap 3 sigma, 4 min left | 13 | 12 | +$0.30 | 11 | +$0.22 |  | +$4.29 | +$4.29 |
| 15m momentum, 11 min left | 169 | 106 | -$4.79 | 135 | -$2.23 |  | -$11.28 | -$29.26 |
| 15m fade, 1 min left | 15 | 9 | +$1.97 | 10 | -$4.72 |  | -$2.97 | -$3.98 |
| 15m BTC-only model, 2 min left, 12c edge | 35 | 6 | -$16.57 | 25 | -$11.81 |  | -$15.09 | -$17.13 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 94 | 84 | +$4.00 | 75 | +$2.13 |  | +$17.54 | +$20.96 |
| 5m buy the 15c dip, sell +10% | 592 | 416 | -$93.70 | 509 | -$110.58 |  | -$241.10 | -$374.14 |
| JUMP, sell when bid beats model [Up] | 223 | 140 | -$13.12 | 152 | -$4.63 | -$47.03 | -$35.74 | -$54.59 |
| JUMP, sell when bid beats model [No] | 233 | 158 | +$10.52 | 157 | +$3.76 | +$31.16 | +$22.21 | +$36.11 |
| JUMP, sell when bid beats model [Both] | 392 | 262 | -$0.99 | 280 | +$1.03 | -$10.71 | -$31.45 | -$16.92 |
| JUMP, sell +50% / -50% [Up] | 223 | 149 | -$9.79 | 152 | -$9.06 | -$40.60 | -$18.82 | -$37.83 |
| JUMP, sell +50% / -50% [No] | 233 | 181 | +$9.08 | 157 | +$3.93 | +$31.55 | +$26.06 | +$36.90 |
| JUMP, sell +50% / -50% [Both] | 392 | 290 | +$1.85 | 280 | -$2.67 | -$8.61 | -$2.92 | +$4.64 |
| JUMP, hold to end [Up] | 223 | 164 | -$17.68 | 152 | -$8.23 | -$64.97 | -$60.07 | -$72.84 |
| JUMP, hold to end [No] | 233 | 195 | +$9.23 | 157 | +$4.32 | +$31.50 | +$35.70 | +$38.45 |
| JUMP, hold to end [Both] | 392 | 317 | -$1.60 | 280 | -$0.54 | -$18.98 | -$13.76 | -$14.86 |
| JUMP any second, sell when bid beats model [Up] | 422 | 217 | -$21.65 | 418 | -$24.91 | -$41.31 | -$59.29 | -$104.82 |
| JUMP any second, sell when bid beats model [No] | 433 | 217 | +$9.93 | 431 | -$3.95 | +$19.29 | +$9.21 | +$24.24 |
| JUMP any second, sell when bid beats model [Both] | 616 | 343 | -$5.79 | 613 | -$12.70 | -$0.49 | -$37.34 | -$44.86 |
| stream copy: lock at 92%+ | 568 | 521 | -$6.12 | 570 | -$7.44 |  | -$34.11 | -$32.25 |
| stream copy: 92%+ or call at 1:00 | 648 | 574 | -$12.71 | 644 | -$13.47 |  | -$58.20 | -$62.04 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 115 | 107 | -$0.41 | 89 | -$2.18 |  | -$1.96 | -$2.68 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 115 | 86 | +$2.12 | 89 | +$0.55 |  | +$6.80 | +$9.12 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 115 | 100 | +$2.79 | 89 | +$0.18 |  | +$11.94 | +$13.21 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 115 | 107 | +$0.20 | 89 | -$1.57 |  | +$0.82 | +$0.39 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 115 | 101 | +$1.42 | 89 | +$0.02 |  | +$7.70 | +$6.65 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 115 | 106 | +$2.37 | 89 | +$0.01 |  | +$8.45 | +$10.70 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 115 | 107 | +$0.04 | 89 | -$1.83 |  | -$0.06 | -$0.41 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 115 | 86 | +$2.12 | 89 | +$0.55 |  | +$6.80 | +$9.12 |
| SL 5m, 3 min left, fav 90-97c, no stop | 118 | 111 | +$1.15 | 101 | +$1.17 |  | +$3.83 | +$4.78 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 117 | 82 | +$1.04 | 101 | +$1.13 |  | +$2.07 | +$3.70 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 117 | 95 | +$0.99 | 101 | +$1.22 |  | +$0.08 | +$3.67 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 117 | 108 | +$0.18 | 101 | +$0.38 |  | +$1.64 | +$0.52 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 117 | 94 | +$1.29 | 101 | +$0.88 |  | +$0.79 | +$4.84 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 117 | 101 | -$0.02 | 101 | +$0.42 |  | -$3.95 | -$1.48 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 117 | 109 | +$0.61 | 101 | +$0.61 |  | +$0.39 | +$1.99 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 117 | 82 | +$1.04 | 101 | +$1.13 |  | +$2.07 | +$3.70 |
| SL 15m, 3 min left, fav 90-97c, no stop | 33 | 32 | +$1.63 | 27 | +$1.05 |  | +$6.55 | +$7.36 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 33 | 23 | +$0.28 | 27 | +$0.26 |  | +$0.56 | +$0.41 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 33 | 26 | +$0.21 | 27 | -$0.06 |  | +$1.79 | +$0.56 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 33 | 32 | +$1.74 | 27 | +$1.16 |  | +$7.12 | +$7.92 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 33 | 24 | +$0.14 | 27 | +$0.17 |  | +$0.66 | -$0.18 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 33 | 28 | +$0.29 | 27 | +$0.23 |  | +$2.05 | +$0.59 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 33 | 32 | +$1.70 | 27 | +$1.09 |  | +$6.91 | +$7.72 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 33 | 23 | +$0.28 | 27 | +$0.26 |  | +$0.56 | +$0.41 |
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
| rest: at best bid | 1271 | 613 | -$119.99 |
| rest: favorite 70-90c | 698 | 496 | -$31.83 |
| rest: 3c under model | 1250 | 592 | -$120.47 |
| rest: 15m at best bid | 442 | 220 | -$25.79 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 5303 | $25445.90 | -$1945.90 | 22060 | 101c |
| pair bot: bid and 2c under | 8958 | $43844.30 | -$3184.30 | 38750 | 102c |
| pair bot: tight balance | 4355 | $21825.00 | -$1505.00 | 19230 | 103c |
| pair bot: all window, no balancing | 27787 | $120243.20 | -$10853.20 | 106070 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 8 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$14.04 | 13 | +$8.84 | 20 | +$5.20 | holding up |
| JUMP, hold to end [No] | +$4.32 | 80 | -$4.05 | 77 | +$8.37 | watch: only one half is positive |
| JUMP, sell +50% / -50% [No] | +$3.93 | 80 | +$2.42 | 77 | +$1.51 | holding up |
| JUMP, sell when bid beats model [No] | +$3.76 | 80 | +$1.43 | 77 | +$2.33 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$2.13 | 36 | +$2.05 | 39 | +$0.07 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.83 | 10 | +$0.82 | 11 | +$1.02 | unproven: under 30 trades |
| 15m, 3 min left, 90-95c, BTC $50+ | +$1.35 | 7 | +$0.56 | 9 | +$0.79 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$1.22 | 55 | +$0.86 | 46 | +$0.36 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$1.17 | 55 | +$3.01 | 46 | -$1.85 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.16 | 15 | +$0.12 | 12 | +$1.04 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.13 | 55 | +$0.81 | 46 | +$0.33 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.13 | 55 | +$0.81 | 46 | +$0.33 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.09 | 15 | +$0.05 | 12 | +$1.04 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, no stop | +$1.05 | 15 | +$0.01 | 12 | +$1.04 | unproven: under 30 trades |
| JUMP, sell when bid beats model [Both] | +$1.03 | 137 | -$1.63 | 143 | +$2.66 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.88 | 55 | +$0.90 | 46 | -$0.01 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.61 | 55 | +$2.24 | 46 | -$1.63 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.55 | 42 | -$0.28 | 47 | +$0.83 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.55 | 42 | -$0.28 | 47 | +$0.83 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$0.42 | 55 | +$1.33 | 46 | -$0.91 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.38 | 55 | +$1.80 | 46 | -$1.42 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.26 | 15 | -$0.01 | 12 | +$0.27 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.26 | 15 | -$0.01 | 12 | +$0.27 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | +$0.23 | 15 | +$0.14 | 12 | +$0.09 | unproven: under 30 trades |
| 5m volatility gap 3 sigma, 4 min left | +$0.22 | 7 | -$0.31 | 4 | +$0.53 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.18 | 42 | +$0.11 | 47 | +$0.07 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.17 | 15 | -$0.06 | 12 | +$0.23 | unproven: under 30 trades |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.05 | 4 | +$0.57 | 4 | -$0.51 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$0.02 | 42 | -$0.22 | 47 | +$0.24 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$0.01 | 42 | +$0.29 | 47 | -$0.28 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.06 | 15 | -$0.15 | 12 | +$0.09 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | -$0.21 | 20 | -$0.49 | 23 | +$0.28 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.53 | 20 | -$0.62 | 23 | +$0.10 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.53 | 20 | -$0.62 | 23 | +$0.10 | losing |
| JUMP, hold to end [Both] | -$0.54 | 137 | -$6.05 | 143 | +$5.50 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.64 | 20 | -$1.17 | 23 | +$0.54 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.85 | 20 | -$0.62 | 23 | -$0.24 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.86 | 20 | -$0.67 | 23 | -$0.19 | losing |
| SL 15m, 5 min left, fav 90-97c, no stop | -$1.02 | 21 | -$0.64 | 23 | -$0.38 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$1.04 | 20 | -$1.60 | 23 | +$0.56 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$1.57 | 42 | -$0.82 | 47 | -$0.75 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.83 | 42 | -$1.04 | 47 | -$0.79 | losing |
| near close underdog 5m | -$2.13 | 1 | -$1.06 | 1 | -$1.07 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, no stop | -$2.18 | 42 | -$1.39 | 47 | -$0.79 | losing |
| 15m momentum, 11 min left | -$2.23 | 67 | -$7.21 | 68 | +$4.98 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$2.33 | 12 | +$5.22 | 21 | -$7.55 | losing |
| JUMP, sell +50% / -50% [Both] | -$2.67 | 137 | -$2.19 | 143 | -$0.48 | losing |
| JUMP any second, sell when bid beats model [No] | -$3.95 | 214 | +$0.73 | 217 | -$4.68 | losing |
| JUMP, sell when bid beats model [Up] | -$4.63 | 73 | -$6.03 | 79 | +$1.40 | losing |
| 15m fade, 1 min left | -$4.72 | 7 | -$2.63 | 3 | -$2.09 | unproven: under 30 trades |
| stream copy: lock at 92%+ | -$7.44 | 290 | +$0.53 | 280 | -$7.98 | losing |
| JUMP, hold to end [Up] | -$8.23 | 73 | -$8.63 | 79 | +$0.40 | losing |
| JUMP, sell +50% / -50% [Up] | -$9.06 | 73 | -$7.42 | 79 | -$1.64 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$11.81 | 11 | -$2.79 | 14 | -$9.01 | unproven: under 30 trades |
| JUMP any second, sell when bid beats model [Both] | -$12.70 | 304 | -$4.63 | 309 | -$8.07 | losing |
| stream copy: 92%+ or call at 1:00 | -$13.47 | 324 | -$2.96 | 320 | -$10.51 | losing |
| JUMP any second, sell when bid beats model [Up] | -$24.91 | 207 | -$12.03 | 211 | -$12.88 | losing |
| 5m buy the 15c dip, sell +10% | -$110.58 | 252 | -$36.75 | 257 | -$73.82 | losing |
