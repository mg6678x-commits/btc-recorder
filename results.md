# Paper results

Updated 2026-12-23 22:04 UTC. 3749 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 91 | 85 | +$1.17 | 75 | +$0.76 |  | +$5.98 | +$5.32 |
| 15m, 3 min left, 90-95c, BTC $50+ | 69 | 63 | -$0.78 | 54 | -$1.08 |  | +$1.12 | -$4.24 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 54 | 51 | +$3.57 | 38 | +$1.81 |  | +$15.65 | +$16.26 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 182 | 120 | -$4.31 | 122 | -$8.11 |  | -$22.83 | -$24.25 |
| 5m underdog, 2 min left, 25-40c | 228 | 68 | +$1.96 | 145 | -$9.16 |  | -$1.11 | +$27.54 |
| 5m volatility gap 3 sigma, 4 min left | 61 | 58 | +$4.27 | 47 | +$3.59 |  | +$21.39 | +$23.85 |
| 15m momentum, 11 min left | 714 | 442 | +$16.72 | 597 | +$0.45 |  | +$17.34 | +$39.85 |
| 15m fade, 1 min left | 71 | 30 | -$28.85 | 52 | -$30.98 |  | -$54.56 | -$83.42 |
| 15m BTC-only model, 2 min left, 12c edge | 160 | 41 | -$33.73 | 119 | -$37.60 |  | -$55.22 | -$71.59 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 342 | 307 | +$15.56 | 269 | +$10.08 |  | +$56.57 | +$76.22 |
| 5m buy the 15c dip, sell +10% | 2556 | 1869 | -$274.81 | 2184 | -$378.66 |  | -$771.84 | -$1176.54 |
| JUMP, sell when bid beats model [Up] | 969 | 651 | -$26.79 | 674 | -$26.64 | -$76.48 | -$84.08 | -$117.13 |
| JUMP, sell when bid beats model [No] | 1002 | 636 | +$3.22 | 720 | -$12.07 | +$23.32 | +$17.63 | +$23.10 |
| JUMP, sell when bid beats model [Both] | 1698 | 1123 | -$24.57 | 1252 | -$28.86 | -$55.43 | -$87.26 | -$104.42 |
| JUMP, sell +50% / -50% [Up] | 969 | 685 | -$16.85 | 674 | -$28.04 | -$67.69 | -$25.82 | -$59.91 |
| JUMP, sell +50% / -50% [No] | 1002 | 739 | +$3.08 | 720 | -$8.43 | +$16.88 | +$31.04 | +$21.55 |
| JUMP, sell +50% / -50% [Both] | 1698 | 1243 | -$10.53 | 1252 | -$27.01 | -$49.06 | +$17.58 | -$34.64 |
| JUMP, hold to end [Up] | 975 | 752 | -$43.48 | 679 | -$40.62 | -$138.03 | -$172.10 | -$202.77 |
| JUMP, hold to end [No] | 1008 | 813 | +$3.57 | 723 | -$1.75 | +$39.19 | +$42.65 | +$13.47 |
| JUMP, hold to end [Both] | 1707 | 1372 | -$24.77 | 1259 | -$32.37 | -$74.92 | -$46.52 | -$103.88 |
| JUMP any second, sell when bid beats model [Up] | 1850 | 1012 | -$30.95 | 1841 | -$69.92 | -$56.04 | -$64.80 | -$92.77 |
| JUMP any second, sell when bid beats model [No] | 1840 | 848 | -$18.50 | 1829 | -$64.23 | -$5.94 | -$56.49 | -$56.09 |
| JUMP any second, sell when bid beats model [Both] | 2652 | 1444 | -$42.08 | 2641 | -$88.45 | -$43.15 | -$135.17 | -$154.70 |
| stream copy: lock at 92%+ | 2380 | 2199 | -$11.54 | 2367 | -$15.62 |  | -$32.07 | -$53.25 |
| stream copy: 92%+ or call at 1:00 | 2789 | 2491 | -$21.31 | 2764 | -$21.31 |  | -$41.99 | -$87.99 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 545 | 511 | +$1.55 | 437 | +$1.11 |  | -$4.39 | +$5.37 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 543 | 390 | +$1.94 | 435 | +$1.65 |  | -$3.79 | +$5.29 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 543 | 449 | +$2.56 | 435 | +$0.70 |  | +$5.19 | +$9.90 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 543 | 506 | +$0.90 | 435 | +$0.16 |  | -$9.00 | +$1.67 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 543 | 467 | +$6.34 | 435 | +$3.06 |  | +$19.45 | +$28.42 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 543 | 491 | +$4.05 | 435 | +$1.96 |  | +$8.41 | +$18.15 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 543 | 509 | +$1.93 | 435 | +$1.37 |  | -$2.85 | +$7.28 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 543 | 390 | +$1.90 | 435 | +$1.65 |  | -$3.96 | +$5.13 |
| SL 5m, 3 min left, fav 90-97c, no stop | 422 | 403 | +$11.49 | 365 | +$11.92 |  | +$50.07 | +$55.45 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 418 | 292 | +$2.17 | 363 | +$1.98 |  | +$3.69 | +$8.12 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 418 | 346 | +$5.71 | 363 | +$4.90 |  | +$13.02 | +$25.05 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 418 | 396 | +$10.29 | 363 | +$11.81 |  | +$46.03 | +$49.97 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 418 | 338 | +$6.32 | 363 | +$5.87 |  | +$19.99 | +$28.34 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 418 | 375 | +$7.88 | 363 | +$8.92 |  | +$22.79 | +$35.80 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 418 | 398 | +$11.04 | 363 | +$11.41 |  | +$47.05 | +$53.15 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 418 | 292 | +$2.17 | 363 | +$1.98 |  | +$3.69 | +$8.12 |
| SL 15m, 3 min left, fav 90-97c, no stop | 153 | 141 | -$1.95 | 130 | -$2.52 |  | -$13.37 | -$10.42 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 153 | 106 | +$0.85 | 130 | -$0.02 |  | -$0.06 | +$1.40 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 153 | 123 | +$0.04 | 130 | -$1.25 |  | -$0.09 | -$1.20 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 153 | 141 | +$0.43 | 130 | -$0.26 |  | -$1.79 | +$1.39 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 153 | 120 | -$0.73 | 130 | -$1.71 |  | -$7.11 | -$6.19 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 153 | 131 | -$1.91 | 130 | -$2.54 |  | -$8.31 | -$10.38 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 153 | 141 | -$0.86 | 130 | -$1.54 |  | -$7.94 | -$4.99 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 153 | 106 | +$0.85 | 130 | -$0.02 |  | -$0.06 | +$1.40 |
| SL 15m, 5 min left, fav 90-97c, no stop | 173 | 165 | +$3.63 | 157 | +$3.18 |  | +$11.26 | +$16.81 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 172 | 121 | +$2.00 | 156 | +$0.68 |  | +$5.53 | +$8.13 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 172 | 143 | +$2.30 | 156 | +$1.71 |  | +$6.09 | +$11.88 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 172 | 161 | +$3.10 | 156 | +$2.54 |  | +$7.17 | +$13.89 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 172 | 137 | +$2.08 | 156 | +$1.66 |  | +$4.34 | +$8.92 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 172 | 155 | +$3.48 | 156 | +$2.61 |  | +$11.02 | +$15.76 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 172 | 161 | +$2.96 | 156 | +$2.06 |  | +$6.38 | +$13.18 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 172 | 121 | +$2.00 | 156 | +$0.68 |  | +$5.53 | +$8.13 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 5466 | 2661 | -$484.18 |
| rest: favorite 70-90c | 3003 | 2116 | -$178.19 |
| rest: 3c under model | 5354 | 2548 | -$483.90 |
| rest: 15m at best bid | 1876 | 937 | -$85.01 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 23208 | $112565.40 | -$8735.40 | 96950 | 101c |
| pair bot: bid and 2c under | 38627 | $191334.00 | -$14864.00 | 167520 | 103c |
| pair bot: tight balance | 19002 | $95978.10 | -$7038.10 | 84460 | 104c |
| pair bot: all window, no balancing | 121501 | $525162.40 | -$46742.40 | 463850 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 13 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$11.92 | 207 | +$3.54 | 158 | +$8.38 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$11.81 | 206 | +$3.17 | 157 | +$8.64 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$11.41 | 206 | +$2.98 | 157 | +$8.43 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$10.08 | 154 | +$5.31 | 115 | +$4.76 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.92 | 206 | +$1.38 | 157 | +$7.54 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$5.87 | 206 | +$1.78 | 157 | +$4.09 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$4.90 | 206 | +$1.34 | 157 | +$3.56 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.59 | 24 | +$1.71 | 23 | +$1.88 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$3.18 | 79 | -$0.79 | 78 | +$3.97 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.06 | 203 | +$3.62 | 232 | -$0.56 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.61 | 78 | +$0.07 | 78 | +$2.54 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$2.54 | 78 | -$1.25 | 78 | +$3.78 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.06 | 78 | -$1.38 | 78 | +$3.44 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.98 | 206 | +$0.58 | 157 | +$1.40 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.98 | 206 | +$0.58 | 157 | +$1.40 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$1.96 | 203 | +$3.06 | 232 | -$1.10 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.81 | 23 | -$0.29 | 15 | +$2.11 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.71 | 78 | -$0.30 | 78 | +$2.02 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.66 | 78 | -$0.15 | 78 | +$1.81 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.65 | 203 | +$1.82 | 232 | -$0.18 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.65 | 203 | +$1.82 | 232 | -$0.18 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.37 | 203 | +$0.35 | 232 | +$1.03 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$1.11 | 204 | +$0.03 | 233 | +$1.08 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.76 | 38 | +$3.18 | 37 | -$2.42 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.70 | 203 | +$1.42 | 232 | -$0.72 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.68 | 78 | -$0.20 | 78 | +$0.88 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.68 | 78 | -$0.20 | 78 | +$0.88 | watch: only one half is positive |
| 15m momentum, 11 min left | +$0.45 | 301 | -$9.07 | 296 | +$9.52 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$0.16 | 203 | +$0.62 | 232 | -$0.46 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.02 | 57 | +$0.75 | 73 | -$0.77 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.02 | 57 | +$0.75 | 73 | -$0.77 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.26 | 57 | +$0.42 | 73 | -$0.68 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.08 | 32 | +$2.60 | 22 | -$3.68 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$1.25 | 57 | -$0.42 | 73 | -$0.84 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.54 | 57 | +$0.18 | 73 | -$1.72 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.71 | 57 | -$0.88 | 73 | -$0.83 | losing |
| JUMP, hold to end [No] | -$1.75 | 350 | -$0.47 | 373 | -$1.28 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.52 | 57 | -$0.00 | 73 | -$2.52 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.54 | 57 | -$0.57 | 73 | -$1.98 | losing |
| near close underdog 5m | -$7.46 | 4 | -$4.27 | 3 | -$3.20 | unproven: under 30 trades |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$8.11 | 57 | -$3.74 | 65 | -$4.37 | losing |
| JUMP, sell +50% / -50% [No] | -$8.43 | 349 | -$7.06 | 371 | -$1.37 | losing |
| 5m underdog, 2 min left, 25-40c | -$9.16 | 73 | +$6.89 | 72 | -$16.05 | losing |
| JUMP, sell when bid beats model [No] | -$12.07 | 349 | -$3.35 | 371 | -$8.72 | losing |
| stream copy: lock at 92%+ | -$15.62 | 1212 | -$11.91 | 1155 | -$3.71 | losing |
| stream copy: 92%+ or call at 1:00 | -$21.31 | 1391 | -$13.44 | 1373 | -$7.87 | losing |
| JUMP, sell when bid beats model [Up] | -$26.64 | 334 | -$23.87 | 340 | -$2.77 | losing |
| JUMP, sell +50% / -50% [Both] | -$27.01 | 608 | -$24.15 | 644 | -$2.86 | losing |
| JUMP, sell +50% / -50% [Up] | -$28.04 | 334 | -$24.15 | 340 | -$3.89 | losing |
| JUMP, sell when bid beats model [Both] | -$28.86 | 608 | -$19.32 | 644 | -$9.53 | losing |
| 15m fade, 1 min left | -$30.98 | 22 | -$15.16 | 30 | -$15.82 | losing |
| JUMP, hold to end [Both] | -$32.37 | 609 | -$19.38 | 650 | -$13.00 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$37.60 | 51 | -$22.28 | 68 | -$15.33 | losing |
| JUMP, hold to end [Up] | -$40.62 | 334 | -$26.93 | 345 | -$13.69 | losing |
| JUMP any second, sell when bid beats model [No] | -$64.23 | 924 | -$20.16 | 905 | -$44.07 | losing |
| JUMP any second, sell when bid beats model [Up] | -$69.92 | 924 | -$48.43 | 917 | -$21.49 | losing |
| JUMP any second, sell when bid beats model [Both] | -$88.45 | 1323 | -$44.66 | 1318 | -$43.80 | losing |
| 5m buy the 15c dip, sell +10% | -$378.66 | 1084 | -$217.94 | 1100 | -$160.71 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 551 | 363 | +$20.49 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 405 | 269 | +$2.02 | -$19.66 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 541 | 360 | +$20.15 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 398 | 269 | +$6.96 | -$21.27 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 503 | 355 | +$38.43 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 371 | 264 | +$20.17 | -$12.52 | -$1.62 |
