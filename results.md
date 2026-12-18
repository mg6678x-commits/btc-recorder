# Paper results

Updated 2026-12-18 17:23 UTC. 1784 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 45 | 45 | +$3.89 | 35 | +$2.92 |  | +$18.46 | +$18.46 |
| 15m, 3 min left, 90-95c, BTC $50+ | 39 | 39 | +$3.31 | 29 | +$2.34 |  | +$15.70 | +$15.70 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 35 | 32 | +$1.03 | 23 | -$0.29 |  | +$3.30 | +$3.57 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 88 | 57 | -$2.95 | 57 | -$3.74 |  | -$13.03 | -$15.38 |
| 5m underdog, 2 min left, 25-40c | 121 | 40 | +$16.73 | 72 | +$4.10 |  | +$24.58 | +$49.95 |
| 5m volatility gap 3 sigma, 4 min left | 31 | 30 | +$2.49 | 22 | +$1.60 |  | +$15.24 | +$15.24 |
| 15m momentum, 11 min left | 345 | 205 | +$0.41 | 281 | -$4.42 |  | +$13.79 | -$21.03 |
| 15m fade, 1 min left | 28 | 13 | -$6.37 | 21 | -$14.10 |  | -$16.31 | -$28.74 |
| 15m BTC-only model, 2 min left, 12c edge | 71 | 20 | -$9.31 | 50 | -$21.22 |  | -$16.97 | -$24.21 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 186 | 169 | +$9.72 | 145 | +$5.30 |  | +$39.77 | +$48.72 |
| 5m buy the 15c dip, sell +10% | 1203 | 859 | -$168.49 | 1024 | -$199.03 |  | -$448.18 | -$691.47 |
| JUMP, sell when bid beats model [Up] | 451 | 284 | -$29.22 | 324 | -$24.87 | -$91.28 | -$70.49 | -$113.36 |
| JUMP, sell when bid beats model [No] | 470 | 297 | +$7.04 | 327 | -$4.40 | +$16.16 | +$18.65 | +$31.49 |
| JUMP, sell when bid beats model [Both] | 784 | 502 | -$18.27 | 577 | -$21.47 | -$64.59 | -$64.73 | -$68.23 |
| JUMP, sell +50% / -50% [Up] | 451 | 303 | -$19.47 | 324 | -$24.58 | -$72.85 | -$38.26 | -$70.17 |
| JUMP, sell +50% / -50% [No] | 470 | 341 | -$3.51 | 327 | -$9.01 | -$5.55 | -$3.32 | -$14.20 |
| JUMP, sell +50% / -50% [Both] | 784 | 557 | -$18.77 | 577 | -$27.19 | -$74.32 | -$51.43 | -$85.00 |
| JUMP, hold to end [Up] | 451 | 334 | -$35.15 | 324 | -$26.75 | -$115.08 | -$109.79 | -$150.79 |
| JUMP, hold to end [No] | 471 | 379 | -$0.13 | 328 | -$3.02 | +$10.45 | +$15.59 | -$9.74 |
| JUMP, hold to end [Both] | 785 | 620 | -$23.63 | 578 | -$22.80 | -$85.50 | -$65.35 | -$108.79 |
| JUMP any second, sell when bid beats model [Up] | 880 | 460 | -$32.47 | 874 | -$48.51 | -$54.22 | -$80.04 | -$122.53 |
| JUMP any second, sell when bid beats model [No] | 879 | 416 | +$1.05 | 876 | -$24.03 | +$8.30 | -$6.33 | +$3.25 |
| JUMP any second, sell when bid beats model [Both] | 1252 | 678 | -$28.68 | 1247 | -$48.84 | -$32.79 | -$99.45 | -$105.77 |
| stream copy: lock at 92%+ | 1140 | 1045 | -$13.40 | 1139 | -$15.21 |  | -$51.46 | -$66.04 |
| stream copy: 92%+ or call at 1:00 | 1322 | 1174 | -$17.56 | 1312 | -$16.93 |  | -$51.73 | -$79.95 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 234 | 219 | +$0.52 | 188 | -$0.95 |  | +$0.47 | +$1.60 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 234 | 167 | +$2.16 | 188 | +$1.11 |  | +$2.89 | +$7.82 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 234 | 195 | +$2.50 | 188 | +$0.47 |  | +$9.52 | +$10.81 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 234 | 219 | +$1.15 | 188 | -$0.32 |  | +$3.35 | +$4.78 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 234 | 205 | +$4.63 | 188 | +$2.90 |  | +$19.30 | +$22.05 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 234 | 216 | +$4.49 | 188 | +$2.12 |  | +$15.10 | +$20.88 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 234 | 219 | +$0.97 | 188 | -$0.60 |  | +$2.37 | +$3.87 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 234 | 167 | +$2.16 | 188 | +$1.11 |  | +$2.89 | +$7.82 |
| SL 5m, 3 min left, fav 90-97c, no stop | 224 | 210 | +$1.46 | 196 | +$2.87 |  | +$3.89 | +$5.79 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 222 | 149 | +$0.00 | 195 | +$0.70 |  | -$0.80 | +$0.36 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 222 | 178 | +$1.13 | 195 | +$1.07 |  | -$2.11 | +$3.77 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 222 | 206 | +$0.64 | 195 | +$2.50 |  | +$2.40 | +$2.29 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 222 | 173 | +$0.98 | 195 | +$1.56 |  | +$2.08 | +$3.74 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 222 | 193 | -$0.14 | 195 | +$1.04 |  | -$7.58 | -$3.13 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 222 | 207 | +$1.04 | 195 | +$2.31 |  | +$0.97 | +$3.59 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 222 | 149 | +$0.00 | 195 | +$0.70 |  | -$0.80 | +$0.36 |
| SL 15m, 3 min left, fav 90-97c, no stop | 64 | 61 | +$1.70 | 53 | +$0.75 |  | +$6.10 | +$7.58 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 64 | 47 | +$1.12 | 53 | +$0.68 |  | +$2.91 | +$3.99 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 64 | 52 | +$0.62 | 53 | -$0.32 |  | +$3.70 | +$2.60 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 64 | 61 | +$2.12 | 53 | +$1.17 |  | +$8.21 | +$9.69 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 64 | 49 | +$0.22 | 53 | -$0.26 |  | +$1.20 | -$0.07 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 64 | 55 | +$0.37 | 53 | -$0.09 |  | +$5.13 | +$1.57 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 64 | 61 | +$1.98 | 53 | +$0.93 |  | +$7.54 | +$9.02 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 64 | 47 | +$1.12 | 53 | +$0.68 |  | +$2.91 | +$3.99 |
| SL 15m, 5 min left, fav 90-97c, no stop | 78 | 73 | +$0.22 | 73 | -$0.20 |  | -$3.79 | -$0.07 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 77 | 49 | +$0.00 | 72 | -$0.11 |  | +$0.97 | -$0.66 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 77 | 59 | -$0.08 | 72 | -$0.45 |  | +$0.01 | +$0.68 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 77 | 70 | -$0.17 | 72 | -$0.67 |  | -$6.42 | -$2.19 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 77 | 56 | +$0.71 | 72 | -$0.10 |  | +$2.52 | +$2.92 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 77 | 66 | +$0.73 | 72 | +$0.47 |  | -$0.94 | +$2.02 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 77 | 70 | -$0.23 | 72 | -$0.79 |  | -$6.77 | -$2.45 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 77 | 49 | +$0.00 | 72 | -$0.11 |  | +$0.97 | -$0.66 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 2586 | 1252 | -$276.40 |
| rest: favorite 70-90c | 1443 | 1027 | -$69.59 |
| rest: 3c under model | 2534 | 1200 | -$278.32 |
| rest: 15m at best bid | 892 | 445 | -$41.25 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 10946 | $52925.00 | -$4005.00 | 45680 | 101c |
| pair bot: bid and 2c under | 18265 | $90020.90 | -$6610.90 | 79170 | 102c |
| pair bot: tight balance | 8953 | $45041.80 | -$3031.80 | 39700 | 103c |
| pair bot: all window, no balancing | 57404 | $248813.00 | -$20583.00 | 220880 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 13 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m early exit, 4 min left, 85-95c, stop 30c | +$5.30 | 76 | +$2.29 | 69 | +$3.01 | holding up |
| 5m underdog, 2 min left, 25-40c | +$4.10 | 34 | +$13.00 | 38 | -$8.90 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.92 | 21 | +$1.83 | 14 | +$1.09 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$2.90 | 92 | +$0.32 | 96 | +$2.58 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$2.87 | 106 | +$1.52 | 90 | +$1.35 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$2.50 | 106 | +$0.73 | 89 | +$1.77 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$2.34 | 16 | +$1.35 | 13 | +$0.99 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.31 | 106 | +$0.97 | 89 | +$1.34 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.12 | 92 | +$0.31 | 96 | +$1.80 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$1.60 | 11 | +$0.22 | 11 | +$1.38 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$1.56 | 106 | +$0.99 | 89 | +$0.57 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.17 | 28 | +$1.30 | 25 | -$0.13 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.11 | 92 | +$0.85 | 96 | +$0.26 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.11 | 92 | +$0.85 | 96 | +$0.26 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$1.07 | 106 | +$1.15 | 89 | -$0.08 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$1.04 | 106 | +$0.78 | 89 | +$0.26 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.93 | 28 | +$1.23 | 25 | -$0.30 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, no stop | +$0.75 | 28 | +$1.20 | 25 | -$0.45 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.70 | 106 | +$1.28 | 89 | -$0.58 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.70 | 106 | +$1.28 | 89 | -$0.58 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.68 | 28 | +$0.40 | 25 | +$0.28 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.68 | 28 | +$0.40 | 25 | +$0.28 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.47 | 92 | +$0.49 | 96 | -$0.01 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$0.47 | 43 | -$0.21 | 29 | +$0.67 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.09 | 28 | +$0.37 | 25 | -$0.46 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.10 | 43 | -$0.64 | 29 | +$0.53 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.11 | 43 | -$0.53 | 29 | +$0.42 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.11 | 43 | -$0.53 | 29 | +$0.42 | losing |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.20 | 44 | -$1.02 | 29 | +$0.82 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.26 | 28 | +$0.31 | 25 | -$0.58 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.29 | 8 | +$0.05 | 15 | -$0.35 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$0.32 | 92 | -$1.27 | 96 | +$0.95 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.32 | 28 | +$0.09 | 25 | -$0.41 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$0.45 | 43 | -$1.04 | 29 | +$0.58 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.60 | 92 | -$1.53 | 96 | +$0.93 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.67 | 43 | -$0.85 | 29 | +$0.19 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.79 | 43 | -$0.86 | 29 | +$0.06 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$0.95 | 92 | -$1.88 | 96 | +$0.93 | losing |
| JUMP, hold to end [No] | -$3.02 | 159 | +$4.51 | 169 | -$7.53 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$3.74 | 36 | -$2.51 | 21 | -$1.23 | losing |
| near close underdog 5m | -$4.27 | 2 | -$2.13 | 2 | -$2.14 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$4.40 | 159 | +$3.95 | 168 | -$8.35 | losing |
| 15m momentum, 11 min left | -$4.42 | 139 | -$0.81 | 142 | -$3.61 | losing |
| JUMP, sell +50% / -50% [No] | -$9.01 | 159 | +$4.11 | 168 | -$13.12 | losing |
| 15m fade, 1 min left | -$14.10 | 10 | -$4.72 | 11 | -$9.37 | unproven: under 30 trades |
| stream copy: lock at 92%+ | -$15.21 | 586 | -$8.55 | 553 | -$6.66 | losing |
| stream copy: 92%+ or call at 1:00 | -$16.93 | 660 | -$14.58 | 652 | -$2.35 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$21.22 | 25 | -$11.81 | 25 | -$9.41 | losing |
| JUMP, sell when bid beats model [Both] | -$21.47 | 286 | +$1.52 | 291 | -$22.99 | losing |
| JUMP, hold to end [Both] | -$22.80 | 286 | -$0.05 | 292 | -$22.75 | losing |
| JUMP any second, sell when bid beats model [No] | -$24.03 | 440 | -$3.05 | 436 | -$20.98 | losing |
| JUMP, sell +50% / -50% [Up] | -$24.58 | 156 | -$8.75 | 168 | -$15.83 | losing |
| JUMP, sell when bid beats model [Up] | -$24.87 | 156 | -$4.32 | 168 | -$20.55 | losing |
| JUMP, hold to end [Up] | -$26.75 | 156 | -$7.92 | 168 | -$18.83 | losing |
| JUMP, sell +50% / -50% [Both] | -$27.19 | 286 | -$2.18 | 291 | -$25.02 | losing |
| JUMP any second, sell when bid beats model [Up] | -$48.51 | 427 | -$23.88 | 447 | -$24.63 | losing |
| JUMP any second, sell when bid beats model [Both] | -$48.84 | 629 | -$10.65 | 618 | -$38.19 | losing |
| 5m buy the 15c dip, sell +10% | -$199.03 | 522 | -$114.08 | 502 | -$84.95 | losing |
