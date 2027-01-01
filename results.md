# Paper results

Updated 2027-01-01 11:32 UTC. 7005 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 174 | 160 | -$0.42 | 145 | -$0.90 |  | -$0.64 | -$2.43 |
| 15m, 3 min left, 90-95c, BTC $50+ | 114 | 105 | -$0.36 | 92 | -$1.26 |  | +$0.93 | -$2.29 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 105 | 95 | +$2.22 | 78 | -$0.92 |  | +$5.76 | +$8.63 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 330 | 224 | +$0.12 | 221 | -$6.46 |  | +$10.46 | +$5.07 |
| 5m underdog, 2 min left, 25-40c | 396 | 118 | -$10.43 | 258 | -$32.23 |  | -$30.89 | -$7.81 |
| 5m volatility gap 3 sigma, 4 min left | 122 | 114 | +$6.26 | 97 | +$4.39 |  | +$28.42 | +$33.12 |
| 15m momentum, 11 min left | 1296 | 801 | +$9.41 | 1099 | -$10.02 |  | +$5.98 | -$9.97 |
| 15m fade, 1 min left | 120 | 50 | +$3.87 | 88 | +$12.61 |  | -$38.13 | -$72.43 |
| 15m BTC-only model, 2 min left, 12c edge | 283 | 76 | -$1.75 | 204 | -$31.12 |  | +$11.05 | +$4.44 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 602 | 533 | +$19.84 | 483 | +$12.76 |  | +$80.61 | +$97.35 |
| 5m buy the 15c dip, sell +10% | 4785 | 3472 | -$516.26 | 4110 | -$822.71 |  | -$1497.13 | -$2249.27 |
| JUMP, sell when bid beats model [Up] | 1854 | 1277 | -$31.30 | 1329 | -$36.82 | -$109.97 | -$109.65 | -$134.07 |
| JUMP, sell when bid beats model [No] | 1842 | 1164 | +$2.96 | 1364 | -$13.42 | +$33.96 | +$10.28 | +$37.77 |
| JUMP, sell when bid beats model [Both] | 3209 | 2153 | -$23.32 | 2425 | -$37.97 | -$52.09 | -$68.06 | -$90.61 |
| JUMP, sell +50% / -50% [Up] | 1854 | 1331 | -$31.38 | 1329 | -$52.02 | -$110.69 | -$67.15 | -$121.79 |
| JUMP, sell +50% / -50% [No] | 1842 | 1344 | -$10.55 | 1364 | -$12.55 | +$9.88 | -$14.30 | -$23.68 |
| JUMP, sell +50% / -50% [Both] | 3209 | 2360 | -$26.34 | 2425 | -$50.09 | -$61.04 | -$28.58 | -$102.51 |
| JUMP, hold to end [Up] | 1864 | 1459 | -$62.88 | 1338 | -$66.22 | -$196.71 | -$245.38 | -$279.97 |
| JUMP, hold to end [No] | 1856 | 1486 | -$0.84 | 1370 | -$1.84 | +$50.68 | +$34.45 | -$3.88 |
| JUMP, hold to end [Both] | 3228 | 2592 | -$54.24 | 2438 | -$65.59 | -$138.10 | -$171.65 | -$255.61 |
| JUMP any second, sell when bid beats model [Up] | 3446 | 1889 | -$70.72 | 3430 | -$148.64 | -$70.54 | -$161.23 | -$255.95 |
| JUMP any second, sell when bid beats model [No] | 3395 | 1582 | -$42.19 | 3373 | -$120.00 | -$40.91 | -$91.33 | -$88.29 |
| JUMP any second, sell when bid beats model [Both] | 4957 | 2728 | -$64.69 | 4937 | -$155.91 | -$47.94 | -$210.41 | -$229.23 |
| stream copy: lock at 92%+ | 4428 | 4107 | -$6.99 | 4402 | -$14.23 |  | -$42.97 | -$32.34 |
| stream copy: 92%+ or call at 1:00 | 5223 | 4665 | -$28.68 | 5176 | -$25.83 |  | -$82.17 | -$123.34 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 943 | 887 | +$7.00 | 761 | +$6.30 |  | +$18.71 | +$31.94 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 938 | 662 | +$0.56 | 757 | -$1.40 |  | -$2.29 | +$3.43 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 938 | 769 | +$3.89 | 757 | +$0.05 |  | +$11.09 | +$15.54 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 938 | 876 | +$4.18 | 757 | +$4.00 |  | +$2.20 | +$17.17 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 938 | 792 | +$9.04 | 757 | +$4.12 |  | +$29.95 | +$40.98 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 938 | 847 | +$7.91 | 757 | +$2.53 |  | +$22.38 | +$35.90 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 938 | 881 | +$6.46 | 757 | +$5.53 |  | +$14.69 | +$29.22 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 938 | 662 | +$0.53 | 757 | -$1.40 |  | -$2.45 | +$3.27 |
| SL 5m, 3 min left, fav 90-97c, no stop | 780 | 739 | +$14.21 | 684 | +$13.22 |  | +$58.34 | +$67.28 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 774 | 543 | +$5.20 | 681 | +$5.09 |  | +$14.90 | +$20.16 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 774 | 645 | +$11.47 | 681 | +$8.50 |  | +$35.10 | +$52.34 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 774 | 727 | +$12.12 | 681 | +$12.53 |  | +$48.63 | +$57.03 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 774 | 635 | +$12.02 | 681 | +$9.93 |  | +$41.69 | +$55.55 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 774 | 691 | +$10.73 | 681 | +$9.24 |  | +$35.21 | +$50.14 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 774 | 731 | +$13.55 | 681 | +$12.43 |  | +$53.58 | +$63.86 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 774 | 543 | +$5.20 | 681 | +$5.09 |  | +$14.90 | +$20.16 |
| SL 15m, 3 min left, fav 90-97c, no stop | 297 | 274 | -$3.23 | 257 | -$3.39 |  | -$22.83 | -$17.80 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 295 | 193 | -$2.89 | 256 | -$1.55 |  | -$8.93 | -$12.06 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 295 | 228 | -$3.52 | 256 | -$3.23 |  | -$11.91 | -$19.94 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 295 | 269 | -$1.41 | 256 | -$1.42 |  | -$14.06 | -$9.03 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 295 | 224 | -$5.98 | 256 | -$6.05 |  | -$27.72 | -$32.35 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 295 | 251 | -$3.41 | 256 | -$3.10 |  | -$17.13 | -$19.59 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 295 | 271 | -$1.97 | 256 | -$2.44 |  | -$17.42 | -$11.62 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 295 | 193 | -$2.89 | 256 | -$1.55 |  | -$8.93 | -$12.06 |
| SL 15m, 5 min left, fav 90-97c, no stop | 317 | 305 | +$9.41 | 291 | +$9.09 |  | +$37.85 | +$45.46 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 315 | 223 | +$3.68 | 289 | +$2.19 |  | +$9.23 | +$14.94 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 315 | 265 | +$5.24 | 289 | +$4.93 |  | +$17.19 | +$26.07 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 315 | 298 | +$8.10 | 289 | +$7.45 |  | +$28.27 | +$38.51 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 315 | 249 | +$2.76 | 289 | +$2.22 |  | +$4.78 | +$11.38 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 315 | 285 | +$7.49 | 289 | +$6.74 |  | +$24.37 | +$34.91 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 315 | 298 | +$8.28 | 289 | +$7.09 |  | +$29.07 | +$39.40 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 315 | 223 | +$3.68 | 289 | +$2.19 |  | +$9.23 | +$14.94 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 10234 | 4988 | -$908.80 |
| rest: favorite 70-90c | 5513 | 3914 | -$292.29 |
| rest: 3c under model | 10008 | 4761 | -$954.48 |
| rest: 15m at best bid | 3505 | 1751 | -$186.97 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 42924 | $208074.00 | -$16394.00 | 178550 | 102c |
| pair bot: bid and 2c under | 71439 | $353957.10 | -$27357.10 | 309210 | 103c |
| pair bot: tight balance | 35355 | $178498.60 | -$13048.60 | 156960 | 104c |
| pair bot: all window, no balancing | 224726 | $969500.60 | -$92080.60 | 850490 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 23 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$13.22 | 340 | +$11.03 | 344 | +$2.18 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$12.76 | 255 | +$9.11 | 228 | +$3.65 | holding up |
| 15m fade, 1 min left | +$12.61 | 49 | -$29.17 | 39 | +$41.78 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$12.53 | 338 | +$10.84 | 343 | +$1.69 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$12.43 | 338 | +$10.52 | 343 | +$1.91 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$9.93 | 338 | +$5.24 | 343 | +$4.69 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$9.24 | 338 | +$7.39 | 343 | +$1.85 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$9.09 | 147 | +$2.53 | 144 | +$6.57 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$8.50 | 338 | +$4.57 | 343 | +$3.93 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.45 | 146 | +$2.56 | 143 | +$4.89 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.09 | 146 | +$2.06 | 143 | +$5.03 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$6.74 | 146 | +$3.00 | 143 | +$3.74 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$6.30 | 408 | +$1.47 | 353 | +$4.83 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.53 | 406 | +$1.74 | 351 | +$3.79 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$5.09 | 338 | +$2.09 | 343 | +$3.00 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$5.09 | 338 | +$2.09 | 343 | +$3.00 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.93 | 146 | +$1.89 | 143 | +$3.03 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$4.39 | 44 | +$3.13 | 53 | +$1.27 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.12 | 406 | +$3.33 | 351 | +$0.79 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$4.00 | 406 | +$0.44 | 351 | +$3.56 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.53 | 406 | +$2.03 | 351 | +$0.51 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.22 | 146 | +$2.05 | 143 | +$0.17 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.19 | 146 | +$0.69 | 143 | +$1.51 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.19 | 146 | +$0.69 | 143 | +$1.51 | holding up |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.05 | 406 | +$1.26 | 351 | -$1.20 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | -$0.90 | 70 | +$0.33 | 75 | -$1.23 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.92 | 35 | +$1.31 | 43 | -$2.22 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.26 | 53 | -$1.15 | 39 | -$0.10 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$1.40 | 406 | +$2.31 | 351 | -$3.71 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$1.40 | 406 | +$2.31 | 351 | -$3.71 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$1.42 | 121 | -$0.87 | 135 | -$0.55 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$1.55 | 121 | -$0.18 | 135 | -$1.37 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$1.55 | 121 | -$0.18 | 135 | -$1.37 | losing |
| JUMP, hold to end [No] | -$1.84 | 678 | +$3.62 | 692 | -$5.47 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.44 | 121 | -$2.15 | 135 | -$0.30 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$3.10 | 121 | -$2.00 | 135 | -$1.10 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$3.23 | 121 | -$1.23 | 135 | -$2.00 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.39 | 121 | -$3.13 | 136 | -$0.26 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$6.05 | 121 | -$1.74 | 135 | -$4.31 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$6.46 | 108 | -$2.95 | 113 | -$3.51 | losing |
| near close underdog 5m | -$9.59 | 7 | -$7.46 | 2 | -$2.13 | unproven: under 30 trades |
| 15m momentum, 11 min left | -$10.02 | 555 | -$0.69 | 544 | -$9.33 | losing |
| JUMP, sell +50% / -50% [No] | -$12.55 | 675 | -$2.11 | 689 | -$10.44 | losing |
| JUMP, sell when bid beats model [No] | -$13.42 | 675 | -$7.78 | 689 | -$5.64 | losing |
| stream copy: lock at 92%+ | -$14.23 | 2196 | -$17.99 | 2206 | +$3.75 | losing |
| stream copy: 92%+ or call at 1:00 | -$25.83 | 2564 | -$26.56 | 2612 | +$0.73 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$31.12 | 107 | -$28.26 | 97 | -$2.86 | losing |
| 5m underdog, 2 min left, 25-40c | -$32.23 | 133 | -$0.15 | 125 | -$32.08 | losing |
| JUMP, sell when bid beats model [Up] | -$36.82 | 631 | -$28.43 | 698 | -$8.39 | losing |
| JUMP, sell when bid beats model [Both] | -$37.97 | 1171 | -$25.82 | 1254 | -$12.16 | losing |
| JUMP, sell +50% / -50% [Both] | -$50.09 | 1171 | -$20.94 | 1254 | -$29.15 | losing |
| JUMP, sell +50% / -50% [Up] | -$52.02 | 631 | -$28.91 | 698 | -$23.11 | losing |
| JUMP, hold to end [Both] | -$65.59 | 1177 | -$27.02 | 1261 | -$38.57 | losing |
| JUMP, hold to end [Up] | -$66.22 | 635 | -$43.69 | 703 | -$22.53 | losing |
| JUMP any second, sell when bid beats model [No] | -$120.00 | 1702 | -$53.17 | 1671 | -$66.83 | losing |
| JUMP any second, sell when bid beats model [Up] | -$148.64 | 1710 | -$81.56 | 1720 | -$67.08 | losing |
| JUMP any second, sell when bid beats model [Both] | -$155.91 | 2452 | -$89.74 | 2485 | -$66.16 | losing |
| 5m buy the 15c dip, sell +10% | -$822.71 | 2020 | -$369.94 | 2090 | -$452.77 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 966 | 629 | +$13.14 | -$23.30 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 721 | 472 | -$17.26 | -$39.41 | -$17.80 |
| COMBO + pause underdog 1h after 6 losses | simple | 953 | 624 | +$11.19 | -$25.20 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 712 | 472 | -$10.22 | -$38.92 | -$10.76 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 889 | 615 | +$38.84 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 668 | 465 | +$12.62 | -$21.43 | -$1.62 |
