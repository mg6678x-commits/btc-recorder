# Paper results

Updated 2026-12-30 10:58 UTC. 6259 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 158 | 144 | -$1.78 | 133 | -$2.00 |  | -$6.68 | -$9.19 |
| 15m, 3 min left, 90-95c, BTC $50+ | 106 | 97 | -$1.00 | 86 | -$1.78 |  | -$1.55 | -$5.46 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 89 | 81 | +$2.48 | 67 | -$0.13 |  | +$7.19 | +$10.15 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 296 | 200 | -$0.41 | 198 | -$6.10 |  | +$13.02 | +$4.44 |
| 5m underdog, 2 min left, 25-40c | 363 | 111 | +$1.85 | 237 | -$12.91 |  | -$13.82 | +$13.31 |
| 5m volatility gap 3 sigma, 4 min left | 103 | 97 | +$5.73 | 81 | +$4.01 |  | +$29.62 | +$30.88 |
| 15m momentum, 11 min left | 1167 | 716 | +$4.45 | 987 | -$18.87 |  | +$0.67 | -$34.30 |
| 15m fade, 1 min left | 107 | 43 | +$3.75 | 80 | +$6.78 |  | -$35.06 | -$68.77 |
| 15m BTC-only model, 2 min left, 12c edge | 257 | 70 | +$8.68 | 188 | -$27.38 |  | +$24.24 | +$14.79 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 538 | 476 | +$17.86 | 432 | +$11.16 |  | +$71.78 | +$88.23 |
| 5m buy the 15c dip, sell +10% | 4289 | 3110 | -$476.12 | 3671 | -$729.18 |  | -$1359.26 | -$2051.51 |
| JUMP, sell when bid beats model [Up] | 1664 | 1149 | -$25.41 | 1188 | -$31.24 | -$81.00 | -$82.27 | -$107.97 |
| JUMP, sell when bid beats model [No] | 1643 | 1034 | -$2.91 | 1219 | -$20.23 | +$20.58 | +$1.94 | +$15.14 |
| JUMP, sell when bid beats model [Both] | 2873 | 1930 | -$22.81 | 2166 | -$37.48 | -$41.13 | -$60.91 | -$83.91 |
| JUMP, sell +50% / -50% [Up] | 1664 | 1196 | -$24.86 | 1188 | -$43.91 | -$87.50 | -$39.90 | -$89.39 |
| JUMP, sell +50% / -50% [No] | 1643 | 1196 | -$12.16 | 1219 | -$14.29 | -$2.64 | -$15.73 | -$30.29 |
| JUMP, sell +50% / -50% [Both] | 2873 | 2113 | -$23.94 | 2166 | -$41.97 | -$59.42 | -$1.48 | -$88.47 |
| JUMP, hold to end [Up] | 1672 | 1312 | -$51.38 | 1195 | -$54.98 | -$158.74 | -$194.29 | -$221.16 |
| JUMP, hold to end [No] | 1653 | 1320 | -$5.27 | 1224 | -$1.99 | +$40.52 | +$36.22 | -$24.06 |
| JUMP, hold to end [Both] | 2887 | 2321 | -$46.18 | 2176 | -$51.62 | -$105.71 | -$118.44 | -$213.29 |
| JUMP any second, sell when bid beats model [Up] | 3090 | 1701 | -$50.95 | 3076 | -$119.73 | -$55.68 | -$115.45 | -$181.47 |
| JUMP any second, sell when bid beats model [No] | 3035 | 1403 | -$46.42 | 3016 | -$115.73 | -$43.88 | -$100.64 | -$106.98 |
| JUMP any second, sell when bid beats model [Both] | 4433 | 2436 | -$58.37 | 4416 | -$140.94 | -$47.34 | -$188.76 | -$200.28 |
| stream copy: lock at 92%+ | 3956 | 3665 | -$9.60 | 3931 | -$15.04 |  | -$40.78 | -$44.12 |
| stream copy: 92%+ or call at 1:00 | 4668 | 4164 | -$35.53 | 4622 | -$32.69 |  | -$100.24 | -$155.80 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 856 | 803 | +$4.12 | 688 | +$3.22 |  | +$6.43 | +$17.70 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 851 | 598 | +$0.63 | 684 | -$1.51 |  | -$1.81 | +$3.60 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 851 | 696 | +$3.38 | 684 | -$1.16 |  | +$12.06 | +$13.70 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 851 | 793 | +$2.23 | 684 | +$1.54 |  | -$6.93 | +$7.68 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 851 | 717 | +$7.48 | 684 | +$2.44 |  | +$25.63 | +$33.77 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 851 | 769 | +$7.64 | 684 | +$2.83 |  | +$20.07 | +$34.62 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 851 | 797 | +$3.58 | 684 | +$2.45 |  | +$2.41 | +$14.98 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 851 | 598 | +$0.59 | 684 | -$1.51 |  | -$1.98 | +$3.44 |
| SL 5m, 3 min left, fav 90-97c, no stop | 703 | 667 | +$14.02 | 614 | +$13.45 |  | +$57.86 | +$66.80 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 698 | 494 | +$5.49 | 611 | +$5.11 |  | +$15.83 | +$22.92 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 698 | 583 | +$10.79 | 611 | +$7.95 |  | +$34.56 | +$49.67 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 698 | 657 | +$12.34 | 611 | +$13.19 |  | +$51.06 | +$58.73 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 698 | 572 | +$10.68 | 611 | +$9.25 |  | +$38.43 | +$49.83 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 698 | 625 | +$11.18 | 611 | +$10.35 |  | +$38.29 | +$52.93 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 698 | 660 | +$13.22 | 611 | +$12.52 |  | +$52.40 | +$62.67 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 698 | 494 | +$5.49 | 611 | +$5.11 |  | +$15.83 | +$22.92 |
| SL 15m, 3 min left, fav 90-97c, no stop | 266 | 244 | -$4.37 | 230 | -$4.29 |  | -$27.30 | -$23.36 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 265 | 174 | -$1.54 | 230 | -$0.82 |  | -$6.26 | -$7.04 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 265 | 206 | -$2.22 | 230 | -$2.91 |  | -$9.56 | -$13.71 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 265 | 241 | -$2.26 | 230 | -$1.97 |  | -$16.33 | -$13.03 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 265 | 201 | -$5.25 | 230 | -$5.42 |  | -$24.60 | -$28.40 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 265 | 225 | -$3.58 | 230 | -$3.04 |  | -$16.49 | -$20.12 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 265 | 242 | -$3.15 | 230 | -$3.35 |  | -$22.08 | -$17.37 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 265 | 174 | -$1.54 | 230 | -$0.82 |  | -$6.26 | -$7.04 |
| SL 15m, 5 min left, fav 90-97c, no stop | 292 | 283 | +$10.85 | 268 | +$9.69 |  | +$46.50 | +$52.81 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 290 | 205 | +$3.32 | 266 | +$2.32 |  | +$8.09 | +$13.00 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 290 | 246 | +$5.74 | 266 | +$5.11 |  | +$19.10 | +$28.33 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 290 | 276 | +$8.73 | 266 | +$7.49 |  | +$33.08 | +$41.79 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 290 | 230 | +$2.88 | 266 | +$2.59 |  | +$4.56 | +$11.65 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 290 | 263 | +$7.10 | 266 | +$6.20 |  | +$24.09 | +$33.10 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 290 | 276 | +$8.96 | 266 | +$7.36 |  | +$34.18 | +$42.97 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 290 | 205 | +$3.32 | 266 | +$2.32 |  | +$8.09 | +$13.00 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 9142 | 4454 | -$807.86 |
| rest: favorite 70-90c | 4935 | 3504 | -$259.59 |
| rest: 3c under model | 8942 | 4253 | -$839.61 |
| rest: 15m at best bid | 3130 | 1564 | -$163.97 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 38424 | $186150.80 | -$14310.80 | 159940 | 101c |
| pair bot: bid and 2c under | 64005 | $316862.40 | -$24042.40 | 277180 | 103c |
| pair bot: tight balance | 31623 | $159568.20 | -$11438.20 | 140400 | 104c |
| pair bot: all window, no balancing | 201181 | $867841.40 | -$80451.40 | 763350 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 22 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$13.45 | 308 | +$8.52 | 306 | +$4.93 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$13.19 | 306 | +$8.33 | 305 | +$4.86 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$12.52 | 306 | +$8.01 | 305 | +$4.51 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$11.16 | 234 | +$8.00 | 198 | +$3.16 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$10.35 | 306 | +$5.20 | 305 | +$5.16 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$9.69 | 131 | +$2.56 | 137 | +$7.13 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$9.25 | 306 | +$3.19 | 305 | +$6.06 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$7.95 | 306 | +$2.38 | 305 | +$5.58 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.49 | 130 | +$2.10 | 136 | +$5.39 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.36 | 130 | +$1.97 | 136 | +$5.38 | holding up |
| 15m fade, 1 min left | +$6.78 | 43 | -$27.09 | 37 | +$33.87 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$6.20 | 130 | +$2.59 | 136 | +$3.61 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$5.11 | 130 | +$1.89 | 136 | +$3.22 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$5.11 | 306 | +$0.77 | 305 | +$4.33 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$5.11 | 306 | +$0.77 | 305 | +$4.33 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$4.01 | 39 | +$3.63 | 42 | +$0.38 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$3.22 | 365 | +$0.93 | 323 | +$2.29 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.83 | 364 | +$2.19 | 320 | +$0.63 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.59 | 130 | +$2.06 | 136 | +$0.53 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.45 | 364 | +$1.27 | 320 | +$1.18 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$2.44 | 364 | +$3.50 | 320 | -$1.07 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.32 | 130 | +$0.38 | 136 | +$1.94 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.32 | 130 | +$0.38 | 136 | +$1.94 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$1.54 | 364 | +$0.50 | 320 | +$1.04 | holding up |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.13 | 34 | +$1.19 | 33 | -$1.32 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.82 | 111 | -$0.62 | 119 | -$0.21 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.82 | 111 | -$0.62 | 119 | -$0.21 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$1.16 | 364 | +$0.81 | 320 | -$1.98 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$1.51 | 364 | +$1.18 | 320 | -$2.69 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$1.51 | 364 | +$1.18 | 320 | -$2.69 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.78 | 48 | -$1.65 | 38 | -$0.13 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$1.97 | 111 | -$0.69 | 119 | -$1.28 | losing |
| JUMP, hold to end [No] | -$1.99 | 602 | +$0.23 | 622 | -$2.22 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$2.00 | 65 | -$0.17 | 68 | -$1.83 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.91 | 111 | -$1.62 | 119 | -$1.29 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$3.04 | 111 | -$2.32 | 119 | -$0.72 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$3.35 | 111 | -$1.90 | 119 | -$1.46 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$4.29 | 111 | -$2.88 | 119 | -$1.41 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.42 | 111 | -$2.04 | 119 | -$3.39 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$6.10 | 94 | -$3.48 | 104 | -$2.62 | losing |
| near close underdog 5m | -$9.59 | 6 | -$6.40 | 3 | -$3.20 | unproven: under 30 trades |
| 5m underdog, 2 min left, 25-40c | -$12.91 | 116 | -$3.18 | 121 | -$9.74 | losing |
| JUMP, sell +50% / -50% [No] | -$14.29 | 600 | -$0.86 | 619 | -$13.44 | losing |
| stream copy: lock at 92%+ | -$15.04 | 1965 | -$21.93 | 1966 | +$6.89 | losing |
| 15m momentum, 11 min left | -$18.87 | 495 | -$4.53 | 492 | -$14.33 | losing |
| JUMP, sell when bid beats model [No] | -$20.23 | 600 | -$3.75 | 619 | -$16.49 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$27.38 | 97 | -$27.18 | 91 | -$0.20 | losing |
| JUMP, sell when bid beats model [Up] | -$31.24 | 575 | -$29.79 | 613 | -$1.44 | losing |
| stream copy: 92%+ or call at 1:00 | -$32.69 | 2298 | -$37.51 | 2324 | +$4.81 | losing |
| JUMP, sell when bid beats model [Both] | -$37.48 | 1048 | -$23.43 | 1118 | -$14.05 | losing |
| JUMP, sell +50% / -50% [Both] | -$41.97 | 1048 | -$20.03 | 1118 | -$21.95 | losing |
| JUMP, sell +50% / -50% [Up] | -$43.91 | 575 | -$30.02 | 613 | -$13.90 | losing |
| JUMP, hold to end [Both] | -$51.62 | 1053 | -$25.00 | 1123 | -$26.62 | losing |
| JUMP, hold to end [Up] | -$54.98 | 579 | -$40.17 | 616 | -$14.81 | losing |
| JUMP any second, sell when bid beats model [No] | -$115.73 | 1528 | -$49.05 | 1488 | -$66.68 | losing |
| JUMP any second, sell when bid beats model [Up] | -$119.73 | 1535 | -$84.26 | 1541 | -$35.47 | losing |
| JUMP any second, sell when bid beats model [Both] | -$140.94 | 2195 | -$85.95 | 2221 | -$54.99 | losing |
| 5m buy the 15c dip, sell +10% | -$729.18 | 1822 | -$334.46 | 1849 | -$394.72 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 871 | 567 | +$23.74 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 651 | 428 | +$0.73 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 859 | 563 | +$23.16 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 643 | 428 | +$6.71 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 802 | 554 | +$44.70 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 604 | 421 | +$24.30 | -$14.90 | -$1.62 |
