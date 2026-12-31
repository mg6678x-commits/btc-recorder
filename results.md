# Paper results

Updated 2026-12-31 13:12 UTC. 6679 windows traded. No real money.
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
| 5m, 4 min left, 85-95c, 08-12 UTC | 98 | 88 | +$1.27 | 72 | -$1.83 |  | +$1.02 | +$3.89 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 312 | 213 | +$2.51 | 205 | -$4.07 |  | +$18.86 | +$17.75 |
| 5m underdog, 2 min left, 25-40c | 380 | 115 | -$3.07 | 248 | -$21.72 |  | -$20.48 | +$2.60 |
| 5m volatility gap 3 sigma, 4 min left | 112 | 105 | +$5.76 | 88 | +$3.95 |  | +$28.09 | +$30.82 |
| 15m momentum, 11 min left | 1245 | 769 | +$9.40 | 1054 | -$11.85 |  | +$9.57 | -$14.58 |
| 15m fade, 1 min left | 111 | 45 | +$3.43 | 83 | +$7.27 |  | -$36.40 | -$70.11 |
| 15m BTC-only model, 2 min left, 12c edge | 269 | 71 | -$1.83 | 195 | -$34.79 |  | +$12.71 | +$3.26 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 579 | 512 | +$18.53 | 461 | +$11.42 |  | +$73.68 | +$91.02 |
| 5m buy the 15c dip, sell +10% | 4573 | 3315 | -$501.62 | 3918 | -$797.03 |  | -$1423.33 | -$2166.79 |
| JUMP, sell when bid beats model [Up] | 1773 | 1223 | -$30.05 | 1268 | -$34.24 | -$99.96 | -$106.15 | -$125.64 |
| JUMP, sell when bid beats model [No] | 1753 | 1106 | +$1.67 | 1301 | -$19.33 | +$36.75 | +$7.58 | +$30.68 |
| JUMP, sell when bid beats model [Both] | 3060 | 2054 | -$24.02 | 2314 | -$40.93 | -$41.16 | -$72.25 | -$92.09 |
| JUMP, sell +50% / -50% [Up] | 1773 | 1275 | -$28.50 | 1268 | -$49.02 | -$102.04 | -$58.60 | -$107.31 |
| JUMP, sell +50% / -50% [No] | 1753 | 1277 | -$10.80 | 1301 | -$15.58 | +$10.51 | -$10.64 | -$23.17 |
| JUMP, sell +50% / -50% [Both] | 3060 | 2250 | -$26.16 | 2314 | -$50.33 | -$57.65 | -$23.09 | -$103.69 |
| JUMP, hold to end [Up] | 1782 | 1396 | -$60.21 | 1276 | -$64.35 | -$184.53 | -$227.88 | -$264.24 |
| JUMP, hold to end [No] | 1766 | 1412 | -$2.44 | 1307 | +$0.12 | +$49.75 | +$39.65 | -$10.05 |
| JUMP, hold to end [Both] | 3077 | 2469 | -$55.82 | 2326 | -$62.61 | -$132.24 | -$170.48 | -$263.52 |
| JUMP any second, sell when bid beats model [Up] | 3297 | 1809 | -$64.04 | 3281 | -$137.36 | -$63.20 | -$144.47 | -$226.65 |
| JUMP any second, sell when bid beats model [No] | 3241 | 1509 | -$38.01 | 3220 | -$114.90 | -$32.19 | -$87.84 | -$82.62 |
| JUMP any second, sell when bid beats model [Both] | 4733 | 2602 | -$66.19 | 4714 | -$154.77 | -$47.26 | -$208.64 | -$230.82 |
| stream copy: lock at 92%+ | 4230 | 3918 | -$12.08 | 4205 | -$18.51 |  | -$62.29 | -$57.22 |
| stream copy: 92%+ or call at 1:00 | 4983 | 4448 | -$32.41 | 4937 | -$28.46 |  | -$90.14 | -$139.16 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 910 | 855 | +$5.72 | 731 | +$5.13 |  | +$12.88 | +$25.58 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 905 | 636 | +$0.24 | 727 | -$1.97 |  | -$2.26 | +$2.21 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 905 | 741 | +$3.69 | 727 | -$0.48 |  | +$10.39 | +$14.74 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 905 | 844 | +$2.90 | 727 | +$2.82 |  | -$3.62 | +$10.80 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 905 | 763 | +$8.21 | 727 | +$3.44 |  | +$25.65 | +$36.95 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 905 | 818 | +$8.31 | 727 | +$3.01 |  | +$21.63 | +$37.67 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 905 | 849 | +$5.18 | 727 | +$4.35 |  | +$8.86 | +$22.86 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 905 | 636 | +$0.20 | 727 | -$1.97 |  | -$2.43 | +$2.05 |
| SL 5m, 3 min left, fav 90-97c, no stop | 749 | 709 | +$12.97 | 656 | +$12.07 |  | +$52.75 | +$61.12 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 744 | 526 | +$6.03 | 653 | +$5.62 |  | +$17.30 | +$24.71 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 744 | 621 | +$11.45 | 653 | +$8.36 |  | +$35.87 | +$52.41 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 744 | 698 | +$10.76 | 653 | +$11.19 |  | +$42.47 | +$50.29 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 744 | 610 | +$11.46 | 653 | +$9.41 |  | +$40.11 | +$53.10 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 744 | 664 | +$10.01 | 653 | +$8.53 |  | +$33.64 | +$46.70 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 744 | 702 | +$12.29 | 653 | +$11.20 |  | +$47.92 | +$57.63 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 744 | 526 | +$6.03 | 653 | +$5.62 |  | +$17.30 | +$24.71 |
| SL 15m, 3 min left, fav 90-97c, no stop | 284 | 262 | -$3.19 | 245 | -$3.29 |  | -$22.07 | -$17.50 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 283 | 187 | -$1.72 | 245 | -$0.85 |  | -$6.65 | -$8.01 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 283 | 221 | -$2.12 | 245 | -$2.46 |  | -$8.70 | -$13.25 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 283 | 259 | -$1.07 | 245 | -$0.97 |  | -$11.10 | -$7.17 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 283 | 216 | -$4.99 | 245 | -$5.13 |  | -$23.70 | -$27.19 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 283 | 242 | -$2.72 | 245 | -$2.37 |  | -$13.67 | -$15.93 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 283 | 260 | -$1.97 | 245 | -$2.35 |  | -$16.85 | -$11.50 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 283 | 187 | -$1.72 | 245 | -$0.85 |  | -$6.65 | -$8.01 |
| SL 15m, 5 min left, fav 90-97c, no stop | 304 | 294 | +$10.57 | 279 | +$10.39 |  | +$44.45 | +$51.39 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 302 | 214 | +$3.55 | 277 | +$2.67 |  | +$8.09 | +$14.00 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 302 | 255 | +$5.61 | 277 | +$5.16 |  | +$17.82 | +$27.48 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 302 | 287 | +$8.69 | 277 | +$8.19 |  | +$31.96 | +$41.53 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 302 | 239 | +$2.86 | 277 | +$2.73 |  | +$3.74 | +$11.40 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 302 | 274 | +$7.47 | 277 | +$6.90 |  | +$25.07 | +$34.92 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 302 | 287 | +$8.94 | 277 | +$8.06 |  | +$33.17 | +$42.82 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 302 | 214 | +$3.55 | 277 | +$2.67 |  | +$8.09 | +$14.00 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 9759 | 4756 | -$871.69 |
| rest: favorite 70-90c | 5264 | 3735 | -$280.03 |
| rest: 3c under model | 9545 | 4541 | -$904.46 |
| rest: 15m at best bid | 3340 | 1669 | -$175.73 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 40975 | $198542.60 | -$15432.60 | 170450 | 102c |
| pair bot: bid and 2c under | 68274 | $338170.50 | -$25920.50 | 295580 | 103c |
| pair bot: tight balance | 33750 | $170294.30 | -$12344.30 | 149830 | 104c |
| pair bot: all window, no balancing | 214683 | $926313.70 | -$87083.70 | 813580 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 22 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$12.07 | 322 | +$9.57 | 334 | +$2.50 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$11.42 | 242 | +$8.33 | 219 | +$3.10 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$11.20 | 320 | +$9.06 | 333 | +$2.14 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$11.19 | 320 | +$9.38 | 333 | +$1.82 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$10.39 | 139 | +$3.08 | 140 | +$7.31 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$9.41 | 320 | +$3.96 | 333 | +$5.44 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.53 | 320 | +$5.93 | 333 | +$2.60 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$8.36 | 320 | +$3.11 | 333 | +$5.25 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$8.19 | 138 | +$2.62 | 139 | +$5.58 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$8.06 | 138 | +$2.49 | 139 | +$5.57 | holding up |
| 15m fade, 1 min left | +$7.27 | 46 | -$27.05 | 37 | +$34.32 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$6.90 | 138 | +$3.10 | 139 | +$3.80 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$5.62 | 320 | +$1.30 | 333 | +$4.32 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$5.62 | 320 | +$1.30 | 333 | +$4.32 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$5.16 | 138 | +$2.10 | 139 | +$3.06 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$5.13 | 389 | +$1.03 | 342 | +$4.09 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.35 | 387 | +$1.30 | 340 | +$3.06 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.95 | 43 | +$3.09 | 45 | +$0.87 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.44 | 387 | +$3.40 | 340 | +$0.04 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.01 | 387 | +$1.50 | 340 | +$1.51 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$2.82 | 387 | -$0.01 | 340 | +$2.83 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.73 | 138 | +$2.25 | 139 | +$0.48 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.67 | 138 | +$0.54 | 139 | +$2.14 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.67 | 138 | +$0.54 | 139 | +$2.14 | holding up |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| JUMP, hold to end [No] | +$0.12 | 647 | +$0.33 | 660 | -$0.21 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.48 | 387 | +$1.24 | 340 | -$1.72 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.85 | 118 | -$0.17 | 127 | -$0.68 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.85 | 118 | -$0.17 | 127 | -$0.68 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.97 | 118 | -$1.03 | 127 | +$0.06 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$1.41 | 69 | +$0.27 | 71 | -$1.68 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.45 | 52 | -$1.21 | 38 | -$0.24 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$1.83 | 35 | +$1.31 | 37 | -$3.14 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$1.97 | 387 | +$1.84 | 340 | -$3.81 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$1.97 | 387 | +$1.84 | 340 | -$3.81 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.35 | 118 | -$2.30 | 127 | -$0.04 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.37 | 118 | -$2.16 | 127 | -$0.21 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.46 | 118 | -$1.39 | 127 | -$1.07 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.29 | 118 | -$3.29 | 127 | +$0.00 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.07 | 106 | -$3.65 | 99 | -$0.41 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.13 | 118 | -$1.90 | 127 | -$3.23 | losing |
| near close underdog 5m | -$9.59 | 6 | -$6.40 | 3 | -$3.20 | unproven: under 30 trades |
| 15m momentum, 11 min left | -$11.85 | 531 | -$8.52 | 523 | -$3.33 | losing |
| JUMP, sell +50% / -50% [No] | -$15.58 | 644 | -$4.03 | 657 | -$11.55 | losing |
| stream copy: lock at 92%+ | -$18.51 | 2089 | -$21.79 | 2116 | +$3.29 | losing |
| JUMP, sell when bid beats model [No] | -$19.33 | 644 | -$8.45 | 657 | -$10.89 | losing |
| 5m underdog, 2 min left, 25-40c | -$21.72 | 130 | -$0.99 | 118 | -$20.73 | losing |
| stream copy: 92%+ or call at 1:00 | -$28.46 | 2443 | -$30.77 | 2494 | +$2.31 | losing |
| JUMP, sell when bid beats model [Up] | -$34.24 | 600 | -$29.83 | 668 | -$4.41 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$34.79 | 103 | -$24.06 | 92 | -$10.74 | losing |
| JUMP, sell when bid beats model [Both] | -$40.93 | 1112 | -$27.15 | 1202 | -$13.78 | losing |
| JUMP, sell +50% / -50% [Up] | -$49.02 | 600 | -$30.67 | 668 | -$18.35 | losing |
| JUMP, sell +50% / -50% [Both] | -$50.33 | 1112 | -$23.88 | 1202 | -$26.46 | losing |
| JUMP, hold to end [Both] | -$62.61 | 1118 | -$29.80 | 1208 | -$32.81 | losing |
| JUMP, hold to end [Up] | -$64.35 | 604 | -$43.91 | 672 | -$20.44 | losing |
| JUMP any second, sell when bid beats model [No] | -$114.90 | 1627 | -$53.94 | 1593 | -$60.96 | losing |
| JUMP any second, sell when bid beats model [Up] | -$137.36 | 1630 | -$86.37 | 1651 | -$51.00 | losing |
| JUMP any second, sell when bid beats model [Both] | -$154.77 | 2337 | -$90.83 | 2377 | -$63.94 | losing |
| 5m buy the 15c dip, sell +10% | -$797.03 | 1933 | -$350.99 | 1985 | -$446.04 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 929 | 607 | +$19.49 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 691 | 454 | -$7.81 | -$29.53 | -$7.91 |
| COMBO + pause underdog 1h after 6 losses | simple | 917 | 603 | +$18.91 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 683 | 454 | -$1.82 | -$30.08 | -$1.93 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 854 | 593 | +$43.09 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 640 | 447 | +$19.96 | -$14.90 | -$1.62 |
