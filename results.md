# Paper results

Updated 2026-12-30 23:05 UTC. 6453 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 161 | 147 | -$1.53 | 135 | -$1.85 |  | -$6.12 | -$7.95 |
| 15m, 3 min left, 90-95c, BTC $50+ | 108 | 99 | -$0.84 | 88 | -$1.63 |  | -$1.28 | -$4.70 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 92 | 83 | +$1.71 | 69 | -$0.99 |  | +$3.56 | +$6.22 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 296 | 200 | -$0.41 | 198 | -$6.10 |  | +$13.02 | +$4.44 |
| 5m underdog, 2 min left, 25-40c | 372 | 114 | +$1.61 | 242 | -$15.40 |  | -$12.77 | +$11.33 |
| 5m volatility gap 3 sigma, 4 min left | 107 | 100 | +$5.22 | 85 | +$3.62 |  | +$25.49 | +$28.08 |
| 15m momentum, 11 min left | 1208 | 739 | +$2.22 | 1022 | -$19.98 |  | -$5.99 | -$48.56 |
| 15m fade, 1 min left | 111 | 45 | +$3.43 | 83 | +$7.27 |  | -$36.40 | -$70.11 |
| 15m BTC-only model, 2 min left, 12c edge | 263 | 71 | +$4.27 | 191 | -$30.58 |  | +$18.81 | +$9.36 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 555 | 490 | +$17.64 | 446 | +$11.44 |  | +$70.51 | +$86.79 |
| 5m buy the 15c dip, sell +10% | 4417 | 3208 | -$485.72 | 3781 | -$759.36 |  | -$1384.07 | -$2102.27 |
| JUMP, sell when bid beats model [Up] | 1708 | 1175 | -$30.18 | 1219 | -$33.36 | -$98.76 | -$97.38 | -$123.67 |
| JUMP, sell when bid beats model [No] | 1701 | 1069 | -$1.32 | 1261 | -$21.01 | +$27.34 | +$2.52 | +$17.68 |
| JUMP, sell when bid beats model [Both] | 2957 | 1980 | -$26.43 | 2234 | -$39.99 | -$45.41 | -$75.72 | -$101.24 |
| JUMP, sell +50% / -50% [Up] | 1708 | 1223 | -$30.54 | 1219 | -$48.01 | -$107.26 | -$58.55 | -$115.56 |
| JUMP, sell +50% / -50% [No] | 1701 | 1237 | -$13.05 | 1261 | -$16.21 | -$0.82 | -$18.25 | -$33.22 |
| JUMP, sell +50% / -50% [Both] | 2957 | 2170 | -$28.98 | 2234 | -$47.36 | -$67.87 | -$20.11 | -$114.91 |
| JUMP, hold to end [Up] | 1716 | 1345 | -$54.98 | 1226 | -$57.28 | -$168.20 | -$206.70 | -$238.56 |
| JUMP, hold to end [No] | 1713 | 1368 | -$4.67 | 1267 | -$0.83 | +$39.77 | +$31.43 | -$21.88 |
| JUMP, hold to end [Both] | 2973 | 2388 | -$50.59 | 2245 | -$53.26 | -$117.03 | -$144.66 | -$237.25 |
| JUMP any second, sell when bid beats model [Up] | 3190 | 1747 | -$59.43 | 3174 | -$128.92 | -$60.89 | -$132.50 | -$208.58 |
| JUMP any second, sell when bid beats model [No] | 3136 | 1448 | -$42.25 | 3116 | -$115.91 | -$35.82 | -$91.72 | -$97.10 |
| JUMP any second, sell when bid beats model [Both] | 4571 | 2501 | -$66.05 | 4553 | -$149.95 | -$52.82 | -$207.18 | -$224.31 |
| stream copy: lock at 92%+ | 4078 | 3777 | -$11.33 | 4053 | -$17.12 |  | -$55.58 | -$53.65 |
| stream copy: 92%+ or call at 1:00 | 4813 | 4295 | -$30.22 | 4767 | -$25.38 |  | -$81.66 | -$130.47 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 885 | 831 | +$5.11 | 710 | +$4.81 |  | +$10.49 | +$22.60 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 880 | 616 | +$0.09 | 706 | -$1.61 |  | -$3.42 | +$0.71 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 880 | 720 | +$3.50 | 706 | -$0.43 |  | +$10.97 | +$14.01 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 880 | 821 | +$3.26 | 706 | +$3.13 |  | -$2.71 | +$12.74 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 880 | 742 | +$7.94 | 706 | +$3.46 |  | +$25.59 | +$35.78 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 880 | 796 | +$8.70 | 706 | +$3.86 |  | +$23.89 | +$39.81 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 880 | 825 | +$4.57 | 706 | +$4.04 |  | +$6.47 | +$19.88 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 880 | 616 | +$0.06 | 706 | -$1.61 |  | -$3.59 | +$0.54 |
| SL 5m, 3 min left, fav 90-97c, no stop | 718 | 681 | +$14.03 | 629 | +$13.56 |  | +$56.80 | +$66.69 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 713 | 503 | +$5.48 | 626 | +$5.71 |  | +$15.74 | +$22.36 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 713 | 595 | +$11.03 | 626 | +$8.39 |  | +$34.26 | +$50.49 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 713 | 670 | +$11.67 | 626 | +$12.56 |  | +$45.76 | +$55.07 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 713 | 584 | +$10.91 | 626 | +$9.66 |  | +$38.21 | +$50.60 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 713 | 637 | +$10.25 | 626 | +$9.29 |  | +$32.90 | +$47.93 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 713 | 674 | +$13.29 | 626 | +$12.64 |  | +$51.60 | +$62.83 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 713 | 503 | +$5.48 | 626 | +$5.71 |  | +$15.74 | +$22.36 |
| SL 15m, 3 min left, fav 90-97c, no stop | 273 | 251 | -$3.89 | 236 | -$3.92 |  | -$25.54 | -$20.97 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 272 | 179 | -$1.47 | 236 | -$0.63 |  | -$6.50 | -$6.81 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 272 | 213 | -$1.73 | 236 | -$2.54 |  | -$7.81 | -$11.32 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 272 | 248 | -$1.77 | 236 | -$1.60 |  | -$14.57 | -$10.64 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 272 | 208 | -$4.77 | 236 | -$5.05 |  | -$22.85 | -$26.01 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 272 | 232 | -$3.09 | 236 | -$2.67 |  | -$14.74 | -$17.73 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 272 | 249 | -$2.66 | 236 | -$2.98 |  | -$20.32 | -$14.98 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 272 | 179 | -$1.47 | 236 | -$0.63 |  | -$6.50 | -$6.81 |
| SL 15m, 5 min left, fav 90-97c, no stop | 297 | 288 | +$11.14 | 273 | +$9.97 |  | +$47.96 | +$54.27 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 295 | 209 | +$3.43 | 271 | +$2.45 |  | +$8.09 | +$13.51 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 295 | 250 | +$5.77 | 271 | +$5.10 |  | +$18.67 | +$28.41 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 295 | 281 | +$9.02 | 271 | +$7.77 |  | +$34.30 | +$43.25 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 295 | 234 | +$2.96 | 271 | +$2.58 |  | +$4.40 | +$12.00 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 295 | 268 | +$7.39 | 271 | +$6.48 |  | +$25.32 | +$34.56 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 295 | 281 | +$9.26 | 271 | +$7.64 |  | +$35.41 | +$44.43 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 295 | 209 | +$3.43 | 271 | +$2.45 |  | +$8.09 | +$13.51 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 9431 | 4597 | -$824.88 |
| rest: favorite 70-90c | 5095 | 3611 | -$276.69 |
| rest: 3c under model | 9223 | 4388 | -$856.87 |
| rest: 15m at best bid | 3228 | 1613 | -$168.03 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 39665 | $192351.20 | -$14881.20 | 165130 | 102c |
| pair bot: bid and 2c under | 66169 | $327897.20 | -$24977.20 | 286630 | 103c |
| pair bot: tight balance | 32659 | $164876.00 | -$11876.00 | 145020 | 104c |
| pair bot: all window, no balancing | 207814 | $897358.20 | -$82988.20 | 789160 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 21 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$13.56 | 315 | +$9.00 | 314 | +$4.56 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$12.64 | 313 | +$8.48 | 313 | +$4.15 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$12.56 | 313 | +$8.80 | 313 | +$3.76 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$11.44 | 238 | +$8.54 | 208 | +$2.90 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$9.97 | 135 | +$2.76 | 138 | +$7.21 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$9.66 | 313 | +$3.39 | 313 | +$6.27 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$9.29 | 313 | +$5.36 | 313 | +$3.93 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$8.39 | 313 | +$2.54 | 313 | +$5.85 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.77 | 134 | +$2.30 | 137 | +$5.47 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.64 | 134 | +$2.17 | 137 | +$5.47 | holding up |
| 15m fade, 1 min left | +$7.27 | 45 | -$28.10 | 38 | +$35.37 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$6.48 | 134 | +$2.79 | 137 | +$3.69 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$5.71 | 313 | +$0.73 | 313 | +$4.98 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$5.71 | 313 | +$0.73 | 313 | +$4.98 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$5.10 | 134 | +$2.09 | 137 | +$3.01 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$4.81 | 377 | +$0.99 | 333 | +$3.82 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.04 | 376 | +$1.32 | 330 | +$2.71 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.86 | 376 | +$1.99 | 330 | +$1.87 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.62 | 40 | +$3.76 | 45 | -$0.14 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.46 | 376 | +$3.88 | 330 | -$0.42 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$3.13 | 376 | +$0.02 | 330 | +$3.11 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.58 | 134 | +$2.26 | 137 | +$0.33 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.45 | 134 | +$0.42 | 137 | +$2.03 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.45 | 134 | +$0.42 | 137 | +$2.03 | holding up |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.43 | 376 | +$1.38 | 330 | -$1.81 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.63 | 115 | -$0.27 | 121 | -$0.36 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.63 | 115 | -$0.27 | 121 | -$0.36 | losing |
| JUMP, hold to end [No] | -$0.83 | 629 | +$1.04 | 638 | -$1.87 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.99 | 34 | +$1.19 | 35 | -$2.19 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$1.60 | 115 | -$0.34 | 121 | -$1.26 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$1.61 | 376 | +$1.73 | 330 | -$3.34 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$1.61 | 376 | +$1.73 | 330 | -$3.34 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.63 | 51 | -$1.35 | 37 | -$0.28 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$1.85 | 68 | +$0.13 | 67 | -$1.98 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.54 | 115 | -$1.27 | 121 | -$1.27 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.67 | 115 | -$1.96 | 121 | -$0.70 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.98 | 115 | -$1.55 | 121 | -$1.43 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.92 | 115 | -$2.53 | 121 | -$1.39 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.05 | 115 | -$1.68 | 121 | -$3.36 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$6.10 | 106 | -$3.65 | 92 | -$2.45 | losing |
| near close underdog 5m | -$9.59 | 6 | -$6.40 | 3 | -$3.20 | unproven: under 30 trades |
| 5m underdog, 2 min left, 25-40c | -$15.40 | 124 | +$2.28 | 118 | -$17.68 | losing |
| JUMP, sell +50% / -50% [No] | -$16.21 | 627 | -$1.29 | 634 | -$14.92 | losing |
| stream copy: lock at 92%+ | -$17.12 | 2026 | -$19.35 | 2027 | +$2.24 | losing |
| 15m momentum, 11 min left | -$19.98 | 515 | -$8.36 | 507 | -$11.62 | losing |
| JUMP, sell when bid beats model [No] | -$21.01 | 627 | -$3.95 | 634 | -$17.06 | losing |
| stream copy: 92%+ or call at 1:00 | -$25.38 | 2369 | -$31.79 | 2398 | +$6.42 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$30.58 | 100 | -$28.44 | 91 | -$2.14 | losing |
| JUMP, sell when bid beats model [Up] | -$33.36 | 587 | -$29.58 | 632 | -$3.78 | losing |
| JUMP, sell when bid beats model [Both] | -$39.99 | 1085 | -$23.05 | 1149 | -$16.93 | losing |
| JUMP, sell +50% / -50% [Both] | -$47.36 | 1085 | -$20.47 | 1149 | -$26.89 | losing |
| JUMP, sell +50% / -50% [Up] | -$48.01 | 587 | -$30.16 | 632 | -$17.85 | losing |
| JUMP, hold to end [Both] | -$53.26 | 1090 | -$26.24 | 1155 | -$27.02 | losing |
| JUMP, hold to end [Up] | -$57.28 | 591 | -$41.76 | 635 | -$15.52 | losing |
| JUMP any second, sell when bid beats model [No] | -$115.91 | 1577 | -$46.01 | 1539 | -$69.90 | losing |
| JUMP any second, sell when bid beats model [Up] | -$128.92 | 1582 | -$84.48 | 1592 | -$44.44 | losing |
| JUMP any second, sell when bid beats model [Both] | -$149.95 | 2267 | -$83.71 | 2286 | -$66.24 | losing |
| 5m buy the 15c dip, sell +10% | -$759.36 | 1877 | -$344.01 | 1904 | -$415.35 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 897 | 584 | +$23.27 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 670 | 441 | -$1.47 | -$26.50 | -$4.88 |
| COMBO + pause underdog 1h after 6 losses | simple | 885 | 580 | +$22.70 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 662 | 441 | +$4.51 | -$27.06 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 827 | 571 | +$45.24 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 622 | 434 | +$23.14 | -$14.90 | -$1.62 |
