# Paper results

Updated 2026-12-30 12:59 UTC. 6291 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 159 | 145 | -$1.73 | 134 | -$1.96 |  | -$6.63 | -$8.98 |
| 15m, 3 min left, 90-95c, BTC $50+ | 107 | 98 | -$0.95 | 87 | -$1.73 |  | -$1.50 | -$5.25 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 92 | 83 | +$1.71 | 69 | -$0.99 |  | +$3.56 | +$6.22 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 296 | 200 | -$0.41 | 198 | -$6.10 |  | +$13.02 | +$4.44 |
| 5m underdog, 2 min left, 25-40c | 365 | 111 | -$0.18 | 239 | -$15.02 |  | -$15.85 | +$8.24 |
| 5m volatility gap 3 sigma, 4 min left | 104 | 97 | +$4.73 | 82 | +$3.01 |  | +$24.61 | +$25.88 |
| 15m momentum, 11 min left | 1173 | 719 | +$2.59 | 992 | -$19.77 |  | -$4.01 | -$41.85 |
| 15m fade, 1 min left | 108 | 43 | +$2.73 | 81 | +$5.72 |  | -$36.08 | -$69.79 |
| 15m BTC-only model, 2 min left, 12c edge | 260 | 71 | +$7.33 | 189 | -$28.44 |  | +$22.89 | +$13.44 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 542 | 478 | +$16.60 | 435 | +$9.63 |  | +$66.99 | +$81.83 |
| 5m buy the 15c dip, sell +10% | 4310 | 3124 | -$479.86 | 3690 | -$737.82 |  | -$1373.09 | -$2071.21 |
| JUMP, sell when bid beats model [Up] | 1673 | 1155 | -$24.39 | 1195 | -$30.12 | -$80.99 | -$83.77 | -$104.30 |
| JUMP, sell when bid beats model [No] | 1655 | 1042 | -$3.08 | 1229 | -$20.72 | +$20.33 | +$1.84 | +$14.76 |
| JUMP, sell when bid beats model [Both] | 2890 | 1941 | -$22.67 | 2180 | -$37.41 | -$41.53 | -$63.34 | -$84.20 |
| JUMP, sell +50% / -50% [Up] | 1673 | 1202 | -$24.62 | 1195 | -$43.71 | -$88.53 | -$43.09 | -$89.12 |
| JUMP, sell +50% / -50% [No] | 1655 | 1205 | -$12.62 | 1229 | -$15.55 | -$4.04 | -$14.84 | -$31.57 |
| JUMP, sell +50% / -50% [Both] | 2890 | 2125 | -$24.40 | 2180 | -$43.36 | -$61.69 | -$5.74 | -$91.45 |
| JUMP, hold to end [Up] | 1681 | 1319 | -$50.84 | 1202 | -$54.25 | -$158.26 | -$196.46 | -$219.53 |
| JUMP, hold to end [No] | 1665 | 1329 | -$7.05 | 1234 | -$4.22 | +$34.65 | +$33.69 | -$31.01 |
| JUMP, hold to end [Both] | 2904 | 2333 | -$48.89 | 2190 | -$54.58 | -$114.38 | -$130.75 | -$227.54 |
| JUMP any second, sell when bid beats model [Up] | 3106 | 1709 | -$51.37 | 3092 | -$120.12 | -$55.71 | -$118.50 | -$185.09 |
| JUMP any second, sell when bid beats model [No] | 3052 | 1412 | -$44.25 | 3033 | -$114.60 | -$40.37 | -$93.26 | -$99.28 |
| JUMP any second, sell when bid beats model [Both] | 4456 | 2447 | -$59.57 | 4439 | -$143.55 | -$48.48 | -$194.26 | -$207.19 |
| stream copy: lock at 92%+ | 3978 | 3685 | -$10.18 | 3953 | -$15.81 |  | -$45.30 | -$47.19 |
| stream copy: 92%+ or call at 1:00 | 4692 | 4186 | -$35.23 | 4646 | -$32.59 |  | -$100.37 | -$154.49 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 861 | 808 | +$4.36 | 692 | +$3.41 |  | +$7.61 | +$18.94 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 856 | 603 | +$0.87 | 688 | -$1.45 |  | -$0.88 | +$4.69 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 856 | 701 | +$3.63 | 688 | -$0.98 |  | +$12.99 | +$14.94 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 856 | 798 | +$2.48 | 688 | +$1.73 |  | -$5.74 | +$8.92 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 856 | 722 | +$7.73 | 688 | +$2.62 |  | +$26.57 | +$35.00 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 856 | 774 | +$7.89 | 688 | +$3.01 |  | +$21.26 | +$35.86 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 856 | 802 | +$3.83 | 688 | +$2.63 |  | +$3.59 | +$16.22 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 856 | 603 | +$0.84 | 688 | -$1.45 |  | -$1.04 | +$4.53 |
| SL 5m, 3 min left, fav 90-97c, no stop | 706 | 670 | +$14.21 | 617 | +$13.69 |  | +$58.81 | +$67.74 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 701 | 497 | +$5.67 | 614 | +$5.34 |  | +$16.78 | +$23.87 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 701 | 586 | +$10.98 | 614 | +$8.19 |  | +$35.51 | +$50.62 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 701 | 660 | +$12.53 | 614 | +$13.42 |  | +$52.00 | +$59.67 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 701 | 575 | +$10.87 | 614 | +$9.49 |  | +$39.37 | +$50.77 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 701 | 628 | +$11.37 | 614 | +$10.59 |  | +$39.23 | +$53.87 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 701 | 663 | +$13.40 | 614 | +$12.76 |  | +$53.34 | +$63.62 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 701 | 497 | +$5.67 | 614 | +$5.34 |  | +$16.78 | +$23.87 |
| SL 15m, 3 min left, fav 90-97c, no stop | 267 | 245 | -$4.32 | 231 | -$4.24 |  | -$27.25 | -$23.15 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 266 | 175 | -$1.49 | 231 | -$0.78 |  | -$6.21 | -$6.83 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 266 | 207 | -$2.17 | 231 | -$2.86 |  | -$9.51 | -$13.50 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 266 | 242 | -$2.20 | 231 | -$1.92 |  | -$16.27 | -$12.83 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 266 | 202 | -$5.20 | 231 | -$5.37 |  | -$24.55 | -$28.19 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 266 | 226 | -$3.53 | 231 | -$2.99 |  | -$16.44 | -$19.91 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 266 | 243 | -$3.10 | 231 | -$3.30 |  | -$22.02 | -$17.16 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 266 | 175 | -$1.49 | 231 | -$0.78 |  | -$6.21 | -$6.83 |
| SL 15m, 5 min left, fav 90-97c, no stop | 293 | 284 | +$10.93 | 269 | +$9.78 |  | +$46.92 | +$53.24 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 291 | 206 | +$3.40 | 267 | +$2.41 |  | +$8.35 | +$13.43 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 291 | 247 | +$5.83 | 267 | +$5.20 |  | +$19.36 | +$28.75 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 291 | 277 | +$8.81 | 267 | +$7.58 |  | +$33.33 | +$42.22 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 291 | 231 | +$2.96 | 267 | +$2.68 |  | +$4.81 | +$12.08 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 291 | 264 | +$7.18 | 267 | +$6.29 |  | +$24.35 | +$33.53 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 291 | 277 | +$9.05 | 267 | +$7.45 |  | +$34.43 | +$43.40 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 291 | 206 | +$3.40 | 267 | +$2.41 |  | +$8.35 | +$13.43 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 9190 | 4478 | -$801.96 |
| rest: favorite 70-90c | 4957 | 3518 | -$262.56 |
| rest: 3c under model | 8989 | 4276 | -$831.94 |
| rest: 15m at best bid | 3146 | 1572 | -$161.47 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 38637 | $187193.10 | -$14413.10 | 160820 | 101c |
| pair bot: bid and 2c under | 64352 | $318595.90 | -$24215.90 | 278680 | 103c |
| pair bot: tight balance | 31806 | $160497.50 | -$11507.50 | 141230 | 104c |
| pair bot: all window, no balancing | 202161 | $872042.80 | -$81012.80 | 766970 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 20 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$13.69 | 310 | +$8.65 | 307 | +$5.03 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$13.42 | 308 | +$8.46 | 306 | +$4.96 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$12.76 | 308 | +$8.14 | 306 | +$4.62 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$10.59 | 308 | +$5.33 | 306 | +$5.26 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$9.78 | 132 | +$2.61 | 137 | +$7.17 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$9.63 | 235 | +$8.13 | 200 | +$1.51 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$9.49 | 308 | +$3.33 | 306 | +$6.16 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$8.19 | 308 | +$2.51 | 306 | +$5.68 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.58 | 131 | +$2.15 | 136 | +$5.43 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.45 | 131 | +$2.02 | 136 | +$5.43 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$6.29 | 131 | +$2.64 | 136 | +$3.66 | holding up |
| 15m fade, 1 min left | +$5.72 | 43 | -$27.09 | 38 | +$32.81 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$5.34 | 308 | +$0.90 | 306 | +$4.44 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$5.34 | 308 | +$0.90 | 306 | +$4.44 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$5.20 | 131 | +$1.94 | 136 | +$3.26 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$3.41 | 369 | +$0.18 | 323 | +$3.22 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.01 | 368 | +$1.18 | 320 | +$1.83 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.01 | 40 | +$3.76 | 42 | -$0.75 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.68 | 131 | +$2.11 | 136 | +$0.58 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.63 | 368 | +$0.52 | 320 | +$2.12 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$2.62 | 368 | +$3.07 | 320 | -$0.45 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.41 | 131 | +$0.27 | 136 | +$2.14 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.41 | 131 | +$0.27 | 136 | +$2.14 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$1.73 | 368 | -$0.78 | 320 | +$2.51 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.78 | 112 | -$0.51 | 119 | -$0.26 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.78 | 112 | -$0.51 | 119 | -$0.26 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.98 | 368 | +$0.58 | 320 | -$1.55 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.99 | 34 | +$1.19 | 35 | -$2.19 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$1.45 | 368 | +$1.11 | 320 | -$2.56 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$1.45 | 368 | +$1.11 | 320 | -$2.56 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.73 | 49 | -$1.55 | 38 | -$0.18 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$1.92 | 112 | -$0.58 | 119 | -$1.34 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$1.96 | 66 | -$0.07 | 68 | -$1.89 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.86 | 112 | -$1.51 | 119 | -$1.35 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.99 | 112 | -$2.21 | 119 | -$0.78 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$3.30 | 112 | -$1.79 | 119 | -$1.51 | losing |
| JUMP, hold to end [No] | -$4.22 | 609 | +$1.08 | 625 | -$5.30 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$4.24 | 112 | -$2.78 | 119 | -$1.47 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.37 | 112 | -$1.93 | 119 | -$3.44 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$6.10 | 100 | -$4.62 | 98 | -$1.48 | losing |
| near close underdog 5m | -$9.59 | 6 | -$6.40 | 3 | -$3.20 | unproven: under 30 trades |
| 5m underdog, 2 min left, 25-40c | -$15.02 | 116 | -$3.18 | 123 | -$11.85 | losing |
| JUMP, sell +50% / -50% [No] | -$15.55 | 607 | +$0.18 | 622 | -$15.73 | losing |
| stream copy: lock at 92%+ | -$15.81 | 1976 | -$22.24 | 1977 | +$6.43 | losing |
| 15m momentum, 11 min left | -$19.77 | 498 | -$4.14 | 494 | -$15.63 | losing |
| JUMP, sell when bid beats model [No] | -$20.72 | 607 | -$2.28 | 622 | -$18.43 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$28.44 | 97 | -$27.18 | 92 | -$1.27 | losing |
| JUMP, sell when bid beats model [Up] | -$30.12 | 577 | -$29.96 | 618 | -$0.15 | losing |
| stream copy: 92%+ or call at 1:00 | -$32.59 | 2310 | -$36.85 | 2336 | +$4.26 | losing |
| JUMP, sell when bid beats model [Both] | -$37.41 | 1057 | -$22.14 | 1123 | -$15.27 | losing |
| JUMP, sell +50% / -50% [Both] | -$43.36 | 1057 | -$19.34 | 1123 | -$24.02 | losing |
| JUMP, sell +50% / -50% [Up] | -$43.71 | 577 | -$30.37 | 618 | -$13.35 | losing |
| JUMP, hold to end [Up] | -$54.25 | 581 | -$41.07 | 621 | -$13.18 | losing |
| JUMP, hold to end [Both] | -$54.58 | 1062 | -$25.05 | 1128 | -$29.53 | losing |
| JUMP any second, sell when bid beats model [No] | -$114.60 | 1537 | -$46.31 | 1496 | -$68.29 | losing |
| JUMP any second, sell when bid beats model [Up] | -$120.12 | 1540 | -$85.35 | 1552 | -$34.77 | losing |
| JUMP any second, sell when bid beats model [Both] | -$143.55 | 2207 | -$84.94 | 2232 | -$58.61 | losing |
| 5m buy the 15c dip, sell +10% | -$737.82 | 1830 | -$333.18 | 1860 | -$404.64 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 877 | 569 | +$20.45 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 656 | 429 | -$2.90 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 865 | 565 | +$19.87 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 648 | 429 | +$3.08 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 807 | 556 | +$42.42 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 608 | 422 | +$21.71 | -$14.90 | -$1.62 |
