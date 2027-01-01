# Paper results

Updated 2027-01-01 19:36 UTC. 7134 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 178 | 164 | -$0.82 | 148 | -$0.69 |  | -$2.09 | -$4.31 |
| 15m, 3 min left, 90-95c, BTC $50+ | 114 | 105 | -$0.79 | 92 | -$1.26 |  | -$0.91 | -$4.38 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 105 | 95 | +$1.67 | 78 | -$0.92 |  | +$3.59 | +$6.00 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 330 | 224 | -$5.02 | 221 | -$6.46 |  | -$3.49 | -$15.94 |
| 5m underdog, 2 min left, 25-40c | 402 | 120 | -$23.81 | 261 | -$31.92 |  | -$51.74 | -$32.97 |
| 5m volatility gap 3 sigma, 4 min left | 126 | 118 | +$6.45 | 100 | +$5.06 |  | +$29.84 | +$34.17 |
| 15m momentum, 11 min left | 1313 | 810 | -$19.95 | 1114 | -$14.24 |  | -$63.75 | -$125.37 |
| 15m fade, 1 min left | 122 | 51 | -$0.52 | 90 | +$11.57 |  | -$44.71 | -$83.28 |
| 15m BTC-only model, 2 min left, 12c edge | 287 | 76 | -$15.89 | 207 | -$34.29 |  | -$6.51 | -$15.01 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.20 | 1 | +$0.32 |  | -$0.38 | -$0.38 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 612 | 540 | +$14.35 | 490 | +$11.75 |  | +$58.60 | +$70.31 |
| 5m buy the 15c dip, sell +10% | 4863 | 3365 | -$843.33 | 4179 | -$826.23 |  | -$2266.82 | -$3578.94 |
| JUMP, sell when bid beats model [Up] | 1881 | 1292 | -$61.18 | 1349 | -$37.60 | -$182.93 | -$182.86 | -$256.03 |
| JUMP, sell when bid beats model [No] | 1868 | 1181 | -$22.62 | 1380 | -$11.19 | -$24.07 | -$49.29 | -$54.82 |
| JUMP, sell when bid beats model [Both] | 3255 | 2182 | -$69.35 | 2457 | -$37.15 | -$153.74 | -$185.62 | -$285.00 |
| JUMP, sell +50% / -50% [Up] | 1881 | 1347 | -$61.08 | 1349 | -$51.92 | -$185.28 | -$145.99 | -$248.15 |
| JUMP, sell +50% / -50% [No] | 1868 | 1367 | -$34.11 | 1380 | -$10.72 | -$44.10 | -$81.20 | -$127.37 |
| JUMP, sell +50% / -50% [Both] | 3255 | 2395 | -$69.21 | 2457 | -$47.77 | -$158.97 | -$156.82 | -$296.49 |
| JUMP, hold to end [Up] | 1892 | 1478 | -$85.16 | 1358 | -$65.52 | -$252.80 | -$314.64 | -$383.99 |
| JUMP, hold to end [No] | 1882 | 1510 | -$15.39 | 1386 | -$0.05 | +$20.54 | -$11.13 | -$70.62 |
| JUMP, hold to end [Both] | 3275 | 2630 | -$84.62 | 2470 | -$63.63 | -$205.10 | -$280.74 | -$400.42 |
| JUMP any second, sell when bid beats model [Up] | 3506 | 1916 | -$152.93 | 3490 | -$155.00 | -$184.28 | -$312.80 | -$515.03 |
| JUMP any second, sell when bid beats model [No] | 3460 | 1595 | -$125.91 | 3438 | -$120.24 | -$148.97 | -$237.96 | -$309.82 |
| JUMP any second, sell when bid beats model [Both] | 5046 | 2768 | -$168.85 | 5026 | -$161.47 | -$183.80 | -$417.35 | -$561.55 |
| stream copy: lock at 92%+ | 4507 | 4182 | -$21.04 | 4481 | -$12.77 |  | -$105.23 | -$101.47 |
| stream copy: 92%+ or call at 1:00 | 5320 | 4753 | -$50.90 | 5272 | -$23.78 |  | -$169.74 | -$230.08 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 963 | 907 | +$5.21 | 777 | +$7.47 |  | +$11.57 | +$23.23 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 958 | 680 | -$4.11 | 773 | -$0.74 |  | -$14.12 | -$16.42 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 958 | 788 | -$0.24 | 773 | +$0.80 |  | -$2.45 | -$3.90 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 958 | 896 | +$2.27 | 773 | +$5.17 |  | -$5.26 | +$7.86 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 958 | 811 | +$5.24 | 773 | +$4.89 |  | +$16.83 | +$22.97 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 958 | 867 | +$5.05 | 773 | +$3.70 |  | +$11.78 | +$22.09 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 958 | 901 | +$4.65 | 773 | +$6.70 |  | +$7.48 | +$20.38 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 958 | 680 | -$4.14 | 773 | -$0.74 |  | -$14.28 | -$16.57 |
| SL 5m, 3 min left, fav 90-97c, no stop | 798 | 756 | +$11.74 | 701 | +$13.31 |  | +$46.91 | +$55.08 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 792 | 558 | +$1.32 | 698 | +$5.68 |  | +$3.69 | +$3.37 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 792 | 661 | +$7.93 | 698 | +$8.93 |  | +$21.82 | +$35.52 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 792 | 744 | +$9.52 | 698 | +$12.63 |  | +$36.79 | +$44.21 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 792 | 651 | +$8.51 | 698 | +$10.31 |  | +$29.04 | +$39.04 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 792 | 708 | +$7.91 | 698 | +$9.96 |  | +$24.03 | +$36.46 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 792 | 748 | +$11.03 | 698 | +$12.52 |  | +$41.96 | +$51.40 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 792 | 558 | +$1.32 | 698 | +$5.68 |  | +$3.69 | +$3.37 |
| SL 15m, 3 min left, fav 90-97c, no stop | 304 | 281 | -$3.75 | 262 | -$3.03 |  | -$24.81 | -$20.28 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 302 | 199 | -$4.69 | 261 | -$1.55 |  | -$13.62 | -$19.61 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 302 | 234 | -$5.21 | 261 | -$3.22 |  | -$17.37 | -$27.85 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 302 | 276 | -$2.07 | 261 | -$1.06 |  | -$16.55 | -$12.18 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 302 | 231 | -$7.21 | 261 | -$5.68 |  | -$30.81 | -$37.81 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 302 | 258 | -$4.43 | 261 | -$2.73 |  | -$20.43 | -$24.42 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 302 | 278 | -$2.56 | 261 | -$2.08 |  | -$19.67 | -$14.44 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 302 | 199 | -$4.69 | 261 | -$1.55 |  | -$13.62 | -$19.61 |
| SL 15m, 5 min left, fav 90-97c, no stop | 324 | 312 | +$8.75 | 298 | +$9.45 |  | +$34.48 | +$42.17 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 322 | 229 | +$2.18 | 296 | +$2.38 |  | +$4.74 | +$8.10 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 322 | 271 | +$3.79 | 296 | +$5.00 |  | +$11.59 | +$19.07 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 322 | 305 | +$7.32 | 296 | +$7.80 |  | +$24.49 | +$34.64 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 322 | 255 | +$1.31 | 296 | +$2.39 |  | -$0.32 | +$4.52 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 322 | 292 | +$6.49 | 296 | +$7.10 |  | +$20.06 | +$30.01 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 322 | 305 | +$7.50 | 296 | +$7.45 |  | +$25.28 | +$35.52 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 322 | 229 | +$2.18 | 296 | +$2.38 |  | +$4.74 | +$8.10 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 10423 | 5080 | -$924.74 |
| rest: favorite 70-90c | 5613 | 3986 | -$296.37 |
| rest: 3c under model | 10198 | 4854 | -$972.88 |
| rest: 15m at best bid | 3569 | 1783 | -$190.37 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 43670 | $211644.90 | -$16734.90 | 181590 | 102c |
| pair bot: bid and 2c under | 72687 | $360067.30 | -$27887.30 | 314540 | 103c |
| pair bot: tight balance | 35966 | $181556.60 | -$13296.60 | 159610 | 104c |
| pair bot: all window, no balancing | 228614 | $986160.90 | -$93910.90 | 864790 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 21 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$13.31 | 345 | +$10.35 | 356 | +$2.96 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$12.63 | 343 | +$10.24 | 355 | +$2.39 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$12.52 | 343 | +$9.83 | 355 | +$2.69 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$11.75 | 257 | +$9.32 | 233 | +$2.42 | holding up |
| 15m fade, 1 min left | +$11.57 | 49 | -$29.17 | 41 | +$40.73 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$10.31 | 343 | +$4.50 | 355 | +$5.81 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$9.96 | 343 | +$7.35 | 355 | +$2.61 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$9.45 | 151 | +$2.78 | 147 | +$6.67 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$8.93 | 343 | +$3.80 | 355 | +$5.13 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.80 | 150 | +$2.81 | 146 | +$5.00 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$7.47 | 414 | -$0.33 | 363 | +$7.80 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.45 | 150 | +$2.31 | 146 | +$5.13 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$7.10 | 150 | +$3.25 | 146 | +$3.85 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$6.70 | 412 | -$0.07 | 361 | +$6.77 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$5.68 | 343 | +$1.78 | 355 | +$3.89 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$5.68 | 343 | +$1.78 | 355 | +$3.89 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$5.17 | 412 | -$1.28 | 361 | +$6.45 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$5.06 | 44 | +$3.13 | 56 | +$1.93 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$5.00 | 150 | +$2.14 | 146 | +$2.85 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.89 | 412 | +$2.44 | 361 | +$2.45 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.70 | 412 | +$1.16 | 361 | +$2.54 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.39 | 150 | +$2.30 | 146 | +$0.09 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.38 | 150 | +$0.94 | 146 | +$1.45 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.38 | 150 | +$0.94 | 146 | +$1.45 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.80 | 412 | +$0.32 | 361 | +$0.47 | holding up |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| JUMP, hold to end [No] | -$0.05 | 686 | +$3.21 | 700 | -$3.26 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$0.69 | 71 | +$0.42 | 77 | -$1.11 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$0.74 | 412 | +$1.71 | 361 | -$2.45 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$0.74 | 412 | +$1.71 | 361 | -$2.45 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.92 | 35 | +$1.31 | 43 | -$2.22 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$1.06 | 122 | -$0.77 | 139 | -$0.28 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.26 | 53 | -$1.15 | 39 | -$0.10 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$1.55 | 122 | -$0.09 | 139 | -$1.46 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$1.55 | 122 | -$0.09 | 139 | -$1.46 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.08 | 122 | -$2.05 | 139 | -$0.02 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.73 | 122 | -$1.91 | 139 | -$0.83 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.03 | 122 | -$3.04 | 140 | +$0.01 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$3.22 | 122 | -$1.14 | 139 | -$2.09 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.68 | 122 | -$1.65 | 139 | -$4.03 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$6.46 | 122 | -$8.11 | 99 | +$1.65 | losing |
| near close underdog 5m | -$10.66 | 7 | -$7.46 | 3 | -$3.19 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$10.72 | 683 | -$2.33 | 697 | -$8.40 | losing |
| JUMP, sell when bid beats model [No] | -$11.19 | 683 | -$8.80 | 697 | -$2.38 | losing |
| stream copy: lock at 92%+ | -$12.77 | 2230 | -$18.47 | 2251 | +$5.71 | losing |
| 15m momentum, 11 min left | -$14.24 | 563 | -$5.32 | 551 | -$8.92 | losing |
| stream copy: 92%+ or call at 1:00 | -$23.78 | 2606 | -$29.52 | 2666 | +$5.74 | losing |
| 5m underdog, 2 min left, 25-40c | -$31.92 | 135 | -$2.24 | 126 | -$29.68 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$34.29 | 110 | -$29.85 | 97 | -$4.44 | losing |
| JUMP, sell when bid beats model [Both] | -$37.15 | 1184 | -$28.59 | 1273 | -$8.56 | losing |
| JUMP, sell when bid beats model [Up] | -$37.60 | 639 | -$30.80 | 710 | -$6.80 | losing |
| JUMP, sell +50% / -50% [Both] | -$47.77 | 1184 | -$23.59 | 1273 | -$24.18 | losing |
| JUMP, sell +50% / -50% [Up] | -$51.92 | 639 | -$31.24 | 710 | -$20.69 | losing |
| JUMP, hold to end [Both] | -$63.63 | 1191 | -$30.42 | 1279 | -$33.21 | losing |
| JUMP, hold to end [Up] | -$65.52 | 644 | -$43.82 | 714 | -$21.69 | losing |
| JUMP any second, sell when bid beats model [No] | -$120.24 | 1733 | -$56.91 | 1705 | -$63.33 | losing |
| JUMP any second, sell when bid beats model [Up] | -$155.00 | 1739 | -$80.21 | 1751 | -$74.79 | losing |
| JUMP any second, sell when bid beats model [Both] | -$161.47 | 2492 | -$89.46 | 2534 | -$72.01 | losing |
| 5m buy the 15c dip, sell +10% | -$826.23 | 2056 | -$366.24 | 2123 | -$459.99 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 982 | 638 | -$5.43 | -$37.56 | -$7.96 |
| COMBO: 5m underdog, else early exit | realistic | 731 | 478 | -$17.97 | -$41.98 | -$20.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 969 | 633 | -$6.92 | -$39.22 | -$9.45 |
| COMBO + pause underdog 1h after 6 losses | realistic | 722 | 478 | -$10.93 | -$41.49 | -$13.33 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 905 | 624 | +$23.04 | -$18.80 | -$2.73 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 678 | 471 | +$11.91 | -$23.32 | -$1.62 |

## Live vs paper, same dates only

Dec 29 17:17 UTC (first real bet) to Jan 01 17:10 UTC. About $1 a bet, full fee everywhere. Paper also covers windows live skipped (calm markets, rule B after Dec 30, downtime).

| Rule | Real bets | Real $ | Paper, same bets $ | Orders missed | Paper $ on missed | Paper, all windows | Paper $, all windows |
|---|---|---|---|---|---|---|---|
| A | 42 | +$0.61 | +$0.61 | 10 | +$0.38 | 97 | -$0.47 |
| B | 22 | -$1.22 | -$1.40 | 1 | +$0.05 | 121 | -$1.09 |

Real total: -$0.62.

## Rule A buy limit test: 1c vs 2c over the price seen (paper only)

Realistic fills. 'Extra' = trades only the 2c limit caught.

| Period | 1c trades | 1c $ | 2c trades | 2c $ | Extra trades | Extra wins | Extra $ |
|---|---|---|---|---|---|---|---|
| All data | 490 | +$11.75 | 553 | +$13.64 | 63 | 58 | +$1.89 |
| Since live | 79 | +$0.09 | 87 | -$0.15 | 8 | 7 | -$0.24 |
