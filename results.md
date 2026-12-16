# Paper results

Updated 2026-12-16 13:08 UTC. 980 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 29 | 29 | +$2.60 | 23 | +$2.01 |  | +$12.01 | +$12.01 |
| 15m, 3 min left, 90-95c, BTC $50+ | 24 | 24 | +$2.11 | 18 | +$1.53 |  | +$9.68 | +$9.68 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 18 | 17 | +$1.34 | 11 | +$0.60 |  | +$4.50 | +$5.35 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 54 | 35 | -$1.67 | 36 | -$2.51 |  | +$1.50 | -$3.43 |
| 5m underdog, 2 min left, 25-40c | 66 | 26 | +$20.94 | 36 | +$13.76 |  | +$24.99 | +$56.45 |
| 5m volatility gap 3 sigma, 4 min left | 13 | 12 | +$0.30 | 11 | +$0.22 |  | +$4.29 | +$4.29 |
| 15m momentum, 11 min left | 187 | 120 | +$4.86 | 150 | +$7.43 |  | +$31.71 | +$17.36 |
| 15m fade, 1 min left | 15 | 9 | +$1.97 | 10 | -$4.72 |  | -$2.97 | -$3.98 |
| 15m BTC-only model, 2 min left, 12c edge | 36 | 6 | -$17.59 | 26 | -$12.87 |  | -$17.13 | -$19.17 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 101 | 91 | +$5.06 | 81 | +$3.09 |  | +$22.84 | +$26.25 |
| 5m buy the 15c dip, sell +10% | 658 | 464 | -$104.95 | 566 | -$128.18 |  | -$281.72 | -$421.14 |
| JUMP, sell when bid beats model [Up] | 249 | 157 | -$14.22 | 171 | -$6.80 | -$47.87 | -$40.29 | -$59.94 |
| JUMP, sell when bid beats model [No] | 260 | 173 | +$10.78 | 177 | +$2.53 | +$31.35 | +$23.30 | +$36.60 |
| JUMP, sell when bid beats model [Both] | 435 | 287 | -$1.85 | 313 | -$0.82 | -$13.41 | -$33.27 | -$18.47 |
| JUMP, sell +50% / -50% [Up] | 249 | 165 | -$12.23 | 171 | -$11.71 | -$46.52 | -$28.31 | -$49.89 |
| JUMP, sell +50% / -50% [No] | 260 | 197 | +$5.93 | 177 | +$0.20 | +$25.53 | +$20.83 | +$25.69 |
| JUMP, sell +50% / -50% [Both] | 435 | 316 | -$2.96 | 313 | -$6.89 | -$19.04 | -$14.90 | -$12.28 |
| JUMP, hold to end [Up] | 249 | 184 | -$19.19 | 171 | -$9.08 | -$65.06 | -$63.09 | -$77.69 |
| JUMP, hold to end [No] | 260 | 213 | +$5.00 | 177 | +$0.69 | +$27.23 | +$25.57 | +$17.44 |
| JUMP, hold to end [Both] | 435 | 347 | -$7.41 | 313 | -$3.75 | -$27.23 | -$24.36 | -$33.95 |
| JUMP any second, sell when bid beats model [Up] | 469 | 244 | -$18.13 | 464 | -$21.86 | -$38.02 | -$58.44 | -$94.86 |
| JUMP any second, sell when bid beats model [No] | 483 | 243 | +$11.74 | 481 | -$3.09 | +$22.06 | +$14.65 | +$28.21 |
| JUMP any second, sell when bid beats model [Both] | 685 | 381 | -$5.37 | 681 | -$13.62 | -$1.53 | -$34.51 | -$35.01 |
| stream copy: lock at 92%+ | 629 | 577 | -$6.89 | 630 | -$8.48 |  | -$37.90 | -$36.39 |
| stream copy: 92%+ or call at 1:00 | 720 | 640 | -$10.80 | 715 | -$11.61 |  | -$49.81 | -$52.84 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 132 | 123 | -$0.17 | 104 | -$2.17 |  | -$1.34 | -$1.54 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 132 | 99 | +$2.67 | 104 | +$0.87 |  | +$7.23 | +$11.48 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 132 | 116 | +$3.74 | 104 | +$0.88 |  | +$15.56 | +$17.93 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 132 | 123 | +$0.46 | 104 | -$1.55 |  | +$1.55 | +$1.64 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 132 | 117 | +$2.50 | 104 | +$0.61 |  | +$11.95 | +$12.00 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 132 | 122 | +$3.18 | 104 | +$0.73 |  | +$11.97 | +$14.73 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 132 | 123 | +$0.28 | 104 | -$1.82 |  | +$0.56 | +$0.73 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 132 | 99 | +$2.67 | 104 | +$0.87 |  | +$7.23 | +$11.48 |
| SL 5m, 3 min left, fav 90-97c, no stop | 127 | 120 | +$1.83 | 110 | +$1.88 |  | +$7.23 | +$8.19 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 126 | 88 | +$1.13 | 110 | +$1.51 |  | +$2.02 | +$4.19 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 126 | 103 | +$1.34 | 110 | +$1.50 |  | +$0.88 | +$5.38 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 126 | 117 | +$0.86 | 110 | +$1.09 |  | +$5.04 | +$3.92 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 126 | 101 | +$1.38 | 110 | +$1.35 |  | +$0.55 | +$5.17 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 126 | 110 | +$0.66 | 110 | +$1.13 |  | -$0.68 | +$1.93 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 126 | 118 | +$1.29 | 110 | +$1.32 |  | +$3.80 | +$5.40 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 126 | 88 | +$1.13 | 110 | +$1.51 |  | +$2.02 | +$4.19 |
| SL 15m, 3 min left, fav 90-97c, no stop | 36 | 35 | +$1.91 | 30 | +$1.37 |  | +$7.97 | +$8.77 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 36 | 26 | +$0.56 | 30 | +$0.58 |  | +$1.08 | +$1.49 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 36 | 29 | +$0.49 | 30 | +$0.26 |  | +$2.31 | +$1.87 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 36 | 35 | +$2.02 | 30 | +$1.48 |  | +$8.53 | +$9.33 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 36 | 27 | +$0.43 | 30 | +$0.49 |  | +$1.18 | +$1.13 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 36 | 31 | +$0.57 | 30 | +$0.55 |  | +$3.46 | +$2.00 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 36 | 35 | +$1.98 | 30 | +$1.41 |  | +$8.32 | +$9.13 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 36 | 26 | +$0.56 | 30 | +$0.58 |  | +$1.08 | +$1.49 |
| SL 15m, 5 min left, fav 90-97c, no stop | 49 | 45 | -$0.64 | 47 | -$0.81 |  | -$7.46 | -$4.30 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 48 | 29 | -$0.29 | 46 | -$0.43 |  | -$0.72 | -$1.79 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 48 | 35 | -$0.44 | 46 | -$0.83 |  | -$0.92 | -$1.05 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 48 | 43 | -$0.39 | 46 | -$0.64 |  | -$6.37 | -$3.20 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 48 | 33 | +$0.23 | 46 | -$0.42 |  | +$0.94 | +$0.67 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 48 | 41 | +$0.30 | 46 | +$0.01 |  | -$1.13 | +$0.13 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 48 | 43 | -$0.28 | 46 | -$0.64 |  | -$5.88 | -$2.62 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 48 | 29 | -$0.29 | 46 | -$0.43 |  | -$0.72 | -$1.79 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 1414 | 683 | -$132.92 |
| rest: favorite 70-90c | 777 | 552 | -$36.02 |
| rest: 3c under model | 1391 | 660 | -$134.35 |
| rest: 15m at best bid | 490 | 244 | -$24.32 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 5904 | $28313.20 | -$2173.20 | 24570 | 101c |
| pair bot: bid and 2c under | 9937 | $48647.20 | -$3577.20 | 43000 | 102c |
| pair bot: tight balance | 4852 | $24297.50 | -$1677.50 | 21430 | 103c |
| pair bot: all window, no balancing | 30992 | $134154.80 | -$12054.80 | 118600 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 11 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$13.76 | 15 | +$6.74 | 21 | +$7.02 | holding up |
| 15m momentum, 11 min left | +$7.43 | 76 | -$4.04 | 74 | +$11.47 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$3.09 | 38 | +$2.30 | 43 | +$0.79 | holding up |
| JUMP, sell when bid beats model [No] | +$2.53 | 87 | +$2.05 | 90 | +$0.48 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.01 | 10 | +$0.82 | 13 | +$1.19 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, no stop | +$1.88 | 60 | +$3.36 | 50 | -$1.48 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $50+ | +$1.53 | 7 | +$0.56 | 11 | +$0.97 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.51 | 60 | +$1.15 | 50 | +$0.36 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.51 | 60 | +$1.15 | 50 | +$0.36 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$1.50 | 60 | +$1.21 | 50 | +$0.30 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.48 | 15 | +$0.12 | 15 | +$1.36 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.41 | 15 | +$0.05 | 15 | +$1.36 | holding up |
| SL 15m, 3 min left, fav 90-97c, no stop | +$1.37 | 15 | +$0.01 | 15 | +$1.36 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$1.35 | 60 | +$1.24 | 50 | +$0.10 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.32 | 60 | +$2.59 | 50 | -$1.27 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$1.13 | 60 | +$1.68 | 50 | -$0.55 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.09 | 60 | +$2.14 | 50 | -$1.06 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.88 | 46 | -$0.63 | 58 | +$1.52 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.87 | 46 | -$0.25 | 58 | +$1.12 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.87 | 46 | -$0.25 | 58 | +$1.12 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$0.73 | 46 | -$0.45 | 58 | +$1.19 | watch: only one half is positive |
| JUMP, hold to end [No] | +$0.69 | 87 | -$3.17 | 90 | +$3.86 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$0.61 | 46 | -$1.01 | 58 | +$1.63 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.60 | 4 | +$0.57 | 7 | +$0.03 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.58 | 15 | -$0.01 | 15 | +$0.59 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.58 | 15 | -$0.01 | 15 | +$0.59 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | +$0.55 | 15 | +$0.14 | 15 | +$0.41 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.49 | 15 | -$0.06 | 15 | +$0.54 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | +$0.26 | 15 | -$0.15 | 15 | +$0.41 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$0.22 | 7 | -$0.31 | 4 | +$0.53 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | +$0.20 | 87 | +$2.27 | 90 | -$2.07 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$0.01 | 22 | -$0.40 | 24 | +$0.40 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.42 | 22 | -$1.08 | 24 | +$0.66 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.43 | 22 | -$0.54 | 24 | +$0.11 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.43 | 22 | -$0.54 | 24 | +$0.11 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.64 | 22 | -$0.53 | 24 | -$0.11 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.64 | 22 | -$0.58 | 24 | -$0.06 | losing |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.81 | 23 | -$0.55 | 24 | -$0.26 | losing |
| JUMP, sell when bid beats model [Both] | -$0.82 | 148 | -$2.20 | 165 | +$1.38 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$0.83 | 22 | -$1.51 | 24 | +$0.69 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$1.55 | 46 | -$1.64 | 58 | +$0.09 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.82 | 46 | -$1.85 | 58 | +$0.03 | losing |
| near close underdog 5m | -$2.13 | 1 | -$1.06 | 1 | -$1.07 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, no stop | -$2.17 | 46 | -$2.20 | 58 | +$0.03 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$2.51 | 22 | +$0.93 | 14 | -$3.44 | losing |
| JUMP any second, sell when bid beats model [No] | -$3.09 | 240 | +$0.14 | 241 | -$3.24 | losing |
| JUMP, hold to end [Both] | -$3.75 | 148 | -$5.60 | 165 | +$1.85 | losing |
| 15m fade, 1 min left | -$4.72 | 7 | -$2.63 | 3 | -$2.09 | unproven: under 30 trades |
| JUMP, sell when bid beats model [Up] | -$6.80 | 79 | -$6.26 | 92 | -$0.54 | losing |
| JUMP, sell +50% / -50% [Both] | -$6.89 | 148 | -$3.36 | 165 | -$3.52 | losing |
| stream copy: lock at 92%+ | -$8.48 | 325 | -$1.03 | 305 | -$7.45 | losing |
| JUMP, hold to end [Up] | -$9.08 | 79 | -$8.11 | 92 | -$0.97 | losing |
| stream copy: 92%+ or call at 1:00 | -$11.61 | 361 | -$3.98 | 354 | -$7.63 | losing |
| JUMP, sell +50% / -50% [Up] | -$11.71 | 79 | -$8.41 | 92 | -$3.30 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$12.87 | 12 | -$3.86 | 14 | -$9.01 | unproven: under 30 trades |
| JUMP any second, sell when bid beats model [Both] | -$13.62 | 339 | -$8.48 | 342 | -$5.15 | losing |
| JUMP any second, sell when bid beats model [Up] | -$21.86 | 229 | -$15.22 | 235 | -$6.64 | losing |
| 5m buy the 15c dip, sell +10% | -$128.18 | 281 | -$44.90 | 285 | -$83.28 | losing |
