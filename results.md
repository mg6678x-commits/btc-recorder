# Paper results

Updated 2026-12-19 21:32 UTC. 2235 windows traded. No real money.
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
| 5m underdog, 2 min left, 25-40c | 138 | 46 | +$20.27 | 81 | +$11.08 |  | +$25.59 | +$52.68 |
| 5m volatility gap 3 sigma, 4 min left | 37 | 36 | +$2.95 | 28 | +$2.07 |  | +$17.59 | +$17.59 |
| 15m momentum, 11 min left | 434 | 260 | +$2.85 | 359 | -$10.99 |  | +$15.52 | +$3.78 |
| 15m fade, 1 min left | 40 | 15 | -$16.16 | 31 | -$22.24 |  | -$28.12 | -$40.56 |
| 15m BTC-only model, 2 min left, 12c edge | 92 | 25 | -$8.57 | 64 | -$20.45 |  | -$19.88 | -$31.18 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 234 | 211 | +$10.85 | 181 | +$6.19 |  | +$42.18 | +$54.28 |
| 5m buy the 15c dip, sell +10% | 1511 | 1091 | -$192.26 | 1291 | -$238.58 |  | -$550.65 | -$811.01 |
| JUMP, sell when bid beats model [Up] | 576 | 366 | -$34.01 | 412 | -$27.40 | -$94.79 | -$86.33 | -$137.01 |
| JUMP, sell when bid beats model [No] | 596 | 378 | +$7.04 | 418 | -$4.47 | +$18.85 | +$23.89 | +$38.22 |
| JUMP, sell when bid beats model [Both] | 997 | 645 | -$22.17 | 738 | -$24.32 | -$64.10 | -$80.51 | -$89.49 |
| JUMP, sell +50% / -50% [Up] | 576 | 390 | -$23.77 | 412 | -$25.01 | -$77.22 | -$47.23 | -$89.57 |
| JUMP, sell +50% / -50% [No] | 596 | 437 | -$0.20 | 418 | -$5.03 | +$1.84 | +$16.88 | +$2.51 |
| JUMP, sell +50% / -50% [Both] | 997 | 716 | -$18.24 | 738 | -$22.73 | -$68.49 | -$27.75 | -$78.80 |
| JUMP, hold to end [Up] | 578 | 431 | -$43.31 | 413 | -$33.75 | -$124.85 | -$136.32 | -$189.72 |
| JUMP, hold to end [No] | 598 | 483 | +$0.67 | 419 | -$2.08 | +$30.12 | +$30.91 | +$0.70 |
| JUMP, hold to end [Both] | 1000 | 798 | -$22.22 | 740 | -$24.59 | -$59.62 | -$58.50 | -$106.21 |
| JUMP any second, sell when bid beats model [Up] | 1115 | 594 | -$40.96 | 1108 | -$61.64 | -$70.15 | -$105.53 | -$154.55 |
| JUMP any second, sell when bid beats model [No] | 1091 | 514 | +$3.42 | 1085 | -$25.34 | +$17.04 | -$3.35 | +$9.47 |
| JUMP any second, sell when bid beats model [Both] | 1574 | 863 | -$28.92 | 1567 | -$56.24 | -$33.87 | -$115.37 | -$120.54 |
| stream copy: lock at 92%+ | 1430 | 1316 | -$11.75 | 1423 | -$14.36 |  | -$41.71 | -$56.45 |
| stream copy: 92%+ or call at 1:00 | 1659 | 1480 | -$13.62 | 1643 | -$16.09 |  | -$34.30 | -$58.57 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 308 | 291 | +$3.49 | 246 | +$2.08 |  | +$13.60 | +$16.27 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 307 | 221 | +$1.82 | 245 | +$1.87 |  | -$0.86 | +$5.48 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 307 | 258 | +$3.41 | 245 | +$1.69 |  | +$12.32 | +$15.26 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 307 | 289 | +$3.23 | 245 | +$2.36 |  | +$10.69 | +$14.74 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 307 | 271 | +$6.74 | 245 | +$4.64 |  | +$25.50 | +$31.93 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 307 | 285 | +$6.78 | 245 | +$4.20 |  | +$24.57 | +$31.82 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 307 | 290 | +$3.90 | 245 | +$2.39 |  | +$15.29 | +$18.33 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 307 | 221 | +$1.79 | 245 | +$1.87 |  | -$1.03 | +$5.32 |
| SL 5m, 3 min left, fav 90-97c, no stop | 280 | 266 | +$5.97 | 245 | +$6.96 |  | +$26.46 | +$28.35 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 277 | 185 | -$0.07 | 244 | +$0.93 |  | -$2.09 | -$0.79 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 277 | 223 | +$1.94 | 244 | +$2.28 |  | -$1.34 | +$7.33 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 277 | 260 | +$4.33 | 244 | +$6.59 |  | +$20.19 | +$20.64 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 277 | 216 | +$1.70 | 244 | +$2.29 |  | +$3.62 | +$6.61 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 277 | 242 | +$1.22 | 244 | +$3.11 |  | -$5.14 | +$3.23 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 277 | 262 | +$5.47 | 244 | +$6.39 |  | +$23.11 | +$25.73 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 277 | 185 | -$0.07 | 244 | +$0.93 |  | -$2.09 | -$0.79 |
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
| rest: at best bid | 3240 | 1568 | -$348.81 |
| rest: favorite 70-90c | 1789 | 1272 | -$91.49 |
| rest: 3c under model | 3173 | 1501 | -$352.45 |
| rest: 15m at best bid | 1118 | 558 | -$51.04 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 13718 | $66412.90 | -$5112.90 | 57250 | 101c |
| pair bot: bid and 2c under | 22801 | $112694.50 | -$8644.50 | 98650 | 102c |
| pair bot: tight balance | 11203 | $56485.50 | -$3985.50 | 49660 | 104c |
| pair bot: all window, no balancing | 71858 | $310722.90 | -$26462.90 | 274830 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 13 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$11.08 | 48 | +$5.29 | 33 | +$5.80 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$6.96 | 119 | -$0.67 | 126 | +$7.63 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$6.59 | 119 | -$1.39 | 125 | +$7.98 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$6.39 | 119 | -$1.19 | 125 | +$7.59 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$6.19 | 85 | +$3.95 | 96 | +$2.24 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.64 | 113 | +$0.24 | 132 | +$4.40 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$4.20 | 113 | +$0.70 | 132 | +$3.50 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$3.11 | 119 | -$0.80 | 125 | +$3.91 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.39 | 113 | -$2.21 | 132 | +$4.61 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.39 | 26 | +$2.22 | 16 | +$0.17 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$2.36 | 113 | -$1.94 | 132 | +$4.30 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$2.29 | 119 | +$0.51 | 125 | +$1.78 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$2.28 | 119 | +$0.52 | 125 | +$1.76 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$2.08 | 113 | -$2.57 | 133 | +$4.65 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$2.07 | 11 | +$0.22 | 17 | +$1.86 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.87 | 113 | +$0.64 | 132 | +$1.23 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.87 | 113 | +$0.64 | 132 | +$1.23 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.69 | 113 | +$0.51 | 132 | +$1.18 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$1.67 | 21 | +$1.74 | 13 | -$0.07 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$1.43 | 49 | +$0.20 | 48 | +$1.24 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.93 | 119 | +$1.25 | 125 | -$0.32 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.93 | 119 | +$1.25 | 125 | -$0.32 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$0.82 | 49 | -$0.23 | 48 | +$1.05 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.82 | 35 | +$0.59 | 36 | +$0.23 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.82 | 35 | +$0.59 | 36 | +$0.23 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$0.73 | 49 | -$0.63 | 48 | +$1.37 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$0.57 | 50 | -$0.62 | 48 | +$1.19 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.54 | 11 | +$0.60 | 19 | -$0.06 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.36 | 49 | -$0.24 | 48 | +$0.60 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.36 | 49 | -$0.24 | 48 | +$0.60 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.20 | 35 | +$1.79 | 36 | -$1.59 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$0.11 | 49 | -$0.45 | 48 | +$0.56 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | +$0.04 | 35 | +$0.24 | 36 | -$0.21 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.02 | 49 | -$0.45 | 48 | +$0.44 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.12 | 35 | +$1.72 | 36 | -$1.84 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.23 | 35 | +$0.86 | 36 | -$1.09 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.35 | 35 | +$0.48 | 36 | -$0.84 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.37 | 35 | +$1.68 | 36 | -$2.05 | losing |
| JUMP, hold to end [No] | -$2.08 | 205 | -$3.90 | 214 | +$1.82 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$2.24 | 36 | -$2.51 | 29 | +$0.26 | losing |
| near close underdog 5m | -$4.27 | 4 | -$4.27 | 0 | +$0.00 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$4.47 | 204 | -$3.54 | 214 | -$0.93 | losing |
| JUMP, sell +50% / -50% [No] | -$5.03 | 204 | -$3.79 | 214 | -$1.25 | losing |
| 15m momentum, 11 min left | -$10.99 | 173 | +$2.31 | 186 | -$13.31 | losing |
| stream copy: lock at 92%+ | -$14.36 | 715 | -$14.29 | 708 | -$0.07 | losing |
| stream copy: 92%+ or call at 1:00 | -$16.09 | 815 | -$17.76 | 828 | +$1.67 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$20.45 | 31 | -$14.92 | 33 | -$5.53 | losing |
| 15m fade, 1 min left | -$22.24 | 11 | -$5.79 | 20 | -$16.45 | losing |
| JUMP, sell +50% / -50% [Both] | -$22.73 | 354 | -$12.28 | 384 | -$10.44 | losing |
| JUMP, sell when bid beats model [Both] | -$24.32 | 354 | -$8.98 | 384 | -$15.34 | losing |
| JUMP, hold to end [Both] | -$24.59 | 355 | -$8.92 | 385 | -$15.67 | losing |
| JUMP, sell +50% / -50% [Up] | -$25.01 | 195 | -$13.13 | 217 | -$11.88 | losing |
| JUMP any second, sell when bid beats model [No] | -$25.34 | 558 | -$12.05 | 527 | -$13.29 | losing |
| JUMP, sell when bid beats model [Up] | -$27.40 | 195 | -$10.90 | 217 | -$16.50 | losing |
| JUMP, hold to end [Up] | -$33.75 | 195 | -$12.25 | 218 | -$21.50 | losing |
| JUMP any second, sell when bid beats model [Both] | -$56.24 | 777 | -$27.07 | 790 | -$29.17 | losing |
| JUMP any second, sell when bid beats model [Up] | -$61.64 | 538 | -$33.04 | 570 | -$28.60 | losing |
| 5m buy the 15c dip, sell +10% | -$238.58 | 640 | -$129.43 | 651 | -$109.15 | losing |
