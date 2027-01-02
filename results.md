# Paper results

Updated 2027-01-02 17:47 UTC. 7457 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), and every column charges the full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 13 | 0 | -$13.84 | 10 | -$10.66 |  | -$13.84 | -$13.84 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 183 | 169 | -$0.35 | 153 | -$0.23 |  | +$0.29 | -$1.93 |
| 15m, 3 min left, 90-95c, BTC $50+ | 118 | 109 | -$0.43 | 96 | -$0.91 |  | +$0.89 | -$2.58 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 109 | 99 | +$2.15 | 81 | -$0.53 |  | +$5.99 | +$8.39 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 342 | 235 | -$0.94 | 229 | -$4.06 |  | +$11.34 | +$3.70 |
| 5m underdog, 2 min left, 25-40c | 419 | 125 | -$26.69 | 274 | -$31.85 |  | -$56.12 | -$37.20 |
| 5m volatility gap 3 sigma, 4 min left | 129 | 119 | +$4.49 | 103 | +$3.10 |  | +$24.09 | +$25.39 |
| 15m momentum, 11 min left | 1368 | 840 | -$32.87 | 1161 | -$25.21 |  | -$88.26 | -$171.39 |
| 15m fade, 1 min left | 127 | 53 | -$2.45 | 94 | +$9.72 |  | -$48.58 | -$90.15 |
| 15m BTC-only model, 2 min left, 12c edge | 298 | 77 | -$26.10 | 217 | -$43.43 |  | -$17.78 | -$26.27 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.20 | 1 | +$0.32 |  | -$0.38 | -$0.38 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 633 | 556 | +$12.51 | 509 | +$9.76 |  | +$51.25 | +$61.15 |
| 5m buy the 15c dip, sell +10% | 5082 | 3511 | -$887.61 | 4371 | -$865.77 |  | -$2386.47 | -$3754.49 |
| JUMP, sell when bid beats model [Up] | 1967 | 1351 | -$61.70 | 1400 | -$37.43 | -$189.15 | -$177.51 | -$247.41 |
| JUMP, sell when bid beats model [No] | 1948 | 1224 | -$28.87 | 1430 | -$12.83 | -$32.84 | -$63.77 | -$83.42 |
| JUMP, sell when bid beats model [Both] | 3398 | 2272 | -$74.78 | 2552 | -$35.95 | -$174.19 | -$196.37 | -$303.60 |
| JUMP, sell +50% / -50% [Up] | 1967 | 1410 | -$62.24 | 1400 | -$51.07 | -$192.67 | -$142.51 | -$242.67 |
| JUMP, sell +50% / -50% [No] | 1948 | 1426 | -$32.79 | 1430 | -$7.46 | -$41.99 | -$74.53 | -$122.69 |
| JUMP, sell +50% / -50% [Both] | 3398 | 2501 | -$69.47 | 2552 | -$42.37 | -$167.63 | -$151.72 | -$288.94 |
| JUMP, hold to end [Up] | 1979 | 1544 | -$88.85 | 1409 | -$68.50 | -$265.65 | -$318.50 | -$393.80 |
| JUMP, hold to end [No] | 1962 | 1572 | -$18.28 | 1436 | +$1.15 | +$11.38 | -$12.53 | -$80.41 |
| JUMP, hold to end [Both] | 3419 | 2741 | -$92.56 | 2565 | -$62.00 | -$237.67 | -$293.46 | -$426.80 |
| JUMP any second, sell when bid beats model [Up] | 3661 | 2002 | -$153.79 | 3646 | -$156.62 | -$180.19 | -$316.08 | -$516.64 |
| JUMP any second, sell when bid beats model [No] | 3614 | 1667 | -$133.05 | 3590 | -$126.23 | -$166.84 | -$260.03 | -$339.63 |
| JUMP any second, sell when bid beats model [Both] | 5272 | 2896 | -$173.35 | 5253 | -$167.26 | -$190.79 | -$423.61 | -$568.60 |
| stream copy: lock at 92%+ | 4713 | 4365 | -$30.79 | 4686 | -$21.56 |  | -$139.78 | -$150.99 |
| stream copy: 92%+ or call at 1:00 | 5560 | 4961 | -$58.87 | 5511 | -$30.83 |  | -$199.74 | -$272.68 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 1007 | 945 | +$1.87 | 813 | +$5.97 |  | +$0.98 | +$7.87 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 1001 | 705 | -$5.15 | 809 | -$1.49 |  | -$17.06 | -$21.45 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 1001 | 820 | -$0.93 | 809 | +$1.06 |  | -$5.63 | -$7.57 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 1001 | 933 | -$0.16 | 809 | +$4.22 |  | -$15.01 | -$3.87 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 1001 | 845 | +$5.08 | 809 | +$5.35 |  | +$15.90 | +$21.97 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 1001 | 902 | +$2.60 | 809 | +$2.25 |  | +$5.18 | +$10.89 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 1001 | 938 | +$1.23 | 809 | +$5.19 |  | -$3.52 | +$4.62 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 1001 | 705 | -$5.18 | 809 | -$1.49 |  | -$17.22 | -$21.60 |
| SL 5m, 3 min left, fav 90-97c, no stop | 843 | 792 | +$5.33 | 735 | +$9.59 |  | +$23.60 | +$24.34 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 837 | 577 | -$1.66 | 732 | +$2.69 |  | -$1.45 | -$4.79 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 837 | 682 | +$1.65 | 732 | +$3.96 |  | +$10.90 | +$19.26 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 837 | 777 | +$2.27 | 732 | +$7.36 |  | +$15.73 | +$9.04 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 837 | 672 | +$1.27 | 732 | +$5.87 |  | +$15.44 | +$19.64 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 837 | 733 | +$0.37 | 732 | +$4.70 |  | +$7.99 | +$10.94 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 837 | 783 | +$3.85 | 732 | +$8.01 |  | +$19.62 | +$16.73 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 837 | 577 | -$1.66 | 732 | +$2.69 |  | -$1.45 | -$4.79 |
| SL 15m, 3 min left, fav 90-97c, no stop | 315 | 291 | -$3.93 | 271 | -$3.36 |  | -$26.24 | -$21.20 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 313 | 207 | -$4.50 | 270 | -$1.53 |  | -$13.01 | -$18.78 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 313 | 244 | -$4.74 | 270 | -$2.95 |  | -$16.20 | -$25.58 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 313 | 286 | -$2.23 | 270 | -$1.37 |  | -$17.89 | -$13.00 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 313 | 240 | -$7.08 | 270 | -$5.50 |  | -$30.73 | -$37.21 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 313 | 268 | -$4.25 | 270 | -$2.77 |  | -$20.06 | -$23.54 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 313 | 288 | -$2.74 | 270 | -$2.41 |  | -$21.11 | -$15.37 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 313 | 207 | -$4.50 | 270 | -$1.53 |  | -$13.01 | -$18.78 |
| SL 15m, 5 min left, fav 90-97c, no stop | 336 | 323 | +$8.46 | 310 | +$9.16 |  | +$32.27 | +$40.63 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 334 | 234 | +$1.27 | 308 | +$1.21 |  | +$3.45 | +$5.84 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 334 | 278 | +$2.61 | 308 | +$3.67 |  | +$7.67 | +$13.43 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 334 | 316 | +$7.23 | 308 | +$7.76 |  | +$23.22 | +$34.04 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 334 | 261 | -$0.17 | 308 | +$1.27 |  | -$3.96 | -$0.17 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 334 | 300 | +$5.11 | 308 | +$5.82 |  | +$15.76 | +$23.69 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 334 | 316 | +$7.34 | 308 | +$7.34 |  | +$23.71 | +$34.61 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 334 | 234 | +$1.27 | 308 | +$1.21 |  | +$3.45 | +$5.84 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 10898 | 5313 | -$964.93 |
| rest: favorite 70-90c | 5867 | 4168 | -$311.69 |
| rest: 3c under model | 10660 | 5075 | -$1022.76 |
| rest: 15m at best bid | 3731 | 1864 | -$199.75 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 45566 | $220870.20 | -$17380.20 | 189370 | 102c |
| pair bot: bid and 2c under | 75821 | $375665.10 | -$29125.10 | 328140 | 103c |
| pair bot: tight balance | 37523 | $189457.80 | -$13877.80 | 166550 | 104c |
| pair bot: all window, no balancing | 238685 | $1029236.50 | -$98446.50 | 901770 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 16 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m early exit, 4 min left, 85-95c, stop 30c | +$9.76 | 264 | +$9.58 | 245 | +$0.19 | holding up |
| 15m fade, 1 min left | +$9.72 | 51 | -$29.92 | 43 | +$39.63 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, no stop | +$9.59 | 363 | +$11.75 | 372 | -$2.16 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$9.16 | 156 | +$3.10 | 154 | +$6.06 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$8.01 | 361 | +$11.23 | 371 | -$3.22 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.76 | 155 | +$2.45 | 153 | +$5.30 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$7.36 | 361 | +$11.64 | 371 | -$4.28 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.34 | 155 | +$1.98 | 153 | +$5.36 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$5.97 | 430 | +$0.65 | 383 | +$5.32 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$5.87 | 361 | +$5.69 | 371 | +$0.18 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$5.82 | 155 | +$2.53 | 153 | +$3.29 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$5.35 | 428 | +$3.12 | 381 | +$2.23 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.19 | 428 | +$0.91 | 381 | +$4.28 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$4.70 | 361 | +$8.75 | 371 | -$4.04 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$4.22 | 428 | -$0.30 | 381 | +$4.53 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$3.96 | 361 | +$4.72 | 371 | -$0.76 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$3.67 | 155 | +$1.63 | 153 | +$2.04 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.10 | 45 | +$3.32 | 58 | -$0.22 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$2.69 | 361 | +$1.81 | 371 | +$0.89 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$2.69 | 361 | +$1.81 | 371 | +$0.89 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.25 | 428 | +$1.50 | 381 | +$0.75 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.27 | 155 | +$1.58 | 153 | -$0.31 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$1.21 | 155 | +$0.60 | 153 | +$0.61 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$1.21 | 155 | +$0.60 | 153 | +$0.61 | holding up |
| JUMP, hold to end [No] | +$1.15 | 714 | -$0.74 | 722 | +$1.90 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.06 | 428 | +$0.90 | 381 | +$0.16 | holding up |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| 15m, 3 min left, 90-95c, BTC $30+ | -$0.23 | 75 | +$0.76 | 78 | -$0.99 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.53 | 38 | +$1.81 | 43 | -$2.34 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.91 | 54 | -$1.08 | 42 | +$0.17 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$1.37 | 128 | -$0.34 | 142 | -$1.03 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$1.49 | 428 | +$2.17 | 381 | -$3.66 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$1.49 | 428 | +$2.17 | 381 | -$3.66 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$1.53 | 128 | -$0.10 | 142 | -$1.43 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$1.53 | 128 | -$0.10 | 142 | -$1.43 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.41 | 128 | -$1.61 | 142 | -$0.79 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.77 | 128 | -$2.62 | 142 | -$0.15 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.95 | 128 | -$1.33 | 142 | -$1.62 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.36 | 128 | -$2.60 | 143 | -$0.76 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.06 | 122 | -$8.11 | 107 | +$4.04 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.50 | 128 | -$1.79 | 142 | -$3.71 | losing |
| JUMP, sell +50% / -50% [No] | -$7.46 | 711 | -$7.16 | 719 | -$0.30 | losing |
| near close underdog 5m | -$10.66 | 7 | -$7.46 | 3 | -$3.19 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$12.83 | 711 | -$11.59 | 719 | -$1.24 | losing |
| stream copy: lock at 92%+ | -$21.56 | 2330 | -$16.58 | 2356 | -$4.99 | losing |
| 15m momentum, 11 min left | -$25.21 | 587 | -$1.37 | 574 | -$23.84 | losing |
| stream copy: 92%+ or call at 1:00 | -$30.83 | 2719 | -$25.80 | 2792 | -$5.04 | losing |
| 5m underdog, 2 min left, 25-40c | -$31.85 | 143 | -$7.06 | 131 | -$24.79 | losing |
| JUMP, sell when bid beats model [Both] | -$35.95 | 1233 | -$29.14 | 1319 | -$6.81 | losing |
| JUMP, sell when bid beats model [Up] | -$37.43 | 662 | -$27.74 | 738 | -$9.69 | losing |
| JUMP, sell +50% / -50% [Both] | -$42.37 | 1233 | -$26.37 | 1319 | -$16.00 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$43.43 | 114 | -$32.31 | 103 | -$11.11 | losing |
| JUMP, sell +50% / -50% [Up] | -$51.07 | 662 | -$28.37 | 738 | -$22.70 | losing |
| JUMP, hold to end [Both] | -$62.00 | 1240 | -$32.20 | 1325 | -$29.80 | losing |
| JUMP, hold to end [Up] | -$68.50 | 667 | -$40.84 | 742 | -$27.67 | losing |
| JUMP any second, sell when bid beats model [No] | -$126.23 | 1801 | -$62.80 | 1789 | -$63.44 | losing |
| JUMP any second, sell when bid beats model [Up] | -$156.62 | 1812 | -$71.26 | 1834 | -$85.36 | losing |
| JUMP any second, sell when bid beats model [Both] | -$167.26 | 2599 | -$88.63 | 2654 | -$78.63 | losing |
| 5m buy the 15c dip, sell +10% | -$865.77 | 2146 | -$374.22 | 2225 | -$491.55 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 1020 | 659 | -$10.16 | -$39.77 | -$10.16 |
| COMBO: 5m underdog, else early exit | realistic | 763 | 496 | -$19.88 | -$41.98 | -$20.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 1006 | 654 | -$10.60 | -$40.37 | -$10.60 |
| COMBO + pause underdog 1h after 6 losses | realistic | 753 | 495 | -$15.36 | -$43.52 | -$15.36 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 939 | 644 | +$19.18 | -$20.13 | -$2.73 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 706 | 488 | +$10.63 | -$23.32 | -$1.62 |

## Live vs paper, same dates only

Dec 29 17:17 UTC (first real bet) to Jan 02 15:36 UTC. About $1 a bet, full fee everywhere. Paper also covers windows live skipped (calm markets, rule B after Dec 30, downtime).

| Rule | Real bets | Real $ | Paper, same bets $ | Orders missed | Paper $ on missed | Paper, all windows | Paper $, all windows |
|---|---|---|---|---|---|---|---|
| A | 42 | +$0.61 | +$0.61 | 10 | +$0.38 | 117 | -$1.57 |
| B | 22 | -$1.22 | -$1.40 | 1 | +$0.05 | 167 | -$7.79 |

Real total: -$0.62.

## Rule A buy limit test: 1c vs 2c over the price seen (paper only)

Realistic fills. 'Extra' = trades only the 2c limit caught.

| Period | 1c trades | 1c $ | 2c trades | 2c $ | Extra trades | Extra wins | Extra $ |
|---|---|---|---|---|---|---|---|
| All data | 509 | +$9.76 | 573 | +$11.72 | 64 | 59 | +$1.96 |
| Since live | 98 | -$1.89 | 107 | -$2.06 | 9 | 8 | -$0.17 |
