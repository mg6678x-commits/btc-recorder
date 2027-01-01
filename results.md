# Paper results

Updated 2027-01-01 09:31 UTC. 6973 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 172 | 158 | -$0.57 | 143 | -$1.04 |  | -$1.40 | -$3.19 |
| 15m, 3 min left, 90-95c, BTC $50+ | 114 | 105 | -$0.36 | 92 | -$1.26 |  | +$0.93 | -$2.29 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 100 | 90 | +$1.63 | 74 | -$1.46 |  | +$2.82 | +$5.69 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 330 | 224 | +$0.12 | 221 | -$6.46 |  | +$10.46 | +$5.07 |
| 5m underdog, 2 min left, 25-40c | 395 | 118 | -$9.38 | 257 | -$31.17 |  | -$29.83 | -$6.76 |
| 5m volatility gap 3 sigma, 4 min left | 121 | 113 | +$6.11 | 96 | +$4.24 |  | +$27.65 | +$32.35 |
| 15m momentum, 11 min left | 1290 | 797 | +$5.40 | 1094 | -$14.28 |  | +$3.79 | -$24.68 |
| 15m fade, 1 min left | 120 | 50 | +$3.87 | 88 | +$12.61 |  | -$38.13 | -$72.43 |
| 15m BTC-only model, 2 min left, 12c edge | 282 | 76 | -$0.70 | 203 | -$30.07 |  | +$12.11 | +$6.54 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 597 | 528 | +$19.26 | 479 | +$12.22 |  | +$77.66 | +$94.41 |
| 5m buy the 15c dip, sell +10% | 4762 | 3454 | -$515.35 | 4091 | -$818.87 |  | -$1487.31 | -$2244.42 |
| JUMP, sell when bid beats model [Up] | 1844 | 1269 | -$32.10 | 1320 | -$37.15 | -$112.73 | -$110.55 | -$137.69 |
| JUMP, sell when bid beats model [No] | 1834 | 1161 | +$4.45 | 1357 | -$11.67 | +$36.21 | +$14.21 | +$44.90 |
| JUMP, sell when bid beats model [Both] | 3195 | 2144 | -$23.15 | 2412 | -$37.57 | -$53.30 | -$68.25 | -$89.99 |
| JUMP, sell +50% / -50% [Up] | 1844 | 1323 | -$31.91 | 1320 | -$52.02 | -$112.85 | -$66.76 | -$124.06 |
| JUMP, sell +50% / -50% [No] | 1834 | 1340 | -$8.50 | 1357 | -$10.53 | +$13.02 | -$7.51 | -$13.81 |
| JUMP, sell +50% / -50% [Both] | 3195 | 2350 | -$25.55 | 2412 | -$49.27 | -$61.15 | -$24.82 | -$98.93 |
| JUMP, hold to end [Up] | 1854 | 1451 | -$62.58 | 1329 | -$65.51 | -$196.80 | -$240.77 | -$278.08 |
| JUMP, hold to end [No] | 1848 | 1480 | +$0.34 | 1363 | -$0.62 | +$52.62 | +$40.35 | +$2.18 |
| JUMP, hold to end [Both] | 3214 | 2580 | -$54.39 | 2425 | -$65.71 | -$139.61 | -$170.76 | -$256.19 |
| JUMP any second, sell when bid beats model [Up] | 3429 | 1877 | -$71.01 | 3413 | -$148.38 | -$70.93 | -$159.38 | -$256.87 |
| JUMP any second, sell when bid beats model [No] | 3381 | 1576 | -$40.97 | 3359 | -$118.65 | -$39.39 | -$88.92 | -$83.12 |
| JUMP any second, sell when bid beats model [Both] | 4934 | 2713 | -$64.88 | 4914 | -$155.97 | -$49.30 | -$211.37 | -$229.89 |
| stream copy: lock at 92%+ | 4406 | 4086 | -$7.65 | 4380 | -$14.83 |  | -$45.60 | -$35.58 |
| stream copy: 92%+ or call at 1:00 | 5199 | 4642 | -$29.65 | 5152 | -$26.76 |  | -$85.73 | -$127.98 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 940 | 884 | +$6.78 | 759 | +$6.19 |  | +$17.59 | +$30.82 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 935 | 659 | +$0.34 | 755 | -$1.51 |  | -$3.37 | +$2.31 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 935 | 766 | +$3.66 | 755 | -$0.06 |  | +$10.00 | +$14.41 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 935 | 873 | +$3.95 | 755 | +$3.89 |  | +$1.08 | +$16.04 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 935 | 789 | +$8.82 | 755 | +$4.01 |  | +$28.82 | +$39.85 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 935 | 844 | +$7.69 | 755 | +$2.42 |  | +$21.26 | +$34.78 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 935 | 878 | +$6.24 | 755 | +$5.42 |  | +$13.56 | +$28.10 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 935 | 659 | +$0.31 | 755 | -$1.51 |  | -$3.54 | +$2.14 |
| SL 5m, 3 min left, fav 90-97c, no stop | 772 | 731 | +$13.51 | 676 | +$12.48 |  | +$54.84 | +$63.78 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 766 | 538 | +$5.27 | 673 | +$5.07 |  | +$15.28 | +$20.73 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 766 | 638 | +$11.14 | 673 | +$8.14 |  | +$34.35 | +$50.79 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 766 | 719 | +$11.42 | 673 | +$11.79 |  | +$45.14 | +$53.53 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 766 | 629 | +$11.94 | 673 | +$9.79 |  | +$42.64 | +$55.38 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 766 | 684 | +$10.57 | 673 | +$9.09 |  | +$35.20 | +$49.42 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 766 | 723 | +$12.85 | 673 | +$11.70 |  | +$50.08 | +$60.37 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 766 | 538 | +$5.27 | 673 | +$5.07 |  | +$15.28 | +$20.73 |
| SL 15m, 3 min left, fav 90-97c, no stop | 295 | 272 | -$3.39 | 255 | -$3.53 |  | -$23.04 | -$18.47 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 293 | 191 | -$3.04 | 254 | -$1.69 |  | -$9.14 | -$12.27 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 293 | 226 | -$3.68 | 254 | -$3.37 |  | -$12.12 | -$20.46 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 293 | 267 | -$1.56 | 254 | -$1.56 |  | -$14.27 | -$9.70 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 293 | 222 | -$6.13 | 254 | -$6.19 |  | -$27.93 | -$33.02 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 293 | 249 | -$3.56 | 254 | -$3.24 |  | -$17.35 | -$20.26 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 293 | 269 | -$2.12 | 254 | -$2.58 |  | -$17.63 | -$12.29 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 293 | 191 | -$3.04 | 254 | -$1.69 |  | -$9.14 | -$12.27 |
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
| rest: at best bid | 10187 | 4965 | -$897.42 |
| rest: favorite 70-90c | 5492 | 3896 | -$295.09 |
| rest: 3c under model | 9964 | 4741 | -$939.82 |
| rest: 15m at best bid | 3489 | 1743 | -$184.98 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 42749 | $207247.50 | -$16337.50 | 177830 | 102c |
| pair bot: bid and 2c under | 71153 | $352566.80 | -$27236.80 | 307980 | 103c |
| pair bot: tight balance | 35209 | $177769.40 | -$12989.40 | 156310 | 104c |
| pair bot: all window, no balancing | 223903 | $966107.80 | -$91627.80 | 847670 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 23 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 15m fade, 1 min left | +$12.61 | 49 | -$29.17 | 39 | +$41.78 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, no stop | +$12.48 | 336 | +$10.81 | 340 | +$1.67 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$12.22 | 255 | +$9.11 | 224 | +$3.11 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$11.79 | 334 | +$10.62 | 339 | +$1.17 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$11.70 | 334 | +$10.30 | 339 | +$1.40 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$9.79 | 334 | +$5.02 | 339 | +$4.77 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$9.09 | 147 | +$2.53 | 144 | +$6.57 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$9.09 | 334 | +$7.18 | 339 | +$1.91 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$8.14 | 334 | +$4.36 | 339 | +$3.78 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.45 | 146 | +$2.56 | 143 | +$4.89 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.09 | 146 | +$2.06 | 143 | +$5.03 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$6.74 | 146 | +$3.00 | 143 | +$3.74 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$6.19 | 407 | +$1.36 | 352 | +$4.83 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.42 | 405 | +$1.62 | 350 | +$3.80 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$5.07 | 334 | +$1.87 | 339 | +$3.19 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$5.07 | 334 | +$1.87 | 339 | +$3.19 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.93 | 146 | +$1.89 | 143 | +$3.03 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$4.24 | 43 | +$3.09 | 53 | +$1.15 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.01 | 405 | +$3.21 | 350 | +$0.80 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$3.89 | 405 | +$0.32 | 350 | +$3.57 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.42 | 405 | +$1.91 | 350 | +$0.51 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.22 | 146 | +$2.05 | 143 | +$0.17 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.19 | 146 | +$0.69 | 143 | +$1.51 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.19 | 146 | +$0.69 | 143 | +$1.51 | holding up |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.06 | 405 | +$1.14 | 350 | -$1.20 | losing |
| JUMP, hold to end [No] | -$0.62 | 676 | +$3.22 | 687 | -$3.84 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$1.04 | 70 | +$0.33 | 73 | -$1.37 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.26 | 53 | -$1.15 | 39 | -$0.10 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$1.46 | 35 | +$1.31 | 39 | -$2.76 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$1.51 | 405 | +$2.19 | 350 | -$3.70 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$1.51 | 405 | +$2.19 | 350 | -$3.70 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$1.56 | 121 | -$0.87 | 133 | -$0.69 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$1.69 | 121 | -$0.18 | 133 | -$1.51 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$1.69 | 121 | -$0.18 | 133 | -$1.51 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.58 | 121 | -$2.15 | 133 | -$0.44 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$3.24 | 121 | -$2.00 | 133 | -$1.24 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$3.37 | 121 | -$1.23 | 133 | -$2.14 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.53 | 121 | -$3.13 | 134 | -$0.40 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$6.19 | 121 | -$1.74 | 133 | -$4.45 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$6.46 | 106 | -$3.65 | 115 | -$2.80 | losing |
| near close underdog 5m | -$9.59 | 7 | -$7.46 | 2 | -$2.13 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$10.53 | 673 | -$1.92 | 684 | -$8.61 | losing |
| JUMP, sell when bid beats model [No] | -$11.67 | 673 | -$8.02 | 684 | -$3.65 | losing |
| 15m momentum, 11 min left | -$14.28 | 551 | -$0.56 | 543 | -$13.72 | losing |
| stream copy: lock at 92%+ | -$14.83 | 2187 | -$18.88 | 2193 | +$4.06 | losing |
| stream copy: 92%+ or call at 1:00 | -$26.76 | 2553 | -$26.79 | 2599 | +$0.04 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$30.07 | 106 | -$27.20 | 97 | -$2.87 | losing |
| 5m underdog, 2 min left, 25-40c | -$31.17 | 133 | -$0.15 | 124 | -$31.03 | losing |
| JUMP, sell when bid beats model [Up] | -$37.15 | 625 | -$28.33 | 695 | -$8.82 | losing |
| JUMP, sell when bid beats model [Both] | -$37.57 | 1164 | -$25.58 | 1248 | -$11.98 | losing |
| JUMP, sell +50% / -50% [Both] | -$49.27 | 1164 | -$20.27 | 1248 | -$29.00 | losing |
| JUMP, sell +50% / -50% [Up] | -$52.02 | 625 | -$28.81 | 695 | -$23.21 | losing |
| JUMP, hold to end [Up] | -$65.51 | 629 | -$42.71 | 700 | -$22.80 | losing |
| JUMP, hold to end [Both] | -$65.71 | 1170 | -$26.08 | 1255 | -$39.62 | losing |
| JUMP any second, sell when bid beats model [No] | -$118.65 | 1698 | -$53.48 | 1661 | -$65.17 | losing |
| JUMP any second, sell when bid beats model [Up] | -$148.38 | 1699 | -$81.92 | 1714 | -$66.45 | losing |
| JUMP any second, sell when bid beats model [Both] | -$155.97 | 2441 | -$91.22 | 2473 | -$64.75 | losing |
| 5m buy the 15c dip, sell +10% | -$818.87 | 2013 | -$368.05 | 2078 | -$450.82 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 960 | 624 | +$13.60 | -$22.40 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 716 | 468 | -$16.74 | -$38.51 | -$16.90 |
| COMBO + pause underdog 1h after 6 losses | simple | 947 | 619 | +$11.66 | -$24.30 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 707 | 468 | -$9.71 | -$38.02 | -$9.86 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 884 | 610 | +$38.25 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 664 | 461 | +$12.08 | -$21.43 | -$1.62 |
