# Paper results

Updated 2026-12-31 11:11 UTC. 6647 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 168 | 154 | -$1.00 | 140 | -$1.41 |  | -$3.56 | -$5.35 |
| 15m, 3 min left, 90-95c, BTC $50+ | 111 | 102 | -$0.61 | 90 | -$1.45 |  | -$0.36 | -$3.58 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 97 | 87 | +$1.15 | 71 | -$1.93 |  | +$0.53 | +$3.28 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 312 | 213 | +$2.51 | 205 | -$4.07 |  | +$18.86 | +$17.75 |
| 5m underdog, 2 min left, 25-40c | 380 | 115 | -$3.07 | 248 | -$21.72 |  | -$20.48 | +$2.60 |
| 5m volatility gap 3 sigma, 4 min left | 111 | 104 | +$5.68 | 88 | +$3.95 |  | +$27.67 | +$30.39 |
| 15m momentum, 11 min left | 1240 | 765 | +$9.04 | 1052 | -$12.24 |  | +$10.56 | -$16.11 |
| 15m fade, 1 min left | 111 | 45 | +$3.43 | 83 | +$7.27 |  | -$36.40 | -$70.11 |
| 15m BTC-only model, 2 min left, 12c edge | 269 | 71 | -$1.83 | 195 | -$34.79 |  | +$12.71 | +$3.26 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 577 | 510 | +$18.32 | 460 | +$11.32 |  | +$72.77 | +$89.99 |
| 5m buy the 15c dip, sell +10% | 4550 | 3299 | -$498.78 | 3899 | -$794.39 |  | -$1419.85 | -$2155.73 |
| JUMP, sell when bid beats model [Up] | 1764 | 1217 | -$29.60 | 1262 | -$32.78 | -$96.40 | -$103.68 | -$123.14 |
| JUMP, sell when bid beats model [No] | 1746 | 1100 | +$1.25 | 1296 | -$19.65 | +$35.47 | +$6.21 | +$29.46 |
| JUMP, sell when bid beats model [Both] | 3046 | 2044 | -$23.74 | 2304 | -$39.60 | -$37.64 | -$71.12 | -$89.90 |
| JUMP, sell +50% / -50% [Up] | 1764 | 1268 | -$29.00 | 1262 | -$48.48 | -$104.84 | -$57.42 | -$109.53 |
| JUMP, sell +50% / -50% [No] | 1746 | 1272 | -$10.31 | 1296 | -$15.10 | +$10.51 | -$8.97 | -$20.77 |
| JUMP, sell +50% / -50% [Both] | 3046 | 2240 | -$25.92 | 2304 | -$49.14 | -$59.22 | -$20.83 | -$102.50 |
| JUMP, hold to end [Up] | 1773 | 1390 | -$58.31 | 1270 | -$61.71 | -$178.49 | -$220.21 | -$254.96 |
| JUMP, hold to end [No] | 1759 | 1406 | -$2.67 | 1302 | -$0.00 | +$49.53 | +$36.50 | -$12.28 |
| JUMP, hold to end [Both] | 3063 | 2459 | -$53.90 | 2316 | -$59.91 | -$125.19 | -$165.01 | -$254.02 |
| JUMP any second, sell when bid beats model [Up] | 3281 | 1799 | -$64.23 | 3265 | -$136.91 | -$62.26 | -$144.30 | -$224.94 |
| JUMP any second, sell when bid beats model [No] | 3224 | 1499 | -$37.74 | 3203 | -$113.78 | -$32.37 | -$86.08 | -$80.27 |
| JUMP any second, sell when bid beats model [Both] | 4709 | 2585 | -$67.59 | 4690 | -$155.19 | -$50.19 | -$213.41 | -$236.77 |
| stream copy: lock at 92%+ | 4208 | 3896 | -$13.65 | 4183 | -$19.84 |  | -$70.08 | -$65.07 |
| stream copy: 92%+ or call at 1:00 | 4959 | 4424 | -$34.67 | 4913 | -$30.54 |  | -$101.02 | -$150.45 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 905 | 850 | +$5.39 | 726 | +$4.83 |  | +$11.25 | +$23.95 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 900 | 631 | -$0.09 | 722 | -$2.27 |  | -$3.89 | +$0.58 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 900 | 736 | +$3.36 | 722 | -$0.78 |  | +$8.76 | +$13.11 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 900 | 839 | +$2.57 | 722 | +$2.52 |  | -$5.25 | +$9.17 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 900 | 758 | +$7.89 | 722 | +$3.14 |  | +$24.02 | +$35.32 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 900 | 813 | +$7.99 | 722 | +$2.71 |  | +$20.00 | +$36.04 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 900 | 844 | +$4.86 | 722 | +$4.05 |  | +$7.23 | +$21.23 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 900 | 631 | -$0.12 | 722 | -$2.27 |  | -$4.06 | +$0.42 |
| SL 5m, 3 min left, fav 90-97c, no stop | 746 | 706 | +$12.78 | 654 | +$12.00 |  | +$51.81 | +$60.18 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 741 | 523 | +$5.84 | 651 | +$5.66 |  | +$16.41 | +$23.77 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 741 | 618 | +$11.26 | 651 | +$8.28 |  | +$34.99 | +$51.47 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 741 | 695 | +$10.57 | 651 | +$11.12 |  | +$41.53 | +$49.35 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 741 | 607 | +$11.27 | 651 | +$9.33 |  | +$39.22 | +$52.16 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 741 | 661 | +$9.82 | 651 | +$8.45 |  | +$32.75 | +$45.76 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 741 | 699 | +$12.10 | 651 | +$11.12 |  | +$46.98 | +$56.69 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 741 | 523 | +$5.84 | 651 | +$5.66 |  | +$16.41 | +$23.77 |
| SL 15m, 3 min left, fav 90-97c, no stop | 283 | 261 | -$3.23 | 244 | -$3.31 |  | -$22.27 | -$17.70 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 282 | 186 | -$1.76 | 244 | -$0.88 |  | -$6.85 | -$8.22 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 282 | 220 | -$2.16 | 244 | -$2.48 |  | -$8.90 | -$13.46 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 282 | 258 | -$1.11 | 244 | -$0.99 |  | -$11.30 | -$7.37 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 282 | 215 | -$5.03 | 244 | -$5.15 |  | -$23.91 | -$27.40 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 282 | 241 | -$2.76 | 244 | -$2.40 |  | -$13.88 | -$16.13 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 282 | 259 | -$2.01 | 244 | -$2.38 |  | -$17.05 | -$11.71 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 282 | 186 | -$1.76 | 244 | -$0.88 |  | -$6.85 | -$8.22 |
| SL 15m, 5 min left, fav 90-97c, no stop | 302 | 292 | +$10.42 | 277 | +$10.24 |  | +$43.70 | +$50.64 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 300 | 212 | +$3.40 | 275 | +$2.52 |  | +$7.68 | +$13.25 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 300 | 253 | +$5.46 | 275 | +$5.00 |  | +$17.41 | +$26.73 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 300 | 285 | +$8.54 | 275 | +$8.04 |  | +$31.21 | +$40.78 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 300 | 237 | +$2.71 | 275 | +$2.58 |  | +$3.34 | +$10.65 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 300 | 272 | +$7.33 | 275 | +$6.75 |  | +$24.32 | +$34.17 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 300 | 285 | +$8.79 | 275 | +$7.91 |  | +$32.42 | +$42.07 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 300 | 212 | +$3.40 | 275 | +$2.52 |  | +$7.68 | +$13.25 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 9713 | 4734 | -$864.19 |
| rest: favorite 70-90c | 5240 | 3716 | -$281.11 |
| rest: 3c under model | 9499 | 4519 | -$899.27 |
| rest: 15m at best bid | 3324 | 1661 | -$173.04 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 40796 | $197699.80 | -$15359.80 | 169720 | 102c |
| pair bot: bid and 2c under | 67984 | $336739.10 | -$25769.10 | 294330 | 103c |
| pair bot: tight balance | 33589 | $169503.00 | -$12293.00 | 149100 | 104c |
| pair bot: all window, no balancing | 213735 | $922287.70 | -$86597.70 | 810130 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 21 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$12.00 | 321 | +$9.49 | 333 | +$2.51 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$11.32 | 242 | +$8.33 | 218 | +$2.99 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$11.12 | 319 | +$8.98 | 332 | +$2.14 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$11.12 | 319 | +$9.29 | 332 | +$1.82 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$10.24 | 137 | +$2.96 | 140 | +$7.28 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$9.33 | 319 | +$3.88 | 332 | +$5.45 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.45 | 319 | +$5.85 | 332 | +$2.60 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$8.28 | 319 | +$3.03 | 332 | +$5.25 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$8.04 | 136 | +$2.50 | 139 | +$5.54 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.91 | 136 | +$2.37 | 139 | +$5.54 | holding up |
| 15m fade, 1 min left | +$7.27 | 46 | -$27.05 | 37 | +$34.32 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$6.75 | 136 | +$2.98 | 139 | +$3.77 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$5.66 | 319 | +$1.22 | 332 | +$4.44 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$5.66 | 319 | +$1.22 | 332 | +$4.44 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$5.00 | 136 | +$1.98 | 139 | +$3.03 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$4.83 | 388 | +$0.88 | 338 | +$3.95 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.05 | 386 | +$1.14 | 336 | +$2.91 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.95 | 43 | +$3.09 | 45 | +$0.87 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.14 | 386 | +$3.25 | 336 | -$0.11 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.71 | 386 | +$1.35 | 336 | +$1.37 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.58 | 136 | +$2.13 | 139 | +$0.45 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$2.52 | 386 | -$0.16 | 336 | +$2.68 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.52 | 136 | +$0.42 | 139 | +$2.10 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.52 | 136 | +$0.42 | 139 | +$2.10 | holding up |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| JUMP, hold to end [No] | -$0.00 | 646 | +$1.35 | 656 | -$1.35 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.78 | 386 | +$1.08 | 336 | -$1.87 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.88 | 118 | -$0.17 | 126 | -$0.71 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.88 | 118 | -$0.17 | 126 | -$0.71 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.99 | 118 | -$1.03 | 126 | +$0.03 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$1.41 | 69 | +$0.27 | 71 | -$1.68 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.45 | 52 | -$1.21 | 38 | -$0.24 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$1.93 | 35 | +$1.31 | 36 | -$3.24 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$2.27 | 386 | +$1.69 | 336 | -$3.96 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$2.27 | 386 | +$1.69 | 336 | -$3.96 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.38 | 118 | -$2.30 | 126 | -$0.07 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.40 | 118 | -$2.16 | 126 | -$0.24 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.48 | 118 | -$1.39 | 126 | -$1.10 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.31 | 118 | -$3.29 | 126 | -$0.03 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.07 | 106 | -$3.65 | 99 | -$0.41 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.15 | 118 | -$1.90 | 126 | -$3.26 | losing |
| near close underdog 5m | -$9.59 | 6 | -$6.40 | 3 | -$3.20 | unproven: under 30 trades |
| 15m momentum, 11 min left | -$12.24 | 528 | -$8.46 | 524 | -$3.77 | losing |
| JUMP, sell +50% / -50% [No] | -$15.10 | 643 | -$3.29 | 653 | -$11.81 | losing |
| JUMP, sell when bid beats model [No] | -$19.65 | 643 | -$8.25 | 653 | -$11.40 | losing |
| stream copy: lock at 92%+ | -$19.84 | 2079 | -$21.63 | 2104 | +$1.79 | losing |
| 5m underdog, 2 min left, 25-40c | -$21.72 | 130 | -$0.99 | 118 | -$20.73 | losing |
| stream copy: 92%+ or call at 1:00 | -$30.54 | 2432 | -$31.24 | 2481 | +$0.70 | losing |
| JUMP, sell when bid beats model [Up] | -$32.78 | 598 | -$30.05 | 664 | -$2.72 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$34.79 | 103 | -$24.06 | 92 | -$10.74 | losing |
| JUMP, sell when bid beats model [Both] | -$39.60 | 1109 | -$27.17 | 1195 | -$12.42 | losing |
| JUMP, sell +50% / -50% [Up] | -$48.48 | 598 | -$30.89 | 664 | -$17.59 | losing |
| JUMP, sell +50% / -50% [Both] | -$49.14 | 1109 | -$23.36 | 1195 | -$25.77 | losing |
| JUMP, hold to end [Both] | -$59.91 | 1115 | -$29.01 | 1201 | -$30.90 | losing |
| JUMP, hold to end [Up] | -$61.71 | 602 | -$44.14 | 668 | -$17.57 | losing |
| JUMP any second, sell when bid beats model [No] | -$113.78 | 1620 | -$52.42 | 1583 | -$61.36 | losing |
| JUMP any second, sell when bid beats model [Up] | -$136.91 | 1623 | -$85.80 | 1642 | -$51.11 | losing |
| JUMP any second, sell when bid beats model [Both] | -$155.19 | 2326 | -$89.86 | 2364 | -$65.33 | losing |
| 5m buy the 15c dip, sell +10% | -$794.39 | 1924 | -$345.86 | 1975 | -$448.53 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 927 | 605 | +$19.29 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 690 | 453 | -$7.91 | -$29.53 | -$7.91 |
| COMBO + pause underdog 1h after 6 losses | simple | 915 | 601 | +$18.71 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 682 | 453 | -$1.93 | -$30.08 | -$1.93 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 852 | 591 | +$42.88 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 639 | 446 | +$19.86 | -$14.90 | -$1.62 |
