# Paper results

Updated 2026-12-17 13:14 UTC. 1333 windows traded. No real money.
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
| 5m underdog, 2 min left, 25-40c | 98 | 32 | +$13.26 | 57 | +$9.10 |  | +$24.98 | +$52.38 |
| 5m volatility gap 3 sigma, 4 min left | 21 | 20 | +$1.36 | 14 | +$0.69 |  | +$9.61 | +$9.61 |
| 15m momentum, 11 min left | 252 | 154 | -$7.98 | 205 | -$1.91 |  | +$3.98 | -$15.84 |
| 15m fade, 1 min left | 21 | 10 | -$2.52 | 15 | -$10.04 |  | -$9.49 | -$20.91 |
| 15m BTC-only model, 2 min left, 12c edge | 57 | 13 | -$9.59 | 40 | -$22.24 |  | -$14.23 | -$17.28 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 138 | 126 | +$8.10 | 106 | +$4.73 |  | +$35.59 | +$41.16 |
| 5m buy the 15c dip, sell +10% | 899 | 636 | -$130.73 | 774 | -$160.00 |  | -$343.50 | -$523.70 |
| JUMP, sell when bid beats model [Up] | 337 | 213 | -$20.88 | 234 | -$16.32 | -$66.30 | -$51.15 | -$80.81 |
| JUMP, sell when bid beats model [No] | 352 | 225 | +$6.87 | 247 | -$2.73 | +$23.35 | +$16.42 | +$35.17 |
| JUMP, sell when bid beats model [Both] | 586 | 380 | -$9.49 | 426 | -$12.06 | -$31.97 | -$42.88 | -$30.81 |
| JUMP, sell +50% / -50% [Up] | 337 | 226 | -$15.59 | 234 | -$18.74 | -$60.14 | -$30.87 | -$59.82 |
| JUMP, sell +50% / -50% [No] | 352 | 260 | +$2.39 | 247 | -$2.46 | +$18.28 | +$15.33 | +$18.32 |
| JUMP, sell +50% / -50% [Both] | 586 | 422 | -$8.51 | 426 | -$15.30 | -$37.11 | -$22.50 | -$38.02 |
| JUMP, hold to end [Up] | 337 | 248 | -$27.47 | 234 | -$21.37 | -$97.85 | -$82.69 | -$110.58 |
| JUMP, hold to end [No] | 353 | 287 | +$4.92 | 248 | +$2.10 | +$23.62 | +$34.80 | +$19.89 |
| JUMP, hold to end [Both] | 587 | 466 | -$12.95 | 427 | -$13.48 | -$55.03 | -$42.50 | -$62.23 |
| JUMP any second, sell when bid beats model [Up] | 653 | 340 | -$28.12 | 648 | -$39.07 | -$51.32 | -$80.59 | -$113.14 |
| JUMP any second, sell when bid beats model [No] | 655 | 315 | +$5.93 | 652 | -$11.42 | +$16.52 | +$6.37 | +$22.56 |
| JUMP any second, sell when bid beats model [Both] | 932 | 505 | -$21.29 | 927 | -$34.20 | -$22.65 | -$66.74 | -$63.23 |
| stream copy: lock at 92%+ | 857 | 784 | -$12.64 | 857 | -$13.42 |  | -$59.52 | -$65.82 |
| stream copy: 92%+ or call at 1:00 | 984 | 872 | -$19.25 | 977 | -$16.34 |  | -$58.91 | -$86.68 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 181 | 168 | -$1.08 | 145 | -$2.43 |  | -$6.24 | -$6.31 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 181 | 132 | +$2.57 | 145 | +$0.47 |  | +$6.00 | +$10.33 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 181 | 153 | +$2.87 | 145 | -$0.33 |  | +$12.54 | +$13.24 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 181 | 168 | -$0.45 | 145 | -$1.80 |  | -$3.35 | -$3.13 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 181 | 157 | +$2.78 | 145 | +$0.92 |  | +$12.59 | +$13.06 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 181 | 166 | +$2.69 | 145 | +$0.46 |  | +$8.03 | +$11.99 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 181 | 168 | -$0.63 | 145 | -$2.08 |  | -$4.34 | -$4.04 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 181 | 132 | +$2.57 | 145 | +$0.47 |  | +$6.00 | +$10.33 |
| SL 5m, 3 min left, fav 90-97c, no stop | 168 | 156 | -$0.62 | 146 | +$0.18 |  | -$5.20 | -$4.43 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 167 | 113 | +$0.46 | 146 | +$1.02 |  | +$0.97 | +$2.18 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 167 | 134 | +$0.71 | 146 | +$0.25 |  | -$3.72 | +$1.58 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 167 | 153 | -$1.45 | 146 | -$0.54 |  | -$6.75 | -$7.99 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 167 | 132 | +$1.10 | 146 | +$1.08 |  | -$0.58 | +$3.26 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 167 | 143 | -$1.73 | 146 | -$1.00 |  | -$13.58 | -$10.65 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 167 | 154 | -$1.01 | 146 | -$0.34 |  | -$7.97 | -$6.47 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 167 | 113 | +$0.46 | 146 | +$1.02 |  | +$0.97 | +$2.18 |
| SL 15m, 3 min left, fav 90-97c, no stop | 49 | 48 | +$2.86 | 39 | +$1.93 |  | +$12.74 | +$13.55 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 49 | 37 | +$1.13 | 39 | +$0.84 |  | +$3.19 | +$4.26 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 49 | 41 | +$1.13 | 39 | +$0.50 |  | +$5.27 | +$5.02 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 49 | 48 | +$2.98 | 39 | +$2.04 |  | +$13.30 | +$14.11 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 49 | 39 | +$1.09 | 39 | +$0.73 |  | +$4.23 | +$4.39 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 49 | 44 | +$1.53 | 39 | +$1.11 |  | +$8.24 | +$6.78 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 49 | 48 | +$2.94 | 39 | +$1.97 |  | +$13.10 | +$13.90 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 49 | 37 | +$1.13 | 39 | +$0.84 |  | +$3.19 | +$4.26 |
| SL 15m, 5 min left, fav 90-97c, no stop | 60 | 56 | +$0.11 | 57 | -$0.13 |  | -$3.70 | -$0.55 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 59 | 36 | -$0.29 | 56 | -$0.54 |  | -$0.25 | -$1.98 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 59 | 45 | -$0.04 | 56 | -$0.48 |  | +$0.44 | +$0.89 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 59 | 53 | -$0.28 | 56 | -$0.59 |  | -$6.34 | -$2.66 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 59 | 42 | +$0.45 | 56 | -$0.30 |  | +$1.73 | +$1.66 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 59 | 51 | +$0.53 | 56 | +$0.11 |  | -$0.54 | +$1.23 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 59 | 53 | -$0.33 | 56 | -$0.72 |  | -$6.68 | -$2.92 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 59 | 36 | -$0.29 | 56 | -$0.54 |  | -$0.25 | -$1.98 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 1928 | 932 | -$199.24 |
| rest: favorite 70-90c | 1077 | 762 | -$57.36 |
| rest: 3c under model | 1891 | 895 | -$203.25 |
| rest: 15m at best bid | 666 | 332 | -$28.14 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 8131 | $39290.60 | -$2910.60 | 33960 | 101c |
| pair bot: bid and 2c under | 13623 | $67057.80 | -$4887.80 | 59000 | 102c |
| pair bot: tight balance | 6689 | $33705.60 | -$2265.60 | 29700 | 104c |
| pair bot: all window, no balancing | 42700 | $185033.10 | -$15903.10 | 164050 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 6 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$9.10 | 23 | +$6.24 | 34 | +$2.86 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$4.73 | 57 | +$2.49 | 49 | +$2.24 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.44 | 13 | +$1.07 | 16 | +$1.37 | unproven: under 30 trades |
| JUMP, hold to end [No] | +$2.10 | 116 | -$0.33 | 132 | +$2.43 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$2.04 | 19 | +$0.40 | 20 | +$1.64 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.97 | 19 | +$0.34 | 20 | +$1.64 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$1.97 | 10 | +$0.82 | 14 | +$1.15 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, no stop | +$1.93 | 19 | +$0.30 | 20 | +$1.64 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.36 | 8 | +$0.05 | 10 | +$1.31 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | +$1.11 | 19 | -$0.53 | 20 | +$1.64 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$1.08 | 79 | +$0.64 | 67 | +$0.43 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.02 | 79 | +$1.32 | 67 | -$0.29 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.02 | 79 | +$1.32 | 67 | -$0.29 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$0.92 | 63 | -$0.84 | 82 | +$1.76 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.84 | 19 | -$0.32 | 20 | +$1.16 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.84 | 19 | -$0.32 | 20 | +$1.16 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.73 | 19 | -$0.34 | 20 | +$1.07 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$0.69 | 9 | -$0.08 | 5 | +$0.77 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -20c | +$0.50 | 19 | -$0.56 | 20 | +$1.05 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.47 | 63 | -$0.24 | 82 | +$0.71 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.47 | 63 | -$0.24 | 82 | +$0.71 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$0.46 | 63 | -$0.18 | 82 | +$0.64 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$0.25 | 79 | +$1.28 | 67 | -$1.03 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, no stop | +$0.18 | 79 | +$2.35 | 67 | -$2.17 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$0.11 | 30 | -$0.04 | 26 | +$0.15 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.13 | 31 | -$0.91 | 26 | +$0.77 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.30 | 30 | -$0.81 | 26 | +$0.51 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.33 | 63 | -$0.59 | 82 | +$0.27 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.34 | 79 | +$1.65 | 67 | -$1.99 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$0.48 | 30 | -$1.09 | 26 | +$0.61 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.54 | 30 | -$0.49 | 26 | -$0.05 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.54 | 30 | -$0.49 | 26 | -$0.05 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.54 | 79 | +$1.35 | 67 | -$1.89 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.59 | 30 | -$0.74 | 26 | +$0.14 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.72 | 30 | -$0.74 | 26 | +$0.02 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$0.78 | 22 | +$0.93 | 26 | -$1.71 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.00 | 79 | +$1.01 | 67 | -$2.01 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$1.80 | 63 | -$2.27 | 82 | +$0.47 | losing |
| 15m momentum, 11 min left | -$1.91 | 103 | -$1.37 | 102 | -$0.54 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.08 | 63 | -$2.52 | 82 | +$0.45 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$2.43 | 63 | -$2.88 | 82 | +$0.45 | losing |
| JUMP, sell +50% / -50% [No] | -$2.46 | 116 | +$4.46 | 131 | -$6.92 | losing |
| JUMP, sell when bid beats model [No] | -$2.73 | 116 | +$4.58 | 131 | -$7.31 | losing |
| near close underdog 5m | -$4.27 | 2 | -$2.13 | 2 | -$2.14 | unproven: under 30 trades |
| 15m fade, 1 min left | -$10.04 | 8 | -$3.68 | 7 | -$6.36 | unproven: under 30 trades |
| JUMP any second, sell when bid beats model [No] | -$11.42 | 325 | -$1.78 | 327 | -$9.63 | losing |
| JUMP, sell when bid beats model [Both] | -$12.06 | 211 | +$0.90 | 215 | -$12.96 | losing |
| stream copy: lock at 92%+ | -$13.42 | 434 | -$5.94 | 423 | -$7.48 | losing |
| JUMP, hold to end [Both] | -$13.48 | 211 | +$0.71 | 216 | -$14.19 | losing |
| JUMP, sell +50% / -50% [Both] | -$15.30 | 211 | -$0.78 | 215 | -$14.52 | losing |
| JUMP, sell when bid beats model [Up] | -$16.32 | 118 | -$5.73 | 116 | -$10.59 | losing |
| stream copy: 92%+ or call at 1:00 | -$16.34 | 490 | -$10.64 | 487 | -$5.71 | losing |
| JUMP, sell +50% / -50% [Up] | -$18.74 | 118 | -$8.51 | 116 | -$10.23 | losing |
| JUMP, hold to end [Up] | -$21.37 | 118 | -$5.55 | 116 | -$15.82 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$22.24 | 18 | -$10.25 | 22 | -$12.00 | losing |
| JUMP any second, sell when bid beats model [Both] | -$34.20 | 467 | -$8.53 | 460 | -$25.67 | losing |
| JUMP any second, sell when bid beats model [Up] | -$39.07 | 326 | -$20.88 | 322 | -$18.18 | losing |
| 5m buy the 15c dip, sell +10% | -$160.00 | 386 | -$72.46 | 388 | -$87.55 | losing |
