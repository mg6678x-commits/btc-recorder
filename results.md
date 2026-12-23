# Paper results

Updated 2026-12-23 12:01 UTC. 3589 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 10 | 0 | -$10.20 | 7 | -$7.46 |  | -$10.20 | -$10.20 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 89 | 83 | +$1.01 | 73 | +$0.61 |  | +$5.18 | +$4.52 |
| 15m, 3 min left, 90-95c, BTC $50+ | 68 | 62 | -$0.84 | 53 | -$1.15 |  | +$0.81 | -$4.55 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 54 | 51 | +$3.57 | 38 | +$1.81 |  | +$15.65 | +$16.26 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 182 | 120 | -$4.31 | 122 | -$8.11 |  | -$22.83 | -$24.25 |
| 5m underdog, 2 min left, 25-40c | 216 | 66 | +$7.79 | 137 | -$4.34 |  | +$6.75 | +$35.39 |
| 5m volatility gap 3 sigma, 4 min left | 57 | 54 | +$3.30 | 44 | +$3.13 |  | +$16.53 | +$19.00 |
| 15m momentum, 11 min left | 681 | 421 | +$13.66 | 571 | -$3.19 |  | +$15.77 | +$33.26 |
| 15m fade, 1 min left | 69 | 30 | -$26.81 | 50 | -$28.85 |  | -$51.50 | -$76.28 |
| 15m BTC-only model, 2 min left, 12c edge | 151 | 41 | -$24.57 | 112 | -$30.19 |  | -$45.05 | -$61.42 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 331 | 297 | +$14.92 | 260 | +$9.83 |  | +$54.67 | +$73.18 |
| 5m buy the 15c dip, sell +10% | 2446 | 1786 | -$262.28 | 2083 | -$365.12 |  | -$744.38 | -$1121.39 |
| JUMP, sell when bid beats model [Up] | 924 | 617 | -$27.81 | 646 | -$29.58 | -$75.89 | -$87.63 | -$120.23 |
| JUMP, sell when bid beats model [No] | 963 | 610 | +$3.69 | 694 | -$10.78 | +$19.58 | +$19.03 | +$25.36 |
| JUMP, sell when bid beats model [Both] | 1626 | 1071 | -$24.35 | 1202 | -$29.35 | -$56.94 | -$90.27 | -$104.35 |
| JUMP, sell +50% / -50% [Up] | 924 | 651 | -$17.26 | 646 | -$30.07 | -$65.42 | -$26.98 | -$61.17 |
| JUMP, sell +50% / -50% [No] | 963 | 713 | +$6.77 | 694 | -$4.52 | +$20.06 | +$40.73 | +$38.19 |
| JUMP, sell +50% / -50% [Both] | 1626 | 1191 | -$7.05 | 1202 | -$24.61 | -$43.79 | +$24.28 | -$20.81 |
| JUMP, hold to end [Up] | 930 | 714 | -$44.20 | 651 | -$42.60 | -$131.29 | -$173.75 | -$205.47 |
| JUMP, hold to end [No] | 969 | 783 | +$6.68 | 697 | +$1.32 | +$43.10 | +$59.56 | +$28.73 |
| JUMP, hold to end [Both] | 1635 | 1312 | -$23.49 | 1209 | -$31.09 | -$69.33 | -$49.86 | -$103.58 |
| JUMP any second, sell when bid beats model [Up] | 1775 | 961 | -$38.46 | 1766 | -$76.81 | -$65.03 | -$85.48 | -$125.72 |
| JUMP any second, sell when bid beats model [No] | 1765 | 813 | -$16.50 | 1755 | -$60.46 | -$2.07 | -$52.68 | -$47.91 |
| JUMP any second, sell when bid beats model [Both] | 2539 | 1374 | -$45.77 | 2528 | -$90.88 | -$45.73 | -$141.66 | -$170.86 |
| stream copy: lock at 92%+ | 2277 | 2100 | -$15.35 | 2265 | -$19.32 |  | -$51.65 | -$71.90 |
| stream copy: 92%+ or call at 1:00 | 2669 | 2379 | -$25.94 | 2646 | -$28.79 |  | -$62.43 | -$110.49 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 522 | 488 | +$0.04 | 418 | -$0.09 |  | -$11.96 | -$2.20 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 520 | 373 | +$1.66 | 416 | +$1.96 |  | -$4.30 | +$4.21 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 520 | 431 | +$2.66 | 416 | +$0.57 |  | +$6.77 | +$10.77 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 520 | 483 | -$0.61 | 416 | -$1.04 |  | -$16.57 | -$5.90 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 520 | 448 | +$5.75 | 416 | +$2.68 |  | +$17.90 | +$25.77 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 520 | 469 | +$3.13 | 416 | +$1.41 |  | +$4.27 | +$13.60 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 520 | 486 | +$0.42 | 416 | +$0.17 |  | -$10.42 | -$0.28 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 520 | 373 | +$1.63 | 416 | +$1.96 |  | -$4.47 | +$4.05 |
| SL 5m, 3 min left, fav 90-97c, no stop | 407 | 389 | +$11.39 | 354 | +$11.04 |  | +$49.98 | +$55.07 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 403 | 283 | +$2.42 | 352 | +$2.07 |  | +$4.78 | +$9.77 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 403 | 334 | +$5.54 | 352 | +$4.49 |  | +$12.77 | +$24.40 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 403 | 382 | +$10.15 | 352 | +$10.93 |  | +$45.72 | +$49.37 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 403 | 325 | +$5.64 | 352 | +$5.19 |  | +$17.81 | +$25.08 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 403 | 361 | +$7.19 | 352 | +$8.04 |  | +$19.76 | +$32.47 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 403 | 384 | +$10.95 | 352 | +$10.52 |  | +$46.95 | +$52.77 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 403 | 283 | +$2.42 | 352 | +$2.07 |  | +$4.78 | +$9.77 |
| SL 15m, 3 min left, fav 90-97c, no stop | 149 | 137 | -$2.19 | 126 | -$2.75 |  | -$14.58 | -$11.62 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 149 | 103 | +$0.82 | 126 | +$0.05 |  | +$0.09 | +$1.32 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 149 | 120 | +$0.09 | 126 | -$1.11 |  | +$0.28 | -$0.91 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 149 | 137 | +$0.19 | 126 | -$0.49 |  | -$2.99 | +$0.19 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 149 | 117 | -$0.60 | 126 | -$1.56 |  | -$6.51 | -$5.52 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 149 | 128 | -$1.42 | 126 | -$2.02 |  | -$6.63 | -$7.91 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 149 | 137 | -$1.11 | 126 | -$1.77 |  | -$9.15 | -$6.19 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 149 | 103 | +$0.82 | 126 | +$0.05 |  | +$0.09 | +$1.32 |
| SL 15m, 5 min left, fav 90-97c, no stop | 169 | 161 | +$3.28 | 154 | +$2.96 |  | +$9.48 | +$15.03 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 168 | 118 | +$1.87 | 153 | +$0.71 |  | +$5.17 | +$7.62 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 168 | 140 | +$2.43 | 153 | +$2.04 |  | +$5.99 | +$12.40 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 168 | 158 | +$3.36 | 153 | +$2.98 |  | +$9.23 | +$15.30 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 168 | 134 | +$2.15 | 153 | +$1.85 |  | +$4.18 | +$9.22 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 168 | 152 | +$3.71 | 153 | +$3.01 |  | +$11.01 | +$16.68 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 168 | 158 | +$3.25 | 153 | +$2.49 |  | +$8.55 | +$14.71 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 168 | 118 | +$1.87 | 153 | +$0.71 |  | +$5.17 | +$7.62 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 5232 | 2547 | -$459.90 |
| rest: favorite 70-90c | 2887 | 2028 | -$178.91 |
| rest: 3c under model | 5122 | 2436 | -$459.24 |
| rest: 15m at best bid | 1796 | 897 | -$79.97 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 22192 | $107611.80 | -$8401.80 | 92700 | 101c |
| pair bot: bid and 2c under | 36933 | $182962.60 | -$14292.60 | 160050 | 103c |
| pair bot: tight balance | 18190 | $91881.50 | -$6761.50 | 80820 | 104c |
| pair bot: all window, no balancing | 116337 | $503039.90 | -$44779.90 | 444320 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 16 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$11.04 | 198 | +$2.97 | 156 | +$8.07 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$10.93 | 197 | +$2.60 | 155 | +$8.33 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$10.52 | 197 | +$2.41 | 155 | +$8.12 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$9.83 | 147 | +$5.09 | 113 | +$4.73 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.04 | 197 | +$1.14 | 155 | +$6.90 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$5.19 | 197 | +$1.66 | 155 | +$3.53 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$4.49 | 197 | +$1.17 | 155 | +$3.32 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.13 | 22 | +$1.60 | 22 | +$1.52 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$3.01 | 74 | +$0.64 | 79 | +$2.37 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$2.98 | 74 | -$0.49 | 79 | +$3.48 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$2.96 | 75 | -$0.03 | 79 | +$2.98 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$2.68 | 193 | +$3.18 | 223 | -$0.50 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.49 | 74 | -$0.62 | 79 | +$3.11 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$2.07 | 197 | +$0.80 | 155 | +$1.27 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$2.07 | 197 | +$0.80 | 155 | +$1.27 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$2.04 | 74 | -$0.28 | 79 | +$2.32 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.96 | 193 | +$1.39 | 223 | +$0.57 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.96 | 193 | +$1.39 | 223 | +$0.57 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.85 | 74 | +$0.07 | 79 | +$1.78 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.81 | 23 | -$0.29 | 15 | +$2.11 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$1.41 | 193 | +$2.39 | 223 | -$0.99 | watch: only one half is positive |
| JUMP, hold to end [No] | +$1.32 | 333 | -$1.39 | 364 | +$2.71 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.71 | 74 | +$0.06 | 79 | +$0.64 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.71 | 74 | +$0.06 | 79 | +$0.64 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.61 | 36 | +$2.99 | 37 | -$2.38 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.57 | 193 | +$0.75 | 223 | -$0.18 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.17 | 193 | -$0.32 | 223 | +$0.49 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.05 | 55 | +$0.56 | 71 | -$0.51 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.05 | 55 | +$0.56 | 71 | -$0.51 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | -$0.09 | 193 | -$0.67 | 225 | +$0.58 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.49 | 55 | +$0.24 | 71 | -$0.73 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$1.04 | 193 | -$0.04 | 223 | -$0.99 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$1.11 | 55 | -$0.60 | 71 | -$0.51 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.15 | 30 | +$2.41 | 23 | -$3.57 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.56 | 55 | -$1.06 | 71 | -$0.50 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.77 | 55 | -$0.00 | 71 | -$1.76 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.02 | 55 | -$0.75 | 71 | -$1.27 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.75 | 55 | -$0.19 | 71 | -$2.56 | losing |
| 15m momentum, 11 min left | -$3.19 | 286 | -$5.48 | 285 | +$2.29 | losing |
| 5m underdog, 2 min left, 25-40c | -$4.34 | 72 | +$4.10 | 65 | -$8.43 | losing |
| JUMP, sell +50% / -50% [No] | -$4.52 | 332 | -$8.54 | 362 | +$4.02 | losing |
| near close underdog 5m | -$7.46 | 4 | -$4.27 | 3 | -$3.20 | unproven: under 30 trades |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$8.11 | 57 | -$3.74 | 65 | -$4.37 | losing |
| JUMP, sell when bid beats model [No] | -$10.78 | 332 | -$3.81 | 362 | -$6.97 | losing |
| stream copy: lock at 92%+ | -$19.32 | 1157 | -$13.77 | 1108 | -$5.56 | losing |
| JUMP, sell +50% / -50% [Both] | -$24.61 | 584 | -$26.20 | 618 | +$1.59 | losing |
| stream copy: 92%+ or call at 1:00 | -$28.79 | 1331 | -$15.47 | 1315 | -$13.32 | losing |
| 15m fade, 1 min left | -$28.85 | 21 | -$14.10 | 29 | -$14.75 | losing |
| JUMP, sell when bid beats model [Both] | -$29.35 | 584 | -$20.36 | 618 | -$8.99 | losing |
| JUMP, sell when bid beats model [Up] | -$29.58 | 326 | -$24.35 | 320 | -$5.23 | losing |
| JUMP, sell +50% / -50% [Up] | -$30.07 | 326 | -$24.06 | 320 | -$6.01 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$30.19 | 51 | -$22.28 | 61 | -$7.92 | losing |
| JUMP, hold to end [Both] | -$31.09 | 585 | -$20.64 | 624 | -$10.44 | losing |
| JUMP, hold to end [Up] | -$42.60 | 326 | -$26.23 | 325 | -$16.37 | losing |
| JUMP any second, sell when bid beats model [No] | -$60.46 | 886 | -$23.19 | 869 | -$37.27 | losing |
| JUMP any second, sell when bid beats model [Up] | -$76.81 | 889 | -$48.42 | 877 | -$28.38 | losing |
| JUMP any second, sell when bid beats model [Both] | -$90.88 | 1266 | -$48.39 | 1262 | -$42.49 | losing |
| 5m buy the 15c dip, sell +10% | -$365.12 | 1040 | -$203.32 | 1043 | -$161.80 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 529 | 352 | +$25.86 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 389 | 261 | +$6.79 | -$18.76 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 520 | 349 | +$24.52 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 382 | 261 | +$11.72 | -$17.71 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 481 | 344 | +$43.81 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 355 | 256 | +$24.94 | -$12.52 | -$1.62 |
