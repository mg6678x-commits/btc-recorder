# Paper results

Updated 2027-01-02 07:42 UTC. 7327 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 180 | 166 | -$0.61 | 150 | -$0.49 |  | -$1.05 | -$3.27 |
| 15m, 3 min left, 90-95c, BTC $50+ | 115 | 106 | -$0.70 | 93 | -$1.17 |  | -$0.45 | -$3.92 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 105 | 95 | +$1.67 | 78 | -$0.92 |  | +$3.59 | +$6.00 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 340 | 234 | -$0.35 | 227 | -$3.49 |  | +$16.03 | +$7.11 |
| 5m underdog, 2 min left, 25-40c | 417 | 125 | -$24.60 | 272 | -$29.75 |  | -$52.97 | -$34.05 |
| 5m volatility gap 3 sigma, 4 min left | 128 | 119 | +$5.50 | 102 | +$4.11 |  | +$25.10 | +$29.43 |
| 15m momentum, 11 min left | 1343 | 826 | -$26.54 | 1137 | -$19.95 |  | -$73.24 | -$143.04 |
| 15m fade, 1 min left | 125 | 53 | -$0.33 | 92 | +$11.84 |  | -$44.36 | -$82.74 |
| 15m BTC-only model, 2 min left, 12c edge | 295 | 76 | -$24.38 | 214 | -$41.73 |  | -$15.00 | -$23.50 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.20 | 1 | +$0.32 |  | -$0.38 | -$0.38 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 626 | 551 | +$13.42 | 503 | +$10.74 |  | +$53.86 | +$65.82 |
| 5m buy the 15c dip, sell +10% | 4993 | 3453 | -$867.82 | 4292 | -$843.86 |  | -$2339.79 | -$3688.62 |
| JUMP, sell when bid beats model [Up] | 1930 | 1321 | -$63.97 | 1373 | -$37.47 | -$196.21 | -$185.46 | -$257.68 |
| JUMP, sell when bid beats model [No] | 1920 | 1209 | -$27.94 | 1412 | -$13.29 | -$36.18 | -$60.74 | -$75.47 |
| JUMP, sell when bid beats model [Both] | 3339 | 2230 | -$76.33 | 2509 | -$37.64 | -$182.25 | -$201.00 | -$309.24 |
| JUMP, sell +50% / -50% [Up] | 1930 | 1376 | -$67.89 | 1373 | -$54.27 | -$208.39 | -$164.06 | -$270.19 |
| JUMP, sell +50% / -50% [No] | 1920 | 1406 | -$33.86 | 1412 | -$9.81 | -$45.85 | -$79.97 | -$126.19 |
| JUMP, sell +50% / -50% [Both] | 3339 | 2452 | -$74.62 | 2509 | -$46.74 | -$184.93 | -$171.34 | -$314.14 |
| JUMP, hold to end [Up] | 1942 | 1511 | -$92.11 | 1382 | -$69.11 | -$278.30 | -$330.93 | -$408.96 |
| JUMP, hold to end [No] | 1934 | 1549 | -$20.16 | 1418 | -$0.26 | +$2.96 | -$21.51 | -$88.62 |
| JUMP, hold to end [Both] | 3360 | 2689 | -$97.83 | 2522 | -$64.58 | -$257.98 | -$315.29 | -$453.73 |
| JUMP any second, sell when bid beats model [Up] | 3592 | 1957 | -$157.83 | 3577 | -$159.63 | -$187.72 | -$320.80 | -$528.74 |
| JUMP any second, sell when bid beats model [No] | 3554 | 1638 | -$132.14 | 3531 | -$126.74 | -$163.78 | -$255.18 | -$331.10 |
| JUMP any second, sell when bid beats model [Both] | 5178 | 2834 | -$180.11 | 5159 | -$174.66 | -$201.52 | -$438.87 | -$592.76 |
| stream copy: lock at 92%+ | 4627 | 4285 | -$30.37 | 4600 | -$21.92 |  | -$137.76 | -$148.39 |
| stream copy: 92%+ or call at 1:00 | 5464 | 4872 | -$61.28 | 5415 | -$33.36 |  | -$207.97 | -$283.25 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 989 | 928 | +$1.74 | 797 | +$5.87 |  | +$0.95 | +$7.24 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 983 | 696 | -$4.22 | 793 | -$0.70 |  | -$14.63 | -$17.33 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 983 | 806 | -$0.80 | 793 | +$0.82 |  | -$4.57 | -$6.80 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 983 | 916 | -$0.36 | 793 | +$4.05 |  | -$15.35 | -$4.81 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 983 | 829 | +$4.44 | 793 | +$4.52 |  | +$13.33 | +$18.80 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 983 | 885 | +$2.03 | 793 | +$1.65 |  | +$2.95 | +$8.05 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 983 | 921 | +$1.10 | 793 | +$5.10 |  | -$3.54 | +$3.99 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 983 | 696 | -$4.25 | 793 | -$0.70 |  | -$14.79 | -$17.49 |
| SL 5m, 3 min left, fav 90-97c, no stop | 832 | 782 | +$5.60 | 725 | +$9.72 |  | +$26.27 | +$25.76 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 826 | 573 | -$0.71 | 722 | +$3.44 |  | +$0.21 | -$2.47 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 826 | 678 | +$3.30 | 722 | +$5.32 |  | +$13.39 | +$22.56 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 826 | 767 | +$2.30 | 722 | +$7.23 |  | +$17.25 | +$9.31 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 826 | 666 | +$2.52 | 722 | +$6.17 |  | +$17.48 | +$23.15 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 826 | 726 | +$1.71 | 722 | +$5.17 |  | +$12.50 | +$15.27 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 826 | 773 | +$3.99 | 722 | +$8.03 |  | +$21.67 | +$17.53 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 826 | 573 | -$0.71 | 722 | +$3.44 |  | +$0.21 | -$2.47 |
| SL 15m, 3 min left, fav 90-97c, no stop | 309 | 286 | -$3.27 | 265 | -$2.70 |  | -$22.41 | -$17.88 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 307 | 204 | -$4.21 | 264 | -$1.22 |  | -$11.85 | -$17.25 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 307 | 239 | -$4.73 | 264 | -$2.90 |  | -$15.60 | -$25.49 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 307 | 281 | -$1.59 | 264 | -$0.73 |  | -$14.15 | -$9.78 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 307 | 236 | -$6.73 | 264 | -$5.36 |  | -$28.42 | -$35.41 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 307 | 263 | -$3.95 | 264 | -$2.41 |  | -$18.03 | -$22.03 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 307 | 283 | -$2.08 | 264 | -$1.75 |  | -$17.27 | -$12.05 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 307 | 204 | -$4.21 | 264 | -$1.22 |  | -$11.85 | -$17.25 |
| SL 15m, 5 min left, fav 90-97c, no stop | 331 | 318 | +$8.19 | 305 | +$8.90 |  | +$30.96 | +$39.28 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 329 | 230 | +$1.24 | 303 | +$1.19 |  | +$3.74 | +$6.03 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 329 | 274 | +$2.70 | 303 | +$4.04 |  | +$8.41 | +$14.05 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 329 | 311 | +$6.96 | 303 | +$7.50 |  | +$21.91 | +$32.69 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 329 | 257 | +$0.19 | 303 | +$1.53 |  | -$2.14 | +$1.55 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 329 | 296 | +$5.38 | 303 | +$6.09 |  | +$17.18 | +$25.16 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 329 | 311 | +$7.07 | 303 | +$7.08 |  | +$22.40 | +$33.26 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 329 | 230 | +$1.24 | 303 | +$1.19 |  | +$3.74 | +$6.03 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 10706 | 5218 | -$955.29 |
| rest: favorite 70-90c | 5761 | 4090 | -$307.78 |
| rest: 3c under model | 10473 | 4984 | -$1009.32 |
| rest: 15m at best bid | 3665 | 1831 | -$196.91 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 44817 | $217172.10 | -$17022.10 | 186330 | 102c |
| pair bot: bid and 2c under | 74545 | $369236.40 | -$28506.40 | 322560 | 103c |
| pair bot: tight balance | 36893 | $186199.50 | -$13559.50 | 163720 | 104c |
| pair bot: all window, no balancing | 234572 | $1011765.30 | -$96135.30 | 887310 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 18 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 15m fade, 1 min left | +$11.84 | 51 | -$29.92 | 41 | +$41.76 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$10.74 | 261 | +$10.02 | 242 | +$0.72 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$9.72 | 359 | +$11.42 | 366 | -$1.70 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$8.90 | 155 | +$3.06 | 150 | +$5.84 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$8.03 | 357 | +$10.90 | 365 | -$2.88 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.50 | 154 | +$2.41 | 149 | +$5.08 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$7.23 | 357 | +$11.31 | 365 | -$4.08 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.08 | 154 | +$1.94 | 149 | +$5.14 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$6.17 | 357 | +$5.36 | 365 | +$0.81 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$6.09 | 154 | +$2.49 | 149 | +$3.60 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$5.87 | 422 | +$0.17 | 375 | +$5.70 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$5.32 | 357 | +$4.39 | 365 | +$0.92 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$5.17 | 357 | +$8.42 | 365 | -$3.25 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.10 | 420 | +$0.43 | 373 | +$4.66 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.52 | 420 | +$2.64 | 373 | +$1.88 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$4.11 | 45 | +$3.32 | 57 | +$0.79 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$4.05 | 420 | -$0.78 | 373 | +$4.83 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.04 | 154 | +$1.59 | 149 | +$2.45 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.44 | 357 | +$2.05 | 365 | +$1.39 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.44 | 357 | +$2.05 | 365 | +$1.39 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$1.65 | 420 | +$1.02 | 373 | +$0.62 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.53 | 154 | +$1.54 | 149 | -$0.01 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$1.19 | 154 | +$0.56 | 149 | +$0.63 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$1.19 | 154 | +$0.56 | 149 | +$0.63 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.82 | 420 | +$0.42 | 373 | +$0.39 | holding up |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| JUMP, hold to end [No] | -$0.26 | 702 | +$0.56 | 716 | -$0.83 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$0.49 | 75 | +$0.76 | 75 | -$1.26 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$0.70 | 420 | +$1.94 | 373 | -$2.64 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$0.70 | 420 | +$1.94 | 373 | -$2.64 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.73 | 128 | -$0.34 | 136 | -$0.39 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.92 | 38 | +$1.81 | 40 | -$2.73 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.17 | 54 | -$1.08 | 39 | -$0.09 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$1.22 | 128 | -$0.10 | 136 | -$1.12 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$1.22 | 128 | -$0.10 | 136 | -$1.12 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.75 | 128 | -$1.61 | 136 | -$0.14 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.41 | 128 | -$2.62 | 136 | +$0.21 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.70 | 128 | -$2.60 | 137 | -$0.10 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.90 | 128 | -$1.33 | 136 | -$1.56 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$3.49 | 122 | -$8.11 | 105 | +$4.62 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.36 | 128 | -$1.79 | 136 | -$3.57 | losing |
| JUMP, sell +50% / -50% [No] | -$9.81 | 699 | -$4.73 | 713 | -$5.07 | losing |
| near close underdog 5m | -$10.66 | 7 | -$7.46 | 3 | -$3.19 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$13.29 | 699 | -$11.00 | 713 | -$2.30 | losing |
| 15m momentum, 11 min left | -$19.95 | 576 | -$2.16 | 561 | -$17.79 | losing |
| stream copy: lock at 92%+ | -$21.92 | 2289 | -$17.33 | 2311 | -$4.59 | losing |
| 5m underdog, 2 min left, 25-40c | -$29.75 | 139 | -$6.44 | 133 | -$23.32 | losing |
| stream copy: 92%+ or call at 1:00 | -$33.36 | 2673 | -$27.84 | 2742 | -$5.53 | losing |
| JUMP, sell when bid beats model [Up] | -$37.47 | 650 | -$28.87 | 723 | -$8.59 | losing |
| JUMP, sell when bid beats model [Both] | -$37.64 | 1210 | -$29.27 | 1299 | -$8.37 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$41.73 | 113 | -$31.25 | 101 | -$10.48 | losing |
| JUMP, sell +50% / -50% [Both] | -$46.74 | 1210 | -$25.05 | 1299 | -$21.69 | losing |
| JUMP, sell +50% / -50% [Up] | -$54.27 | 650 | -$29.88 | 723 | -$24.39 | losing |
| JUMP, hold to end [Both] | -$64.58 | 1217 | -$31.55 | 1305 | -$33.03 | losing |
| JUMP, hold to end [Up] | -$69.11 | 655 | -$41.90 | 727 | -$27.22 | losing |
| JUMP any second, sell when bid beats model [No] | -$126.74 | 1772 | -$62.10 | 1759 | -$64.64 | losing |
| JUMP any second, sell when bid beats model [Up] | -$159.63 | 1784 | -$76.25 | 1793 | -$83.38 | losing |
| JUMP any second, sell when bid beats model [Both] | -$174.66 | 2554 | -$90.58 | 2605 | -$84.07 | losing |
| 5m buy the 15c dip, sell +10% | -$843.86 | 2109 | -$369.66 | 2183 | -$474.20 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 1011 | 654 | -$7.15 | -$39.70 | -$10.09 |
| COMBO: 5m underdog, else early exit | realistic | 755 | 492 | -$16.80 | -$41.98 | -$20.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 997 | 649 | -$7.59 | -$40.31 | -$10.53 |
| COMBO + pause underdog 1h after 6 losses | realistic | 745 | 491 | -$12.29 | -$41.49 | -$13.33 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 931 | 639 | +$21.13 | -$18.83 | -$2.73 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 699 | 484 | +$12.65 | -$23.32 | -$1.62 |

## Live vs paper, same dates only

Dec 29 17:17 UTC (first real bet) to Jan 02 05:05 UTC. About $1 a bet, full fee everywhere. Paper also covers windows live skipped (calm markets, rule B after Dec 30, downtime).

| Rule | Real bets | Real $ | Paper, same bets $ | Orders missed | Paper $ on missed | Paper, all windows | Paper $, all windows |
|---|---|---|---|---|---|---|---|
| A | 42 | +$0.61 | +$0.61 | 10 | +$0.38 | 108 | -$2.00 |
| B | 22 | -$1.22 | -$1.40 | 1 | +$0.05 | 150 | -$6.08 |

Real total: -$0.62.

## Rule A buy limit test: 1c vs 2c over the price seen (paper only)

Realistic fills. 'Extra' = trades only the 2c limit caught.

| Period | 1c trades | 1c $ | 2c trades | 2c $ | Extra trades | Extra wins | Extra $ |
|---|---|---|---|---|---|---|---|
| All data | 503 | +$10.74 | 566 | +$12.63 | 63 | 58 | +$1.89 |
| Since live | 92 | -$0.91 | 100 | -$1.15 | 8 | 7 | -$0.24 |
