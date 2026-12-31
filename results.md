# Paper results

Updated 2026-12-31 15:13 UTC. 6711 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 169 | 155 | -$0.88 | 141 | -$1.28 |  | -$2.95 | -$4.74 |
| 15m, 3 min left, 90-95c, BTC $50+ | 112 | 103 | -$0.49 | 91 | -$1.33 |  | +$0.25 | -$2.97 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 98 | 88 | +$1.27 | 72 | -$1.83 |  | +$1.02 | +$3.89 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 312 | 213 | +$2.51 | 205 | -$4.07 |  | +$18.86 | +$17.75 |
| 5m underdog, 2 min left, 25-40c | 382 | 115 | -$5.10 | 249 | -$22.77 |  | -$22.51 | +$0.57 |
| 5m volatility gap 3 sigma, 4 min left | 113 | 105 | +$4.76 | 89 | +$2.95 |  | +$23.09 | +$25.81 |
| 15m momentum, 11 min left | 1252 | 773 | +$8.40 | 1061 | -$12.87 |  | +$10.55 | -$17.57 |
| 15m fade, 1 min left | 111 | 45 | +$3.43 | 83 | +$7.27 |  | -$36.40 | -$70.11 |
| 15m BTC-only model, 2 min left, 12c edge | 269 | 71 | -$1.83 | 195 | -$34.79 |  | +$12.71 | +$3.26 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 582 | 513 | +$17.12 | 464 | +$10.13 |  | +$68.29 | +$83.87 |
| 5m buy the 15c dip, sell +10% | 4595 | 3332 | -$504.17 | 3939 | -$799.43 |  | -$1438.14 | -$2180.60 |
| JUMP, sell when bid beats model [Up] | 1780 | 1228 | -$29.39 | 1272 | -$33.84 | -$98.71 | -$106.17 | -$123.27 |
| JUMP, sell when bid beats model [No] | 1762 | 1111 | +$1.39 | 1308 | -$19.07 | +$34.87 | +$5.01 | +$28.61 |
| JUMP, sell when bid beats model [Both] | 3075 | 2063 | -$23.84 | 2324 | -$40.48 | -$42.80 | -$72.24 | -$92.01 |
| JUMP, sell +50% / -50% [Up] | 1780 | 1280 | -$28.52 | 1272 | -$49.59 | -$102.03 | -$59.66 | -$107.77 |
| JUMP, sell +50% / -50% [No] | 1762 | 1284 | -$9.97 | 1308 | -$15.14 | +$10.51 | -$6.06 | -$18.73 |
| JUMP, sell +50% / -50% [Both] | 3075 | 2261 | -$25.56 | 2324 | -$50.68 | -$58.65 | -$21.34 | -$101.45 |
| JUMP, hold to end [Up] | 1789 | 1401 | -$60.67 | 1280 | -$64.99 | -$185.56 | -$231.33 | -$266.95 |
| JUMP, hold to end [No] | 1775 | 1420 | -$1.03 | 1314 | +$0.59 | +$50.88 | +$46.34 | -$3.07 |
| JUMP, hold to end [Both] | 3092 | 2481 | -$55.08 | 2336 | -$63.01 | -$133.14 | -$172.11 | -$260.84 |
| JUMP any second, sell when bid beats model [Up] | 3313 | 1817 | -$65.64 | 3297 | -$139.65 | -$65.51 | -$148.64 | -$232.75 |
| JUMP any second, sell when bid beats model [No] | 3257 | 1520 | -$35.17 | 3235 | -$112.40 | -$30.09 | -$79.74 | -$71.89 |
| JUMP any second, sell when bid beats model [Both] | 4757 | 2617 | -$66.03 | 4737 | -$155.55 | -$48.11 | -$212.36 | -$231.54 |
| stream copy: lock at 92%+ | 4252 | 3938 | -$12.58 | 4227 | -$19.13 |  | -$66.32 | -$59.89 |
| stream copy: 92%+ or call at 1:00 | 5007 | 4469 | -$33.28 | 4961 | -$29.47 |  | -$96.48 | -$143.74 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 915 | 860 | +$6.08 | 735 | +$5.42 |  | +$14.68 | +$27.37 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 910 | 640 | +$0.31 | 731 | -$1.88 |  | -$2.55 | +$2.51 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 910 | 746 | +$4.05 | 731 | -$0.19 |  | +$12.18 | +$16.53 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 910 | 849 | +$3.26 | 731 | +$3.12 |  | -$1.83 | +$12.60 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 910 | 768 | +$8.57 | 731 | +$3.73 |  | +$27.45 | +$38.75 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 910 | 823 | +$8.67 | 731 | +$3.31 |  | +$23.42 | +$39.46 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 910 | 854 | +$5.54 | 731 | +$4.65 |  | +$10.66 | +$24.65 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 910 | 640 | +$0.28 | 731 | -$1.88 |  | -$2.71 | +$2.35 |
| SL 5m, 3 min left, fav 90-97c, no stop | 751 | 711 | +$13.09 | 657 | +$12.12 |  | +$53.38 | +$61.75 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 746 | 527 | +$5.98 | 654 | +$5.40 |  | +$16.72 | +$24.36 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 746 | 622 | +$11.30 | 654 | +$8.16 |  | +$34.87 | +$51.63 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 746 | 700 | +$10.89 | 654 | +$11.24 |  | +$43.10 | +$50.91 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 746 | 611 | +$11.42 | 654 | +$9.32 |  | +$39.64 | +$52.85 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 746 | 666 | +$10.14 | 654 | +$8.58 |  | +$34.26 | +$47.32 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 746 | 704 | +$12.42 | 654 | +$11.25 |  | +$48.55 | +$58.25 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 746 | 527 | +$5.98 | 654 | +$5.40 |  | +$16.72 | +$24.36 |
| SL 15m, 3 min left, fav 90-97c, no stop | 285 | 263 | -$3.07 | 246 | -$3.16 |  | -$21.46 | -$16.89 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 284 | 188 | -$1.59 | 246 | -$0.72 |  | -$6.04 | -$7.40 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 284 | 222 | -$2.00 | 246 | -$2.33 |  | -$8.09 | -$12.65 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 284 | 260 | -$0.95 | 246 | -$0.84 |  | -$10.49 | -$6.56 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 284 | 217 | -$4.87 | 246 | -$5.00 |  | -$23.10 | -$26.59 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 284 | 243 | -$2.60 | 246 | -$2.24 |  | -$13.07 | -$15.32 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 284 | 261 | -$1.85 | 246 | -$2.22 |  | -$16.24 | -$10.90 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 284 | 188 | -$1.59 | 246 | -$0.72 |  | -$6.04 | -$7.40 |
| SL 15m, 5 min left, fav 90-97c, no stop | 305 | 295 | +$10.66 | 279 | +$10.39 |  | +$44.87 | +$51.81 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 303 | 215 | +$3.64 | 277 | +$2.67 |  | +$8.43 | +$14.43 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 303 | 256 | +$5.69 | 277 | +$5.16 |  | +$18.16 | +$27.91 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 303 | 288 | +$8.77 | 277 | +$8.19 |  | +$32.39 | +$41.95 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 303 | 240 | +$2.95 | 277 | +$2.73 |  | +$4.09 | +$11.83 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 303 | 275 | +$7.56 | 277 | +$6.90 |  | +$25.49 | +$35.35 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 303 | 288 | +$9.03 | 277 | +$8.06 |  | +$33.59 | +$43.24 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 303 | 215 | +$3.64 | 277 | +$2.67 |  | +$8.43 | +$14.43 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 9805 | 4778 | -$864.14 |
| rest: favorite 70-90c | 5290 | 3751 | -$284.94 |
| rest: 3c under model | 9591 | 4563 | -$900.05 |
| rest: 15m at best bid | 3356 | 1677 | -$174.19 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 41163 | $199465.40 | -$15525.40 | 171230 | 102c |
| pair bot: bid and 2c under | 68583 | $339707.60 | -$26057.60 | 296910 | 103c |
| pair bot: tight balance | 33896 | $171044.30 | -$12414.30 | 150480 | 104c |
| pair bot: all window, no balancing | 215694 | $930658.30 | -$87368.30 | 817480 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 22 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$12.12 | 324 | +$9.73 | 333 | +$2.39 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$11.25 | 322 | +$9.22 | 332 | +$2.02 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$11.24 | 322 | +$9.54 | 332 | +$1.71 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$10.39 | 140 | +$2.07 | 139 | +$8.32 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$10.13 | 243 | +$8.43 | 221 | +$1.70 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$9.32 | 322 | +$4.13 | 332 | +$5.19 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.58 | 322 | +$6.09 | 332 | +$2.49 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$8.19 | 139 | +$2.10 | 138 | +$6.09 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$8.16 | 322 | +$3.27 | 332 | +$4.89 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$8.06 | 139 | +$1.61 | 138 | +$6.45 | holding up |
| 15m fade, 1 min left | +$7.27 | 46 | -$27.05 | 37 | +$34.32 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$6.90 | 139 | +$2.54 | 138 | +$4.36 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$5.42 | 390 | +$1.10 | 345 | +$4.32 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$5.40 | 322 | +$1.47 | 332 | +$3.94 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$5.40 | 322 | +$1.47 | 332 | +$3.94 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$5.16 | 139 | +$1.80 | 138 | +$3.36 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.65 | 388 | +$1.37 | 343 | +$3.28 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.73 | 388 | +$3.47 | 343 | +$0.26 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.31 | 388 | +$1.57 | 343 | +$1.74 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$3.12 | 388 | +$0.06 | 343 | +$3.05 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$2.95 | 43 | +$3.09 | 46 | -$0.14 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.73 | 139 | +$1.96 | 138 | +$0.77 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.67 | 139 | +$0.42 | 138 | +$2.26 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.67 | 139 | +$0.42 | 138 | +$2.26 | holding up |
| JUMP, hold to end [No] | +$0.59 | 650 | +$0.67 | 664 | -$0.08 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.19 | 388 | +$1.31 | 343 | -$1.49 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.72 | 119 | -$0.12 | 127 | -$0.60 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.72 | 119 | -$0.12 | 127 | -$0.60 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.84 | 119 | -$0.98 | 127 | +$0.14 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$1.28 | 69 | +$0.27 | 72 | -$1.55 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.33 | 52 | -$1.21 | 39 | -$0.11 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$1.83 | 35 | +$1.31 | 37 | -$3.14 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$1.88 | 388 | +$1.91 | 343 | -$3.79 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$1.88 | 388 | +$1.91 | 343 | -$3.79 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.22 | 119 | -$2.25 | 127 | +$0.04 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.24 | 119 | -$2.11 | 127 | -$0.14 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.33 | 119 | -$1.34 | 127 | -$0.99 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.16 | 119 | -$3.24 | 127 | +$0.08 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.07 | 106 | -$3.65 | 99 | -$0.41 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.00 | 119 | -$1.85 | 127 | -$3.15 | losing |
| near close underdog 5m | -$9.59 | 6 | -$6.40 | 3 | -$3.20 | unproven: under 30 trades |
| 15m momentum, 11 min left | -$12.87 | 535 | -$7.43 | 526 | -$5.44 | losing |
| JUMP, sell +50% / -50% [No] | -$15.14 | 647 | -$3.69 | 661 | -$11.45 | losing |
| JUMP, sell when bid beats model [No] | -$19.07 | 647 | -$8.11 | 661 | -$10.96 | losing |
| stream copy: lock at 92%+ | -$19.13 | 2099 | -$20.97 | 2128 | +$1.85 | losing |
| 5m underdog, 2 min left, 25-40c | -$22.77 | 131 | -$2.04 | 118 | -$20.73 | losing |
| stream copy: 92%+ or call at 1:00 | -$29.47 | 2455 | -$29.13 | 2506 | -$0.35 | losing |
| JUMP, sell when bid beats model [Up] | -$33.84 | 603 | -$28.76 | 669 | -$5.08 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$34.79 | 104 | -$25.09 | 91 | -$9.70 | losing |
| JUMP, sell when bid beats model [Both] | -$40.48 | 1118 | -$25.74 | 1206 | -$14.74 | losing |
| JUMP, sell +50% / -50% [Up] | -$49.59 | 603 | -$29.68 | 669 | -$19.90 | losing |
| JUMP, sell +50% / -50% [Both] | -$50.68 | 1118 | -$22.55 | 1206 | -$28.13 | losing |
| JUMP, hold to end [Both] | -$63.01 | 1124 | -$28.39 | 1212 | -$34.62 | losing |
| JUMP, hold to end [Up] | -$64.99 | 607 | -$42.84 | 673 | -$22.16 | losing |
| JUMP any second, sell when bid beats model [No] | -$112.40 | 1633 | -$51.60 | 1602 | -$60.80 | losing |
| JUMP any second, sell when bid beats model [Up] | -$139.65 | 1639 | -$84.88 | 1658 | -$54.77 | losing |
| JUMP any second, sell when bid beats model [Both] | -$155.55 | 2348 | -$90.14 | 2389 | -$65.42 | losing |
| 5m buy the 15c dip, sell +10% | -$799.43 | 1942 | -$352.81 | 1997 | -$446.62 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 934 | 608 | +$16.05 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 695 | 455 | -$10.15 | -$31.77 | -$10.15 |
| COMBO + pause underdog 1h after 6 losses | simple | 922 | 604 | +$15.47 | -$20.33 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 687 | 455 | -$4.17 | -$32.32 | -$4.17 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 859 | 594 | +$39.65 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 644 | 448 | +$17.62 | -$15.21 | -$1.62 |
