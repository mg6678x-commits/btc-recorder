# Paper results

Updated 2026-12-20 07:36 UTC. 2396 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 7 | 0 | -$7.14 | 5 | -$5.33 |  | -$7.14 | -$7.14 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 58 | 56 | +$2.80 | 46 | +$1.68 |  | +$12.45 | +$12.82 |
| 15m, 3 min left, 90-95c, BTC $50+ | 47 | 45 | +$1.80 | 36 | +$0.74 |  | +$10.84 | +$8.06 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 43 | 40 | +$1.93 | 30 | +$0.54 |  | +$7.48 | +$8.08 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 110 | 74 | +$0.41 | 74 | -$1.23 |  | -$7.00 | +$0.12 |
| 5m underdog, 2 min left, 25-40c | 144 | 48 | +$21.58 | 86 | +$13.38 |  | +$26.56 | +$53.64 |
| 5m volatility gap 3 sigma, 4 min left | 43 | 41 | +$2.53 | 32 | +$2.57 |  | +$14.39 | +$15.26 |
| 15m momentum, 11 min left | 465 | 280 | +$3.60 | 386 | -$10.79 |  | +$13.44 | +$4.63 |
| 15m fade, 1 min left | 45 | 17 | -$18.83 | 35 | -$23.98 |  | -$32.80 | -$46.26 |
| 15m BTC-only model, 2 min left, 12c edge | 99 | 26 | -$14.01 | 70 | -$24.97 |  | -$26.34 | -$37.64 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 247 | 221 | +$10.18 | 191 | +$5.97 |  | +$37.94 | +$50.49 |
| 5m buy the 15c dip, sell +10% | 1628 | 1176 | -$199.96 | 1395 | -$246.05 |  | -$573.86 | -$847.49 |
| JUMP, sell when bid beats model [Up] | 614 | 393 | -$32.96 | 440 | -$28.69 | -$89.63 | -$86.75 | -$134.09 |
| JUMP, sell when bid beats model [No] | 651 | 413 | +$6.38 | 457 | -$4.20 | +$20.81 | +$21.23 | +$38.25 |
| JUMP, sell when bid beats model [Both] | 1076 | 697 | -$22.34 | 796 | -$24.13 | -$59.89 | -$83.49 | -$87.86 |
| JUMP, sell +50% / -50% [Up] | 614 | 419 | -$21.59 | 440 | -$25.79 | -$69.65 | -$37.47 | -$80.02 |
| JUMP, sell +50% / -50% [No] | 651 | 477 | -$1.30 | 457 | -$5.03 | +$2.96 | +$8.97 | -$4.52 |
| JUMP, sell +50% / -50% [Both] | 1076 | 775 | -$16.89 | 796 | -$22.50 | -$61.58 | -$23.89 | -$66.96 |
| JUMP, hold to end [Up] | 617 | 462 | -$42.80 | 442 | -$35.25 | -$121.57 | -$133.65 | -$186.95 |
| JUMP, hold to end [No] | 653 | 524 | -$3.63 | 458 | -$2.67 | +$28.02 | +$17.29 | -$21.77 |
| JUMP, hold to end [Both] | 1080 | 860 | -$24.13 | 799 | -$23.78 | -$56.59 | -$60.90 | -$105.56 |
| JUMP any second, sell when bid beats model [Up] | 1193 | 631 | -$48.14 | 1186 | -$71.64 | -$79.59 | -$122.74 | -$177.29 |
| JUMP any second, sell when bid beats model [No] | 1176 | 552 | +$4.42 | 1169 | -$27.57 | +$19.82 | -$4.69 | +$8.56 |
| JUMP any second, sell when bid beats model [Both] | 1688 | 917 | -$37.44 | 1680 | -$67.45 | -$45.94 | -$132.89 | -$151.45 |
| stream copy: lock at 92%+ | 1532 | 1411 | -$11.73 | 1524 | -$14.66 |  | -$39.98 | -$55.92 |
| stream copy: 92%+ or call at 1:00 | 1780 | 1589 | -$13.91 | 1763 | -$16.96 |  | -$30.59 | -$58.80 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 335 | 317 | +$4.30 | 269 | +$2.69 |  | +$16.91 | +$20.26 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 334 | 241 | +$1.47 | 268 | +$1.38 |  | -$3.03 | +$3.77 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 334 | 281 | +$3.37 | 268 | +$1.26 |  | +$12.09 | +$15.20 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 334 | 315 | +$4.07 | 268 | +$3.00 |  | +$14.16 | +$18.89 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 334 | 294 | +$6.51 | 268 | +$4.14 |  | +$24.09 | +$30.85 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 334 | 309 | +$6.63 | 268 | +$3.73 |  | +$23.91 | +$31.20 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 334 | 316 | +$4.73 | 268 | +$3.03 |  | +$18.71 | +$22.43 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 334 | 241 | +$1.44 | 268 | +$1.38 |  | -$3.20 | +$3.60 |
| SL 5m, 3 min left, fav 90-97c, no stop | 298 | 283 | +$6.17 | 261 | +$7.02 |  | +$26.74 | +$29.24 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 294 | 197 | -$0.58 | 259 | +$0.40 |  | -$3.86 | -$3.33 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 294 | 237 | +$1.71 | 259 | +$1.83 |  | -$3.32 | +$5.99 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 294 | 276 | +$4.65 | 259 | +$6.73 |  | +$21.12 | +$22.18 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 294 | 230 | +$1.32 | 259 | +$1.74 |  | +$0.88 | +$4.55 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 294 | 258 | +$1.67 | 259 | +$3.30 |  | -$3.60 | +$5.38 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 294 | 278 | +$5.72 | 259 | +$6.50 |  | +$23.71 | +$26.94 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 294 | 197 | -$0.58 | 259 | +$0.40 |  | -$3.86 | -$3.33 |
| SL 15m, 3 min left, fav 90-97c, no stop | 91 | 85 | +$0.23 | 78 | -$0.93 |  | -$2.92 | +$0.01 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 91 | 68 | +$1.72 | 78 | +$1.09 |  | +$3.58 | +$6.71 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 91 | 76 | +$1.30 | 78 | -$0.05 |  | +$4.61 | +$5.73 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 91 | 85 | +$0.74 | 78 | -$0.37 |  | -$0.37 | +$2.56 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 91 | 73 | +$0.80 | 78 | -$0.51 |  | +$1.62 | +$2.60 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 91 | 79 | +$0.26 | 78 | -$0.54 |  | +$2.49 | +$0.74 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 91 | 85 | +$0.60 | 78 | -$0.68 |  | -$1.10 | +$1.83 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 91 | 68 | +$1.72 | 78 | +$1.09 |  | +$3.58 | +$6.71 |
| SL 15m, 5 min left, fav 90-97c, no stop | 114 | 108 | +$1.88 | 106 | +$1.13 |  | +$3.74 | +$8.15 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 113 | 75 | +$0.71 | 105 | +$0.48 |  | +$2.75 | +$2.35 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 113 | 91 | +$1.41 | 105 | +$1.29 |  | +$4.49 | +$7.71 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 113 | 105 | +$1.49 | 105 | +$0.67 |  | +$1.10 | +$6.03 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 113 | 86 | +$2.03 | 105 | +$1.27 |  | +$6.23 | +$9.02 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 113 | 101 | +$2.69 | 105 | +$1.99 |  | +$7.78 | +$11.75 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 113 | 105 | +$1.44 | 105 | +$0.54 |  | +$0.75 | +$5.77 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 113 | 75 | +$0.71 | 105 | +$0.48 |  | +$2.75 | +$2.35 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 3478 | 1685 | -$365.41 |
| rest: favorite 70-90c | 1924 | 1360 | -$109.97 |
| rest: 3c under model | 3400 | 1607 | -$367.65 |
| rest: 15m at best bid | 1198 | 598 | -$55.59 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 14656 | $71026.10 | -$5706.10 | 61110 | 101c |
| pair bot: bid and 2c under | 24321 | $120328.40 | -$9518.40 | 105100 | 103c |
| pair bot: tight balance | 11969 | $60440.50 | -$4440.50 | 53040 | 104c |
| pair bot: all window, no balancing | 76880 | $332081.80 | -$29011.80 | 293200 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 12 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$13.38 | 53 | +$7.05 | 33 | +$6.32 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$7.02 | 128 | -$1.11 | 133 | +$8.12 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$6.73 | 128 | -$1.83 | 131 | +$8.56 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$6.50 | 128 | -$1.63 | 131 | +$8.14 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$5.97 | 91 | +$4.65 | 100 | +$1.31 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.14 | 125 | +$0.89 | 143 | +$3.25 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.73 | 125 | +$0.68 | 143 | +$3.05 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$3.30 | 128 | -$1.16 | 131 | +$4.46 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.03 | 125 | -$2.32 | 143 | +$5.34 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$3.00 | 125 | -$2.04 | 143 | +$5.04 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$2.69 | 125 | -$2.67 | 144 | +$5.36 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$2.57 | 13 | +$0.47 | 19 | +$2.10 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$1.99 | 52 | -$0.15 | 53 | +$2.14 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$1.83 | 128 | +$0.51 | 131 | +$1.32 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$1.74 | 128 | +$0.29 | 131 | +$1.44 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.68 | 27 | +$2.29 | 19 | -$0.61 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.38 | 125 | +$0.50 | 143 | +$0.88 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.38 | 125 | +$0.50 | 143 | +$0.88 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.29 | 52 | -$0.74 | 53 | +$2.03 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.27 | 52 | -$0.56 | 53 | +$1.84 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.26 | 125 | +$0.57 | 143 | +$0.69 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$1.13 | 53 | -$0.39 | 53 | +$1.52 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.09 | 36 | +$0.66 | 42 | +$0.43 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$1.09 | 36 | +$0.66 | 42 | +$0.43 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$0.74 | 22 | +$1.81 | 14 | -$1.08 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$0.67 | 52 | -$0.86 | 53 | +$1.52 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.54 | 52 | -$0.98 | 53 | +$1.52 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.54 | 11 | +$0.60 | 19 | -$0.06 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.48 | 52 | -$0.61 | 53 | +$1.09 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.48 | 52 | -$0.61 | 53 | +$1.09 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.40 | 128 | +$0.64 | 131 | -$0.23 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.40 | 128 | +$0.64 | 131 | -$0.23 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.05 | 36 | +$0.32 | 42 | -$0.36 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.37 | 36 | +$1.86 | 42 | -$2.23 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.51 | 36 | +$0.55 | 42 | -$1.06 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.54 | 36 | +$0.93 | 42 | -$1.46 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.68 | 36 | +$1.79 | 42 | -$2.47 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.93 | 36 | +$1.75 | 42 | -$2.68 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$1.23 | 36 | -$2.51 | 38 | +$1.28 | losing |
| JUMP, hold to end [No] | -$2.67 | 220 | +$0.24 | 238 | -$2.91 | losing |
| JUMP, sell when bid beats model [No] | -$4.20 | 219 | -$2.34 | 238 | -$1.85 | losing |
| JUMP, sell +50% / -50% [No] | -$5.03 | 219 | -$3.08 | 238 | -$1.94 | losing |
| near close underdog 5m | -$5.33 | 4 | -$4.27 | 1 | -$1.07 | unproven: under 30 trades |
| 15m momentum, 11 min left | -$10.79 | 185 | +$2.63 | 201 | -$13.43 | losing |
| stream copy: lock at 92%+ | -$14.66 | 766 | -$15.29 | 758 | +$0.62 | losing |
| stream copy: 92%+ or call at 1:00 | -$16.96 | 873 | -$18.15 | 890 | +$1.19 | losing |
| JUMP, sell +50% / -50% [Both] | -$22.50 | 379 | -$12.36 | 417 | -$10.14 | losing |
| JUMP, hold to end [Both] | -$23.78 | 380 | -$8.19 | 419 | -$15.59 | losing |
| 15m fade, 1 min left | -$23.98 | 11 | -$5.79 | 24 | -$18.20 | losing |
| JUMP, sell when bid beats model [Both] | -$24.13 | 379 | -$9.17 | 417 | -$14.96 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$24.97 | 35 | -$17.00 | 35 | -$7.97 | losing |
| JUMP, sell +50% / -50% [Up] | -$25.79 | 209 | -$15.16 | 231 | -$10.63 | losing |
| JUMP any second, sell when bid beats model [No] | -$27.57 | 593 | -$9.12 | 576 | -$18.45 | losing |
| JUMP, sell when bid beats model [Up] | -$28.69 | 209 | -$12.85 | 231 | -$15.84 | losing |
| JUMP, hold to end [Up] | -$35.25 | 209 | -$15.05 | 233 | -$20.20 | losing |
| JUMP any second, sell when bid beats model [Both] | -$67.45 | 830 | -$28.61 | 850 | -$38.84 | losing |
| JUMP any second, sell when bid beats model [Up] | -$71.64 | 576 | -$34.84 | 610 | -$36.81 | losing |
| 5m buy the 15c dip, sell +10% | -$246.05 | 687 | -$143.05 | 708 | -$103.00 | losing |
