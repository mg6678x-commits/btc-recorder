# Paper results

Updated 2026-12-28 02:37 UTC. 5358 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 133 | 125 | +$2.55 | 113 | +$1.76 |  | +$11.26 | +$12.08 |
| 15m, 3 min left, 90-95c, BTC $50+ | 94 | 86 | -$0.85 | 76 | -$1.42 |  | -$0.79 | -$4.69 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 77 | 71 | +$3.16 | 56 | +$0.73 |  | +$10.65 | +$13.74 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 248 | 169 | +$1.71 | 166 | -$4.36 |  | +$4.50 | +$2.12 |
| 5m underdog, 2 min left, 25-40c | 318 | 98 | +$6.47 | 209 | -$4.09 |  | -$3.27 | +$24.91 |
| 5m volatility gap 3 sigma, 4 min left | 91 | 85 | +$4.62 | 69 | +$2.95 |  | +$25.15 | +$25.52 |
| 15m momentum, 11 min left | 1006 | 614 | -$1.26 | 847 | -$22.92 |  | -$32.47 | -$45.97 |
| 15m fade, 1 min left | 92 | 36 | +$9.40 | 69 | +$11.87 |  | -$22.33 | -$53.23 |
| 15m BTC-only model, 2 min left, 12c edge | 220 | 59 | -$8.69 | 162 | -$47.90 |  | -$16.19 | -$22.18 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 463 | 410 | +$16.26 | 367 | +$10.60 |  | +$63.86 | +$79.89 |
| 5m buy the 15c dip, sell +10% | 3672 | 2666 | -$411.23 | 3132 | -$605.64 |  | -$1182.51 | -$1781.62 |
| JUMP, sell when bid beats model [Up] | 1414 | 968 | -$26.67 | 1004 | -$28.56 | -$73.53 | -$100.14 | -$122.21 |
| JUMP, sell when bid beats model [No] | 1410 | 888 | +$0.91 | 1048 | -$15.45 | +$20.23 | +$12.06 | +$29.51 |
| JUMP, sell when bid beats model [Both] | 2441 | 1628 | -$25.50 | 1843 | -$35.25 | -$48.13 | -$82.57 | -$104.32 |
| JUMP, sell +50% / -50% [Up] | 1414 | 1011 | -$23.64 | 1004 | -$37.85 | -$73.23 | -$54.85 | -$92.65 |
| JUMP, sell +50% / -50% [No] | 1410 | 1033 | -$1.19 | 1048 | -$7.92 | +$13.59 | +$25.71 | +$19.06 |
| JUMP, sell +50% / -50% [Both] | 2441 | 1791 | -$19.51 | 1843 | -$35.50 | -$50.43 | -$6.06 | -$80.27 |
| JUMP, hold to end [Up] | 1420 | 1106 | -$51.00 | 1009 | -$49.39 | -$151.38 | -$214.79 | -$227.25 |
| JUMP, hold to end [No] | 1418 | 1135 | +$2.42 | 1051 | +$1.42 | +$37.81 | +$54.64 | +$12.34 |
| JUMP, hold to end [Both] | 2452 | 1966 | -$40.39 | 1850 | -$46.30 | -$99.85 | -$116.98 | -$185.58 |
| JUMP any second, sell when bid beats model [Up] | 2654 | 1461 | -$35.82 | 2641 | -$90.70 | -$41.36 | -$98.76 | -$147.30 |
| JUMP any second, sell when bid beats model [No] | 2605 | 1203 | -$30.07 | 2589 | -$95.15 | -$29.90 | -$83.95 | -$66.58 |
| JUMP any second, sell when bid beats model [Both] | 3793 | 2073 | -$48.71 | 3778 | -$117.98 | -$42.34 | -$172.65 | -$187.54 |
| stream copy: lock at 92%+ | 3392 | 3141 | -$9.23 | 3369 | -$13.05 |  | -$28.49 | -$41.69 |
| stream copy: 92%+ or call at 1:00 | 3995 | 3571 | -$26.68 | 3955 | -$24.79 |  | -$58.76 | -$112.49 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 749 | 705 | +$5.79 | 592 | +$4.55 |  | +$10.83 | +$25.89 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 744 | 529 | +$1.87 | 588 | -$0.29 |  | -$0.18 | +$6.47 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 744 | 613 | +$3.91 | 588 | +$0.03 |  | +$12.77 | +$17.24 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 744 | 696 | +$4.11 | 588 | +$2.54 |  | +$0.41 | +$17.01 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 744 | 633 | +$8.86 | 588 | +$3.91 |  | +$30.88 | +$40.58 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 744 | 676 | +$8.04 | 588 | +$3.52 |  | +$23.93 | +$37.32 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 744 | 699 | +$5.07 | 588 | +$3.69 |  | +$6.34 | +$22.24 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 744 | 529 | +$1.83 | 588 | -$0.29 |  | -$0.34 | +$6.30 |
| SL 5m, 3 min left, fav 90-97c, no stop | 599 | 567 | +$10.99 | 531 | +$10.77 |  | +$45.21 | +$51.89 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 595 | 420 | +$4.23 | 529 | +$3.35 |  | +$11.90 | +$17.00 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 595 | 497 | +$9.76 | 529 | +$7.18 |  | +$30.34 | +$44.27 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 595 | 558 | +$9.33 | 529 | +$10.46 |  | +$38.48 | +$43.90 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 595 | 485 | +$9.41 | 529 | +$8.21 |  | +$32.61 | +$43.38 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 595 | 532 | +$9.35 | 529 | +$8.79 |  | +$27.91 | +$43.02 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 595 | 561 | +$10.31 | 529 | +$9.95 |  | +$40.35 | +$48.37 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 595 | 420 | +$4.23 | 529 | +$3.35 |  | +$11.90 | +$17.00 |
| SL 15m, 3 min left, fav 90-97c, no stop | 226 | 210 | -$0.93 | 196 | -$1.29 |  | -$11.52 | -$5.63 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 225 | 153 | -$0.26 | 196 | +$0.71 |  | -$3.06 | -$2.45 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 225 | 179 | -$0.67 | 196 | -$0.71 |  | -$3.47 | -$5.51 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 225 | 207 | +$0.35 | 196 | +$0.39 |  | -$2.73 | +$0.49 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 225 | 175 | -$2.59 | 196 | -$3.04 |  | -$16.23 | -$16.32 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 225 | 195 | -$0.95 | 196 | -$0.70 |  | -$4.12 | -$6.19 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 225 | 208 | -$0.00 | 196 | -$0.63 |  | -$7.20 | -$1.11 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 225 | 153 | -$0.26 | 196 | +$0.71 |  | -$3.06 | -$2.45 |
| SL 15m, 5 min left, fav 90-97c, no stop | 252 | 243 | +$8.08 | 229 | +$7.06 |  | +$32.64 | +$38.96 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 250 | 180 | +$3.67 | 227 | +$2.28 |  | +$10.15 | +$15.13 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 250 | 212 | +$5.00 | 227 | +$4.27 |  | +$17.01 | +$24.89 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 250 | 237 | +$6.79 | 227 | +$5.68 |  | +$23.86 | +$32.16 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 250 | 202 | +$3.78 | 227 | +$3.29 |  | +$9.31 | +$16.47 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 250 | 227 | +$6.26 | 227 | +$5.13 |  | +$22.27 | +$29.23 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 250 | 237 | +$6.89 | 227 | +$5.33 |  | +$24.26 | +$32.65 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 250 | 180 | +$3.67 | 227 | +$2.28 |  | +$10.15 | +$15.13 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 7830 | 3818 | -$662.58 |
| rest: favorite 70-90c | 4238 | 3016 | -$210.54 |
| rest: 3c under model | 7664 | 3651 | -$681.53 |
| rest: 15m at best bid | 2680 | 1339 | -$138.76 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 33028 | $160149.70 | -$12509.70 | 137710 | 101c |
| pair bot: bid and 2c under | 54997 | $272452.90 | -$20922.90 | 238310 | 103c |
| pair bot: tight balance | 27161 | $137183.70 | -$9943.70 | 120680 | 104c |
| pair bot: all window, no balancing | 172573 | $744368.90 | -$69628.90 | 654590 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 24 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 15m fade, 1 min left | +$11.87 | 39 | -$25.44 | 30 | +$37.31 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, no stop | +$10.77 | 279 | +$8.48 | 252 | +$2.29 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$10.60 | 205 | +$6.36 | 162 | +$4.24 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$10.46 | 277 | +$8.19 | 252 | +$2.27 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$9.95 | 277 | +$7.97 | 252 | +$1.99 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.79 | 277 | +$4.77 | 252 | +$4.03 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$8.21 | 277 | +$2.50 | 252 | +$5.71 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$7.18 | 277 | +$2.51 | 252 | +$4.67 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$7.06 | 112 | +$1.44 | 117 | +$5.63 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$5.68 | 111 | +$0.97 | 116 | +$4.71 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.33 | 111 | +$0.85 | 116 | +$4.49 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$5.13 | 111 | +$2.29 | 116 | +$2.84 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$4.55 | 301 | +$2.85 | 291 | +$1.70 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.27 | 111 | +$1.59 | 116 | +$2.68 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.91 | 300 | +$3.75 | 288 | +$0.16 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.69 | 300 | +$3.19 | 288 | +$0.51 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.52 | 300 | +$3.50 | 288 | +$0.03 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.35 | 277 | +$1.08 | 252 | +$2.27 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.35 | 277 | +$1.08 | 252 | +$2.27 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$3.29 | 111 | +$1.58 | 116 | +$1.72 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$2.95 | 36 | +$3.12 | 33 | -$0.17 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$2.54 | 300 | +$2.39 | 288 | +$0.15 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.28 | 111 | +$0.66 | 116 | +$1.63 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.28 | 111 | +$0.66 | 116 | +$1.63 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.76 | 53 | +$1.14 | 60 | +$0.62 | holding up |
| JUMP, hold to end [No] | +$1.42 | 521 | -$2.26 | 530 | +$3.68 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.73 | 31 | +$0.72 | 25 | +$0.02 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.71 | 89 | +$0.78 | 107 | -$0.07 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.71 | 89 | +$0.78 | 107 | -$0.07 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.39 | 89 | -$0.12 | 107 | +$0.51 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.03 | 300 | +$1.07 | 288 | -$1.04 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$0.29 | 300 | +$1.54 | 288 | -$1.83 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$0.29 | 300 | +$1.54 | 288 | -$1.83 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.63 | 89 | -$0.98 | 107 | +$0.34 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.70 | 89 | -$0.33 | 107 | -$0.37 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.71 | 89 | +$0.24 | 107 | -$0.95 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.29 | 89 | -$1.23 | 107 | -$0.06 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.42 | 39 | -$0.13 | 37 | -$1.29 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$3.04 | 89 | -$0.16 | 107 | -$2.88 | losing |
| 5m underdog, 2 min left, 25-40c | -$4.09 | 96 | +$2.88 | 113 | -$6.97 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.36 | 76 | -$0.28 | 90 | -$4.07 | losing |
| JUMP, sell +50% / -50% [No] | -$7.92 | 519 | -$2.00 | 529 | -$5.92 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| stream copy: lock at 92%+ | -$13.05 | 1692 | -$11.62 | 1677 | -$1.43 | losing |
| JUMP, sell when bid beats model [No] | -$15.45 | 519 | -$3.58 | 529 | -$11.87 | losing |
| 15m momentum, 11 min left | -$22.92 | 431 | -$14.03 | 416 | -$8.88 | losing |
| stream copy: 92%+ or call at 1:00 | -$24.79 | 1980 | -$21.30 | 1975 | -$3.49 | losing |
| JUMP, sell when bid beats model [Up] | -$28.56 | 489 | -$27.28 | 515 | -$1.29 | losing |
| JUMP, sell when bid beats model [Both] | -$35.25 | 899 | -$20.99 | 944 | -$14.26 | losing |
| JUMP, sell +50% / -50% [Both] | -$35.50 | 899 | -$18.36 | 944 | -$17.14 | losing |
| JUMP, sell +50% / -50% [Up] | -$37.85 | 489 | -$25.77 | 515 | -$12.08 | losing |
| JUMP, hold to end [Both] | -$46.30 | 903 | -$23.58 | 947 | -$22.72 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$47.90 | 84 | -$33.62 | 78 | -$14.29 | losing |
| JUMP, hold to end [Up] | -$49.39 | 492 | -$32.32 | 517 | -$17.07 | losing |
| JUMP any second, sell when bid beats model [Up] | -$90.70 | 1325 | -$77.15 | 1316 | -$13.55 | losing |
| JUMP any second, sell when bid beats model [No] | -$95.15 | 1320 | -$39.35 | 1269 | -$55.80 | losing |
| JUMP any second, sell when bid beats model [Both] | -$117.98 | 1891 | -$78.34 | 1887 | -$39.65 | losing |
| 5m buy the 15c dip, sell +10% | -$605.64 | 1569 | -$279.43 | 1563 | -$326.21 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 755 | 492 | +$27.25 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 561 | 369 | +$9.35 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 744 | 488 | +$25.66 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 553 | 369 | +$15.34 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 694 | 480 | +$44.31 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 519 | 362 | +$27.68 | -$14.90 | -$1.62 |
