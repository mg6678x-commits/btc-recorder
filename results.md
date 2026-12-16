# Paper results

Updated 2026-12-16 11:08 UTC. 948 windows traded. No real money.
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
| 5m underdog, 2 min left, 25-40c | 64 | 25 | +$19.93 | 34 | +$13.00 |  | +$25.00 | +$56.46 |
| 5m volatility gap 3 sigma, 4 min left | 13 | 12 | +$0.30 | 11 | +$0.22 |  | +$4.29 | +$4.29 |
| 15m momentum, 11 min left | 180 | 114 | -$3.64 | 144 | -$0.28 |  | -$7.05 | -$24.39 |
| 15m fade, 1 min left | 15 | 9 | +$1.97 | 10 | -$4.72 |  | -$2.97 | -$3.98 |
| 15m BTC-only model, 2 min left, 12c edge | 36 | 6 | -$17.59 | 26 | -$12.87 |  | -$17.13 | -$19.17 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 99 | 89 | +$4.77 | 79 | +$2.83 |  | +$21.37 | +$24.78 |
| 5m buy the 15c dip, sell +10% | 636 | 448 | -$101.19 | 547 | -$120.26 |  | -$266.79 | -$403.31 |
| JUMP, sell when bid beats model [Up] | 237 | 150 | -$13.09 | 163 | -$4.66 | -$45.75 | -$37.13 | -$55.25 |
| JUMP, sell when bid beats model [No] | 246 | 167 | +$11.36 | 166 | +$4.00 | +$33.13 | +$23.90 | +$39.78 |
| JUMP, sell when bid beats model [Both] | 417 | 280 | +$0.49 | 298 | +$1.82 | -$7.20 | -$29.35 | -$10.79 |
| JUMP, sell +50% / -50% [Up] | 237 | 159 | -$10.08 | 163 | -$9.19 | -$39.99 | -$21.52 | -$40.06 |
| JUMP, sell +50% / -50% [No] | 246 | 191 | +$9.35 | 166 | +$3.68 | +$32.94 | +$26.41 | +$37.89 |
| JUMP, sell +50% / -50% [Both] | 417 | 309 | +$2.44 | 298 | -$2.47 | -$6.35 | -$5.21 | +$6.80 |
| JUMP, hold to end [Up] | 237 | 177 | -$15.56 | 163 | -$5.39 | -$55.79 | -$52.53 | -$62.33 |
| JUMP, hold to end [No] | 246 | 205 | +$8.48 | 166 | +$3.66 | +$31.87 | +$32.35 | +$34.34 |
| JUMP, hold to end [Both] | 417 | 339 | +$0.69 | 298 | +$2.51 | -$8.86 | -$8.25 | -$3.76 |
| JUMP any second, sell when bid beats model [Up] | 448 | 234 | -$18.48 | 444 | -$22.57 | -$37.78 | -$56.89 | -$94.91 |
| JUMP any second, sell when bid beats model [No] | 467 | 237 | +$11.29 | 465 | -$3.06 | +$21.49 | +$13.14 | +$28.11 |
| JUMP any second, sell when bid beats model [Both] | 663 | 374 | -$1.74 | 660 | -$9.77 | +$5.20 | -$29.34 | -$26.96 |
| stream copy: lock at 92%+ | 610 | 560 | -$6.23 | 612 | -$7.72 |  | -$33.67 | -$32.98 |
| stream copy: 92%+ or call at 1:00 | 697 | 619 | -$11.77 | 693 | -$12.43 |  | -$53.76 | -$57.61 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 127 | 119 | +$0.54 | 99 | -$1.41 |  | +$2.77 | +$2.05 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 127 | 96 | +$2.72 | 99 | +$1.01 |  | +$7.77 | +$11.89 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 127 | 112 | +$3.74 | 99 | +$0.95 |  | +$16.10 | +$17.95 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 127 | 119 | +$1.15 | 99 | -$0.80 |  | +$5.55 | +$5.12 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 127 | 113 | +$2.37 | 99 | +$0.79 |  | +$11.86 | +$11.39 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 127 | 118 | +$3.31 | 99 | +$0.78 |  | +$13.18 | +$15.43 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 127 | 119 | +$0.99 | 99 | -$1.06 |  | +$4.67 | +$4.32 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 127 | 96 | +$2.72 | 99 | +$1.01 |  | +$7.77 | +$11.89 |
| SL 5m, 3 min left, fav 90-97c, no stop | 125 | 118 | +$1.69 | 108 | +$1.71 |  | +$6.54 | +$7.50 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 124 | 88 | +$1.36 | 108 | +$1.46 |  | +$2.47 | +$5.20 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 124 | 101 | +$1.21 | 108 | +$1.34 |  | +$0.42 | +$4.69 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 124 | 115 | +$0.72 | 108 | +$0.92 |  | +$4.35 | +$3.23 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 124 | 100 | +$1.45 | 108 | +$1.18 |  | +$0.86 | +$5.58 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 124 | 108 | +$0.52 | 108 | +$0.96 |  | -$1.37 | +$1.24 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 124 | 116 | +$1.15 | 108 | +$1.15 |  | +$3.11 | +$4.71 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 124 | 88 | +$1.36 | 108 | +$1.46 |  | +$2.47 | +$5.20 |
| SL 15m, 3 min left, fav 90-97c, no stop | 36 | 35 | +$1.91 | 30 | +$1.37 |  | +$7.97 | +$8.77 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 36 | 26 | +$0.56 | 30 | +$0.58 |  | +$1.08 | +$1.49 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 36 | 29 | +$0.49 | 30 | +$0.26 |  | +$2.31 | +$1.87 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 36 | 35 | +$2.02 | 30 | +$1.48 |  | +$8.53 | +$9.33 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 36 | 27 | +$0.43 | 30 | +$0.49 |  | +$1.18 | +$1.13 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 36 | 31 | +$0.57 | 30 | +$0.55 |  | +$3.46 | +$2.00 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 36 | 35 | +$1.98 | 30 | +$1.41 |  | +$8.32 | +$9.13 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 36 | 26 | +$0.56 | 30 | +$0.58 |  | +$1.08 | +$1.49 |
| SL 15m, 5 min left, fav 90-97c, no stop | 48 | 44 | -$0.72 | 46 | -$0.90 |  | -$7.88 | -$4.73 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 47 | 28 | -$0.38 | 45 | -$0.52 |  | -$0.89 | -$1.96 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 47 | 34 | -$0.52 | 45 | -$0.92 |  | -$1.17 | -$1.48 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 47 | 42 | -$0.48 | 45 | -$0.73 |  | -$6.80 | -$3.63 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 47 | 32 | +$0.15 | 45 | -$0.51 |  | +$0.68 | +$0.24 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 47 | 40 | +$0.22 | 45 | -$0.09 |  | -$1.56 | -$0.29 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 47 | 42 | -$0.36 | 45 | -$0.74 |  | -$6.30 | -$3.05 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 47 | 28 | -$0.38 | 45 | -$0.52 |  | -$0.89 | -$1.96 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 1366 | 659 | -$133.87 |
| rest: favorite 70-90c | 748 | 534 | -$31.54 |
| rest: 3c under model | 1344 | 637 | -$134.71 |
| rest: 15m at best bid | 474 | 236 | -$26.85 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 5724 | $27447.30 | -$2067.30 | 23830 | 101c |
| pair bot: bid and 2c under | 9607 | $47003.70 | -$3433.70 | 41530 | 102c |
| pair bot: tight balance | 4694 | $23499.30 | -$1609.30 | 20730 | 103c |
| pair bot: all window, no balancing | 29925 | $129596.60 | -$11606.60 | 114540 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 14 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$13.00 | 15 | +$6.74 | 19 | +$6.25 | holding up |
| JUMP, sell when bid beats model [No] | +$4.00 | 84 | +$1.03 | 82 | +$2.97 | holding up |
| JUMP, sell +50% / -50% [No] | +$3.68 | 84 | +$1.37 | 82 | +$2.31 | holding up |
| JUMP, hold to end [No] | +$3.66 | 84 | -$4.19 | 82 | +$7.85 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$2.83 | 38 | +$2.30 | 41 | +$0.53 | holding up |
| JUMP, hold to end [Both] | +$2.51 | 145 | -$4.99 | 153 | +$7.51 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.01 | 10 | +$0.82 | 13 | +$1.19 | unproven: under 30 trades |
| JUMP, sell when bid beats model [Both] | +$1.82 | 145 | -$2.01 | 153 | +$3.83 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, no stop | +$1.71 | 58 | +$3.21 | 50 | -$1.50 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $50+ | +$1.53 | 7 | +$0.56 | 11 | +$0.97 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.48 | 15 | +$0.12 | 15 | +$1.36 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.46 | 58 | +$1.01 | 50 | +$0.45 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.46 | 58 | +$1.01 | 50 | +$0.45 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.41 | 15 | +$0.05 | 15 | +$1.36 | holding up |
| SL 15m, 3 min left, fav 90-97c, no stop | +$1.37 | 15 | +$0.01 | 15 | +$1.36 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$1.34 | 58 | +$1.06 | 50 | +$0.28 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$1.18 | 58 | +$1.10 | 50 | +$0.08 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.15 | 58 | +$2.44 | 50 | -$1.29 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.01 | 44 | -$0.19 | 55 | +$1.19 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.01 | 44 | -$0.19 | 55 | +$1.19 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$0.96 | 58 | +$1.54 | 50 | -$0.57 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.95 | 44 | +$0.20 | 55 | +$0.76 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.92 | 58 | +$2.00 | 50 | -$1.08 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$0.79 | 44 | -$0.13 | 55 | +$0.92 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$0.78 | 44 | +$0.38 | 55 | +$0.40 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.60 | 4 | +$0.57 | 7 | +$0.03 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.58 | 15 | -$0.01 | 15 | +$0.59 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.58 | 15 | -$0.01 | 15 | +$0.59 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | +$0.55 | 15 | +$0.14 | 15 | +$0.41 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.49 | 15 | -$0.06 | 15 | +$0.54 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | +$0.26 | 15 | -$0.15 | 15 | +$0.41 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$0.22 | 7 | -$0.31 | 4 | +$0.53 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | -$0.09 | 21 | -$0.43 | 24 | +$0.34 | losing |
| 15m momentum, 11 min left | -$0.28 | 72 | -$6.77 | 72 | +$6.49 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.51 | 21 | -$1.11 | 24 | +$0.60 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.52 | 21 | -$0.56 | 24 | +$0.05 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.52 | 21 | -$0.56 | 24 | +$0.05 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.73 | 21 | -$0.56 | 24 | -$0.18 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.74 | 21 | -$0.61 | 24 | -$0.13 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$0.80 | 44 | -$0.73 | 55 | -$0.07 | losing |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.90 | 22 | -$0.58 | 24 | -$0.32 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$0.92 | 21 | -$1.54 | 24 | +$0.62 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.06 | 44 | -$0.95 | 55 | -$0.11 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$1.41 | 44 | -$1.30 | 55 | -$0.11 | losing |
| near close underdog 5m | -$2.13 | 1 | -$1.06 | 1 | -$1.07 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [Both] | -$2.47 | 145 | -$3.29 | 153 | +$0.82 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$2.51 | 20 | +$1.61 | 16 | -$4.12 | losing |
| JUMP any second, sell when bid beats model [No] | -$3.06 | 231 | -$0.35 | 234 | -$2.70 | losing |
| JUMP, sell when bid beats model [Up] | -$4.66 | 78 | -$5.65 | 85 | +$1.00 | losing |
| 15m fade, 1 min left | -$4.72 | 7 | -$2.63 | 3 | -$2.09 | unproven: under 30 trades |
| JUMP, hold to end [Up] | -$5.39 | 78 | -$7.09 | 85 | +$1.70 | losing |
| stream copy: lock at 92%+ | -$7.72 | 312 | -$0.15 | 300 | -$7.57 | losing |
| JUMP, sell +50% / -50% [Up] | -$9.19 | 78 | -$7.93 | 85 | -$1.27 | losing |
| JUMP any second, sell when bid beats model [Both] | -$9.77 | 326 | -$7.44 | 334 | -$2.33 | losing |
| stream copy: 92%+ or call at 1:00 | -$12.43 | 348 | -$3.10 | 345 | -$9.33 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$12.87 | 12 | -$3.86 | 14 | -$9.01 | unproven: under 30 trades |
| JUMP any second, sell when bid beats model [Up] | -$22.57 | 223 | -$13.92 | 221 | -$8.65 | losing |
| 5m buy the 15c dip, sell +10% | -$120.26 | 269 | -$45.01 | 278 | -$75.25 | losing |
