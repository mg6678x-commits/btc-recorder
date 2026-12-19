# Paper results

Updated 2026-12-19 11:29 UTC. 2073 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 51 | 50 | +$3.30 | 40 | +$2.25 |  | +$15.52 | +$15.52 |
| 15m, 3 min left, 90-95c, BTC $50+ | 45 | 44 | +$2.73 | 34 | +$1.67 |  | +$12.77 | +$12.77 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 43 | 40 | +$1.93 | 30 | +$0.54 |  | +$7.48 | +$8.08 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 99 | 66 | -$0.17 | 65 | -$2.24 |  | -$4.55 | -$1.84 |
| 5m underdog, 2 min left, 25-40c | 130 | 42 | +$13.83 | 77 | +$2.69 |  | +$19.64 | +$45.01 |
| 5m volatility gap 3 sigma, 4 min left | 37 | 36 | +$2.95 | 28 | +$2.07 |  | +$17.59 | +$17.59 |
| 15m momentum, 11 min left | 404 | 240 | +$1.00 | 330 | -$11.49 |  | +$16.02 | -$4.80 |
| 15m fade, 1 min left | 36 | 14 | -$13.30 | 29 | -$21.35 |  | -$23.24 | -$35.67 |
| 15m BTC-only model, 2 min left, 12c edge | 85 | 24 | -$8.14 | 61 | -$17.34 |  | -$17.42 | -$28.73 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 220 | 200 | +$11.65 | 172 | +$6.71 |  | +$45.85 | +$58.07 |
| 5m buy the 15c dip, sell +10% | 1399 | 1007 | -$182.84 | 1192 | -$220.74 |  | -$506.70 | -$761.13 |
| JUMP, sell when bid beats model [Up] | 526 | 335 | -$30.62 | 371 | -$25.84 | -$89.72 | -$81.44 | -$121.95 |
| JUMP, sell when bid beats model [No] | 548 | 354 | +$11.45 | 384 | -$0.48 | +$31.13 | +$33.99 | +$53.47 |
| JUMP, sell when bid beats model [Both] | 912 | 594 | -$16.97 | 672 | -$20.04 | -$55.13 | -$69.40 | -$65.32 |
| JUMP, sell +50% / -50% [Up] | 526 | 355 | -$22.02 | 371 | -$26.97 | -$76.41 | -$48.33 | -$83.27 |
| JUMP, sell +50% / -50% [No] | 548 | 404 | +$0.57 | 384 | -$5.03 | +$11.19 | +$21.27 | +$9.03 |
| JUMP, sell +50% / -50% [Both] | 912 | 655 | -$16.77 | 672 | -$24.28 | -$62.02 | -$37.18 | -$74.34 |
| JUMP, hold to end [Up] | 527 | 390 | -$43.59 | 371 | -$33.89 | -$125.42 | -$138.44 | -$189.27 |
| JUMP, hold to end [No] | 549 | 445 | +$3.10 | 385 | +$0.22 | +$32.13 | +$45.52 | +$13.49 |
| JUMP, hold to end [Both] | 914 | 725 | -$25.96 | 673 | -$24.60 | -$72.48 | -$68.31 | -$123.49 |
| JUMP any second, sell when bid beats model [Up] | 1029 | 553 | -$32.73 | 1022 | -$50.59 | -$56.28 | -$94.27 | -$135.26 |
| JUMP any second, sell when bid beats model [No] | 1011 | 486 | +$10.77 | 1008 | -$17.50 | +$25.91 | +$9.66 | +$24.89 |
| JUMP any second, sell when bid beats model [Both] | 1459 | 806 | -$22.45 | 1453 | -$46.39 | -$23.65 | -$100.55 | -$89.90 |
| stream copy: lock at 92%+ | 1334 | 1229 | -$9.12 | 1329 | -$11.50 |  | -$31.56 | -$44.57 |
| stream copy: 92%+ or call at 1:00 | 1538 | 1377 | -$8.56 | 1526 | -$8.82 |  | -$8.38 | -$34.29 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 285 | 269 | +$2.73 | 228 | +$0.69 |  | +$10.66 | +$12.55 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 284 | 202 | +$1.79 | 227 | +$1.31 |  | +$1.81 | +$5.83 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 284 | 239 | +$3.67 | 227 | +$1.33 |  | +$16.35 | +$17.06 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 284 | 268 | +$3.33 | 227 | +$1.28 |  | +$13.40 | +$15.58 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 284 | 250 | +$6.24 | 227 | +$3.59 |  | +$25.23 | +$29.74 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 284 | 264 | +$6.49 | 227 | +$3.50 |  | +$25.31 | +$30.69 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 284 | 268 | +$3.14 | 227 | +$1.00 |  | +$12.36 | +$14.62 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 284 | 202 | +$1.79 | 227 | +$1.31 |  | +$1.81 | +$5.83 |
| SL 5m, 3 min left, fav 90-97c, no stop | 263 | 249 | +$4.68 | 230 | +$5.73 |  | +$19.98 | +$21.88 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 260 | 173 | -$0.40 | 229 | +$0.34 |  | -$2.39 | -$2.13 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 260 | 208 | +$1.23 | 229 | +$1.36 |  | -$4.10 | +$3.83 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 260 | 243 | +$3.03 | 229 | +$5.36 |  | +$13.71 | +$14.17 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 260 | 201 | +$0.82 | 229 | +$1.28 |  | +$0.05 | +$2.30 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 260 | 226 | +$0.45 | 229 | +$1.88 |  | -$8.31 | -$0.58 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 260 | 245 | +$4.17 | 229 | +$5.17 |  | +$16.64 | +$19.26 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 260 | 173 | -$0.40 | 229 | +$0.34 |  | -$2.39 | -$2.13 |
| SL 15m, 3 min left, fav 90-97c, no stop | 76 | 71 | +$0.31 | 64 | -$0.74 |  | -$0.99 | +$0.57 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 76 | 56 | +$1.35 | 64 | +$0.67 |  | +$2.85 | +$4.99 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 76 | 62 | +$0.78 | 64 | -$0.33 |  | +$3.56 | +$3.32 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 76 | 71 | +$0.82 | 64 | -$0.17 |  | +$1.56 | +$3.13 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 76 | 59 | +$0.46 | 64 | -$0.72 |  | +$1.43 | +$1.04 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 76 | 65 | +$0.07 | 64 | -$0.60 |  | +$3.09 | -$0.02 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 76 | 71 | +$0.68 | 64 | -$0.48 |  | +$0.83 | +$2.40 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 76 | 56 | +$1.35 | 64 | +$0.67 |  | +$2.85 | +$4.99 |
| SL 15m, 5 min left, fav 90-97c, no stop | 93 | 87 | +$0.34 | 86 | -$0.35 |  | -$4.00 | +$0.41 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 92 | 59 | +$0.15 | 85 | -$0.16 |  | +$1.45 | -$0.22 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 92 | 71 | +$0.15 | 85 | -$0.20 |  | -$0.69 | +$1.41 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 92 | 84 | -$0.06 | 85 | -$0.82 |  | -$6.64 | -$1.71 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 92 | 67 | +$0.89 | 85 | +$0.11 |  | +$2.29 | +$3.42 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 92 | 80 | +$1.15 | 85 | +$0.50 |  | +$0.04 | +$4.01 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 92 | 84 | -$0.11 | 85 | -$0.94 |  | -$6.99 | -$1.97 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 92 | 59 | +$0.15 | 85 | -$0.16 |  | +$1.45 | -$0.22 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 3005 | 1454 | -$329.55 |
| rest: favorite 70-90c | 1654 | 1178 | -$81.23 |
| rest: 3c under model | 2944 | 1393 | -$334.89 |
| rest: 15m at best bid | 1036 | 517 | -$46.51 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 12681 | $61368.80 | -$4768.80 | 52910 | 101c |
| pair bot: bid and 2c under | 21085 | $104103.20 | -$7993.20 | 91200 | 102c |
| pair bot: tight balance | 10361 | $52210.40 | -$3680.40 | 45930 | 104c |
| pair bot: all window, no balancing | 66484 | $287337.00 | -$24697.00 | 254230 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 16 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m early exit, 4 min left, 85-95c, stop 30c | +$6.71 | 82 | +$3.33 | 90 | +$3.38 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$5.73 | 114 | +$1.15 | 116 | +$4.58 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$5.36 | 114 | +$0.43 | 115 | +$4.94 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.17 | 114 | +$0.63 | 115 | +$4.54 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.59 | 106 | +$0.72 | 121 | +$2.87 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.50 | 106 | +$0.84 | 121 | +$2.66 | holding up |
| 5m underdog, 2 min left, 25-40c | +$2.69 | 45 | +$4.29 | 32 | -$1.60 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.25 | 25 | +$2.15 | 15 | +$0.10 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$2.07 | 11 | +$0.22 | 17 | +$1.86 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$1.88 | 114 | +$0.40 | 115 | +$1.48 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$1.67 | 20 | +$1.67 | 14 | -$0.00 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$1.36 | 114 | +$0.89 | 115 | +$0.47 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.33 | 106 | +$0.99 | 121 | +$0.34 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.31 | 106 | +$0.79 | 121 | +$0.52 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.31 | 106 | +$0.79 | 121 | +$0.52 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$1.28 | 114 | +$0.81 | 115 | +$0.47 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$1.28 | 106 | -$1.44 | 121 | +$2.72 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.00 | 106 | -$1.71 | 121 | +$2.72 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$0.69 | 106 | -$2.06 | 122 | +$2.76 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.67 | 33 | +$0.46 | 31 | +$0.21 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.67 | 33 | +$0.46 | 31 | +$0.21 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.54 | 11 | +$0.60 | 19 | -$0.06 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$0.50 | 48 | +$0.11 | 37 | +$0.39 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.34 | 114 | +$1.31 | 115 | -$0.97 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.34 | 114 | +$1.31 | 115 | -$0.97 | watch: only one half is positive |
| JUMP, hold to end [No] | +$0.22 | 189 | +$0.91 | 196 | -$0.70 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$0.11 | 48 | -$0.31 | 37 | +$0.42 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.16 | 48 | -$0.32 | 37 | +$0.16 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.16 | 48 | -$0.32 | 37 | +$0.16 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.17 | 33 | +$1.66 | 31 | -$1.83 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$0.20 | 48 | -$0.72 | 37 | +$0.52 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.33 | 33 | +$0.11 | 31 | -$0.45 | losing |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.35 | 49 | -$0.70 | 37 | +$0.35 | losing |
| JUMP, sell when bid beats model [No] | -$0.48 | 189 | +$0.28 | 195 | -$0.76 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.48 | 33 | +$1.59 | 31 | -$2.08 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.60 | 33 | +$0.73 | 31 | -$1.32 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.72 | 33 | +$0.35 | 31 | -$1.08 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.74 | 33 | +$1.55 | 31 | -$2.29 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.82 | 48 | -$0.53 | 37 | -$0.29 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.94 | 48 | -$0.54 | 37 | -$0.41 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$2.24 | 36 | -$2.51 | 29 | +$0.26 | losing |
| near close underdog 5m | -$4.27 | 4 | -$4.27 | 0 | +$0.00 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$5.03 | 189 | -$0.31 | 195 | -$4.72 | losing |
| stream copy: 92%+ or call at 1:00 | -$8.82 | 755 | -$14.81 | 771 | +$5.99 | losing |
| 15m momentum, 11 min left | -$11.49 | 162 | +$7.76 | 168 | -$19.25 | losing |
| stream copy: lock at 92%+ | -$11.50 | 668 | -$12.16 | 661 | +$0.66 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$17.34 | 27 | -$10.70 | 34 | -$6.64 | losing |
| JUMP any second, sell when bid beats model [No] | -$17.50 | 518 | -$7.45 | 490 | -$10.05 | losing |
| JUMP, sell when bid beats model [Both] | -$20.04 | 330 | -$3.81 | 342 | -$16.23 | losing |
| 15m fade, 1 min left | -$21.35 | 11 | -$5.79 | 18 | -$15.56 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [Both] | -$24.28 | 330 | -$7.85 | 342 | -$16.43 | losing |
| JUMP, hold to end [Both] | -$24.60 | 330 | -$4.11 | 343 | -$20.48 | losing |
| JUMP, sell when bid beats model [Up] | -$25.84 | 180 | -$8.27 | 191 | -$17.57 | losing |
| JUMP, sell +50% / -50% [Up] | -$26.97 | 180 | -$12.82 | 191 | -$14.15 | losing |
| JUMP, hold to end [Up] | -$33.89 | 180 | -$10.21 | 191 | -$23.68 | losing |
| JUMP any second, sell when bid beats model [Both] | -$46.39 | 724 | -$21.45 | 729 | -$24.94 | losing |
| JUMP any second, sell when bid beats model [Up] | -$50.59 | 493 | -$31.55 | 529 | -$19.05 | losing |
| 5m buy the 15c dip, sell +10% | -$220.74 | 600 | -$123.42 | 592 | -$97.32 | losing |
