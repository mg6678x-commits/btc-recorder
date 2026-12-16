# Paper results

Updated 2026-12-16 17:09 UTC. 1044 windows traded. No real money.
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
| 5m underdog, 2 min left, 25-40c | 78 | 27 | +$11.70 | 45 | +$4.29 |  | +$14.74 | +$46.20 |
| 5m volatility gap 3 sigma, 4 min left | 14 | 13 | +$0.51 | 11 | +$0.22 |  | +$5.37 | +$5.37 |
| 15m momentum, 11 min left | 202 | 127 | +$2.01 | 163 | +$6.73 |  | +$22.90 | +$9.63 |
| 15m fade, 1 min left | 16 | 9 | +$0.95 | 11 | -$5.79 |  | -$5.00 | -$9.07 |
| 15m BTC-only model, 2 min left, 12c edge | 38 | 8 | -$14.39 | 27 | -$10.70 |  | -$12.94 | -$14.98 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 104 | 94 | +$5.52 | 83 | +$3.48 |  | +$25.12 | +$28.54 |
| 5m buy the 15c dip, sell +10% | 703 | 504 | -$98.00 | 604 | -$123.70 |  | -$260.43 | -$386.24 |
| JUMP, sell when bid beats model [Up] | 262 | 162 | -$17.28 | 182 | -$8.77 | -$58.56 | -$45.26 | -$67.07 |
| JUMP, sell when bid beats model [No] | 285 | 181 | +$5.66 | 193 | -$1.98 | +$22.73 | +$15.10 | +$27.41 |
| JUMP, sell when bid beats model [Both] | 465 | 298 | -$7.48 | 335 | -$5.78 | -$24.38 | -$42.22 | -$28.89 |
| JUMP, sell +50% / -50% [Up] | 262 | 173 | -$12.63 | 182 | -$12.44 | -$53.46 | -$28.16 | -$50.78 |
| JUMP, sell +50% / -50% [No] | 285 | 209 | +$0.57 | 193 | -$2.40 | +$17.00 | +$10.10 | +$9.60 |
| JUMP, sell +50% / -50% [Both] | 465 | 333 | -$6.64 | 335 | -$8.74 | -$26.69 | -$24.70 | -$30.56 |
| JUMP, hold to end [Up] | 262 | 192 | -$20.03 | 182 | -$9.21 | -$77.59 | -$64.19 | -$80.59 |
| JUMP, hold to end [No] | 285 | 229 | -$0.73 | 193 | -$1.98 | +$17.58 | +$13.78 | -$7.33 |
| JUMP, hold to end [Both] | 465 | 368 | -$9.75 | 335 | -$4.99 | -$34.02 | -$40.97 | -$49.81 |
| JUMP any second, sell when bid beats model [Up] | 503 | 253 | -$25.28 | 498 | -$31.42 | -$46.79 | -$68.81 | -$104.99 |
| JUMP any second, sell when bid beats model [No] | 524 | 254 | +$6.55 | 522 | -$8.43 | +$15.78 | +$6.93 | +$18.14 |
| JUMP any second, sell when bid beats model [Both] | 733 | 395 | -$13.04 | 729 | -$22.17 | -$11.85 | -$44.07 | -$46.78 |
| stream copy: lock at 92%+ | 672 | 612 | -$12.26 | 672 | -$12.92 |  | -$59.81 | -$62.96 |
| stream copy: 92%+ or call at 1:00 | 768 | 678 | -$17.56 | 761 | -$17.60 |  | -$72.03 | -$83.72 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 136 | 126 | -$1.03 | 107 | -$3.07 |  | -$5.62 | -$5.83 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 136 | 101 | +$2.51 | 107 | +$0.65 |  | +$6.75 | +$10.63 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 136 | 119 | +$3.61 | 107 | +$0.43 |  | +$14.89 | +$17.26 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 136 | 126 | -$0.40 | 107 | -$2.44 |  | -$2.74 | -$2.65 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 136 | 120 | +$2.23 | 107 | +$0.26 |  | +$10.63 | +$10.67 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 136 | 125 | +$2.77 | 107 | +$0.20 |  | +$9.94 | +$12.70 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 136 | 126 | -$0.58 | 107 | -$2.72 |  | -$3.72 | -$3.56 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 136 | 101 | +$2.51 | 107 | +$0.65 |  | +$6.75 | +$10.63 |
| SL 5m, 3 min left, fav 90-97c, no stop | 133 | 125 | +$1.22 | 115 | +$1.20 |  | +$3.46 | +$5.03 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 132 | 91 | +$1.01 | 115 | +$1.35 |  | +$2.05 | +$3.88 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 132 | 107 | +$1.12 | 115 | +$0.94 |  | -$0.38 | +$4.10 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 132 | 122 | +$0.34 | 115 | +$0.48 |  | +$1.71 | +$1.21 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 132 | 105 | +$0.98 | 115 | +$0.86 |  | -$0.38 | +$2.99 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 132 | 114 | +$0.14 | 115 | +$0.45 |  | -$2.88 | -$0.87 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 132 | 123 | +$0.75 | 115 | +$0.68 |  | +$0.36 | +$2.57 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 132 | 91 | +$1.01 | 115 | +$1.35 |  | +$2.05 | +$3.88 |
| SL 15m, 3 min left, fav 90-97c, no stop | 40 | 39 | +$2.13 | 33 | +$1.55 |  | +$9.06 | +$9.86 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 40 | 28 | +$0.40 | 33 | +$0.46 |  | +$0.36 | +$0.64 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 40 | 32 | +$0.40 | 33 | +$0.11 |  | +$1.65 | +$1.34 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 40 | 39 | +$2.24 | 33 | +$1.66 |  | +$9.62 | +$10.42 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 40 | 30 | +$0.35 | 33 | +$0.35 |  | +$0.60 | +$0.71 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 40 | 35 | +$0.79 | 33 | +$0.73 |  | +$4.55 | +$3.09 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 40 | 39 | +$2.20 | 33 | +$1.59 |  | +$9.41 | +$10.22 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 40 | 28 | +$0.40 | 33 | +$0.46 |  | +$0.36 | +$0.64 |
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
| rest: at best bid | 1509 | 730 | -$136.18 |
| rest: favorite 70-90c | 841 | 594 | -$44.01 |
| rest: 3c under model | 1485 | 706 | -$136.93 |
| rest: 15m at best bid | 522 | 260 | -$23.82 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 6376 | $30624.70 | -$2154.70 | 26630 | 101c |
| pair bot: bid and 2c under | 10739 | $52641.30 | -$3701.30 | 46590 | 102c |
| pair bot: tight balance | 5242 | $26286.40 | -$1746.40 | 23220 | 103c |
| pair bot: all window, no balancing | 33492 | $145348.10 | -$12398.10 | 129100 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 12 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 15m momentum, 11 min left | +$6.73 | 80 | -$4.03 | 83 | +$10.76 | watch: only one half is positive |
| 5m underdog, 2 min left, 25-40c | +$4.29 | 16 | +$5.69 | 29 | -$1.41 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$3.48 | 43 | +$2.15 | 40 | +$1.33 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.15 | 10 | +$0.82 | 15 | +$1.33 | unproven: under 30 trades |
| 15m, 3 min left, 90-95c, BTC $50+ | +$1.67 | 7 | +$0.56 | 13 | +$1.11 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.66 | 16 | +$0.15 | 17 | +$1.51 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.59 | 16 | +$0.08 | 17 | +$1.51 | holding up |
| SL 15m, 3 min left, fav 90-97c, no stop | +$1.55 | 16 | +$0.04 | 17 | +$1.51 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.35 | 61 | +$1.21 | 54 | +$0.14 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.35 | 61 | +$1.21 | 54 | +$0.14 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$1.20 | 61 | +$3.42 | 54 | -$2.22 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$0.94 | 61 | +$1.27 | 54 | -$0.33 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.86 | 61 | +$1.30 | 54 | -$0.44 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | +$0.73 | 16 | +$0.17 | 17 | +$0.56 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.68 | 61 | +$2.65 | 54 | -$1.97 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.65 | 50 | +$0.02 | 57 | +$0.63 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.65 | 50 | +$0.02 | 57 | +$0.63 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.60 | 6 | -$0.27 | 5 | +$0.86 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.48 | 61 | +$2.20 | 54 | -$1.73 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.46 | 16 | +$0.02 | 17 | +$0.44 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.46 | 16 | +$0.02 | 17 | +$0.44 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$0.45 | 61 | +$1.74 | 54 | -$1.29 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.43 | 50 | -$0.36 | 57 | +$0.79 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.35 | 16 | -$0.03 | 17 | +$0.38 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$0.26 | 50 | -$0.74 | 57 | +$1.00 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$0.22 | 7 | -$0.31 | 4 | +$0.53 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$0.20 | 50 | -$0.18 | 57 | +$0.38 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | +$0.11 | 16 | -$0.12 | 17 | +$0.23 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$0.11 | 26 | +$0.01 | 22 | +$0.10 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.31 | 26 | -$0.67 | 22 | +$0.36 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.32 | 26 | -$0.36 | 22 | +$0.04 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.32 | 26 | -$0.36 | 22 | +$0.04 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.53 | 26 | -$0.12 | 22 | -$0.42 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.54 | 26 | -$0.17 | 22 | -$0.37 | losing |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.70 | 27 | -$0.14 | 22 | -$0.56 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$0.72 | 26 | -$1.10 | 22 | +$0.38 | losing |
| JUMP, hold to end [No] | -$1.98 | 94 | -$1.41 | 99 | -$0.57 | losing |
| JUMP, sell when bid beats model [No] | -$1.98 | 94 | +$3.19 | 99 | -$5.18 | losing |
| JUMP, sell +50% / -50% [No] | -$2.40 | 94 | +$3.74 | 99 | -$6.14 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$2.44 | 50 | -$1.36 | 57 | -$1.08 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$2.51 | 22 | +$0.93 | 14 | -$3.44 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.72 | 50 | -$1.58 | 57 | -$1.14 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$3.07 | 50 | -$1.93 | 57 | -$1.14 | losing |
| near close underdog 5m | -$4.27 | 2 | -$2.13 | 2 | -$2.14 | unproven: under 30 trades |
| JUMP, hold to end [Both] | -$4.99 | 161 | -$3.27 | 174 | -$1.73 | losing |
| JUMP, sell when bid beats model [Both] | -$5.78 | 161 | -$1.48 | 174 | -$4.30 | losing |
| 15m fade, 1 min left | -$5.79 | 7 | -$2.63 | 4 | -$3.15 | unproven: under 30 trades |
| JUMP any second, sell when bid beats model [No] | -$8.43 | 257 | +$2.02 | 265 | -$10.44 | losing |
| JUMP, sell +50% / -50% [Both] | -$8.74 | 161 | -$2.78 | 174 | -$5.96 | losing |
| JUMP, sell when bid beats model [Up] | -$8.77 | 86 | -$6.45 | 96 | -$2.32 | losing |
| JUMP, hold to end [Up] | -$9.21 | 86 | -$7.29 | 96 | -$1.92 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$10.70 | 12 | -$3.86 | 15 | -$6.83 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [Up] | -$12.44 | 86 | -$9.07 | 96 | -$3.37 | losing |
| stream copy: lock at 92%+ | -$12.92 | 347 | -$1.73 | 325 | -$11.19 | losing |
| stream copy: 92%+ or call at 1:00 | -$17.60 | 388 | -$3.20 | 373 | -$14.40 | losing |
| JUMP any second, sell when bid beats model [Both] | -$22.17 | 366 | -$7.64 | 363 | -$14.53 | losing |
| JUMP any second, sell when bid beats model [Up] | -$31.42 | 249 | -$16.23 | 249 | -$15.19 | losing |
| 5m buy the 15c dip, sell +10% | -$123.70 | 303 | -$53.77 | 301 | -$69.94 | losing |
