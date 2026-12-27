# Paper results

Updated 2026-12-27 00:28 UTC. 4939 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 11 | 0 | -$11.21 | 8 | -$8.53 |  | -$11.21 | -$11.21 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 118 | 111 | +$2.44 | 99 | +$1.76 |  | +$11.48 | +$11.63 |
| 15m, 3 min left, 90-95c, BTC $50+ | 86 | 79 | -$0.37 | 68 | -$0.95 |  | +$2.29 | -$2.27 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 73 | 68 | +$3.77 | 52 | +$1.38 |  | +$14.89 | +$16.92 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 232 | 154 | -$4.66 | 155 | -$8.83 |  | -$24.74 | -$29.20 |
| 5m underdog, 2 min left, 25-40c | 294 | 91 | +$7.94 | 191 | -$4.58 |  | +$1.72 | +$30.44 |
| 5m volatility gap 3 sigma, 4 min left | 83 | 78 | +$4.06 | 63 | +$2.90 |  | +$22.34 | +$22.72 |
| 15m momentum, 11 min left | 930 | 566 | -$3.33 | 787 | -$23.16 |  | -$40.33 | -$66.70 |
| 15m fade, 1 min left | 86 | 34 | +$10.81 | 64 | +$10.18 |  | -$18.90 | -$49.79 |
| 15m BTC-only model, 2 min left, 12c edge | 206 | 54 | -$23.62 | 152 | -$59.07 |  | -$36.03 | -$51.83 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 439 | 389 | +$15.53 | 346 | +$10.22 |  | +$62.27 | +$76.57 |
| 5m buy the 15c dip, sell +10% | 3382 | 2456 | -$387.42 | 2886 | -$550.99 |  | -$1109.76 | -$1677.91 |
| JUMP, sell when bid beats model [Up] | 1309 | 897 | -$23.97 | 926 | -$25.75 | -$68.27 | -$88.19 | -$106.90 |
| JUMP, sell when bid beats model [No] | 1300 | 816 | +$1.25 | 958 | -$14.41 | +$16.87 | +$9.04 | +$31.13 |
| JUMP, sell when bid beats model [Both] | 2255 | 1503 | -$21.31 | 1695 | -$30.29 | -$44.76 | -$72.50 | -$88.28 |
| JUMP, sell +50% / -50% [Up] | 1309 | 936 | -$20.93 | 926 | -$35.30 | -$69.77 | -$46.09 | -$76.47 |
| JUMP, sell +50% / -50% [No] | 1300 | 955 | +$2.05 | 958 | -$5.88 | +$13.83 | +$34.23 | +$33.79 |
| JUMP, sell +50% / -50% [Both] | 2255 | 1658 | -$12.90 | 1695 | -$30.50 | -$47.04 | +$10.28 | -$50.82 |
| JUMP, hold to end [Up] | 1315 | 1024 | -$48.69 | 931 | -$47.87 | -$146.44 | -$197.07 | -$211.94 |
| JUMP, hold to end [No] | 1308 | 1051 | +$7.11 | 961 | +$7.63 | +$44.89 | +$72.17 | +$35.51 |
| JUMP, hold to end [Both] | 2266 | 1823 | -$29.43 | 1702 | -$39.20 | -$82.59 | -$73.23 | -$131.78 |
| JUMP any second, sell when bid beats model [Up] | 2443 | 1342 | -$35.07 | 2431 | -$87.36 | -$43.24 | -$101.41 | -$138.83 |
| JUMP any second, sell when bid beats model [No] | 2407 | 1109 | -$25.46 | 2393 | -$88.14 | -$24.11 | -$80.57 | -$65.25 |
| JUMP any second, sell when bid beats model [Both] | 3497 | 1909 | -$45.96 | 3483 | -$111.41 | -$36.71 | -$177.61 | -$191.44 |
| stream copy: lock at 92%+ | 3136 | 2904 | -$7.58 | 3116 | -$13.06 |  | -$20.00 | -$33.85 |
| stream copy: 92%+ or call at 1:00 | 3682 | 3293 | -$23.51 | 3646 | -$22.32 |  | -$53.65 | -$96.89 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 694 | 655 | +$7.38 | 552 | +$7.00 |  | +$20.64 | +$34.12 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 690 | 494 | +$3.04 | 548 | +$1.93 |  | +$2.64 | +$11.00 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 690 | 573 | +$5.50 | 548 | +$1.79 |  | +$15.64 | +$24.35 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 690 | 647 | +$5.55 | 548 | +$4.85 |  | +$9.62 | +$24.45 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 690 | 590 | +$9.09 | 548 | +$5.01 |  | +$30.45 | +$41.55 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 690 | 628 | +$8.77 | 548 | +$5.37 |  | +$28.15 | +$41.33 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 690 | 650 | +$6.67 | 548 | +$6.15 |  | +$16.22 | +$30.52 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 690 | 494 | +$3.00 | 548 | +$1.93 |  | +$2.48 | +$10.83 |
| SL 5m, 3 min left, fav 90-97c, no stop | 557 | 528 | +$10.61 | 491 | +$10.54 |  | +$46.64 | +$50.25 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 553 | 391 | +$3.75 | 489 | +$3.36 |  | +$11.01 | +$14.90 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 553 | 463 | +$9.08 | 489 | +$6.95 |  | +$27.97 | +$41.64 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 553 | 520 | +$9.31 | 489 | +$10.63 |  | +$42.36 | +$44.09 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 553 | 453 | +$8.99 | 489 | +$7.43 |  | +$30.50 | +$41.10 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 553 | 495 | +$9.06 | 489 | +$8.80 |  | +$27.79 | +$41.61 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 553 | 523 | +$10.36 | 489 | +$10.22 |  | +$44.60 | +$48.94 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 553 | 391 | +$3.75 | 489 | +$3.36 |  | +$11.01 | +$14.90 |
| SL 15m, 3 min left, fav 90-97c, no stop | 204 | 189 | -$1.40 | 177 | -$1.52 |  | -$12.97 | -$7.90 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 204 | 142 | +$1.06 | 177 | +$1.23 |  | -$0.59 | +$1.89 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 204 | 163 | -$0.07 | 177 | -$0.25 |  | -$1.39 | -$2.20 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 204 | 188 | +$0.62 | 177 | +$0.63 |  | -$3.20 | +$1.99 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 204 | 160 | -$1.51 | 177 | -$1.68 |  | -$11.57 | -$10.55 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 204 | 176 | -$1.30 | 177 | -$1.33 |  | -$6.80 | -$7.83 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 204 | 188 | -$0.45 | 177 | -$0.87 |  | -$8.55 | -$3.28 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 204 | 142 | +$1.06 | 177 | +$1.23 |  | -$0.59 | +$1.89 |
| SL 15m, 5 min left, fav 90-97c, no stop | 229 | 220 | +$6.54 | 209 | +$5.74 |  | +$24.95 | +$31.26 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 227 | 160 | +$2.70 | 207 | +$1.14 |  | +$7.73 | +$10.58 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 227 | 190 | +$3.75 | 207 | +$2.94 |  | +$11.60 | +$18.74 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 227 | 214 | +$5.25 | 207 | +$4.36 |  | +$16.16 | +$24.46 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 227 | 181 | +$2.70 | 207 | +$2.18 |  | +$4.89 | +$11.20 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 227 | 204 | +$4.72 | 207 | +$3.81 |  | +$14.57 | +$21.53 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 227 | 214 | +$5.35 | 207 | +$4.01 |  | +$16.57 | +$24.95 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 227 | 160 | +$2.70 | 207 | +$1.14 |  | +$7.73 | +$10.58 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 7212 | 3514 | -$612.60 |
| rest: favorite 70-90c | 3911 | 2778 | -$200.71 |
| rest: 3c under model | 7058 | 3359 | -$638.84 |
| rest: 15m at best bid | 2470 | 1234 | -$125.06 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 30540 | $148011.40 | -$11291.40 | 127510 | 101c |
| pair bot: bid and 2c under | 50893 | $251940.70 | -$18990.70 | 220740 | 102c |
| pair bot: tight balance | 25133 | $126858.50 | -$9088.50 | 111760 | 104c |
| pair bot: all window, no balancing | 159602 | $688905.10 | -$63105.10 | 606890 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 30 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$10.63 | 264 | +$7.15 | 225 | +$3.48 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$10.54 | 266 | +$7.44 | 225 | +$3.10 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$10.22 | 264 | +$6.93 | 225 | +$3.29 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$10.22 | 194 | +$6.58 | 152 | +$3.64 | holding up |
| 15m fade, 1 min left | +$10.18 | 37 | -$24.99 | 27 | +$35.18 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.80 | 264 | +$3.73 | 225 | +$5.07 | holding up |
| JUMP, hold to end [No] | +$7.63 | 477 | -$2.04 | 484 | +$9.67 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$7.43 | 264 | +$2.16 | 225 | +$5.28 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$7.00 | 276 | +$2.08 | 276 | +$4.93 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$6.95 | 264 | +$2.25 | 225 | +$4.70 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$6.15 | 275 | +$2.41 | 273 | +$3.74 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$5.74 | 107 | +$1.19 | 102 | +$4.55 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$5.37 | 275 | +$3.42 | 273 | +$1.95 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$5.01 | 275 | +$4.17 | 273 | +$0.85 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$4.85 | 275 | +$2.39 | 273 | +$2.46 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$4.36 | 106 | +$0.73 | 101 | +$3.63 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.01 | 106 | +$0.60 | 101 | +$3.41 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$3.81 | 106 | +$2.05 | 101 | +$1.76 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.36 | 264 | +$0.83 | 225 | +$2.53 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.36 | 264 | +$0.83 | 225 | +$2.53 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$2.94 | 106 | +$1.35 | 101 | +$1.60 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$2.90 | 32 | +$2.57 | 31 | +$0.33 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.18 | 106 | +$1.33 | 101 | +$0.85 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.93 | 275 | +$1.15 | 273 | +$0.77 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.93 | 275 | +$1.15 | 273 | +$0.77 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.79 | 275 | +$1.31 | 273 | +$0.49 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.76 | 49 | +$1.92 | 50 | -$0.16 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.38 | 31 | +$0.72 | 21 | +$0.66 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.23 | 84 | +$0.64 | 93 | +$0.59 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$1.23 | 84 | +$0.64 | 93 | +$0.59 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$1.14 | 106 | +$0.54 | 101 | +$0.59 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$1.14 | 106 | +$0.54 | 101 | +$0.59 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.63 | 84 | +$0.06 | 93 | +$0.57 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.25 | 84 | +$0.38 | 93 | -$0.63 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.87 | 84 | -$0.25 | 93 | -$0.62 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.95 | 37 | +$0.81 | 31 | -$1.76 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.33 | 84 | -$0.11 | 93 | -$1.22 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.52 | 84 | -$0.50 | 93 | -$1.02 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.68 | 84 | -$0.24 | 93 | -$1.44 | losing |
| 5m underdog, 2 min left, 25-40c | -$4.58 | 88 | +$11.27 | 103 | -$15.85 | losing |
| JUMP, sell +50% / -50% [No] | -$5.88 | 476 | -$2.85 | 482 | -$3.03 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$8.83 | 76 | -$0.28 | 79 | -$8.54 | losing |
| stream copy: lock at 92%+ | -$13.06 | 1580 | -$13.92 | 1536 | +$0.85 | losing |
| JUMP, sell when bid beats model [No] | -$14.41 | 476 | -$4.67 | 482 | -$9.74 | losing |
| stream copy: 92%+ or call at 1:00 | -$22.32 | 1829 | -$17.21 | 1817 | -$5.11 | losing |
| 15m momentum, 11 min left | -$23.16 | 401 | -$11.49 | 386 | -$11.67 | losing |
| JUMP, sell when bid beats model [Up] | -$25.75 | 454 | -$26.56 | 472 | +$0.81 | losing |
| JUMP, sell when bid beats model [Both] | -$30.29 | 829 | -$22.47 | 866 | -$7.82 | losing |
| JUMP, sell +50% / -50% [Both] | -$30.50 | 829 | -$18.11 | 866 | -$12.39 | losing |
| JUMP, sell +50% / -50% [Up] | -$35.30 | 454 | -$23.57 | 472 | -$11.73 | losing |
| JUMP, hold to end [Both] | -$39.20 | 832 | -$21.24 | 870 | -$17.96 | losing |
| JUMP, hold to end [Up] | -$47.87 | 456 | -$33.33 | 475 | -$14.54 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$59.07 | 71 | -$26.03 | 81 | -$33.03 | losing |
| JUMP any second, sell when bid beats model [Up] | -$87.36 | 1232 | -$68.02 | 1199 | -$19.34 | losing |
| JUMP any second, sell when bid beats model [No] | -$88.14 | 1213 | -$31.75 | 1180 | -$56.40 | losing |
| JUMP any second, sell when bid beats model [Both] | -$111.41 | 1746 | -$71.06 | 1737 | -$40.35 | losing |
| 5m buy the 15c dip, sell +10% | -$550.99 | 1450 | -$257.66 | 1436 | -$293.33 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 709 | 465 | +$27.38 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 524 | 346 | +$7.90 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 698 | 461 | +$25.79 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 516 | 346 | +$13.89 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 653 | 455 | +$46.26 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 486 | 341 | +$28.85 | -$14.90 | -$1.62 |
