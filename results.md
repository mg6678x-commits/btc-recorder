# Paper results

Updated 2027-01-02 01:39 UTC. 7230 windows traded. No real money.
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
| 5m underdog, 2 min left, 25-40c | 410 | 124 | -$20.60 | 266 | -$27.02 |  | -$48.98 | -$30.05 |
| 5m volatility gap 3 sigma, 4 min left | 127 | 119 | +$6.51 | 101 | +$5.12 |  | +$30.13 | +$34.47 |
| 15m momentum, 11 min left | 1326 | 816 | -$25.09 | 1125 | -$19.02 |  | -$76.54 | -$146.65 |
| 15m fade, 1 min left | 122 | 51 | -$0.52 | 90 | +$11.57 |  | -$44.71 | -$83.28 |
| 15m BTC-only model, 2 min left, 12c edge | 292 | 76 | -$21.21 | 212 | -$39.61 |  | -$11.83 | -$20.33 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.20 | 1 | +$0.32 |  | -$0.38 | -$0.38 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 619 | 545 | +$13.42 | 496 | +$10.70 |  | +$55.46 | +$65.97 |
| 5m buy the 15c dip, sell +10% | 4928 | 3411 | -$854.03 | 4236 | -$832.75 |  | -$2299.67 | -$3627.82 |
| JUMP, sell when bid beats model [Up] | 1906 | 1307 | -$63.27 | 1357 | -$39.13 | -$188.02 | -$184.80 | -$260.21 |
| JUMP, sell when bid beats model [No] | 1894 | 1195 | -$25.57 | 1395 | -$11.37 | -$29.93 | -$56.07 | -$66.71 |
| JUMP, sell when bid beats model [Both] | 3298 | 2205 | -$75.53 | 2479 | -$38.46 | -$170.38 | -$201.02 | -$310.14 |
| JUMP, sell +50% / -50% [Up] | 1906 | 1362 | -$64.51 | 1357 | -$53.41 | -$196.99 | -$156.75 | -$262.46 |
| JUMP, sell +50% / -50% [No] | 1894 | 1386 | -$34.07 | 1395 | -$10.71 | -$40.08 | -$84.29 | -$127.91 |
| JUMP, sell +50% / -50% [Both] | 3298 | 2422 | -$74.25 | 2479 | -$48.84 | -$171.99 | -$172.65 | -$313.65 |
| JUMP, hold to end [Up] | 1917 | 1494 | -$89.58 | 1366 | -$67.97 | -$264.24 | -$325.08 | -$402.35 |
| JUMP, hold to end [No] | 1908 | 1528 | -$20.14 | 1401 | -$0.55 | +$12.27 | -$24.62 | -$90.65 |
| JUMP, hold to end [Both] | 3318 | 2656 | -$98.04 | 2492 | -$66.83 | -$239.88 | -$316.68 | -$455.83 |
| JUMP any second, sell when bid beats model [Up] | 3547 | 1935 | -$154.12 | 3532 | -$155.01 | -$182.88 | -$310.07 | -$517.23 |
| JUMP any second, sell when bid beats model [No] | 3511 | 1618 | -$129.00 | 3488 | -$121.71 | -$156.71 | -$247.71 | -$322.16 |
| JUMP any second, sell when bid beats model [Both] | 5114 | 2800 | -$174.96 | 5095 | -$167.72 | -$194.08 | -$427.76 | -$577.17 |
| stream copy: lock at 92%+ | 4566 | 4228 | -$30.59 | 4540 | -$22.05 |  | -$138.27 | -$149.23 |
| stream copy: 92%+ or call at 1:00 | 5392 | 4807 | -$63.22 | 5344 | -$34.27 |  | -$218.78 | -$292.50 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 977 | 917 | +$1.92 | 787 | +$6.15 |  | +$2.56 | +$8.23 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 972 | 690 | -$3.94 | 783 | -$0.43 |  | -$13.59 | -$15.82 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 972 | 798 | -$0.53 | 783 | +$1.07 |  | -$3.24 | -$5.41 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 972 | 906 | -$0.09 | 783 | +$4.33 |  | -$13.33 | -$3.42 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 972 | 821 | +$4.68 | 783 | +$4.88 |  | +$15.07 | +$20.20 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 972 | 877 | +$3.33 | 783 | +$3.22 |  | +$6.57 | +$14.00 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 972 | 911 | +$1.36 | 783 | +$5.38 |  | -$1.53 | +$5.39 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 972 | 690 | -$3.97 | 783 | -$0.43 |  | -$13.74 | -$15.97 |
| SL 5m, 3 min left, fav 90-97c, no stop | 814 | 766 | +$6.31 | 711 | +$9.65 |  | +$31.25 | +$29.51 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 808 | 563 | -$0.04 | 708 | +$4.18 |  | +$1.81 | -$0.09 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 808 | 667 | +$5.14 | 708 | +$6.39 |  | +$16.61 | +$27.94 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 808 | 753 | +$4.47 | 708 | +$8.48 |  | +$24.19 | +$20.50 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 808 | 656 | +$4.87 | 708 | +$7.47 |  | +$23.40 | +$31.05 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 808 | 715 | +$3.90 | 708 | +$6.54 |  | +$16.20 | +$21.48 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 808 | 757 | +$4.58 | 708 | +$7.86 |  | +$26.06 | +$20.70 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 808 | 563 | -$0.04 | 708 | +$4.18 |  | +$1.81 | -$0.09 |
| SL 15m, 3 min left, fav 90-97c, no stop | 305 | 282 | -$3.71 | 262 | -$3.03 |  | -$24.61 | -$20.09 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 303 | 200 | -$4.65 | 261 | -$1.55 |  | -$13.58 | -$19.46 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 303 | 235 | -$5.17 | 261 | -$3.22 |  | -$17.33 | -$27.69 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 303 | 277 | -$2.03 | 261 | -$1.06 |  | -$16.36 | -$11.99 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 303 | 232 | -$7.17 | 261 | -$5.68 |  | -$30.62 | -$37.61 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 303 | 259 | -$4.39 | 261 | -$2.73 |  | -$20.24 | -$24.23 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 303 | 279 | -$2.52 | 261 | -$2.08 |  | -$19.48 | -$14.25 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 303 | 200 | -$4.65 | 261 | -$1.55 |  | -$13.58 | -$19.46 |
| SL 15m, 5 min left, fav 90-97c, no stop | 326 | 314 | +$8.91 | 300 | +$9.61 |  | +$35.30 | +$42.99 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 324 | 230 | +$2.16 | 298 | +$2.10 |  | +$4.66 | +$8.02 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 324 | 272 | +$3.39 | 298 | +$4.72 |  | +$9.60 | +$17.09 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 324 | 307 | +$7.49 | 298 | +$7.97 |  | +$25.31 | +$35.46 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 324 | 256 | +$1.24 | 298 | +$2.30 |  | -$0.67 | +$4.16 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 324 | 294 | +$6.66 | 298 | +$7.26 |  | +$20.88 | +$30.83 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 324 | 307 | +$7.66 | 298 | +$7.61 |  | +$26.10 | +$36.34 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 324 | 230 | +$2.16 | 298 | +$2.10 |  | +$4.66 | +$8.02 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 10564 | 5149 | -$935.55 |
| rest: favorite 70-90c | 5685 | 4033 | -$306.59 |
| rest: 3c under model | 10335 | 4919 | -$983.46 |
| rest: 15m at best bid | 3617 | 1807 | -$193.65 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 44258 | $214485.20 | -$16805.20 | 184050 | 102c |
| pair bot: bid and 2c under | 73615 | $364654.30 | -$28144.30 | 318550 | 103c |
| pair bot: tight balance | 36425 | $183853.00 | -$13403.00 | 161650 | 104c |
| pair bot: all window, no balancing | 231661 | $999377.00 | -$94917.00 | 876450 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 18 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 15m fade, 1 min left | +$11.57 | 50 | -$28.85 | 40 | +$40.42 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$10.70 | 259 | +$9.65 | 237 | +$1.05 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$9.65 | 352 | +$10.89 | 359 | -$1.25 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$9.61 | 154 | +$2.96 | 146 | +$6.65 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$8.48 | 350 | +$10.79 | 358 | -$2.30 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.97 | 153 | +$2.98 | 145 | +$4.98 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.86 | 350 | +$10.38 | 358 | -$2.52 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.61 | 153 | +$2.49 | 145 | +$5.12 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$7.47 | 350 | +$5.05 | 358 | +$2.42 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$7.26 | 153 | +$3.01 | 145 | +$4.25 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$6.54 | 350 | +$7.90 | 358 | -$1.35 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$6.39 | 350 | +$4.35 | 358 | +$2.05 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$6.15 | 417 | -$0.14 | 370 | +$6.29 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.38 | 415 | +$0.12 | 368 | +$5.25 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$5.12 | 44 | +$3.13 | 57 | +$1.99 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.88 | 415 | +$2.63 | 368 | +$2.25 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.72 | 153 | +$2.04 | 145 | +$2.68 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$4.33 | 415 | -$1.09 | 368 | +$5.42 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$4.18 | 350 | +$2.16 | 358 | +$2.02 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$4.18 | 350 | +$2.16 | 358 | +$2.02 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.22 | 415 | +$1.36 | 368 | +$1.86 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.30 | 153 | +$1.85 | 145 | +$0.45 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.10 | 153 | +$0.71 | 145 | +$1.40 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.10 | 153 | +$0.71 | 145 | +$1.40 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.07 | 415 | +$0.52 | 368 | +$0.55 | holding up |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$0.43 | 415 | +$1.91 | 368 | -$2.34 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$0.43 | 415 | +$1.91 | 368 | -$2.34 | losing |
| JUMP, hold to end [No] | -$0.55 | 696 | +$2.33 | 705 | -$2.88 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$0.69 | 72 | +$0.48 | 76 | -$1.17 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.92 | 37 | +$1.63 | 41 | -$2.55 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$1.06 | 125 | -$0.62 | 136 | -$0.44 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.26 | 53 | -$1.15 | 39 | -$0.10 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$1.55 | 125 | -$0.07 | 136 | -$1.47 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$1.55 | 125 | -$0.07 | 136 | -$1.47 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.08 | 125 | -$1.89 | 136 | -$0.18 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.73 | 125 | -$2.15 | 136 | -$0.58 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.03 | 125 | -$2.88 | 137 | -$0.15 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$3.22 | 125 | -$1.24 | 136 | -$1.98 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.68 | 125 | -$1.69 | 136 | -$3.99 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$6.46 | 122 | -$8.11 | 99 | +$1.65 | losing |
| near close underdog 5m | -$10.66 | 7 | -$7.46 | 3 | -$3.19 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$10.71 | 693 | -$3.55 | 702 | -$7.16 | losing |
| JUMP, sell when bid beats model [No] | -$11.37 | 693 | -$9.82 | 702 | -$1.55 | losing |
| 15m momentum, 11 min left | -$19.02 | 570 | -$4.42 | 555 | -$14.60 | losing |
| stream copy: lock at 92%+ | -$22.05 | 2259 | -$18.65 | 2281 | -$3.40 | losing |
| 5m underdog, 2 min left, 25-40c | -$27.02 | 136 | -$3.29 | 130 | -$23.73 | losing |
| stream copy: 92%+ or call at 1:00 | -$34.27 | 2639 | -$28.90 | 2705 | -$5.38 | losing |
| JUMP, sell when bid beats model [Both] | -$38.46 | 1200 | -$28.49 | 1279 | -$9.97 | losing |
| JUMP, sell when bid beats model [Up] | -$39.13 | 645 | -$29.68 | 712 | -$9.45 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$39.61 | 112 | -$30.19 | 100 | -$9.42 | losing |
| JUMP, sell +50% / -50% [Both] | -$48.84 | 1200 | -$23.75 | 1279 | -$25.09 | losing |
| JUMP, sell +50% / -50% [Up] | -$53.41 | 645 | -$30.17 | 712 | -$23.24 | losing |
| JUMP, hold to end [Both] | -$66.83 | 1207 | -$30.18 | 1285 | -$36.65 | losing |
| JUMP, hold to end [Up] | -$67.97 | 650 | -$42.70 | 716 | -$25.26 | losing |
| JUMP any second, sell when bid beats model [No] | -$121.71 | 1753 | -$59.59 | 1735 | -$62.12 | losing |
| JUMP any second, sell when bid beats model [Up] | -$155.01 | 1762 | -$77.13 | 1770 | -$77.88 | losing |
| JUMP any second, sell when bid beats model [Both] | -$167.72 | 2522 | -$90.33 | 2573 | -$77.38 | losing |
| 5m buy the 15c dip, sell +10% | -$832.75 | 2078 | -$366.20 | 2158 | -$466.55 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 997 | 647 | -$3.16 | -$37.56 | -$7.96 |
| COMBO: 5m underdog, else early exit | realistic | 742 | 485 | -$14.11 | -$41.98 | -$20.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 984 | 642 | -$4.65 | -$39.22 | -$9.45 |
| COMBO + pause underdog 1h after 6 losses | realistic | 733 | 485 | -$7.08 | -$41.49 | -$13.33 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 920 | 633 | +$25.31 | -$18.80 | -$2.73 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 689 | 478 | +$15.76 | -$23.32 | -$1.62 |

## Live vs paper, same dates only

Dec 29 17:17 UTC (first real bet) to Jan 01 23:25 UTC. About $1 a bet, full fee everywhere. Paper also covers windows live skipped (calm markets, rule B after Dec 30, downtime).

| Rule | Real bets | Real $ | Paper, same bets $ | Orders missed | Paper $ on missed | Paper, all windows | Paper $, all windows |
|---|---|---|---|---|---|---|---|
| A | 42 | +$0.61 | +$0.61 | 10 | +$0.38 | 104 | -$1.40 |
| B | 22 | -$1.22 | -$1.40 | 1 | +$0.05 | 137 | -$4.08 |

Real total: -$0.62.

## Rule A buy limit test: 1c vs 2c over the price seen (paper only)

Realistic fills. 'Extra' = trades only the 2c limit caught.

| Period | 1c trades | 1c $ | 2c trades | 2c $ | Extra trades | Extra wins | Extra $ |
|---|---|---|---|---|---|---|---|
| All data | 496 | +$10.70 | 559 | +$12.58 | 63 | 58 | +$1.89 |
| Since live | 85 | -$0.96 | 93 | -$1.20 | 8 | 7 | -$0.24 |
