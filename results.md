# Paper results

Updated 2026-12-20 17:38 UTC. 2556 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 7 | 0 | -$7.14 | 5 | -$5.33 |  | -$7.14 | -$7.14 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 63 | 60 | +$2.15 | 50 | +$0.91 |  | +$9.10 | +$9.52 |
| 15m, 3 min left, 90-95c, BTC $50+ | 50 | 47 | +$0.97 | 38 | -$0.20 |  | +$8.10 | +$3.83 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 44 | 41 | +$2.11 | 31 | +$0.72 |  | +$8.35 | +$8.95 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 112 | 76 | +$1.36 | 76 | -$0.28 |  | -$4.59 | +$4.44 |
| 5m underdog, 2 min left, 25-40c | 150 | 48 | +$15.50 | 91 | +$8.13 |  | +$20.47 | +$46.54 |
| 5m volatility gap 3 sigma, 4 min left | 44 | 42 | +$2.68 | 33 | +$2.71 |  | +$14.83 | +$15.99 |
| 15m momentum, 11 min left | 493 | 297 | +$0.58 | 411 | -$14.33 |  | +$8.03 | -$6.28 |
| 15m fade, 1 min left | 49 | 19 | -$20.76 | 37 | -$24.99 |  | -$36.73 | -$50.19 |
| 15m BTC-only model, 2 min left, 12c edge | 106 | 26 | -$21.12 | 74 | -$29.21 |  | -$33.45 | -$44.75 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 259 | 232 | +$11.14 | 199 | +$6.45 |  | +$41.13 | +$55.18 |
| 5m buy the 15c dip, sell +10% | 1740 | 1260 | -$211.71 | 1489 | -$263.31 |  | -$607.21 | -$898.47 |
| JUMP, sell when bid beats model [Up] | 657 | 422 | -$31.94 | 467 | -$27.59 | -$94.03 | -$80.65 | -$126.90 |
| JUMP, sell when bid beats model [No] | 697 | 444 | +$7.59 | 494 | -$4.09 | +$26.45 | +$24.60 | +$42.83 |
| JUMP, sell when bid beats model [Both] | 1155 | 751 | -$20.33 | 854 | -$22.10 | -$57.48 | -$75.75 | -$79.38 |
| JUMP, sell +50% / -50% [Up] | 657 | 449 | -$21.34 | 467 | -$25.22 | -$75.40 | -$32.88 | -$76.32 |
| JUMP, sell +50% / -50% [No] | 697 | 514 | +$3.30 | 494 | -$2.52 | +$12.95 | +$29.12 | +$16.40 |
| JUMP, sell +50% / -50% [Both] | 1155 | 835 | -$12.07 | 854 | -$19.06 | -$54.61 | -$2.06 | -$43.28 |
| JUMP, hold to end [Up] | 660 | 497 | -$39.74 | 469 | -$32.29 | -$125.93 | -$124.38 | -$173.12 |
| JUMP, hold to end [No] | 699 | 562 | -$0.61 | 495 | -$2.33 | +$35.35 | +$28.67 | -$8.48 |
| JUMP, hold to end [Both] | 1159 | 924 | -$21.18 | 857 | -$23.61 | -$56.67 | -$51.53 | -$93.65 |
| JUMP any second, sell when bid beats model [Up] | 1276 | 676 | -$45.53 | 1269 | -$70.68 | -$78.37 | -$114.44 | -$174.00 |
| JUMP any second, sell when bid beats model [No] | 1259 | 586 | -$0.31 | 1252 | -$35.12 | +$14.18 | -$16.00 | -$2.44 |
| JUMP any second, sell when bid beats model [Both] | 1804 | 974 | -$41.50 | 1796 | -$74.78 | -$49.78 | -$137.92 | -$168.45 |
| stream copy: lock at 92%+ | 1626 | 1500 | -$10.06 | 1618 | -$13.28 |  | -$30.79 | -$47.03 |
| stream copy: 92%+ or call at 1:00 | 1900 | 1693 | -$15.96 | 1883 | -$19.88 |  | -$26.89 | -$64.91 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 355 | 335 | +$3.45 | 284 | +$1.53 |  | +$11.53 | +$15.93 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 354 | 254 | +$1.29 | 283 | +$1.42 |  | -$4.32 | +$2.41 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 354 | 297 | +$3.39 | 283 | +$1.59 |  | +$10.59 | +$14.98 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 354 | 333 | +$3.23 | 283 | +$1.83 |  | +$8.78 | +$14.56 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 354 | 311 | +$6.70 | 283 | +$4.11 |  | +$24.47 | +$31.52 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 354 | 327 | +$6.65 | 283 | +$3.48 |  | +$22.86 | +$31.20 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 354 | 334 | +$3.89 | 283 | +$1.86 |  | +$13.33 | +$18.10 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 354 | 254 | +$1.26 | 283 | +$1.42 |  | -$4.48 | +$2.25 |
| SL 5m, 3 min left, fav 90-97c, no stop | 309 | 294 | +$7.07 | 269 | +$7.70 |  | +$31.12 | +$33.74 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 305 | 208 | +$0.32 | 267 | +$1.08 |  | -$0.14 | +$0.89 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 305 | 248 | +$2.61 | 267 | +$2.51 |  | +$0.40 | +$10.36 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 305 | 287 | +$5.55 | 267 | +$7.41 |  | +$25.50 | +$26.68 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 305 | 241 | +$2.22 | 267 | +$2.41 |  | +$4.61 | +$8.93 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 305 | 269 | +$2.57 | 267 | +$3.98 |  | +$0.78 | +$9.88 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 305 | 289 | +$6.62 | 267 | +$7.18 |  | +$28.09 | +$31.44 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 305 | 208 | +$0.32 | 267 | +$1.08 |  | -$0.14 | +$0.89 |
| SL 15m, 3 min left, fav 90-97c, no stop | 100 | 93 | -$0.20 | 85 | -$1.51 |  | -$5.06 | -$2.13 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 100 | 71 | +$1.13 | 85 | +$0.50 |  | +$2.24 | +$3.96 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 100 | 83 | +$1.33 | 85 | -$0.04 |  | +$5.23 | +$5.82 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 100 | 93 | +$0.98 | 85 | -$0.40 |  | +$0.80 | +$3.73 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 100 | 79 | +$0.71 | 85 | -$0.44 |  | +$0.44 | +$1.94 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 100 | 87 | +$0.16 | 85 | -$0.62 |  | +$1.99 | +$0.24 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 100 | 93 | +$0.17 | 85 | -$1.26 |  | -$3.23 | -$0.30 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 100 | 71 | +$1.13 | 85 | +$0.50 |  | +$2.24 | +$3.96 |
| SL 15m, 5 min left, fav 90-97c, no stop | 118 | 112 | +$2.10 | 108 | +$1.23 |  | +$4.83 | +$9.24 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 117 | 79 | +$0.93 | 107 | +$0.58 |  | +$3.64 | +$3.44 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 117 | 95 | +$1.63 | 107 | +$1.39 |  | +$5.58 | +$8.80 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 117 | 109 | +$1.71 | 107 | +$0.77 |  | +$2.19 | +$7.12 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 117 | 90 | +$2.25 | 107 | +$1.37 |  | +$7.32 | +$10.11 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 117 | 105 | +$2.91 | 107 | +$2.09 |  | +$8.87 | +$12.84 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 117 | 109 | +$1.66 | 107 | +$0.64 |  | +$1.85 | +$6.86 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 117 | 79 | +$0.93 | 107 | +$0.58 |  | +$3.64 | +$3.44 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 3711 | 1798 | -$379.37 |
| rest: favorite 70-90c | 2053 | 1446 | -$122.59 |
| rest: 3c under model | 3629 | 1716 | -$374.11 |
| rest: 15m at best bid | 1278 | 638 | -$57.88 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 15633 | $75743.50 | -$6083.50 | 65120 | 101c |
| pair bot: bid and 2c under | 25990 | $128663.90 | -$10203.90 | 112310 | 103c |
| pair bot: tight balance | 12796 | $64622.20 | -$4772.20 | 56730 | 104c |
| pair bot: all window, no balancing | 82219 | $355462.00 | -$30892.00 | 314010 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 11 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$8.13 | 56 | +$10.15 | 35 | -$2.02 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, no stop | +$7.70 | 140 | -$0.29 | 129 | +$7.98 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$7.41 | 140 | -$1.01 | 127 | +$8.42 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.18 | 140 | -$0.81 | 127 | +$7.99 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$6.45 | 99 | +$4.86 | 100 | +$1.59 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.11 | 137 | +$0.93 | 146 | +$3.18 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$3.98 | 140 | -$1.47 | 127 | +$5.45 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.48 | 137 | +$0.09 | 146 | +$3.39 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$2.71 | 14 | +$0.69 | 19 | +$2.02 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$2.51 | 140 | -$0.21 | 127 | +$2.72 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$2.41 | 140 | +$0.61 | 127 | +$1.81 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.09 | 56 | +$0.11 | 51 | +$1.98 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.86 | 137 | -$2.45 | 146 | +$4.31 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$1.83 | 137 | -$2.18 | 146 | +$4.01 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.59 | 137 | -$0.37 | 146 | +$1.96 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$1.53 | 137 | -$2.80 | 147 | +$4.33 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.42 | 137 | +$0.27 | 146 | +$1.15 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.42 | 137 | +$0.27 | 146 | +$1.15 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.39 | 56 | -$0.48 | 51 | +$1.87 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.37 | 56 | -$0.30 | 51 | +$1.67 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$1.23 | 57 | -$0.13 | 51 | +$1.36 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.08 | 140 | +$0.68 | 127 | +$0.40 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.08 | 140 | +$0.68 | 127 | +$0.40 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.91 | 28 | +$2.37 | 22 | -$1.46 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$0.77 | 56 | -$0.59 | 51 | +$1.36 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.72 | 11 | +$0.60 | 20 | +$0.12 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.64 | 56 | -$0.72 | 51 | +$1.36 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.58 | 56 | -$0.54 | 51 | +$1.12 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.58 | 56 | -$0.54 | 51 | +$1.12 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.50 | 37 | +$0.74 | 48 | -$0.25 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.50 | 37 | +$0.74 | 48 | -$0.25 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.04 | 37 | +$0.40 | 48 | -$0.44 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.20 | 23 | +$1.90 | 15 | -$2.09 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$0.28 | 48 | -$0.78 | 28 | +$0.49 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.40 | 37 | +$1.94 | 48 | -$2.34 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.44 | 37 | +$0.64 | 48 | -$1.07 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.62 | 37 | +$1.01 | 48 | -$1.63 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.26 | 37 | +$1.87 | 48 | -$3.13 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.51 | 37 | +$1.83 | 48 | -$3.34 | losing |
| JUMP, hold to end [No] | -$2.33 | 233 | -$0.53 | 262 | -$1.80 | losing |
| JUMP, sell +50% / -50% [No] | -$2.52 | 232 | -$3.93 | 262 | +$1.42 | losing |
| JUMP, sell when bid beats model [No] | -$4.09 | 232 | -$3.43 | 262 | -$0.66 | losing |
| near close underdog 5m | -$5.33 | 4 | -$4.27 | 1 | -$1.07 | unproven: under 30 trades |
| stream copy: lock at 92%+ | -$13.28 | 819 | -$13.25 | 799 | -$0.04 | losing |
| 15m momentum, 11 min left | -$14.33 | 198 | -$2.37 | 213 | -$11.96 | losing |
| JUMP, sell +50% / -50% [Both] | -$19.06 | 402 | -$16.63 | 452 | -$2.43 | losing |
| stream copy: 92%+ or call at 1:00 | -$19.88 | 937 | -$16.43 | 946 | -$3.46 | losing |
| JUMP, sell when bid beats model [Both] | -$22.10 | 402 | -$12.25 | 452 | -$9.86 | losing |
| JUMP, hold to end [Both] | -$23.61 | 403 | -$14.23 | 454 | -$9.38 | losing |
| 15m fade, 1 min left | -$24.99 | 14 | -$8.98 | 23 | -$16.02 | losing |
| JUMP, sell +50% / -50% [Up] | -$25.22 | 223 | -$18.44 | 244 | -$6.79 | losing |
| JUMP, sell when bid beats model [Up] | -$27.59 | 223 | -$15.40 | 244 | -$12.19 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$29.21 | 40 | -$22.24 | 34 | -$6.96 | losing |
| JUMP, hold to end [Up] | -$32.29 | 223 | -$20.36 | 246 | -$11.93 | losing |
| JUMP any second, sell when bid beats model [No] | -$35.12 | 627 | -$12.94 | 625 | -$22.18 | losing |
| JUMP any second, sell when bid beats model [Up] | -$70.68 | 623 | -$38.31 | 646 | -$32.37 | losing |
| JUMP any second, sell when bid beats model [Both] | -$74.78 | 888 | -$36.03 | 908 | -$38.75 | losing |
| 5m buy the 15c dip, sell +10% | -$263.31 | 740 | -$157.18 | 749 | -$106.13 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 392 | 270 | +$29.95 | -$16.54 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 283 | 197 | +$16.03 | -$12.33 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 387 | 269 | +$29.91 | -$13.18 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 278 | 198 | +$22.57 | -$9.20 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 364 | 266 | +$39.48 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 265 | 195 | +$26.49 | -$12.23 | -$1.62 |
