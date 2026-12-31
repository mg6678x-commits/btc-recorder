# Paper results

Updated 2026-12-31 17:14 UTC. 6743 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 169 | 155 | -$0.88 | 141 | -$1.28 |  | -$2.95 | -$4.74 |
| 15m, 3 min left, 90-95c, BTC $50+ | 112 | 103 | -$0.49 | 91 | -$1.33 |  | +$0.25 | -$2.97 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 98 | 88 | +$1.27 | 72 | -$1.83 |  | +$1.02 | +$3.89 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 312 | 213 | +$2.51 | 205 | -$4.07 |  | +$18.86 | +$17.75 |
| 5m underdog, 2 min left, 25-40c | 385 | 116 | -$5.76 | 251 | -$24.87 |  | -$24.19 | -$1.11 |
| 5m volatility gap 3 sigma, 4 min left | 113 | 105 | +$4.76 | 89 | +$2.95 |  | +$23.09 | +$25.81 |
| 15m momentum, 11 min left | 1256 | 774 | +$6.13 | 1064 | -$14.18 |  | +$5.25 | -$26.41 |
| 15m fade, 1 min left | 111 | 45 | +$3.43 | 83 | +$7.27 |  | -$36.40 | -$70.11 |
| 15m BTC-only model, 2 min left, 12c edge | 269 | 71 | -$1.83 | 195 | -$34.79 |  | +$12.71 | +$3.26 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 584 | 515 | +$17.34 | 466 | +$10.37 |  | +$68.59 | +$84.83 |
| 5m buy the 15c dip, sell +10% | 4617 | 3351 | -$503.41 | 3959 | -$800.91 |  | -$1440.45 | -$2177.19 |
| JUMP, sell when bid beats model [Up] | 1789 | 1232 | -$30.50 | 1280 | -$35.29 | -$103.86 | -$109.02 | -$129.92 |
| JUMP, sell when bid beats model [No] | 1777 | 1125 | +$5.10 | 1315 | -$17.04 | +$41.22 | +$17.25 | +$46.15 |
| JUMP, sell when bid beats model [Both] | 3095 | 2078 | -$21.80 | 2338 | -$39.94 | -$42.78 | -$64.89 | -$82.34 |
| JUMP, sell +50% / -50% [Up] | 1789 | 1285 | -$29.42 | 1280 | -$50.97 | -$103.86 | -$62.58 | -$112.85 |
| JUMP, sell +50% / -50% [No] | 1777 | 1298 | -$6.92 | 1315 | -$13.27 | +$15.09 | +$3.79 | -$4.20 |
| JUMP, sell +50% / -50% [Both] | 3095 | 2277 | -$23.54 | 2338 | -$50.24 | -$55.55 | -$14.13 | -$91.16 |
| JUMP, hold to end [Up] | 1798 | 1407 | -$61.41 | 1288 | -$65.94 | -$187.01 | -$234.41 | -$271.05 |
| JUMP, hold to end [No] | 1790 | 1434 | +$2.17 | 1321 | +$2.61 | +$54.67 | +$56.02 | +$12.73 |
| JUMP, hold to end [Both] | 3112 | 2498 | -$52.66 | 2350 | -$61.97 | -$129.41 | -$158.24 | -$249.16 |
| JUMP any second, sell when bid beats model [Up] | 3324 | 1822 | -$65.12 | 3308 | -$140.23 | -$65.17 | -$149.73 | -$235.42 |
| JUMP any second, sell when bid beats model [No] | 3277 | 1534 | -$32.25 | 3255 | -$109.83 | -$25.55 | -$72.97 | -$58.09 |
| JUMP any second, sell when bid beats model [Both] | 4781 | 2633 | -$61.87 | 4761 | -$151.82 | -$44.11 | -$204.26 | -$215.50 |
| stream copy: lock at 92%+ | 4271 | 3956 | -$12.26 | 4246 | -$18.89 |  | -$65.33 | -$58.35 |
| stream copy: 92%+ or call at 1:00 | 5030 | 4491 | -$32.04 | 4984 | -$28.11 |  | -$88.88 | -$137.58 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 918 | 863 | +$6.36 | 737 | +$5.68 |  | +$16.11 | +$28.80 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 913 | 641 | +$0.09 | 733 | -$2.24 |  | -$3.40 | +$1.37 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 913 | 748 | +$3.83 | 733 | -$0.45 |  | +$11.09 | +$15.43 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 913 | 852 | +$3.54 | 733 | +$3.38 |  | -$0.40 | +$14.03 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 913 | 770 | +$8.38 | 733 | +$3.41 |  | +$26.46 | +$37.76 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 913 | 825 | +$8.15 | 733 | +$2.63 |  | +$20.81 | +$36.86 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 913 | 857 | +$5.83 | 733 | +$4.91 |  | +$12.09 | +$26.08 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 913 | 641 | +$0.06 | 733 | -$2.24 |  | -$3.57 | +$1.21 |
| SL 5m, 3 min left, fav 90-97c, no stop | 756 | 715 | +$12.34 | 662 | +$11.36 |  | +$49.01 | +$57.96 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 751 | 530 | +$5.65 | 659 | +$4.86 |  | +$16.37 | +$22.81 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 751 | 625 | +$10.83 | 659 | +$7.63 |  | +$34.22 | +$49.34 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 751 | 704 | +$10.34 | 659 | +$10.67 |  | +$39.73 | +$48.13 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 751 | 615 | +$11.13 | 659 | +$8.95 |  | +$39.20 | +$51.36 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 751 | 670 | +$9.91 | 659 | +$8.37 |  | +$32.53 | +$46.17 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 751 | 708 | +$11.77 | 659 | +$10.57 |  | +$44.68 | +$54.96 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 751 | 530 | +$5.65 | 659 | +$4.86 |  | +$16.37 | +$22.81 |
| SL 15m, 3 min left, fav 90-97c, no stop | 286 | 264 | -$3.02 | 247 | -$3.12 |  | -$21.20 | -$16.63 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 285 | 189 | -$1.54 | 247 | -$0.68 |  | -$5.79 | -$7.15 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 285 | 223 | -$1.95 | 247 | -$2.29 |  | -$7.84 | -$12.39 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 285 | 261 | -$0.90 | 247 | -$0.80 |  | -$10.23 | -$6.30 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 285 | 218 | -$4.82 | 247 | -$4.96 |  | -$22.84 | -$26.33 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 285 | 244 | -$2.55 | 247 | -$2.21 |  | -$12.81 | -$15.07 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 285 | 262 | -$1.80 | 247 | -$2.18 |  | -$15.98 | -$10.64 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 285 | 189 | -$1.54 | 247 | -$0.68 |  | -$5.79 | -$7.15 |
| SL 15m, 5 min left, fav 90-97c, no stop | 307 | 297 | +$10.82 | 281 | +$10.52 |  | +$45.67 | +$52.61 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 305 | 217 | +$3.80 | 279 | +$2.80 |  | +$9.23 | +$15.23 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 305 | 258 | +$5.85 | 279 | +$5.29 |  | +$18.96 | +$28.70 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 305 | 290 | +$8.93 | 279 | +$8.32 |  | +$33.18 | +$42.75 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 305 | 242 | +$3.11 | 279 | +$2.86 |  | +$4.88 | +$12.63 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 305 | 277 | +$7.72 | 279 | +$7.03 |  | +$26.29 | +$36.15 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 305 | 290 | +$9.19 | 279 | +$8.19 |  | +$34.39 | +$44.04 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 305 | 217 | +$3.80 | 279 | +$2.80 |  | +$9.23 | +$15.23 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 9851 | 4800 | -$862.34 |
| rest: favorite 70-90c | 5313 | 3766 | -$287.91 |
| rest: 3c under model | 9636 | 4584 | -$901.21 |
| rest: 15m at best bid | 3372 | 1685 | -$175.09 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 41368 | $200475.70 | -$15615.70 | 172100 | 102c |
| pair bot: bid and 2c under | 68907 | $341339.70 | -$26209.70 | 298320 | 103c |
| pair bot: tight balance | 34070 | $171949.20 | -$12479.20 | 151260 | 104c |
| pair bot: all window, no balancing | 216694 | $935015.70 | -$87695.70 | 821210 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 22 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$11.36 | 324 | +$9.73 | 338 | +$1.62 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$10.67 | 322 | +$9.54 | 337 | +$1.13 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$10.57 | 322 | +$9.22 | 337 | +$1.35 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$10.52 | 141 | +$2.12 | 140 | +$8.40 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$10.37 | 245 | +$8.69 | 221 | +$1.68 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$8.95 | 322 | +$4.13 | 337 | +$4.82 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.37 | 322 | +$6.09 | 337 | +$2.28 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$8.32 | 140 | +$2.15 | 139 | +$6.17 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$8.19 | 140 | +$1.66 | 139 | +$6.53 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$7.63 | 322 | +$3.27 | 337 | +$4.36 | holding up |
| 15m fade, 1 min left | +$7.27 | 47 | -$27.04 | 36 | +$34.30 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$7.03 | 140 | +$2.59 | 139 | +$4.44 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$5.68 | 394 | +$0.35 | 343 | +$5.34 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$5.29 | 140 | +$1.85 | 139 | +$3.44 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.91 | 392 | +$0.61 | 341 | +$4.30 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$4.86 | 322 | +$1.47 | 337 | +$3.39 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$4.86 | 322 | +$1.47 | 337 | +$3.39 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.41 | 392 | +$2.20 | 341 | +$1.21 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$3.38 | 392 | -$0.69 | 341 | +$4.07 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$2.95 | 43 | +$3.09 | 46 | -$0.14 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.86 | 140 | +$2.01 | 139 | +$0.86 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.80 | 140 | +$0.47 | 139 | +$2.34 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.80 | 140 | +$0.47 | 139 | +$2.34 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.63 | 392 | +$0.90 | 341 | +$1.74 | holding up |
| JUMP, hold to end [No] | +$2.61 | 653 | +$1.05 | 668 | +$1.57 | holding up |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.45 | 392 | +$0.13 | 341 | -$0.58 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.68 | 121 | -$0.18 | 126 | -$0.50 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.68 | 121 | -$0.18 | 126 | -$0.50 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.80 | 121 | -$0.87 | 126 | +$0.07 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$1.28 | 70 | +$0.33 | 71 | -$1.61 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.33 | 53 | -$1.15 | 38 | -$0.17 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$1.83 | 35 | +$1.31 | 37 | -$3.14 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.18 | 121 | -$2.15 | 126 | -$0.03 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.21 | 121 | -$2.00 | 126 | -$0.21 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$2.24 | 392 | +$1.18 | 341 | -$3.41 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$2.24 | 392 | +$1.18 | 341 | -$3.41 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.29 | 121 | -$1.23 | 126 | -$1.06 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.12 | 121 | -$3.13 | 126 | +$0.01 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.07 | 106 | -$3.65 | 99 | -$0.41 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$4.96 | 121 | -$1.74 | 126 | -$3.22 | losing |
| near close underdog 5m | -$9.59 | 6 | -$6.40 | 3 | -$3.20 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$13.27 | 650 | -$3.84 | 665 | -$9.43 | losing |
| 15m momentum, 11 min left | -$14.18 | 535 | -$7.43 | 529 | -$6.75 | losing |
| JUMP, sell when bid beats model [No] | -$17.04 | 650 | -$8.33 | 665 | -$8.72 | losing |
| stream copy: lock at 92%+ | -$18.89 | 2111 | -$21.25 | 2135 | +$2.36 | losing |
| 5m underdog, 2 min left, 25-40c | -$24.87 | 131 | -$2.04 | 120 | -$22.83 | losing |
| stream copy: 92%+ or call at 1:00 | -$28.11 | 2469 | -$30.39 | 2515 | +$2.28 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$34.79 | 104 | -$25.09 | 91 | -$9.70 | losing |
| JUMP, sell when bid beats model [Up] | -$35.29 | 606 | -$28.33 | 674 | -$6.96 | losing |
| JUMP, sell when bid beats model [Both] | -$39.94 | 1124 | -$25.53 | 1214 | -$14.41 | losing |
| JUMP, sell +50% / -50% [Both] | -$50.24 | 1124 | -$22.28 | 1214 | -$27.96 | losing |
| JUMP, sell +50% / -50% [Up] | -$50.97 | 606 | -$29.26 | 674 | -$21.72 | losing |
| JUMP, hold to end [Both] | -$61.97 | 1130 | -$27.59 | 1220 | -$34.39 | losing |
| JUMP, hold to end [Up] | -$65.94 | 610 | -$42.41 | 678 | -$23.53 | losing |
| JUMP any second, sell when bid beats model [No] | -$109.83 | 1639 | -$51.97 | 1616 | -$57.86 | losing |
| JUMP any second, sell when bid beats model [Up] | -$140.23 | 1649 | -$84.93 | 1659 | -$55.30 | losing |
| JUMP any second, sell when bid beats model [Both] | -$151.82 | 2360 | -$89.83 | 2401 | -$61.99 | losing |
| 5m buy the 15c dip, sell +10% | -$800.91 | 1952 | -$346.94 | 2007 | -$453.96 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 939 | 611 | +$15.61 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 699 | 457 | -$12.01 | -$33.63 | -$12.01 |
| COMBO + pause underdog 1h after 6 losses | simple | 926 | 606 | +$13.66 | -$22.14 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 691 | 457 | -$6.03 | -$34.18 | -$6.03 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 864 | 597 | +$39.21 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 648 | 450 | +$15.76 | -$17.07 | -$1.62 |
