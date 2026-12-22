# Paper results

Updated 2026-12-22 05:51 UTC. 3135 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 8 | 0 | -$8.16 | 6 | -$6.40 |  | -$8.16 | -$8.16 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 83 | 77 | +$0.44 | 67 | +$0.01 |  | +$2.44 | +$1.70 |
| 15m, 3 min left, 90-95c, BTC $50+ | 65 | 59 | -$1.12 | 50 | -$1.47 |  | -$0.52 | -$5.95 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 48 | 45 | +$2.67 | 34 | +$1.19 |  | +$11.17 | +$11.78 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 148 | 96 | -$5.00 | 100 | -$4.62 |  | -$24.03 | -$25.89 |
| 5m underdog, 2 min left, 25-40c | 185 | 54 | +$2.94 | 117 | +$0.53 |  | +$6.58 | +$31.63 |
| 5m volatility gap 3 sigma, 4 min left | 52 | 50 | +$3.81 | 40 | +$3.76 |  | +$20.35 | +$21.66 |
| 15m momentum, 11 min left | 594 | 365 | +$9.57 | 499 | -$5.17 |  | +$17.30 | +$22.26 |
| 15m fade, 1 min left | 60 | 25 | -$24.14 | 43 | -$27.09 |  | -$44.09 | -$62.12 |
| 15m BTC-only model, 2 min left, 12c edge | 135 | 35 | -$25.33 | 97 | -$27.18 |  | -$41.03 | -$56.39 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 301 | 269 | +$12.62 | 236 | +$8.21 |  | +$45.58 | +$61.95 |
| 5m buy the 15c dip, sell +10% | 2141 | 1556 | -$247.93 | 1832 | -$332.88 |  | -$688.77 | -$1046.26 |
| JUMP, sell when bid beats model [Up] | 804 | 523 | -$32.61 | 577 | -$29.96 | -$97.21 | -$95.12 | -$140.69 |
| JUMP, sell when bid beats model [No] | 855 | 547 | +$9.44 | 609 | -$2.81 | +$30.92 | +$27.94 | +$48.13 |
| JUMP, sell when bid beats model [Both] | 1427 | 933 | -$23.26 | 1059 | -$22.66 | -$64.12 | -$85.19 | -$95.80 |
| JUMP, sell +50% / -50% [Up] | 804 | 554 | -$22.81 | 577 | -$30.37 | -$86.83 | -$34.93 | -$85.69 |
| JUMP, sell +50% / -50% [No] | 855 | 638 | +$9.09 | 609 | -$0.31 | +$24.85 | +$37.87 | +$41.43 |
| JUMP, sell +50% / -50% [Both] | 1427 | 1041 | -$8.53 | 1059 | -$19.83 | -$52.38 | +$13.09 | -$29.33 |
| JUMP, hold to end [Up] | 809 | 612 | -$46.66 | 581 | -$41.07 | -$148.30 | -$164.31 | -$214.05 |
| JUMP, hold to end [No] | 859 | 696 | +$6.11 | 611 | +$2.44 | +$40.65 | +$45.98 | +$22.10 |
| JUMP, hold to end [Both] | 1433 | 1147 | -$23.72 | 1064 | -$23.68 | -$75.26 | -$49.83 | -$102.01 |
| JUMP any second, sell when bid beats model [Up] | 1550 | 823 | -$52.57 | 1541 | -$86.00 | -$88.04 | -$111.84 | -$174.03 |
| JUMP any second, sell when bid beats model [No] | 1546 | 719 | -$7.62 | 1539 | -$46.91 | +$8.79 | -$36.67 | -$25.17 |
| JUMP any second, sell when bid beats model [Both] | 2218 | 1198 | -$44.45 | 2209 | -$85.55 | -$47.23 | -$130.10 | -$153.61 |
| stream copy: lock at 92%+ | 1990 | 1831 | -$19.06 | 1979 | -$22.03 |  | -$66.42 | -$91.05 |
| stream copy: 92%+ or call at 1:00 | 2331 | 2069 | -$32.34 | 2313 | -$36.64 |  | -$88.69 | -$141.57 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 458 | 429 | +$0.69 | 369 | +$0.18 |  | -$7.34 | +$1.37 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 457 | 326 | +$0.97 | 368 | +$1.11 |  | -$6.42 | +$0.95 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 457 | 379 | +$2.24 | 368 | +$0.58 |  | +$3.94 | +$8.38 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 457 | 425 | -$0.05 | 368 | -$0.78 |  | -$11.50 | -$2.67 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 457 | 395 | +$5.86 | 368 | +$3.07 |  | +$17.40 | +$26.24 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 457 | 415 | +$3.75 | 368 | +$1.18 |  | +$7.00 | +$15.67 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 457 | 428 | +$1.13 | 368 | +$0.52 |  | -$5.54 | +$3.54 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 457 | 326 | +$0.94 | 368 | +$1.11 |  | -$6.58 | +$0.79 |
| SL 5m, 3 min left, fav 90-97c, no stop | 358 | 341 | +$8.78 | 312 | +$8.80 |  | +$37.88 | +$42.13 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 354 | 244 | +$0.73 | 310 | +$0.73 |  | +$0.07 | +$2.08 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 354 | 288 | +$2.86 | 310 | +$2.34 |  | -$0.19 | +$11.11 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 354 | 334 | +$7.42 | 310 | +$8.60 |  | +$33.06 | +$35.87 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 354 | 280 | +$3.29 | 310 | +$3.19 |  | +$7.04 | +$13.49 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 354 | 313 | +$3.94 | 310 | +$5.16 |  | +$4.90 | +$16.33 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 354 | 336 | +$8.33 | 310 | +$8.28 |  | +$34.86 | +$39.83 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 354 | 244 | +$0.73 | 310 | +$0.73 |  | +$0.07 | +$2.08 |
| SL 15m, 3 min left, fav 90-97c, no stop | 133 | 122 | -$2.17 | 113 | -$2.69 |  | -$13.69 | -$11.38 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 133 | 93 | +$0.75 | 113 | -$0.43 |  | +$0.38 | +$1.42 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 133 | 106 | -$0.30 | 113 | -$1.43 |  | -$0.39 | -$2.63 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 133 | 122 | +$0.10 | 113 | -$0.50 |  | -$2.67 | -$0.14 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 133 | 103 | -$1.01 | 113 | -$1.85 |  | -$7.24 | -$7.30 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 133 | 114 | -$1.44 | 113 | -$2.13 |  | -$5.42 | -$7.74 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 133 | 122 | -$1.08 | 113 | -$1.71 |  | -$8.26 | -$5.95 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 133 | 93 | +$0.75 | 113 | -$0.43 |  | +$0.38 | +$1.42 |
| SL 15m, 5 min left, fav 90-97c, no stop | 143 | 136 | +$2.54 | 132 | +$2.61 |  | +$6.46 | +$11.41 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 142 | 97 | +$1.09 | 131 | +$0.27 |  | +$4.03 | +$4.06 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 142 | 118 | +$1.93 | 131 | +$1.94 |  | +$5.88 | +$10.20 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 142 | 133 | +$2.15 | 131 | +$2.15 |  | +$3.83 | +$9.30 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 142 | 113 | +$2.01 | 131 | +$2.11 |  | +$4.92 | +$8.81 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 142 | 128 | +$3.01 | 131 | +$2.64 |  | +$8.14 | +$13.21 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 142 | 133 | +$2.10 | 131 | +$2.02 |  | +$3.48 | +$9.04 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 142 | 97 | +$1.09 | 131 | +$0.27 |  | +$4.03 | +$4.06 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 4562 | 2216 | -$435.52 |
| rest: favorite 70-90c | 2502 | 1759 | -$152.77 |
| rest: 3c under model | 4466 | 2119 | -$431.36 |
| rest: 15m at best bid | 1568 | 783 | -$75.42 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 19333 | $93723.60 | -$7373.60 | 80770 | 101c |
| pair bot: bid and 2c under | 32127 | $159082.50 | -$12482.50 | 139020 | 103c |
| pair bot: tight balance | 15856 | $80052.40 | -$5912.40 | 70450 | 104c |
| pair bot: all window, no balancing | 101301 | $438017.90 | -$38617.90 | 386910 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 13 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$8.80 | 172 | +$2.03 | 140 | +$6.76 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$8.60 | 172 | +$1.31 | 138 | +$7.29 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$8.28 | 172 | +$1.51 | 138 | +$6.78 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$8.21 | 125 | +$5.33 | 111 | +$2.88 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$5.16 | 172 | -$0.53 | 138 | +$5.68 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$3.76 | 17 | +$0.99 | 23 | +$2.77 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$3.19 | 172 | +$1.14 | 138 | +$2.05 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.07 | 170 | +$1.97 | 198 | +$1.10 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.64 | 66 | +$0.08 | 65 | +$2.55 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$2.61 | 67 | -$0.59 | 65 | +$3.20 | watch: only one half is positive |
| JUMP, hold to end [No] | +$2.44 | 294 | -$1.64 | 317 | +$4.09 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$2.34 | 172 | +$0.46 | 138 | +$1.87 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$2.15 | 66 | -$1.05 | 65 | +$3.20 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.11 | 66 | -$0.10 | 65 | +$2.21 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.02 | 66 | -$1.18 | 65 | +$3.20 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.94 | 66 | -$0.52 | 65 | +$2.45 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.19 | 18 | +$1.36 | 16 | -$0.17 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$1.18 | 170 | +$0.72 | 198 | +$0.47 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.11 | 170 | +$0.56 | 198 | +$0.54 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.11 | 170 | +$0.56 | 198 | +$0.54 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.73 | 172 | +$1.02 | 138 | -$0.29 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.73 | 172 | +$1.02 | 138 | -$0.29 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.58 | 170 | +$0.21 | 198 | +$0.37 | holding up |
| 5m underdog, 2 min left, 25-40c | +$0.53 | 63 | +$9.97 | 54 | -$9.44 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.52 | 170 | -$2.36 | 198 | +$2.87 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.27 | 66 | -$0.34 | 65 | +$0.61 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.27 | 66 | -$0.34 | 65 | +$0.61 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$0.18 | 170 | -$2.71 | 199 | +$2.89 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.01 | 32 | +$2.70 | 35 | -$2.69 | watch: only one half is positive |
| JUMP, sell +50% / -50% [No] | -$0.31 | 293 | -$7.49 | 316 | +$7.18 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.43 | 45 | +$1.07 | 68 | -$1.50 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.43 | 45 | +$1.07 | 68 | -$1.50 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.50 | 45 | +$2.50 | 68 | -$3.00 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$0.78 | 170 | -$2.08 | 198 | +$1.30 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$1.43 | 45 | +$0.96 | 68 | -$2.39 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.47 | 27 | +$2.22 | 23 | -$3.69 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.71 | 45 | +$2.43 | 68 | -$4.14 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.85 | 45 | +$0.96 | 68 | -$2.81 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.13 | 45 | +$1.57 | 68 | -$3.70 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.69 | 45 | +$2.39 | 68 | -$5.09 | losing |
| JUMP, sell when bid beats model [No] | -$2.81 | 293 | -$5.18 | 316 | +$2.38 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.62 | 50 | -$1.13 | 50 | -$3.49 | losing |
| 15m momentum, 11 min left | -$5.17 | 253 | +$5.34 | 246 | -$10.51 | losing |
| near close underdog 5m | -$6.40 | 4 | -$4.27 | 2 | -$2.13 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [Both] | -$19.83 | 514 | -$22.66 | 545 | +$2.82 | losing |
| stream copy: lock at 92%+ | -$22.03 | 1013 | -$21.17 | 966 | -$0.86 | losing |
| JUMP, sell when bid beats model [Both] | -$22.66 | 514 | -$19.80 | 545 | -$2.86 | losing |
| JUMP, hold to end [Both] | -$23.68 | 515 | -$19.91 | 549 | -$3.78 | losing |
| 15m fade, 1 min left | -$27.09 | 17 | -$9.83 | 26 | -$17.25 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$27.18 | 45 | -$24.99 | 52 | -$2.19 | losing |
| JUMP, sell when bid beats model [Up] | -$29.96 | 286 | -$20.79 | 291 | -$9.18 | losing |
| JUMP, sell +50% / -50% [Up] | -$30.37 | 286 | -$20.35 | 291 | -$10.02 | losing |
| stream copy: 92%+ or call at 1:00 | -$36.64 | 1165 | -$22.70 | 1148 | -$13.93 | losing |
| JUMP, hold to end [Up] | -$41.07 | 286 | -$24.21 | 295 | -$16.86 | losing |
| JUMP any second, sell when bid beats model [No] | -$46.91 | 782 | -$18.54 | 757 | -$28.38 | losing |
| JUMP any second, sell when bid beats model [Both] | -$85.55 | 1109 | -$45.35 | 1100 | -$40.20 | losing |
| JUMP any second, sell when bid beats model [Up] | -$86.00 | 774 | -$46.64 | 767 | -$39.36 | losing |
| 5m buy the 15c dip, sell +10% | -$332.88 | 920 | -$185.16 | 912 | -$147.72 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 468 | 312 | +$18.71 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 345 | 234 | +$10.04 | -$18.76 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 461 | 311 | +$20.69 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 338 | 234 | +$14.97 | -$17.71 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 434 | 308 | +$34.33 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 323 | 232 | +$24.70 | -$12.52 | -$1.62 |
