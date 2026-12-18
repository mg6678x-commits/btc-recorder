# Paper results

Updated 2026-12-18 23:25 UTC. 1881 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 6 | 0 | -$6.12 | 4 | -$4.27 |  | -$6.12 | -$6.12 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 49 | 49 | +$4.22 | 38 | +$3.18 |  | +$20.11 | +$20.11 |
| 15m, 3 min left, 90-95c, BTC $50+ | 43 | 43 | +$3.64 | 32 | +$2.60 |  | +$17.35 | +$17.35 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 35 | 32 | +$1.03 | 23 | -$0.29 |  | +$3.30 | +$3.57 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 88 | 57 | -$2.95 | 57 | -$3.74 |  | -$13.03 | -$15.38 |
| 5m underdog, 2 min left, 25-40c | 125 | 41 | +$16.12 | 73 | +$6.89 |  | +$22.96 | +$48.33 |
| 5m volatility gap 3 sigma, 4 min left | 33 | 32 | +$2.61 | 24 | +$1.71 |  | +$15.87 | +$15.87 |
| 15m momentum, 11 min left | 366 | 217 | -$2.31 | 299 | -$8.54 |  | +$8.42 | -$24.36 |
| 15m fade, 1 min left | 29 | 13 | -$7.39 | 22 | -$15.16 |  | -$17.33 | -$29.76 |
| 15m BTC-only model, 2 min left, 12c edge | 73 | 20 | -$11.34 | 51 | -$22.28 |  | -$19.01 | -$29.29 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 196 | 178 | +$10.30 | 153 | +$5.81 |  | +$41.30 | +$51.46 |
| 5m buy the 15c dip, sell +10% | 1268 | 904 | -$179.83 | 1076 | -$213.89 |  | -$483.61 | -$744.35 |
| JUMP, sell when bid beats model [Up] | 471 | 299 | -$27.71 | 332 | -$23.29 | -$86.19 | -$67.58 | -$106.44 |
| JUMP, sell when bid beats model [No] | 493 | 314 | +$8.40 | 346 | -$3.38 | +$19.68 | +$18.81 | +$37.06 |
| JUMP, sell when bid beats model [Both] | 821 | 531 | -$15.40 | 603 | -$18.77 | -$56.70 | -$60.97 | -$55.33 |
| JUMP, sell +50% / -50% [Up] | 471 | 319 | -$17.77 | 332 | -$23.57 | -$68.47 | -$34.27 | -$62.19 |
| JUMP, sell +50% / -50% [No] | 493 | 361 | -$0.84 | 346 | -$6.59 | +$1.37 | +$6.62 | -$1.43 |
| JUMP, sell +50% / -50% [Both] | 821 | 589 | -$14.72 | 603 | -$23.09 | -$63.96 | -$36.17 | -$65.73 |
| JUMP, hold to end [Up] | 472 | 351 | -$34.92 | 332 | -$26.12 | -$113.16 | -$112.82 | -$150.16 |
| JUMP, hold to end [No] | 494 | 400 | +$2.65 | 347 | +$0.18 | +$19.59 | +$27.62 | +$3.71 |
| JUMP, hold to end [Both] | 823 | 655 | -$18.49 | 604 | -$17.91 | -$70.60 | -$46.60 | -$83.72 |
| JUMP any second, sell when bid beats model [Up] | 922 | 488 | -$31.71 | 916 | -$47.69 | -$56.92 | -$79.40 | -$120.72 |
| JUMP any second, sell when bid beats model [No] | 923 | 440 | +$4.65 | 920 | -$20.56 | +$14.14 | -$0.92 | +$9.50 |
| JUMP any second, sell when bid beats model [Both] | 1318 | 720 | -$23.19 | 1313 | -$44.02 | -$25.66 | -$89.32 | -$84.52 |
| stream copy: lock at 92%+ | 1208 | 1112 | -$9.47 | 1204 | -$11.41 |  | -$32.57 | -$46.45 |
| stream copy: 92%+ or call at 1:00 | 1394 | 1244 | -$13.27 | 1382 | -$13.03 |  | -$27.03 | -$57.71 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 257 | 242 | +$1.88 | 203 | -$0.07 |  | +$7.29 | +$8.42 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 256 | 185 | +$2.71 | 202 | +$1.72 |  | +$4.15 | +$10.18 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 256 | 217 | +$3.83 | 202 | +$1.31 |  | +$15.57 | +$17.39 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 256 | 241 | +$2.48 | 202 | +$0.52 |  | +$9.97 | +$11.40 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 256 | 226 | +$5.70 | 202 | +$3.51 |  | +$23.95 | +$27.32 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 256 | 238 | +$5.82 | 202 | +$2.96 |  | +$21.72 | +$27.50 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 256 | 241 | +$2.30 | 202 | +$0.24 |  | +$8.99 | +$10.49 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 256 | 185 | +$2.71 | 202 | +$1.72 |  | +$4.15 | +$10.18 |
| SL 5m, 3 min left, fav 90-97c, no stop | 239 | 225 | +$2.54 | 207 | +$3.54 |  | +$9.31 | +$11.20 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 236 | 157 | -$0.29 | 206 | +$0.58 |  | -$1.89 | -$1.29 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 236 | 190 | +$1.48 | 206 | +$1.34 |  | -$1.76 | +$5.38 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 236 | 219 | +$0.90 | 206 | +$3.17 |  | +$3.04 | +$3.49 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 236 | 184 | +$1.21 | 206 | +$1.78 |  | +$2.59 | +$4.75 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 236 | 205 | -$0.14 | 206 | +$1.38 |  | -$8.20 | -$3.18 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 236 | 221 | +$2.04 | 206 | +$2.98 |  | +$5.96 | +$8.58 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 236 | 157 | -$0.29 | 206 | +$0.58 |  | -$1.89 | -$1.29 |
| SL 15m, 3 min left, fav 90-97c, no stop | 69 | 65 | +$1.02 | 57 | -$0.00 |  | +$2.74 | +$4.14 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 69 | 51 | +$1.33 | 57 | +$0.75 |  | +$3.12 | +$5.00 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 69 | 56 | +$0.73 | 57 | -$0.42 |  | +$3.48 | +$3.07 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 69 | 65 | +$1.45 | 57 | +$0.42 |  | +$4.85 | +$6.25 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 69 | 53 | +$0.34 | 57 | -$0.88 |  | +$1.01 | +$0.46 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 69 | 59 | +$0.07 | 57 | -$0.57 |  | +$3.24 | -$0.04 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 69 | 65 | +$1.31 | 57 | +$0.18 |  | +$4.18 | +$5.58 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 69 | 51 | +$1.33 | 57 | +$0.75 |  | +$3.12 | +$5.00 |
| SL 15m, 5 min left, fav 90-97c, no stop | 83 | 78 | +$0.68 | 77 | +$0.11 |  | -$1.48 | +$2.24 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 82 | 54 | +$0.47 | 76 | +$0.20 |  | +$2.70 | +$1.54 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 82 | 64 | +$0.38 | 76 | -$0.14 |  | +$1.73 | +$2.88 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 82 | 75 | +$0.29 | 76 | -$0.35 |  | -$4.11 | +$0.12 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 82 | 61 | +$1.17 | 76 | +$0.21 |  | +$4.25 | +$5.12 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 82 | 71 | +$1.19 | 76 | +$0.78 |  | +$1.06 | +$4.33 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 82 | 75 | +$0.24 | 76 | -$0.48 |  | -$4.46 | -$0.14 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 82 | 54 | +$0.47 | 76 | +$0.20 |  | +$2.70 | +$1.54 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 2728 | 1321 | -$289.82 |
| rest: favorite 70-90c | 1512 | 1079 | -$69.29 |
| rest: 3c under model | 2672 | 1265 | -$297.34 |
| rest: 15m at best bid | 940 | 469 | -$44.51 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 11528 | $55732.60 | -$4312.60 | 48070 | 101c |
| pair bot: bid and 2c under | 19224 | $94798.20 | -$7068.20 | 83260 | 102c |
| pair bot: tight balance | 9440 | $47492.60 | -$3232.60 | 41870 | 103c |
| pair bot: all window, no balancing | 60340 | $261314.30 | -$22064.30 | 231660 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 15 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$6.89 | 34 | +$13.00 | 39 | -$6.10 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$5.81 | 79 | +$2.83 | 74 | +$2.98 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$3.54 | 108 | +$1.71 | 99 | +$1.83 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.51 | 99 | +$0.79 | 103 | +$2.72 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$3.18 | 23 | +$2.01 | 15 | +$1.17 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$3.17 | 108 | +$0.92 | 98 | +$2.25 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.98 | 108 | +$1.15 | 98 | +$1.83 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.96 | 99 | +$0.78 | 103 | +$2.18 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$2.60 | 18 | +$1.53 | 14 | +$1.07 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$1.78 | 108 | +$1.18 | 98 | +$0.60 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.72 | 99 | +$1.01 | 103 | +$0.71 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.72 | 99 | +$1.01 | 103 | +$0.71 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$1.71 | 11 | +$0.22 | 13 | +$1.49 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$1.38 | 108 | +$0.96 | 98 | +$0.42 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$1.34 | 108 | +$1.34 | 98 | -$0.00 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.31 | 99 | +$0.95 | 103 | +$0.36 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$0.78 | 45 | -$0.09 | 31 | +$0.87 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.75 | 30 | +$0.58 | 27 | +$0.17 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.75 | 30 | +$0.58 | 27 | +$0.17 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.58 | 108 | +$1.46 | 98 | -$0.88 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.58 | 108 | +$1.46 | 98 | -$0.88 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$0.52 | 99 | -$0.80 | 103 | +$1.32 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.42 | 30 | +$1.48 | 27 | -$1.06 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.24 | 99 | -$1.06 | 103 | +$1.30 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$0.21 | 45 | -$0.51 | 31 | +$0.73 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.20 | 45 | -$0.52 | 31 | +$0.72 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.20 | 45 | -$0.52 | 31 | +$0.72 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.18 | 30 | +$1.41 | 27 | -$1.23 | watch: only one half is positive |
| JUMP, hold to end [No] | +$0.18 | 167 | +$4.41 | 180 | -$4.23 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$0.11 | 46 | -$0.90 | 31 | +$1.02 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.00 | 30 | +$1.37 | 27 | -$1.38 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$0.07 | 99 | -$1.41 | 104 | +$1.34 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$0.14 | 45 | -$0.92 | 31 | +$0.78 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.29 | 11 | +$0.60 | 12 | -$0.89 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.35 | 45 | -$0.73 | 31 | +$0.38 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.42 | 30 | +$0.26 | 27 | -$0.68 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.48 | 45 | -$0.74 | 31 | +$0.26 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.57 | 30 | +$0.55 | 27 | -$1.11 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.88 | 30 | +$0.49 | 27 | -$1.37 | losing |
| JUMP, sell when bid beats model [No] | -$3.38 | 167 | +$3.63 | 179 | -$7.01 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$3.74 | 36 | -$2.51 | 21 | -$1.23 | losing |
| near close underdog 5m | -$4.27 | 2 | -$2.13 | 2 | -$2.14 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$6.59 | 167 | +$3.14 | 179 | -$9.73 | losing |
| 15m momentum, 11 min left | -$8.54 | 145 | +$0.48 | 154 | -$9.01 | losing |
| stream copy: lock at 92%+ | -$11.41 | 612 | -$7.72 | 592 | -$3.69 | losing |
| stream copy: 92%+ or call at 1:00 | -$13.03 | 693 | -$12.43 | 689 | -$0.60 | losing |
| 15m fade, 1 min left | -$15.16 | 10 | -$4.72 | 12 | -$10.44 | unproven: under 30 trades |
| JUMP, hold to end [Both] | -$17.91 | 299 | +$3.27 | 305 | -$21.18 | losing |
| JUMP, sell when bid beats model [Both] | -$18.77 | 299 | +$1.46 | 304 | -$20.23 | losing |
| JUMP any second, sell when bid beats model [No] | -$20.56 | 466 | -$3.42 | 454 | -$17.14 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$22.28 | 26 | -$12.87 | 25 | -$9.40 | losing |
| JUMP, sell +50% / -50% [Both] | -$23.09 | 299 | -$3.01 | 304 | -$20.08 | losing |
| JUMP, sell when bid beats model [Up] | -$23.29 | 163 | -$4.66 | 169 | -$18.64 | losing |
| JUMP, sell +50% / -50% [Up] | -$23.57 | 163 | -$9.19 | 169 | -$14.37 | losing |
| JUMP, hold to end [Up] | -$26.12 | 163 | -$5.39 | 169 | -$20.74 | losing |
| JUMP any second, sell when bid beats model [Both] | -$44.02 | 661 | -$10.13 | 652 | -$33.89 | losing |
| JUMP any second, sell when bid beats model [Up] | -$47.69 | 444 | -$22.57 | 472 | -$25.12 | losing |
| 5m buy the 15c dip, sell +10% | -$213.89 | 548 | -$120.14 | 528 | -$93.75 | losing |
