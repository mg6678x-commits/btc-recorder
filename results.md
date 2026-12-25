# Paper results

Updated 2026-12-25 12:17 UTC. 4361 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 111 | 104 | +$1.91 | 92 | +$1.21 |  | +$8.83 | +$8.97 |
| 15m, 3 min left, 90-95c, BTC $50+ | 84 | 77 | -$0.51 | 66 | -$1.08 |  | +$1.61 | -$2.95 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 68 | 63 | +$3.19 | 49 | +$0.94 |  | +$12.01 | +$14.03 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 216 | 143 | -$5.14 | 142 | -$7.70 |  | -$23.53 | -$30.56 |
| 5m underdog, 2 min left, 25-40c | 257 | 81 | +$12.51 | 162 | +$0.10 |  | +$12.17 | +$46.97 |
| 5m volatility gap 3 sigma, 4 min left | 74 | 71 | +$5.39 | 56 | +$4.42 |  | +$26.98 | +$29.45 |
| 15m momentum, 11 min left | 824 | 505 | +$2.27 | 697 | -$15.10 |  | -$17.04 | -$28.85 |
| 15m fade, 1 min left | 78 | 32 | -$32.56 | 58 | -$33.44 |  | -$60.23 | -$91.13 |
| 15m BTC-only model, 2 min left, 12c edge | 181 | 45 | -$42.38 | 137 | -$48.66 |  | -$64.97 | -$82.36 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 402 | 355 | +$12.93 | 316 | +$7.86 |  | +$46.08 | +$62.74 |
| 5m buy the 15c dip, sell +10% | 2980 | 2154 | -$356.65 | 2549 | -$485.40 |  | -$1005.40 | -$1534.27 |
| JUMP, sell when bid beats model [Up] | 1146 | 784 | -$22.84 | 805 | -$21.27 | -$61.92 | -$78.51 | -$103.40 |
| JUMP, sell when bid beats model [No] | 1143 | 717 | +$1.32 | 830 | -$15.03 | +$15.39 | +$13.70 | +$23.80 |
| JUMP, sell when bid beats model [Both] | 1977 | 1315 | -$21.96 | 1471 | -$27.09 | -$47.20 | -$82.16 | -$100.55 |
| JUMP, sell +50% / -50% [Up] | 1146 | 822 | -$13.01 | 805 | -$26.33 | -$54.12 | -$15.27 | -$42.41 |
| JUMP, sell +50% / -50% [No] | 1143 | 837 | +$0.76 | 830 | -$9.48 | +$11.48 | +$27.37 | +$13.71 |
| JUMP, sell +50% / -50% [Both] | 1977 | 1453 | -$8.25 | 1471 | -$25.85 | -$42.48 | +$11.79 | -$32.74 |
| JUMP, hold to end [Up] | 1152 | 897 | -$43.45 | 810 | -$39.20 | -$128.63 | -$180.75 | -$199.60 |
| JUMP, hold to end [No] | 1150 | 920 | +$0.37 | 833 | -$3.19 | +$29.44 | +$38.63 | -$0.80 |
| JUMP, hold to end [Both] | 1987 | 1597 | -$28.25 | 1478 | -$37.29 | -$83.56 | -$67.71 | -$124.95 |
| JUMP any second, sell when bid beats model [Up] | 2163 | 1196 | -$30.35 | 2152 | -$73.43 | -$43.00 | -$90.56 | -$107.54 |
| JUMP any second, sell when bid beats model [No] | 2117 | 972 | -$27.35 | 2103 | -$81.03 | -$19.99 | -$85.68 | -$83.37 |
| JUMP any second, sell when bid beats model [Both] | 3086 | 1693 | -$40.10 | 3073 | -$95.03 | -$36.48 | -$160.78 | -$167.18 |
| stream copy: lock at 92%+ | 2781 | 2569 | -$14.10 | 2764 | -$19.80 |  | -$49.66 | -$67.58 |
| stream copy: 92%+ or call at 1:00 | 3248 | 2904 | -$21.68 | 3218 | -$22.93 |  | -$54.80 | -$92.17 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 613 | 576 | +$3.46 | 488 | +$4.07 |  | +$2.37 | +$14.67 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 611 | 432 | +$1.50 | 486 | +$1.08 |  | -$5.03 | +$3.29 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 611 | 508 | +$4.53 | 486 | +$1.91 |  | +$11.11 | +$19.54 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 611 | 571 | +$2.82 | 486 | +$3.12 |  | -$2.18 | +$11.02 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 611 | 524 | +$7.54 | 486 | +$4.29 |  | +$22.20 | +$33.91 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 611 | 554 | +$5.80 | 486 | +$3.90 |  | +$13.48 | +$26.44 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 611 | 574 | +$3.85 | 486 | +$4.33 |  | +$3.92 | +$16.58 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 611 | 432 | +$1.47 | 486 | +$1.08 |  | -$5.19 | +$3.13 |
| SL 5m, 3 min left, fav 90-97c, no stop | 501 | 476 | +$10.85 | 439 | +$10.80 |  | +$47.44 | +$51.71 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 497 | 354 | +$4.06 | 437 | +$3.63 |  | +$10.27 | +$16.67 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 497 | 415 | +$7.98 | 437 | +$6.33 |  | +$21.46 | +$35.72 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 497 | 469 | +$9.85 | 437 | +$10.87 |  | +$44.37 | +$47.21 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 497 | 406 | +$7.59 | 437 | +$6.55 |  | +$23.03 | +$33.90 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 497 | 445 | +$8.74 | 437 | +$9.33 |  | +$23.99 | +$39.35 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 497 | 471 | +$10.60 | 437 | +$10.48 |  | +$45.39 | +$50.40 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 497 | 354 | +$4.06 | 437 | +$3.63 |  | +$10.27 | +$16.67 |
| SL 15m, 3 min left, fav 90-97c, no stop | 185 | 172 | -$0.64 | 158 | -$0.91 |  | -$7.69 | -$3.93 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 185 | 129 | +$0.88 | 158 | +$0.99 |  | +$0.08 | +$1.42 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 185 | 149 | +$0.17 | 158 | -$0.49 |  | +$0.39 | -$0.64 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 185 | 171 | +$1.38 | 158 | +$1.25 |  | +$2.08 | +$5.96 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 185 | 145 | -$1.13 | 158 | -$1.65 |  | -$8.60 | -$8.30 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 185 | 160 | -$0.93 | 158 | -$1.08 |  | -$5.17 | -$5.76 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 185 | 171 | +$0.31 | 158 | -$0.26 |  | -$3.27 | +$0.69 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 185 | 129 | +$0.88 | 158 | +$0.99 |  | +$0.08 | +$1.42 |
| SL 15m, 5 min left, fav 90-97c, no stop | 206 | 198 | +$5.95 | 186 | +$5.18 |  | +$22.85 | +$28.40 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 204 | 143 | +$2.24 | 184 | +$0.74 |  | +$6.28 | +$8.99 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 204 | 169 | +$2.72 | 184 | +$1.99 |  | +$8.19 | +$13.93 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 204 | 192 | +$4.62 | 184 | +$3.77 |  | +$14.29 | +$21.40 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 204 | 161 | +$2.30 | 184 | +$1.82 |  | +$4.81 | +$9.72 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 204 | 182 | +$3.63 | 184 | +$2.89 |  | +$10.36 | +$16.12 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 204 | 192 | +$4.76 | 184 | +$3.45 |  | +$14.90 | +$22.09 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 204 | 143 | +$2.24 | 184 | +$0.74 |  | +$6.28 | +$8.99 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 6361 | 3097 | -$567.84 |
| rest: favorite 70-90c | 3455 | 2452 | -$181.17 |
| rest: 3c under model | 6220 | 2955 | -$579.03 |
| rest: 15m at best bid | 2182 | 1090 | -$107.94 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 26901 | $130412.10 | -$10022.10 | 112310 | 101c |
| pair bot: bid and 2c under | 44874 | $221946.60 | -$16836.60 | 194470 | 102c |
| pair bot: tight balance | 22064 | $111359.50 | -$8059.50 | 98010 | 104c |
| pair bot: all window, no balancing | 140738 | $607568.20 | -$55008.20 | 535590 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 25 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$10.87 | 240 | +$6.23 | 197 | +$4.65 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$10.80 | 241 | +$6.60 | 198 | +$4.21 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$10.48 | 240 | +$6.03 | 197 | +$4.45 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$9.33 | 240 | +$2.75 | 197 | +$6.58 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$7.86 | 180 | +$6.09 | 136 | +$1.77 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$6.55 | 240 | +$2.15 | 197 | +$4.40 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$6.33 | 240 | +$2.22 | 197 | +$4.10 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$5.18 | 95 | +$0.39 | 91 | +$4.79 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$4.42 | 28 | +$2.07 | 28 | +$2.35 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.33 | 241 | +$2.06 | 245 | +$2.27 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.29 | 241 | +$4.30 | 245 | -$0.01 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$4.07 | 242 | +$1.74 | 246 | +$2.33 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.90 | 241 | +$3.86 | 245 | +$0.04 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$3.77 | 94 | -$0.07 | 90 | +$3.84 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.63 | 240 | +$0.99 | 197 | +$2.64 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.63 | 240 | +$0.99 | 197 | +$2.64 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.45 | 94 | -$0.20 | 90 | +$3.64 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$3.12 | 241 | +$2.02 | 245 | +$1.10 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.89 | 94 | +$1.25 | 90 | +$1.64 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.99 | 94 | +$0.55 | 90 | +$1.44 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.91 | 241 | +$1.64 | 245 | +$0.27 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.82 | 94 | +$0.64 | 90 | +$1.18 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.25 | 69 | +$0.13 | 89 | +$1.12 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.21 | 42 | +$2.39 | 50 | -$1.19 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.08 | 241 | +$1.76 | 245 | -$0.68 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.08 | 241 | +$1.76 | 245 | -$0.68 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.99 | 69 | +$0.75 | 89 | +$0.24 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.99 | 69 | +$0.75 | 89 | +$0.24 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.94 | 30 | +$0.54 | 19 | +$0.40 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.74 | 94 | +$0.18 | 90 | +$0.55 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.74 | 94 | +$0.18 | 90 | +$0.55 | holding up |
| 5m underdog, 2 min left, 25-40c | +$0.10 | 81 | +$11.08 | 81 | -$10.98 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.26 | 69 | -$0.18 | 89 | -$0.07 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.49 | 69 | -$0.03 | 89 | -$0.46 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.91 | 69 | -$0.44 | 89 | -$0.47 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.08 | 69 | -$0.29 | 89 | -$0.78 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.08 | 34 | +$1.67 | 32 | -$2.75 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.65 | 69 | -$0.42 | 89 | -$1.23 | losing |
| JUMP, hold to end [No] | -$3.19 | 410 | -$0.66 | 423 | -$2.53 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$7.70 | 65 | -$2.24 | 77 | -$5.46 | losing |
| near close underdog 5m | -$8.53 | 4 | -$4.27 | 4 | -$4.26 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$9.48 | 409 | -$6.29 | 421 | -$3.18 | losing |
| JUMP, sell when bid beats model [No] | -$15.03 | 409 | -$3.40 | 421 | -$11.63 | losing |
| 15m momentum, 11 min left | -$15.10 | 351 | -$12.43 | 346 | -$2.66 | losing |
| stream copy: lock at 92%+ | -$19.80 | 1397 | -$15.14 | 1367 | -$4.66 | losing |
| JUMP, sell when bid beats model [Up] | -$21.27 | 400 | -$29.22 | 405 | +$7.94 | losing |
| stream copy: 92%+ or call at 1:00 | -$22.93 | 1610 | -$15.95 | 1608 | -$6.98 | losing |
| JUMP, sell +50% / -50% [Both] | -$25.85 | 719 | -$26.34 | 752 | +$0.49 | losing |
| JUMP, sell +50% / -50% [Up] | -$26.33 | 400 | -$27.98 | 405 | +$1.65 | losing |
| JUMP, sell when bid beats model [Both] | -$27.09 | 719 | -$24.33 | 752 | -$2.76 | losing |
| 15m fade, 1 min left | -$33.44 | 30 | -$21.17 | 28 | -$12.27 | losing |
| JUMP, hold to end [Both] | -$37.29 | 721 | -$25.03 | 757 | -$12.26 | losing |
| JUMP, hold to end [Up] | -$39.20 | 401 | -$36.35 | 409 | -$2.85 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$48.66 | 63 | -$19.40 | 74 | -$29.27 | losing |
| JUMP any second, sell when bid beats model [Up] | -$73.43 | 1085 | -$61.85 | 1067 | -$11.57 | losing |
| JUMP any second, sell when bid beats model [No] | -$81.03 | 1065 | -$23.83 | 1038 | -$57.21 | losing |
| JUMP any second, sell when bid beats model [Both] | -$95.03 | 1536 | -$55.52 | 1537 | -$39.51 | losing |
| 5m buy the 15c dip, sell +10% | -$485.40 | 1263 | -$228.51 | 1286 | -$256.89 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 638 | 423 | +$29.01 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 468 | 313 | +$9.83 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 628 | 420 | +$28.68 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 460 | 313 | +$15.82 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 586 | 413 | +$45.46 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 432 | 308 | +$30.36 | -$14.90 | -$1.62 |
