# Paper results

Updated 2026-12-31 09:10 UTC. 6615 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 12 | 0 | -$12.23 | 9 | -$9.59 |  | -$12.23 | -$12.23 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 166 | 152 | -$1.13 | 139 | -$1.48 |  | -$4.18 | -$5.97 |
| 15m, 3 min left, 90-95c, BTC $50+ | 111 | 102 | -$0.61 | 90 | -$1.45 |  | -$0.36 | -$3.58 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 94 | 84 | +$0.79 | 71 | -$1.93 |  | -$0.19 | +$1.63 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 312 | 213 | +$2.51 | 205 | -$4.07 |  | +$18.86 | +$17.75 |
| 5m underdog, 2 min left, 25-40c | 377 | 115 | -$0.02 | 246 | -$19.61 |  | -$17.44 | +$5.64 |
| 5m volatility gap 3 sigma, 4 min left | 110 | 103 | +$5.55 | 88 | +$3.95 |  | +$27.00 | +$29.72 |
| 15m momentum, 11 min left | 1236 | 762 | +$8.50 | 1049 | -$12.45 |  | +$9.46 | -$18.59 |
| 15m fade, 1 min left | 111 | 45 | +$3.43 | 83 | +$7.27 |  | -$36.40 | -$70.11 |
| 15m BTC-only model, 2 min left, 12c edge | 268 | 71 | -$0.81 | 195 | -$34.79 |  | +$13.73 | +$4.28 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 574 | 507 | +$17.97 | 460 | +$11.32 |  | +$72.04 | +$88.34 |
| 5m buy the 15c dip, sell +10% | 4530 | 3284 | -$498.41 | 3880 | -$789.88 |  | -$1418.83 | -$2152.65 |
| JUMP, sell when bid beats model [Up] | 1755 | 1210 | -$29.94 | 1256 | -$33.15 | -$96.37 | -$101.84 | -$123.76 |
| JUMP, sell when bid beats model [No] | 1736 | 1095 | +$1.44 | 1288 | -$19.25 | +$35.56 | +$6.09 | +$29.77 |
| JUMP, sell when bid beats model [Both] | 3029 | 2033 | -$24.24 | 2290 | -$39.56 | -$38.51 | -$73.19 | -$92.86 |
| JUMP, sell +50% / -50% [Up] | 1755 | 1261 | -$29.12 | 1256 | -$48.87 | -$104.53 | -$55.25 | -$109.16 |
| JUMP, sell +50% / -50% [No] | 1736 | 1266 | -$9.55 | 1288 | -$14.22 | +$12.56 | -$5.25 | -$16.83 |
| JUMP, sell +50% / -50% [Both] | 3029 | 2228 | -$25.82 | 2290 | -$48.65 | -$58.44 | -$19.72 | -$101.58 |
| JUMP, hold to end [Up] | 1764 | 1383 | -$57.75 | 1264 | -$61.59 | -$176.32 | -$214.99 | -$251.07 |
| JUMP, hold to end [No] | 1749 | 1399 | -$1.83 | 1294 | +$1.34 | +$50.67 | +$39.44 | -$8.86 |
| JUMP, hold to end [Both] | 3046 | 2447 | -$52.24 | 2302 | -$58.46 | -$121.04 | -$159.91 | -$245.99 |
| JUMP any second, sell when bid beats model [Up] | 3266 | 1791 | -$63.53 | 3250 | -$135.56 | -$62.24 | -$141.23 | -$219.81 |
| JUMP any second, sell when bid beats model [No] | 3207 | 1490 | -$38.52 | 3186 | -$114.01 | -$33.57 | -$88.09 | -$85.30 |
| JUMP any second, sell when bid beats model [Both] | 4686 | 2571 | -$68.57 | 4667 | -$155.16 | -$52.02 | -$214.02 | -$238.52 |
| stream copy: lock at 92%+ | 4188 | 3877 | -$14.15 | 4163 | -$20.36 |  | -$71.86 | -$67.47 |
| stream copy: 92%+ or call at 1:00 | 4935 | 4402 | -$35.29 | 4889 | -$31.40 |  | -$105.30 | -$153.42 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 899 | 844 | +$5.03 | 721 | +$4.54 |  | +$10.09 | +$22.20 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 894 | 625 | -$0.45 | 717 | -$2.56 |  | -$5.06 | -$1.17 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 894 | 730 | +$3.00 | 717 | -$1.07 |  | +$7.59 | +$11.36 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 894 | 833 | +$2.21 | 717 | +$2.23 |  | -$6.42 | +$7.42 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 894 | 752 | +$7.52 | 717 | +$2.85 |  | +$22.86 | +$33.57 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 894 | 807 | +$7.62 | 717 | +$2.42 |  | +$18.83 | +$34.29 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 894 | 838 | +$4.49 | 717 | +$3.76 |  | +$6.07 | +$19.48 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 894 | 625 | -$0.49 | 717 | -$2.56 |  | -$5.22 | -$1.33 |
| SL 5m, 3 min left, fav 90-97c, no stop | 743 | 703 | +$12.55 | 652 | +$11.87 |  | +$51.11 | +$59.06 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 738 | 520 | +$5.62 | 649 | +$5.53 |  | +$15.93 | +$22.84 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 738 | 615 | +$11.03 | 649 | +$8.15 |  | +$34.51 | +$50.54 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 738 | 692 | +$10.35 | 649 | +$10.99 |  | +$40.83 | +$48.23 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 738 | 604 | +$11.04 | 649 | +$9.20 |  | +$38.74 | +$51.23 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 738 | 658 | +$9.60 | 649 | +$8.32 |  | +$32.27 | +$44.83 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 738 | 696 | +$11.88 | 649 | +$10.99 |  | +$46.28 | +$55.57 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 738 | 520 | +$5.62 | 649 | +$5.53 |  | +$15.93 | +$22.84 |
| SL 15m, 3 min left, fav 90-97c, no stop | 281 | 259 | -$3.36 | 243 | -$3.38 |  | -$22.90 | -$18.33 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 280 | 184 | -$1.88 | 243 | -$0.95 |  | -$7.41 | -$8.84 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 280 | 218 | -$2.29 | 243 | -$2.55 |  | -$9.46 | -$14.08 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 280 | 256 | -$1.24 | 243 | -$1.07 |  | -$11.93 | -$8.00 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 280 | 213 | -$5.16 | 243 | -$5.22 |  | -$24.46 | -$28.02 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 280 | 239 | -$2.89 | 243 | -$2.47 |  | -$14.51 | -$16.76 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 280 | 257 | -$2.13 | 243 | -$2.45 |  | -$17.68 | -$12.34 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 280 | 184 | -$1.88 | 243 | -$0.95 |  | -$7.41 | -$8.84 |
| SL 15m, 5 min left, fav 90-97c, no stop | 302 | 292 | +$10.42 | 277 | +$10.24 |  | +$43.70 | +$50.64 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 300 | 212 | +$3.40 | 275 | +$2.52 |  | +$7.68 | +$13.25 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 300 | 253 | +$5.46 | 275 | +$5.00 |  | +$17.41 | +$26.73 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 300 | 285 | +$8.54 | 275 | +$8.04 |  | +$31.21 | +$40.78 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 300 | 237 | +$2.71 | 275 | +$2.58 |  | +$3.34 | +$10.65 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 300 | 272 | +$7.33 | 275 | +$6.75 |  | +$24.32 | +$34.17 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 300 | 285 | +$8.79 | 275 | +$7.91 |  | +$32.42 | +$42.07 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 300 | 212 | +$3.40 | 275 | +$2.52 |  | +$7.68 | +$13.25 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 9665 | 4710 | -$860.65 |
| rest: favorite 70-90c | 5209 | 3693 | -$280.77 |
| rest: 3c under model | 9451 | 4495 | -$894.56 |
| rest: 15m at best bid | 3308 | 1653 | -$174.25 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 40611 | $196799.60 | -$15269.60 | 168960 | 101c |
| pair bot: bid and 2c under | 67683 | $335221.70 | -$25621.70 | 293050 | 103c |
| pair bot: tight balance | 33444 | $168761.00 | -$12221.00 | 148460 | 104c |
| pair bot: all window, no balancing | 212686 | $917832.00 | -$86162.00 | 806170 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 21 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$11.87 | 320 | +$9.40 | 332 | +$2.47 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$11.32 | 240 | +$8.76 | 220 | +$2.55 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$10.99 | 318 | +$8.88 | 331 | +$2.10 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$10.99 | 318 | +$9.20 | 331 | +$1.78 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$10.24 | 137 | +$2.96 | 140 | +$7.28 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$9.20 | 318 | +$3.79 | 331 | +$5.41 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.32 | 318 | +$5.76 | 331 | +$2.56 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$8.15 | 318 | +$2.94 | 331 | +$5.21 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$8.04 | 136 | +$2.50 | 139 | +$5.54 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.91 | 136 | +$2.37 | 139 | +$5.54 | holding up |
| 15m fade, 1 min left | +$7.27 | 46 | -$27.05 | 37 | +$34.32 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$6.75 | 136 | +$2.98 | 139 | +$3.77 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$5.53 | 318 | +$1.13 | 331 | +$4.40 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$5.53 | 318 | +$1.13 | 331 | +$4.40 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$5.00 | 136 | +$1.98 | 139 | +$3.03 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$4.54 | 385 | +$0.62 | 336 | +$3.92 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.95 | 42 | +$2.85 | 46 | +$1.10 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.76 | 383 | +$0.88 | 334 | +$2.88 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$2.85 | 383 | +$3.44 | 334 | -$0.59 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.58 | 136 | +$2.13 | 139 | +$0.45 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.52 | 136 | +$0.42 | 139 | +$2.10 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.52 | 136 | +$0.42 | 139 | +$2.10 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.42 | 383 | +$1.55 | 334 | +$0.88 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$2.23 | 383 | -$0.42 | 334 | +$2.65 | watch: only one half is positive |
| JUMP, hold to end [No] | +$1.34 | 645 | +$2.36 | 649 | -$1.02 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.95 | 118 | -$0.17 | 125 | -$0.78 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.95 | 118 | -$0.17 | 125 | -$0.78 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$1.07 | 118 | -$1.03 | 125 | -$0.04 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$1.07 | 383 | +$1.21 | 334 | -$2.28 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.45 | 52 | -$1.21 | 38 | -$0.24 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$1.48 | 69 | +$0.27 | 70 | -$1.75 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$1.93 | 35 | +$1.31 | 36 | -$3.24 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.45 | 118 | -$2.30 | 125 | -$0.14 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.47 | 118 | -$2.16 | 125 | -$0.31 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.55 | 118 | -$1.39 | 125 | -$1.17 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$2.56 | 383 | +$1.68 | 334 | -$4.24 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$2.56 | 383 | +$1.68 | 334 | -$4.24 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.38 | 118 | -$3.29 | 125 | -$0.10 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.07 | 106 | -$3.65 | 99 | -$0.41 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.22 | 118 | -$1.90 | 125 | -$3.33 | losing |
| near close underdog 5m | -$9.59 | 6 | -$6.40 | 3 | -$3.20 | unproven: under 30 trades |
| 15m momentum, 11 min left | -$12.45 | 525 | -$11.00 | 524 | -$1.46 | losing |
| JUMP, sell +50% / -50% [No] | -$14.22 | 642 | -$2.60 | 646 | -$11.62 | losing |
| JUMP, sell when bid beats model [No] | -$19.25 | 642 | -$8.02 | 646 | -$11.22 | losing |
| 5m underdog, 2 min left, 25-40c | -$19.61 | 128 | -$1.92 | 118 | -$17.69 | losing |
| stream copy: lock at 92%+ | -$20.36 | 2068 | -$20.21 | 2095 | -$0.15 | losing |
| stream copy: 92%+ or call at 1:00 | -$31.40 | 2421 | -$29.83 | 2468 | -$1.57 | losing |
| JUMP, sell when bid beats model [Up] | -$33.15 | 597 | -$30.31 | 659 | -$2.84 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$34.79 | 103 | -$24.06 | 92 | -$10.74 | losing |
| JUMP, sell when bid beats model [Both] | -$39.56 | 1107 | -$27.20 | 1183 | -$12.36 | losing |
| JUMP, sell +50% / -50% [Both] | -$48.65 | 1107 | -$22.93 | 1183 | -$25.72 | losing |
| JUMP, sell +50% / -50% [Up] | -$48.87 | 597 | -$31.14 | 659 | -$17.73 | losing |
| JUMP, hold to end [Both] | -$58.46 | 1113 | -$28.25 | 1189 | -$30.21 | losing |
| JUMP, hold to end [Up] | -$61.59 | 601 | -$44.39 | 663 | -$17.21 | losing |
| JUMP any second, sell when bid beats model [No] | -$114.01 | 1613 | -$50.68 | 1573 | -$63.34 | losing |
| JUMP any second, sell when bid beats model [Up] | -$135.56 | 1618 | -$85.47 | 1632 | -$50.09 | losing |
| JUMP any second, sell when bid beats model [Both] | -$155.16 | 2317 | -$88.64 | 2350 | -$66.52 | losing |
| 5m buy the 15c dip, sell +10% | -$789.88 | 1918 | -$350.95 | 1962 | -$438.93 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 921 | 602 | +$21.98 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 688 | 453 | -$5.80 | -$27.42 | -$5.80 |
| COMBO + pause underdog 1h after 6 losses | simple | 909 | 598 | +$21.40 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 680 | 453 | +$0.18 | -$27.98 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 849 | 588 | +$42.53 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 639 | 446 | +$19.86 | -$14.90 | -$1.62 |
