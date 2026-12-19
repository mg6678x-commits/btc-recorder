# Paper results

Updated 2026-12-19 19:32 UTC. 2203 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 53 | 52 | +$3.45 | 42 | +$2.39 |  | +$15.74 | +$16.19 |
| 15m, 3 min left, 90-95c, BTC $50+ | 45 | 44 | +$2.73 | 34 | +$1.67 |  | +$12.77 | +$12.77 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 43 | 40 | +$1.93 | 30 | +$0.54 |  | +$7.48 | +$8.08 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 99 | 66 | -$0.17 | 65 | -$2.24 |  | -$4.55 | -$1.84 |
| 5m underdog, 2 min left, 25-40c | 137 | 45 | +$18.90 | 81 | +$11.08 |  | +$24.22 | +$51.31 |
| 5m volatility gap 3 sigma, 4 min left | 37 | 36 | +$2.95 | 28 | +$2.07 |  | +$17.59 | +$17.59 |
| 15m momentum, 11 min left | 429 | 257 | +$1.92 | 354 | -$11.76 |  | +$19.78 | +$1.21 |
| 15m fade, 1 min left | 38 | 15 | -$14.12 | 30 | -$21.17 |  | -$25.07 | -$37.51 |
| 15m BTC-only model, 2 min left, 12c edge | 90 | 25 | -$6.54 | 63 | -$19.40 |  | -$17.84 | -$29.15 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 233 | 210 | +$10.74 | 180 | +$6.09 |  | +$41.64 | +$53.73 |
| 5m buy the 15c dip, sell +10% | 1489 | 1074 | -$190.92 | 1270 | -$232.49 |  | -$541.63 | -$802.93 |
| JUMP, sell when bid beats model [Up] | 566 | 359 | -$34.46 | 404 | -$27.84 | -$98.14 | -$86.80 | -$138.94 |
| JUMP, sell when bid beats model [No] | 585 | 373 | +$7.83 | 410 | -$3.31 | +$18.67 | +$25.93 | +$41.55 |
| JUMP, sell when bid beats model [Both] | 979 | 635 | -$21.48 | 724 | -$22.86 | -$64.63 | -$76.09 | -$85.80 |
| JUMP, sell +50% / -50% [Up] | 566 | 382 | -$24.37 | 404 | -$26.92 | -$79.67 | -$50.65 | -$92.56 |
| JUMP, sell +50% / -50% [No] | 585 | 428 | -$2.04 | 410 | -$6.20 | -$2.63 | +$11.38 | -$5.72 |
| JUMP, sell +50% / -50% [Both] | 979 | 701 | -$20.79 | 724 | -$25.19 | -$73.93 | -$43.72 | -$92.64 |
| JUMP, hold to end [Up] | 568 | 423 | -$43.91 | 405 | -$34.98 | -$127.75 | -$140.47 | -$192.65 |
| JUMP, hold to end [No] | 587 | 475 | +$1.53 | 411 | -$0.57 | +$29.43 | +$35.85 | +$5.54 |
| JUMP, hold to end [Both] | 982 | 784 | -$22.19 | 726 | -$23.56 | -$61.40 | -$52.77 | -$106.15 |
| JUMP any second, sell when bid beats model [Up] | 1100 | 587 | -$39.93 | 1093 | -$60.00 | -$69.47 | -$103.72 | -$150.67 |
| JUMP any second, sell when bid beats model [No] | 1076 | 509 | +$5.44 | 1071 | -$23.41 | +$19.37 | -$0.14 | +$13.44 |
| JUMP any second, sell when bid beats model [Both] | 1552 | 853 | -$27.41 | 1546 | -$54.59 | -$33.08 | -$112.41 | -$113.37 |
| stream copy: lock at 92%+ | 1411 | 1298 | -$12.06 | 1404 | -$14.63 |  | -$42.69 | -$57.95 |
| stream copy: 92%+ or call at 1:00 | 1635 | 1460 | -$12.15 | 1619 | -$14.49 |  | -$26.55 | -$50.97 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 304 | 287 | +$3.16 | 243 | +$1.83 |  | +$12.47 | +$14.62 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 303 | 218 | +$1.71 | 242 | +$1.84 |  | -$0.85 | +$5.04 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 303 | 255 | +$3.40 | 242 | +$1.72 |  | +$12.63 | +$15.30 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 303 | 285 | +$2.90 | 242 | +$2.10 |  | +$9.57 | +$13.09 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 303 | 267 | +$6.41 | 242 | +$4.38 |  | +$24.38 | +$30.28 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 303 | 281 | +$6.45 | 242 | +$3.94 |  | +$23.45 | +$30.17 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 303 | 286 | +$3.57 | 242 | +$2.14 |  | +$14.17 | +$16.68 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 303 | 218 | +$1.68 | 242 | +$1.84 |  | -$1.01 | +$4.87 |
| SL 5m, 3 min left, fav 90-97c, no stop | 279 | 265 | +$5.90 | 244 | +$6.89 |  | +$26.09 | +$27.99 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 276 | 185 | +$0.04 | 243 | +$1.03 |  | -$1.75 | -$0.23 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 276 | 223 | +$2.19 | 243 | +$2.51 |  | -$0.12 | +$8.55 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 276 | 259 | +$4.25 | 243 | +$6.52 |  | +$19.82 | +$20.27 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 276 | 216 | +$1.82 | 243 | +$2.44 |  | +$4.24 | +$7.23 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 276 | 241 | +$1.15 | 243 | +$3.04 |  | -$5.51 | +$2.87 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 276 | 261 | +$5.39 | 243 | +$6.32 |  | +$22.74 | +$25.37 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 276 | 185 | +$0.04 | 243 | +$1.03 |  | -$1.75 | -$0.23 |
| SL 15m, 3 min left, fav 90-97c, no stop | 83 | 78 | +$0.72 | 71 | -$0.37 |  | +$0.38 | +$2.52 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 83 | 62 | +$1.54 | 71 | +$0.82 |  | +$3.78 | +$5.96 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 83 | 69 | +$1.19 | 71 | +$0.04 |  | +$4.93 | +$5.26 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 83 | 78 | +$1.23 | 71 | +$0.20 |  | +$2.93 | +$5.07 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 83 | 66 | +$0.87 | 71 | -$0.35 |  | +$2.80 | +$2.98 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 83 | 72 | +$0.48 | 71 | -$0.23 |  | +$4.47 | +$1.93 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 83 | 78 | +$1.09 | 71 | -$0.12 |  | +$2.21 | +$4.34 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 83 | 62 | +$1.54 | 71 | +$0.82 |  | +$3.78 | +$5.96 |
| SL 15m, 5 min left, fav 90-97c, no stop | 106 | 100 | +$1.37 | 98 | +$0.57 |  | +$1.17 | +$5.58 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 105 | 70 | +$0.80 | 97 | +$0.36 |  | +$3.19 | +$2.90 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 105 | 83 | +$0.90 | 97 | +$0.73 |  | +$1.92 | +$5.14 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 105 | 97 | +$0.98 | 97 | +$0.11 |  | -$1.47 | +$3.47 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 105 | 79 | +$1.74 | 97 | +$0.82 |  | +$5.39 | +$7.64 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 105 | 93 | +$2.18 | 97 | +$1.43 |  | +$5.21 | +$9.18 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 105 | 97 | +$0.93 | 97 | -$0.02 |  | -$1.81 | +$3.21 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 105 | 70 | +$0.80 | 97 | +$0.36 |  | +$3.19 | +$2.90 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 3193 | 1545 | -$341.71 |
| rest: favorite 70-90c | 1757 | 1249 | -$90.56 |
| rest: 3c under model | 3128 | 1480 | -$347.40 |
| rest: 15m at best bid | 1102 | 550 | -$50.94 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 13514 | $65405.00 | -$5025.00 | 56420 | 101c |
| pair bot: bid and 2c under | 22441 | $110874.00 | -$8474.00 | 97060 | 102c |
| pair bot: tight balance | 11030 | $55600.40 | -$3910.40 | 48890 | 104c |
| pair bot: all window, no balancing | 70760 | $305969.50 | -$25859.50 | 270710 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 14 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$11.08 | 46 | +$3.23 | 35 | +$7.86 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$6.89 | 118 | +$0.34 | 126 | +$6.55 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$6.52 | 118 | -$0.39 | 125 | +$6.90 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$6.32 | 118 | -$0.19 | 125 | +$6.51 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$6.09 | 85 | +$3.95 | 95 | +$2.14 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.38 | 112 | +$0.11 | 130 | +$4.27 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.94 | 112 | +$0.57 | 130 | +$3.37 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$3.04 | 118 | -$0.22 | 125 | +$3.25 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$2.51 | 118 | +$0.76 | 125 | +$1.75 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$2.44 | 118 | +$0.70 | 125 | +$1.74 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.39 | 25 | +$2.15 | 17 | +$0.24 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.14 | 112 | -$2.34 | 130 | +$4.48 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$2.10 | 112 | -$2.07 | 130 | +$4.17 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$2.07 | 11 | +$0.22 | 17 | +$1.86 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.84 | 112 | +$0.51 | 130 | +$1.33 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.84 | 112 | +$0.51 | 130 | +$1.33 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$1.83 | 112 | -$2.70 | 131 | +$4.52 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.72 | 112 | +$0.38 | 130 | +$1.34 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$1.67 | 20 | +$1.67 | 14 | -$0.00 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$1.43 | 49 | +$0.20 | 48 | +$1.24 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.03 | 118 | +$1.38 | 125 | -$0.35 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.03 | 118 | +$1.38 | 125 | -$0.35 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$0.82 | 49 | -$0.23 | 48 | +$1.05 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.82 | 34 | +$0.52 | 37 | +$0.30 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.82 | 34 | +$0.52 | 37 | +$0.30 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$0.73 | 49 | -$0.63 | 48 | +$1.37 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$0.57 | 50 | -$0.62 | 48 | +$1.19 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.54 | 11 | +$0.60 | 19 | -$0.06 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.36 | 49 | -$0.24 | 48 | +$0.60 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.36 | 49 | -$0.24 | 48 | +$0.60 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.20 | 34 | +$1.72 | 37 | -$1.52 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$0.11 | 49 | -$0.45 | 48 | +$0.56 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | +$0.04 | 34 | +$0.17 | 37 | -$0.14 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.02 | 49 | -$0.45 | 48 | +$0.44 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.12 | 34 | +$1.65 | 37 | -$1.77 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.23 | 34 | +$0.79 | 37 | -$1.01 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.35 | 34 | +$0.41 | 37 | -$0.77 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.37 | 34 | +$1.61 | 37 | -$1.98 | losing |
| JUMP, hold to end [No] | -$0.57 | 204 | -$4.03 | 207 | +$3.46 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$2.24 | 36 | -$2.51 | 29 | +$0.26 | losing |
| JUMP, sell when bid beats model [No] | -$3.31 | 203 | -$3.67 | 207 | +$0.36 | losing |
| near close underdog 5m | -$4.27 | 4 | -$4.27 | 0 | +$0.00 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$6.20 | 203 | -$3.92 | 207 | -$2.28 | losing |
| 15m momentum, 11 min left | -$11.76 | 171 | +$2.59 | 183 | -$14.36 | losing |
| stream copy: 92%+ or call at 1:00 | -$14.49 | 803 | -$14.24 | 816 | -$0.25 | losing |
| stream copy: lock at 92%+ | -$14.63 | 705 | -$12.81 | 699 | -$1.82 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$19.40 | 30 | -$13.86 | 33 | -$5.54 | losing |
| 15m fade, 1 min left | -$21.17 | 11 | -$5.79 | 19 | -$15.38 | losing |
| JUMP, sell when bid beats model [Both] | -$22.86 | 350 | -$8.28 | 374 | -$14.57 | losing |
| JUMP any second, sell when bid beats model [No] | -$23.41 | 552 | -$11.71 | 519 | -$11.70 | losing |
| JUMP, hold to end [Both] | -$23.56 | 351 | -$7.15 | 375 | -$16.42 | losing |
| JUMP, sell +50% / -50% [Both] | -$25.19 | 350 | -$11.39 | 374 | -$13.80 | losing |
| JUMP, sell +50% / -50% [Up] | -$26.92 | 192 | -$12.12 | 212 | -$14.81 | losing |
| JUMP, sell when bid beats model [Up] | -$27.84 | 192 | -$10.07 | 212 | -$17.76 | losing |
| JUMP, hold to end [Up] | -$34.98 | 192 | -$10.35 | 213 | -$24.63 | losing |
| JUMP any second, sell when bid beats model [Both] | -$54.59 | 766 | -$27.31 | 780 | -$27.28 | losing |
| JUMP any second, sell when bid beats model [Up] | -$60.00 | 528 | -$34.16 | 565 | -$25.84 | losing |
| 5m buy the 15c dip, sell +10% | -$232.49 | 630 | -$128.49 | 640 | -$104.00 | losing |
