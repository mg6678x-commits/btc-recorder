# Paper results

Updated 2026-12-22 01:50 UTC. 3071 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 8 | 0 | -$8.16 | 6 | -$6.40 |  | -$8.16 | -$8.16 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 80 | 74 | +$0.18 | 64 | -$0.23 |  | +$1.88 | +$0.44 |
| 15m, 3 min left, 90-95c, BTC $50+ | 62 | 56 | -$1.39 | 47 | -$1.71 |  | -$1.08 | -$7.22 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 48 | 45 | +$2.67 | 34 | +$1.19 |  | +$11.17 | +$11.78 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 138 | 91 | -$2.49 | 92 | -$2.97 |  | -$17.12 | -$13.80 |
| 5m underdog, 2 min left, 25-40c | 179 | 52 | +$1.60 | 112 | -$2.54 |  | +$6.26 | +$31.32 |
| 5m volatility gap 3 sigma, 4 min left | 51 | 49 | +$3.68 | 39 | +$3.63 |  | +$19.69 | +$20.99 |
| 15m momentum, 11 min left | 582 | 358 | +$12.37 | 487 | -$2.28 |  | +$27.53 | +$37.57 |
| 15m fade, 1 min left | 59 | 24 | -$24.55 | 42 | -$27.47 |  | -$44.49 | -$62.92 |
| 15m BTC-only model, 2 min left, 12c edge | 135 | 35 | -$25.33 | 97 | -$27.18 |  | -$41.03 | -$56.39 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 298 | 266 | +$12.27 | 233 | +$7.88 |  | +$44.22 | +$60.18 |
| 5m buy the 15c dip, sell +10% | 2095 | 1518 | -$247.22 | 1791 | -$327.42 |  | -$688.22 | -$1042.82 |
| JUMP, sell when bid beats model [Up] | 786 | 509 | -$33.41 | 567 | -$29.62 | -$101.82 | -$98.75 | -$143.73 |
| JUMP, sell when bid beats model [No] | 833 | 531 | +$7.15 | 589 | -$4.39 | +$26.74 | +$17.25 | +$37.10 |
| JUMP, sell when bid beats model [Both] | 1391 | 907 | -$24.80 | 1031 | -$22.90 | -$67.65 | -$87.36 | -$103.34 |
| JUMP, sell +50% / -50% [Up] | 786 | 540 | -$23.14 | 567 | -$29.42 | -$90.74 | -$37.40 | -$86.99 |
| JUMP, sell +50% / -50% [No] | 833 | 620 | +$6.84 | 589 | -$2.24 | +$20.07 | +$27.28 | +$30.39 |
| JUMP, sell +50% / -50% [Both] | 1391 | 1013 | -$9.78 | 1031 | -$19.93 | -$56.28 | +$9.05 | -$34.28 |
| JUMP, hold to end [Up] | 791 | 598 | -$45.21 | 571 | -$38.88 | -$149.63 | -$161.28 | -$206.35 |
| JUMP, hold to end [No] | 837 | 677 | +$2.48 | 591 | -$0.70 | +$36.74 | +$28.11 | +$3.48 |
| JUMP, hold to end [Both] | 1397 | 1118 | -$24.36 | 1036 | -$23.63 | -$75.25 | -$49.10 | -$105.75 |
| JUMP any second, sell when bid beats model [Up] | 1520 | 805 | -$53.67 | 1512 | -$87.07 | -$91.30 | -$117.64 | -$184.48 |
| JUMP any second, sell when bid beats model [No] | 1515 | 701 | -$10.26 | 1508 | -$48.75 | +$4.52 | -$42.03 | -$39.66 |
| JUMP any second, sell when bid beats model [Both] | 2171 | 1169 | -$48.25 | 2162 | -$88.27 | -$53.56 | -$144.43 | -$170.82 |
| stream copy: lock at 92%+ | 1947 | 1791 | -$19.08 | 1936 | -$22.03 |  | -$64.09 | -$90.86 |
| stream copy: 92%+ or call at 1:00 | 2283 | 2025 | -$32.63 | 2265 | -$37.38 |  | -$85.61 | -$142.53 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 446 | 419 | +$1.93 | 358 | +$1.39 |  | +$0.20 | +$7.73 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 445 | 317 | +$0.72 | 357 | +$0.81 |  | -$6.91 | -$0.14 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 445 | 370 | +$2.28 | 357 | +$0.59 |  | +$4.61 | +$8.76 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 445 | 416 | +$1.75 | 357 | +$0.96 |  | -$2.83 | +$6.51 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 445 | 386 | +$6.69 | 357 | +$3.52 |  | +$22.18 | +$30.59 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 445 | 406 | +$4.93 | 357 | +$2.42 |  | +$12.18 | +$21.71 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 445 | 418 | +$2.36 | 357 | +$1.72 |  | +$2.00 | +$9.90 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 445 | 317 | +$0.69 | 357 | +$0.81 |  | -$7.07 | -$0.30 |
| SL 5m, 3 min left, fav 90-97c, no stop | 350 | 333 | +$8.22 | 305 | +$8.35 |  | +$35.07 | +$39.32 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 346 | 237 | +$0.36 | 303 | +$0.60 |  | -$0.83 | +$0.37 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 346 | 281 | +$2.62 | 303 | +$2.21 |  | -$0.43 | +$10.05 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 346 | 326 | +$6.86 | 303 | +$8.16 |  | +$30.24 | +$33.05 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 346 | 273 | +$2.94 | 303 | +$3.02 |  | +$6.19 | +$11.82 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 346 | 306 | +$3.71 | 303 | +$5.03 |  | +$4.66 | +$15.28 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 346 | 328 | +$7.77 | 303 | +$7.84 |  | +$32.04 | +$37.02 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 346 | 237 | +$0.36 | 303 | +$0.60 |  | -$0.83 | +$0.37 |
| SL 15m, 3 min left, fav 90-97c, no stop | 129 | 118 | -$2.48 | 109 | -$2.98 |  | -$14.53 | -$12.85 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 129 | 89 | +$0.44 | 109 | -$0.72 |  | -$0.46 | +$0.07 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 129 | 102 | -$0.61 | 109 | -$1.72 |  | -$1.23 | -$3.98 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 129 | 118 | -$0.21 | 109 | -$0.78 |  | -$3.51 | -$1.61 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 129 | 99 | -$1.32 | 109 | -$2.13 |  | -$8.07 | -$8.77 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 129 | 110 | -$1.75 | 109 | -$2.41 |  | -$6.26 | -$9.21 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 129 | 118 | -$1.39 | 109 | -$1.99 |  | -$9.10 | -$7.42 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 129 | 89 | +$0.44 | 109 | -$0.72 |  | -$0.46 | +$0.07 |
| SL 15m, 5 min left, fav 90-97c, no stop | 139 | 132 | +$2.34 | 128 | +$2.42 |  | +$5.43 | +$10.38 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 138 | 94 | +$1.05 | 127 | +$0.24 |  | +$3.89 | +$3.89 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 138 | 114 | +$1.73 | 127 | +$1.75 |  | +$4.85 | +$9.16 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 138 | 129 | +$1.95 | 127 | +$1.96 |  | +$2.79 | +$8.26 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 138 | 109 | +$1.80 | 127 | +$1.92 |  | +$3.89 | +$7.78 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 138 | 124 | +$2.80 | 127 | +$2.45 |  | +$7.10 | +$12.17 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 138 | 129 | +$1.89 | 127 | +$1.83 |  | +$2.45 | +$8.00 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 138 | 94 | +$1.05 | 127 | +$0.24 |  | +$3.89 | +$3.89 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 4468 | 2170 | -$437.22 |
| rest: favorite 70-90c | 2453 | 1729 | -$144.18 |
| rest: 3c under model | 4375 | 2076 | -$432.68 |
| rest: 15m at best bid | 1536 | 767 | -$72.51 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 18923 | $91793.90 | -$7273.90 | 79020 | 101c |
| pair bot: bid and 2c under | 31432 | $155727.10 | -$12247.10 | 135990 | 103c |
| pair bot: tight balance | 15541 | $78489.90 | -$5789.90 | 69070 | 104c |
| pair bot: all window, no balancing | 99248 | $429307.20 | -$37947.20 | 378960 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 12 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$8.35 | 169 | +$1.86 | 136 | +$6.49 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$8.16 | 169 | +$1.14 | 134 | +$7.02 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$7.88 | 120 | +$5.48 | 113 | +$2.40 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.84 | 169 | +$1.34 | 134 | +$6.50 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$5.03 | 169 | -$0.25 | 134 | +$5.27 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$3.63 | 17 | +$0.99 | 22 | +$2.64 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.52 | 166 | +$1.80 | 191 | +$1.72 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$3.02 | 169 | +$1.41 | 134 | +$1.62 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.45 | 63 | -$0.08 | 64 | +$2.52 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$2.42 | 64 | -$0.74 | 64 | +$3.17 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.42 | 166 | +$0.55 | 191 | +$1.87 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$2.21 | 169 | +$0.92 | 134 | +$1.29 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$1.96 | 63 | -$1.21 | 64 | +$3.17 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.92 | 63 | -$0.26 | 64 | +$2.18 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.83 | 63 | -$1.33 | 64 | +$3.17 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.75 | 63 | -$0.67 | 64 | +$2.42 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.72 | 166 | -$2.52 | 191 | +$4.25 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$1.39 | 166 | -$2.87 | 192 | +$4.26 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.19 | 18 | +$1.36 | 16 | -$0.17 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$0.96 | 166 | -$2.25 | 191 | +$3.20 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.81 | 166 | +$0.59 | 191 | +$0.22 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.81 | 166 | +$0.59 | 191 | +$0.22 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.60 | 169 | +$1.26 | 134 | -$0.66 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.60 | 169 | +$1.26 | 134 | -$0.66 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.59 | 166 | +$0.15 | 191 | +$0.43 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.24 | 63 | -$0.50 | 64 | +$0.74 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.24 | 63 | -$0.50 | 64 | +$0.74 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | -$0.23 | 32 | +$2.70 | 32 | -$2.93 | losing |
| JUMP, hold to end [No] | -$0.70 | 284 | +$0.34 | 307 | -$1.04 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.72 | 45 | +$1.07 | 64 | -$1.79 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.72 | 45 | +$1.07 | 64 | -$1.79 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.78 | 45 | +$2.50 | 64 | -$3.28 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.71 | 27 | +$2.22 | 20 | -$3.94 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$1.72 | 45 | +$0.96 | 64 | -$2.67 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.99 | 45 | +$2.43 | 64 | -$4.43 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$2.13 | 45 | +$0.96 | 64 | -$3.10 | losing |
| JUMP, sell +50% / -50% [No] | -$2.24 | 283 | -$5.94 | 306 | +$3.70 | losing |
| 15m momentum, 11 min left | -$2.28 | 245 | +$1.66 | 242 | -$3.94 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.41 | 45 | +$1.57 | 64 | -$3.98 | losing |
| 5m underdog, 2 min left, 25-40c | -$2.54 | 63 | +$9.97 | 49 | -$12.52 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$2.97 | 48 | -$0.78 | 44 | -$2.19 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.98 | 45 | +$2.39 | 64 | -$5.37 | losing |
| JUMP, sell when bid beats model [No] | -$4.39 | 283 | -$4.82 | 306 | +$0.44 | losing |
| near close underdog 5m | -$6.40 | 4 | -$4.27 | 2 | -$2.13 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [Both] | -$19.93 | 497 | -$20.25 | 534 | +$0.32 | losing |
| stream copy: lock at 92%+ | -$22.03 | 987 | -$19.99 | 949 | -$2.04 | losing |
| JUMP, sell when bid beats model [Both] | -$22.90 | 497 | -$17.95 | 534 | -$4.95 | losing |
| JUMP, hold to end [Both] | -$23.63 | 498 | -$15.55 | 538 | -$8.08 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$27.18 | 44 | -$23.92 | 53 | -$3.25 | losing |
| 15m fade, 1 min left | -$27.47 | 17 | -$9.83 | 25 | -$17.64 | losing |
| JUMP, sell +50% / -50% [Up] | -$29.42 | 277 | -$20.33 | 290 | -$9.08 | losing |
| JUMP, sell when bid beats model [Up] | -$29.62 | 277 | -$20.87 | 290 | -$8.75 | losing |
| stream copy: 92%+ or call at 1:00 | -$37.38 | 1137 | -$22.31 | 1128 | -$15.08 | losing |
| JUMP, hold to end [Up] | -$38.88 | 277 | -$23.41 | 294 | -$15.46 | losing |
| JUMP any second, sell when bid beats model [No] | -$48.75 | 765 | -$16.41 | 743 | -$32.34 | losing |
| JUMP any second, sell when bid beats model [Up] | -$87.07 | 756 | -$50.13 | 756 | -$36.94 | losing |
| JUMP any second, sell when bid beats model [Both] | -$88.27 | 1084 | -$43.48 | 1078 | -$44.79 | losing |
| 5m buy the 15c dip, sell +10% | -$327.42 | 896 | -$178.45 | 895 | -$148.97 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 459 | 307 | +$17.03 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 337 | 229 | +$6.63 | -$18.76 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 452 | 306 | +$19.01 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 330 | 229 | +$11.57 | -$17.71 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 425 | 303 | +$32.64 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 315 | 227 | +$21.30 | -$12.52 | -$1.62 |
