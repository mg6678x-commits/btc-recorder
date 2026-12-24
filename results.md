# Paper results

Updated 2026-12-24 10:07 UTC. 3942 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 10 | 0 | -$10.20 | 7 | -$7.46 |  | -$10.20 | -$10.20 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 95 | 89 | +$1.53 | 79 | +$1.10 |  | +$7.81 | +$7.15 |
| 15m, 3 min left, 90-95c, BTC $50+ | 69 | 63 | -$0.78 | 54 | -$1.08 |  | +$1.12 | -$4.24 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 59 | 54 | +$2.03 | 42 | +$0.05 |  | +$7.47 | +$8.38 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 197 | 132 | -$1.87 | 130 | -$4.48 |  | -$12.40 | -$13.35 |
| 5m underdog, 2 min left, 25-40c | 236 | 70 | -$0.85 | 150 | -$14.40 |  | -$5.95 | +$22.70 |
| 5m volatility gap 3 sigma, 4 min left | 64 | 61 | +$4.55 | 49 | +$3.78 |  | +$22.78 | +$25.25 |
| 15m momentum, 11 min left | 749 | 463 | +$14.57 | 628 | -$2.70 |  | +$6.51 | +$23.36 |
| 15m fade, 1 min left | 74 | 31 | -$29.58 | 55 | -$31.38 |  | -$55.28 | -$85.16 |
| 15m BTC-only model, 2 min left, 12c edge | 166 | 41 | -$39.84 | 125 | -$43.97 |  | -$61.33 | -$77.70 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 356 | 318 | +$15.06 | 280 | +$9.16 |  | +$52.23 | +$73.42 |
| 5m buy the 15c dip, sell +10% | 2691 | 1953 | -$304.39 | 2306 | -$415.55 |  | -$854.95 | -$1306.50 |
| JUMP, sell when bid beats model [Up] | 1030 | 701 | -$21.67 | 716 | -$20.89 | -$65.59 | -$68.83 | -$95.28 |
| JUMP, sell when bid beats model [No] | 1042 | 660 | +$2.77 | 749 | -$14.16 | +$21.70 | +$16.12 | +$21.84 |
| JUMP, sell when bid beats model [Both] | 1790 | 1192 | -$19.96 | 1319 | -$26.26 | -$46.83 | -$70.70 | -$83.63 |
| JUMP, sell +50% / -50% [Up] | 1030 | 735 | -$13.16 | 716 | -$25.06 | -$63.34 | -$13.41 | -$44.44 |
| JUMP, sell +50% / -50% [No] | 1042 | 768 | +$2.38 | 749 | -$8.90 | +$17.24 | +$27.05 | +$18.09 |
| JUMP, sell +50% / -50% [Both] | 1790 | 1317 | -$6.24 | 1319 | -$24.62 | -$43.52 | +$28.90 | -$15.65 |
| JUMP, hold to end [Up] | 1036 | 803 | -$42.37 | 721 | -$36.85 | -$137.19 | -$173.80 | -$199.11 |
| JUMP, hold to end [No] | 1048 | 845 | +$3.85 | 752 | -$1.38 | +$44.99 | +$43.07 | +$15.74 |
| JUMP, hold to end [Both] | 1799 | 1450 | -$22.02 | 1326 | -$29.65 | -$68.40 | -$36.74 | -$89.15 |
| JUMP any second, sell when bid beats model [Up] | 1952 | 1074 | -$27.70 | 1943 | -$67.80 | -$51.47 | -$68.19 | -$87.10 |
| JUMP any second, sell when bid beats model [No] | 1923 | 884 | -$24.09 | 1912 | -$72.92 | -$13.79 | -$69.80 | -$74.17 |
| JUMP any second, sell when bid beats model [Both] | 2790 | 1521 | -$42.70 | 2779 | -$91.26 | -$47.84 | -$142.62 | -$165.38 |
| stream copy: lock at 92%+ | 2506 | 2315 | -$12.59 | 2493 | -$17.07 |  | -$36.33 | -$58.23 |
| stream copy: 92%+ or call at 1:00 | 2934 | 2620 | -$23.35 | 2907 | -$24.85 |  | -$47.39 | -$97.85 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 567 | 532 | +$1.99 | 453 | +$2.25 |  | -$3.04 | +$7.49 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 565 | 405 | +$2.03 | 451 | +$1.81 |  | -$3.24 | +$5.60 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 565 | 469 | +$3.37 | 451 | +$1.45 |  | +$8.00 | +$13.85 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 565 | 527 | +$1.34 | 451 | +$1.30 |  | -$7.65 | +$3.79 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 565 | 486 | +$6.78 | 451 | +$3.93 |  | +$19.67 | +$30.41 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 565 | 512 | +$4.83 | 451 | +$3.10 |  | +$11.46 | +$21.97 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 565 | 530 | +$2.38 | 451 | +$2.51 |  | -$1.50 | +$9.40 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 565 | 405 | +$2.00 | 451 | +$1.81 |  | -$3.40 | +$5.43 |
| SL 5m, 3 min left, fav 90-97c, no stop | 441 | 420 | +$10.60 | 383 | +$10.95 |  | +$47.15 | +$50.83 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 437 | 307 | +$2.58 | 381 | +$2.46 |  | +$4.30 | +$9.88 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 437 | 362 | +$5.95 | 381 | +$5.15 |  | +$13.96 | +$25.96 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 437 | 413 | +$9.50 | 381 | +$10.94 |  | +$43.59 | +$45.84 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 437 | 354 | +$6.31 | 381 | +$5.86 |  | +$20.19 | +$28.04 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 437 | 391 | +$7.67 | 381 | +$8.93 |  | +$22.36 | +$34.50 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 437 | 415 | +$10.16 | 381 | +$10.44 |  | +$44.12 | +$48.54 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 437 | 307 | +$2.58 | 381 | +$2.46 |  | +$4.30 | +$9.88 |
| SL 15m, 3 min left, fav 90-97c, no stop | 163 | 151 | -$1.30 | 139 | -$1.94 |  | -$10.10 | -$7.15 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 163 | 114 | +$1.06 | 139 | +$0.14 |  | +$0.48 | +$2.36 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 163 | 132 | +$0.23 | 139 | -$1.18 |  | +$0.06 | -$0.34 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 163 | 151 | +$1.08 | 139 | +$0.33 |  | +$1.48 | +$4.66 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 163 | 129 | -$0.52 | 139 | -$1.53 |  | -$6.84 | -$5.21 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 163 | 141 | -$1.25 | 139 | -$1.96 |  | -$5.23 | -$7.11 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 163 | 151 | -$0.21 | 139 | -$0.95 |  | -$4.67 | -$1.72 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 163 | 114 | +$1.06 | 139 | +$0.14 |  | +$0.48 | +$2.36 |
| SL 15m, 5 min left, fav 90-97c, no stop | 184 | 176 | +$4.46 | 167 | +$3.89 |  | +$15.40 | +$20.96 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 183 | 129 | +$2.20 | 166 | +$0.95 |  | +$6.74 | +$9.03 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 183 | 153 | +$2.80 | 166 | +$2.19 |  | +$8.49 | +$14.36 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 183 | 172 | +$3.93 | 166 | +$3.25 |  | +$11.22 | +$18.03 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 183 | 146 | +$2.26 | 166 | +$2.10 |  | +$4.83 | +$9.76 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 183 | 165 | +$3.86 | 166 | +$3.32 |  | +$12.81 | +$17.65 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 183 | 172 | +$3.79 | 166 | +$2.77 |  | +$10.43 | +$17.33 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 183 | 129 | +$2.20 | 166 | +$0.95 |  | +$6.74 | +$9.03 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 5749 | 2799 | -$504.45 |
| rest: favorite 70-90c | 3149 | 2224 | -$181.67 |
| rest: 3c under model | 5629 | 2678 | -$515.95 |
| rest: 15m at best bid | 1972 | 985 | -$90.94 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 24383 | $118284.70 | -$9204.70 | 101790 | 101c |
| pair bot: bid and 2c under | 40558 | $200880.20 | -$15550.20 | 175730 | 103c |
| pair bot: tight balance | 19976 | $100927.60 | -$7387.60 | 88760 | 104c |
| pair bot: all window, no balancing | 127515 | $550685.30 | -$50305.30 | 485520 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 19 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$10.95 | 219 | +$4.57 | 164 | +$6.39 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$10.94 | 218 | +$4.20 | 163 | +$6.74 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$10.44 | 218 | +$4.00 | 163 | +$6.44 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$9.16 | 163 | +$6.47 | 117 | +$2.70 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.93 | 218 | +$1.36 | 163 | +$7.58 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$5.86 | 218 | +$1.51 | 163 | +$4.35 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$5.15 | 218 | +$1.36 | 163 | +$3.80 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.93 | 219 | +$3.36 | 232 | +$0.57 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$3.89 | 81 | -$0.68 | 86 | +$4.57 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$3.78 | 26 | +$1.85 | 23 | +$1.93 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$3.32 | 80 | +$0.18 | 86 | +$3.14 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$3.25 | 80 | -$1.14 | 86 | +$4.39 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.10 | 219 | +$2.86 | 232 | +$0.24 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.77 | 80 | -$1.27 | 86 | +$4.04 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.51 | 219 | +$0.37 | 232 | +$2.14 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$2.46 | 218 | +$0.33 | 163 | +$2.13 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$2.46 | 218 | +$0.33 | 163 | +$2.13 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$2.25 | 220 | +$0.06 | 233 | +$2.19 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$2.19 | 80 | -$0.20 | 86 | +$2.39 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.10 | 80 | -$0.05 | 86 | +$2.15 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.81 | 219 | +$1.02 | 232 | +$0.79 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.81 | 219 | +$1.02 | 232 | +$0.79 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.45 | 219 | +$1.03 | 232 | +$0.41 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$1.30 | 219 | +$0.65 | 232 | +$0.65 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.10 | 39 | +$3.26 | 40 | -$2.16 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.95 | 80 | -$0.09 | 86 | +$1.04 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.95 | 80 | -$0.09 | 86 | +$1.04 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.33 | 62 | +$0.65 | 77 | -$0.32 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.14 | 62 | +$0.81 | 77 | -$0.67 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.14 | 62 | +$0.81 | 77 | -$0.67 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.05 | 23 | -$0.29 | 19 | +$0.35 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.95 | 62 | +$0.41 | 77 | -$1.36 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.08 | 33 | +$2.68 | 21 | -$3.76 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$1.18 | 62 | -$0.19 | 77 | -$0.99 | losing |
| JUMP, hold to end [No] | -$1.38 | 366 | -$1.68 | 386 | +$0.29 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.53 | 62 | -$0.65 | 77 | -$0.88 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.94 | 62 | +$0.22 | 77 | -$2.16 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.96 | 62 | -$0.34 | 77 | -$1.62 | losing |
| 15m momentum, 11 min left | -$2.70 | 317 | -$7.66 | 311 | +$4.96 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.48 | 60 | -$3.87 | 70 | -$0.61 | losing |
| near close underdog 5m | -$7.46 | 4 | -$4.27 | 3 | -$3.20 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$8.90 | 365 | -$7.30 | 384 | -$1.60 | losing |
| JUMP, sell when bid beats model [No] | -$14.16 | 365 | -$3.92 | 384 | -$10.24 | losing |
| 5m underdog, 2 min left, 25-40c | -$14.40 | 74 | +$5.84 | 76 | -$20.24 | losing |
| stream copy: lock at 92%+ | -$17.07 | 1274 | -$10.62 | 1219 | -$6.44 | losing |
| JUMP, sell when bid beats model [Up] | -$20.89 | 351 | -$22.63 | 365 | +$1.74 | losing |
| JUMP, sell +50% / -50% [Both] | -$24.62 | 638 | -$21.84 | 681 | -$2.78 | losing |
| stream copy: 92%+ or call at 1:00 | -$24.85 | 1463 | -$10.04 | 1444 | -$14.81 | losing |
| JUMP, sell +50% / -50% [Up] | -$25.06 | 351 | -$23.02 | 365 | -$2.04 | losing |
| JUMP, sell when bid beats model [Both] | -$26.26 | 638 | -$18.54 | 681 | -$7.72 | losing |
| JUMP, hold to end [Both] | -$29.65 | 639 | -$18.17 | 687 | -$11.48 | losing |
| 15m fade, 1 min left | -$31.38 | 25 | -$18.35 | 30 | -$13.03 | losing |
| JUMP, hold to end [Up] | -$36.85 | 351 | -$26.49 | 370 | -$10.36 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$43.97 | 57 | -$15.55 | 68 | -$28.42 | losing |
| JUMP any second, sell when bid beats model [Up] | -$67.80 | 976 | -$49.21 | 967 | -$18.58 | losing |
| JUMP any second, sell when bid beats model [No] | -$72.92 | 968 | -$20.07 | 944 | -$52.85 | losing |
| JUMP any second, sell when bid beats model [Both] | -$91.26 | 1392 | -$47.90 | 1387 | -$43.37 | losing |
| 5m buy the 15c dip, sell +10% | -$415.55 | 1142 | -$215.42 | 1164 | -$200.13 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 572 | 376 | +$17.91 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 420 | 277 | -$3.37 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 562 | 373 | +$17.58 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 412 | 277 | +$2.62 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 524 | 368 | +$36.13 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 386 | 272 | +$15.07 | -$14.90 | -$1.62 |
