# Paper results

Updated 2026-12-18 01:18 UTC. 1527 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 41 | 41 | +$3.64 | 32 | +$2.70 |  | +$17.20 | +$17.20 |
| 15m, 3 min left, 90-95c, BTC $50+ | 36 | 36 | +$3.15 | 27 | +$2.22 |  | +$14.87 | +$14.87 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 29 | 28 | +$2.56 | 18 | +$1.36 |  | +$10.59 | +$11.44 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 73 | 48 | -$1.38 | 48 | -$0.78 |  | -$5.60 | -$4.12 |
| 5m underdog, 2 min left, 25-40c | 109 | 37 | +$19.19 | 63 | +$9.97 |  | +$26.85 | +$54.25 |
| 5m volatility gap 3 sigma, 4 min left | 26 | 25 | +$1.87 | 17 | +$0.99 |  | +$12.19 | +$12.19 |
| 15m momentum, 11 min left | 294 | 178 | -$9.19 | 240 | -$1.01 |  | -$7.84 | -$27.50 |
| 15m fade, 1 min left | 23 | 12 | -$2.35 | 17 | -$9.83 |  | -$9.22 | -$20.64 |
| 15m BTC-only model, 2 min left, 12c edge | 64 | 16 | -$12.00 | 44 | -$23.92 |  | -$19.15 | -$26.66 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 155 | 142 | +$9.27 | 119 | +$5.33 |  | +$40.26 | +$46.88 |
| 5m buy the 15c dip, sell +10% | 1029 | 732 | -$146.52 | 881 | -$177.92 |  | -$391.90 | -$591.67 |
| JUMP, sell when bid beats model [Up] | 385 | 240 | -$26.30 | 273 | -$22.05 | -$75.98 | -$67.11 | -$104.49 |
| JUMP, sell when bid beats model [No] | 398 | 255 | +$6.58 | 275 | -$3.82 | +$18.60 | +$16.39 | +$32.98 |
| JUMP, sell when bid beats model [Both] | 667 | 430 | -$14.15 | 485 | -$18.12 | -$47.84 | -$55.52 | -$50.34 |
| JUMP, sell +50% / -50% [Up] | 385 | 257 | -$17.86 | 273 | -$21.48 | -$65.15 | -$38.31 | -$67.40 |
| JUMP, sell +50% / -50% [No] | 398 | 292 | -$0.24 | 275 | -$4.71 | +$6.04 | +$6.15 | +$4.48 |
| JUMP, sell +50% / -50% [Both] | 667 | 477 | -$12.41 | 485 | -$20.16 | -$54.26 | -$35.76 | -$57.16 |
| JUMP, hold to end [Up] | 385 | 284 | -$30.37 | 273 | -$24.59 | -$99.78 | -$92.09 | -$124.89 |
| JUMP, hold to end [No] | 399 | 324 | +$3.70 | 276 | +$1.26 | +$20.36 | +$27.85 | +$13.47 |
| JUMP, hold to end [Both] | 668 | 532 | -$12.70 | 486 | -$15.81 | -$54.72 | -$28.80 | -$56.49 |
| JUMP any second, sell when bid beats model [Up] | 752 | 385 | -$36.86 | 747 | -$51.21 | -$63.03 | -$95.12 | -$138.23 |
| JUMP any second, sell when bid beats model [No] | 756 | 362 | +$3.61 | 753 | -$15.48 | +$13.07 | +$0.92 | +$13.45 |
| JUMP any second, sell when bid beats model [Both] | 1072 | 578 | -$27.47 | 1067 | -$44.67 | -$30.45 | -$86.87 | -$91.58 |
| stream copy: lock at 92%+ | 974 | 887 | -$18.59 | 973 | -$19.76 |  | -$70.92 | -$91.32 |
| stream copy: 92%+ or call at 1:00 | 1129 | 995 | -$23.97 | 1121 | -$21.24 |  | -$73.55 | -$110.91 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 202 | 187 | -$1.75 | 163 | -$3.12 |  | -$10.86 | -$9.73 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 202 | 147 | +$2.95 | 163 | +$1.05 |  | +$6.27 | +$11.97 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 202 | 172 | +$3.64 | 163 | +$0.35 |  | +$15.06 | +$16.96 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 202 | 187 | -$1.11 | 163 | -$2.49 |  | -$7.97 | -$6.55 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 202 | 176 | +$3.50 | 163 | +$1.56 |  | +$14.89 | +$16.57 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 202 | 185 | +$2.78 | 163 | +$0.31 |  | +$7.16 | +$12.33 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 202 | 187 | -$1.29 | 163 | -$2.76 |  | -$8.96 | -$7.46 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 202 | 147 | +$2.95 | 163 | +$1.05 |  | +$6.27 | +$11.97 |
| SL 5m, 3 min left, fav 90-97c, no stop | 192 | 179 | +$0.07 | 166 | +$1.63 |  | -$2.35 | -$1.08 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 191 | 130 | +$0.34 | 166 | +$1.02 |  | -$0.34 | +$1.64 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 191 | 153 | +$0.78 | 166 | +$0.69 |  | -$3.61 | +$1.97 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 191 | 176 | -$0.77 | 166 | +$0.91 |  | -$3.90 | -$4.64 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 191 | 150 | +$0.71 | 166 | +$1.18 |  | -$0.44 | +$2.08 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 191 | 164 | -$1.68 | 166 | -$0.48 |  | -$13.47 | -$10.60 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 191 | 177 | -$0.33 | 166 | +$1.11 |  | -$5.11 | -$3.12 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 191 | 130 | +$0.34 | 166 | +$1.02 |  | -$0.34 | +$1.64 |
| SL 15m, 3 min left, fav 90-97c, no stop | 55 | 54 | +$3.31 | 45 | +$2.39 |  | +$14.99 | +$15.79 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 55 | 42 | +$1.37 | 45 | +$1.07 |  | +$3.78 | +$5.34 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 55 | 47 | +$1.58 | 45 | +$0.96 |  | +$7.51 | +$7.27 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 55 | 54 | +$3.43 | 45 | +$2.50 |  | +$15.55 | +$16.35 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 55 | 44 | +$1.33 | 45 | +$0.96 |  | +$4.81 | +$5.47 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 55 | 50 | +$1.97 | 45 | +$1.57 |  | +$10.48 | +$9.02 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 55 | 54 | +$3.38 | 45 | +$2.43 |  | +$15.34 | +$16.15 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 55 | 42 | +$1.37 | 45 | +$1.07 |  | +$3.78 | +$5.34 |
| SL 15m, 5 min left, fav 90-97c, no stop | 65 | 61 | +$0.44 | 62 | +$0.18 |  | -$2.07 | +$1.09 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 64 | 40 | -$0.12 | 61 | -$0.43 |  | +$0.04 | -$1.25 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 64 | 49 | -$0.02 | 61 | -$0.51 |  | +$0.04 | +$0.93 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 64 | 58 | +$0.05 | 61 | -$0.28 |  | -$4.71 | -$1.03 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 64 | 46 | +$0.56 | 61 | -$0.23 |  | +$1.75 | +$2.13 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 64 | 55 | +$0.54 | 61 | +$0.09 |  | -$1.06 | +$1.16 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 64 | 58 | -$0.00 | 61 | -$0.41 |  | -$5.05 | -$1.29 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 64 | 40 | -$0.12 | 61 | -$0.43 |  | +$0.04 | -$1.25 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 2208 | 1067 | -$228.42 |
| rest: favorite 70-90c | 1235 | 871 | -$69.56 |
| rest: 3c under model | 2164 | 1023 | -$231.76 |
| rest: 15m at best bid | 764 | 381 | -$34.96 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 9314 | $45067.00 | -$3337.00 | 38860 | 101c |
| pair bot: bid and 2c under | 15650 | $77081.10 | -$5521.10 | 67860 | 102c |
| pair bot: tight balance | 7668 | $38605.20 | -$2555.20 | 34050 | 103c |
| pair bot: all window, no balancing | 49003 | $212518.20 | -$17428.20 | 188760 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 13 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$9.97 | 27 | +$7.52 | 36 | +$2.45 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$5.33 | 65 | +$0.95 | 54 | +$4.37 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.70 | 15 | +$1.26 | 17 | +$1.44 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$2.50 | 21 | +$0.59 | 24 | +$1.91 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.43 | 21 | +$0.52 | 24 | +$1.91 | holding up |
| SL 15m, 3 min left, fav 90-97c, no stop | +$2.39 | 21 | +$0.48 | 24 | +$1.91 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$2.22 | 11 | +$0.91 | 16 | +$1.31 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, no stop | +$1.63 | 88 | +$1.19 | 78 | +$0.44 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | +$1.57 | 21 | -$0.34 | 24 | +$1.91 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$1.56 | 72 | -$0.65 | 91 | +$2.22 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.36 | 8 | +$0.05 | 10 | +$1.31 | unproven: under 30 trades |
| JUMP, hold to end [No] | +$1.26 | 141 | +$2.25 | 135 | -$0.99 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$1.18 | 88 | +$0.25 | 78 | +$0.92 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.11 | 88 | +$0.49 | 78 | +$0.61 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.07 | 21 | -$0.13 | 24 | +$1.20 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$1.07 | 21 | -$0.13 | 24 | +$1.20 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.05 | 72 | -$0.28 | 91 | +$1.33 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.05 | 72 | -$0.28 | 91 | +$1.33 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.02 | 88 | +$0.92 | 78 | +$0.10 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.02 | 88 | +$0.92 | 78 | +$0.10 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$0.99 | 10 | +$0.10 | 7 | +$0.89 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.96 | 21 | -$0.15 | 24 | +$1.12 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | +$0.96 | 21 | -$0.37 | 24 | +$1.33 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.91 | 88 | +$0.20 | 78 | +$0.71 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$0.69 | 88 | +$0.43 | 78 | +$0.26 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.35 | 72 | -$0.44 | 91 | +$0.79 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$0.31 | 72 | -$0.53 | 91 | +$0.84 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$0.18 | 38 | -$1.58 | 24 | +$1.76 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$0.09 | 37 | -$0.77 | 24 | +$0.86 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.23 | 37 | -$0.81 | 24 | +$0.58 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.28 | 37 | -$1.41 | 24 | +$1.13 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.41 | 37 | -$1.42 | 24 | +$1.01 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.43 | 37 | -$0.49 | 24 | +$0.06 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.43 | 37 | -$0.49 | 24 | +$0.06 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.48 | 88 | -$0.21 | 78 | -$0.27 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$0.51 | 37 | -$1.34 | 24 | +$0.83 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$0.78 | 22 | +$0.93 | 26 | -$1.71 | losing |
| 15m momentum, 11 min left | -$1.01 | 118 | +$0.65 | 122 | -$1.67 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$2.49 | 72 | -$2.80 | 91 | +$0.31 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.76 | 72 | -$3.05 | 91 | +$0.29 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$3.12 | 72 | -$3.41 | 91 | +$0.29 | losing |
| JUMP, sell when bid beats model [No] | -$3.82 | 141 | +$4.59 | 134 | -$8.41 | losing |
| near close underdog 5m | -$4.27 | 2 | -$2.13 | 2 | -$2.14 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$4.71 | 141 | +$4.22 | 134 | -$8.93 | losing |
| 15m fade, 1 min left | -$9.83 | 8 | -$3.68 | 9 | -$6.15 | unproven: under 30 trades |
| JUMP any second, sell when bid beats model [No] | -$15.48 | 376 | -$2.96 | 377 | -$12.52 | losing |
| JUMP, hold to end [Both] | -$15.81 | 244 | +$2.01 | 242 | -$17.82 | losing |
| JUMP, sell when bid beats model [Both] | -$18.12 | 244 | +$0.66 | 241 | -$18.79 | losing |
| stream copy: lock at 92%+ | -$19.76 | 492 | -$7.66 | 481 | -$12.11 | losing |
| JUMP, sell +50% / -50% [Both] | -$20.16 | 244 | -$1.72 | 241 | -$18.44 | losing |
| stream copy: 92%+ or call at 1:00 | -$21.24 | 559 | -$14.29 | 562 | -$6.95 | losing |
| JUMP, sell +50% / -50% [Up] | -$21.48 | 126 | -$9.21 | 147 | -$12.26 | losing |
| JUMP, sell when bid beats model [Up] | -$22.05 | 126 | -$5.99 | 147 | -$16.06 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$23.92 | 19 | -$11.31 | 25 | -$12.61 | losing |
| JUMP, hold to end [Up] | -$24.59 | 126 | -$6.84 | 147 | -$17.75 | losing |
| JUMP any second, sell when bid beats model [Both] | -$44.67 | 532 | -$13.80 | 535 | -$30.87 | losing |
| JUMP any second, sell when bid beats model [Up] | -$51.21 | 364 | -$25.30 | 383 | -$25.91 | losing |
| 5m buy the 15c dip, sell +10% | -$177.92 | 437 | -$84.15 | 444 | -$93.76 | losing |
