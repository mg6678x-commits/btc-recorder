# Paper results

Updated 2026-12-24 18:10 UTC. 4071 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 101 | 95 | +$2.10 | 84 | +$1.62 |  | +$10.67 | +$10.00 |
| 15m, 3 min left, 90-95c, BTC $50+ | 75 | 69 | -$0.21 | 59 | -$0.57 |  | +$3.98 | -$1.38 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 65 | 60 | +$2.77 | 47 | +$0.70 |  | +$9.87 | +$11.90 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 197 | 132 | -$1.87 | 130 | -$4.48 |  | -$12.40 | -$13.35 |
| 5m underdog, 2 min left, 25-40c | 241 | 72 | +$1.82 | 153 | -$8.84 |  | -$5.31 | +$23.34 |
| 5m volatility gap 3 sigma, 4 min left | 70 | 67 | +$5.08 | 52 | +$4.09 |  | +$25.43 | +$27.90 |
| 15m momentum, 11 min left | 773 | 475 | +$6.97 | 651 | -$11.40 |  | -$6.96 | -$7.38 |
| 15m fade, 1 min left | 76 | 32 | -$30.52 | 56 | -$31.31 |  | -$58.19 | -$88.07 |
| 15m BTC-only model, 2 min left, 12c edge | 172 | 43 | -$40.33 | 131 | -$43.88 |  | -$60.88 | -$78.27 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 379 | 337 | +$14.39 | 297 | +$8.43 |  | +$50.60 | +$70.15 |
| 5m buy the 15c dip, sell +10% | 2779 | 2014 | -$318.74 | 2379 | -$435.70 |  | -$901.81 | -$1376.02 |
| JUMP, sell when bid beats model [Up] | 1068 | 731 | -$21.57 | 743 | -$22.76 | -$62.99 | -$73.94 | -$95.66 |
| JUMP, sell when bid beats model [No] | 1068 | 674 | +$2.21 | 770 | -$14.88 | +$20.82 | +$15.27 | +$20.00 |
| JUMP, sell when bid beats model [Both] | 1847 | 1235 | -$18.06 | 1363 | -$26.68 | -$35.61 | -$67.51 | -$76.28 |
| JUMP, sell +50% / -50% [Up] | 1068 | 765 | -$12.82 | 743 | -$27.04 | -$59.31 | -$17.12 | -$43.55 |
| JUMP, sell +50% / -50% [No] | 1068 | 787 | +$3.51 | 770 | -$7.90 | +$19.30 | +$31.01 | +$23.10 |
| JUMP, sell +50% / -50% [Both] | 1847 | 1363 | -$3.89 | 1363 | -$24.01 | -$32.50 | +$34.58 | -$5.17 |
| JUMP, hold to end [Up] | 1074 | 835 | -$42.85 | 748 | -$39.19 | -$135.21 | -$181.59 | -$202.26 |
| JUMP, hold to end [No] | 1074 | 866 | +$6.52 | 773 | +$1.27 | +$45.81 | +$48.44 | +$27.09 |
| JUMP, hold to end [Both] | 1856 | 1499 | -$19.39 | 1370 | -$28.24 | -$62.06 | -$25.79 | -$76.44 |
| JUMP any second, sell when bid beats model [Up] | 2016 | 1113 | -$27.39 | 2007 | -$68.48 | -$43.54 | -$80.79 | -$92.64 |
| JUMP any second, sell when bid beats model [No] | 1974 | 908 | -$26.00 | 1962 | -$76.46 | -$15.72 | -$76.38 | -$83.97 |
| JUMP any second, sell when bid beats model [Both] | 2878 | 1579 | -$37.69 | 2867 | -$87.99 | -$33.43 | -$145.93 | -$149.24 |
| stream copy: lock at 92%+ | 2596 | 2400 | -$11.25 | 2581 | -$16.25 |  | -$32.91 | -$51.88 |
| stream copy: 92%+ or call at 1:00 | 3031 | 2709 | -$23.91 | 3003 | -$23.90 |  | -$54.83 | -$101.26 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 578 | 542 | +$1.70 | 460 | +$1.71 |  | -$5.22 | +$5.94 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 576 | 411 | +$1.74 | 458 | +$1.61 |  | -$3.55 | +$4.43 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 576 | 479 | +$3.76 | 458 | +$1.58 |  | +$9.23 | +$15.72 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 576 | 537 | +$1.04 | 458 | +$0.76 |  | -$9.83 | +$2.24 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 576 | 496 | +$7.09 | 458 | +$3.95 |  | +$20.52 | +$31.88 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 576 | 522 | +$4.73 | 458 | +$2.68 |  | +$10.26 | +$21.40 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 576 | 540 | +$2.08 | 458 | +$1.97 |  | -$3.68 | +$7.85 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 576 | 411 | +$1.71 | 458 | +$1.61 |  | -$3.72 | +$4.27 |
| SL 5m, 3 min left, fav 90-97c, no stop | 470 | 448 | +$11.80 | 410 | +$11.86 |  | +$52.41 | +$56.74 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 466 | 329 | +$2.99 | 408 | +$2.84 |  | +$6.68 | +$11.72 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 466 | 389 | +$7.31 | 408 | +$6.15 |  | +$19.05 | +$32.58 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 466 | 441 | +$10.80 | 408 | +$11.93 |  | +$49.34 | +$52.24 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 466 | 380 | +$7.25 | 408 | +$6.74 |  | +$22.44 | +$32.48 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 466 | 418 | +$8.86 | 408 | +$9.76 |  | +$26.61 | +$40.27 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 466 | 443 | +$11.55 | 408 | +$11.54 |  | +$50.37 | +$55.43 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 466 | 329 | +$2.99 | 408 | +$2.84 |  | +$6.68 | +$11.72 |
| SL 15m, 3 min left, fav 90-97c, no stop | 171 | 159 | -$0.63 | 146 | -$1.33 |  | -$6.78 | -$3.83 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 171 | 121 | +$1.50 | 146 | +$0.74 |  | +$1.85 | +$4.43 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 171 | 140 | +$0.89 | 146 | -$0.58 |  | +$3.38 | +$2.98 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 171 | 159 | +$1.74 | 146 | +$0.93 |  | +$4.80 | +$7.98 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 171 | 137 | +$0.14 | 146 | -$0.93 |  | -$3.52 | -$1.89 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 171 | 149 | -$0.59 | 146 | -$1.35 |  | -$1.91 | -$3.79 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 171 | 159 | +$0.45 | 146 | -$0.35 |  | -$1.35 | +$1.60 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 171 | 121 | +$1.50 | 146 | +$0.74 |  | +$1.85 | +$4.43 |
| SL 15m, 5 min left, fav 90-97c, no stop | 191 | 183 | +$4.95 | 174 | +$4.41 |  | +$17.85 | +$23.40 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 190 | 134 | +$2.32 | 173 | +$1.11 |  | +$6.65 | +$9.43 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 190 | 159 | +$3.03 | 173 | +$2.38 |  | +$8.83 | +$15.36 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 190 | 179 | +$4.42 | 173 | +$3.77 |  | +$13.66 | +$20.48 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 190 | 152 | +$2.55 | 173 | +$2.40 |  | +$5.33 | +$11.02 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 190 | 171 | +$4.16 | 173 | +$3.64 |  | +$12.98 | +$18.95 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 190 | 179 | +$4.28 | 173 | +$3.30 |  | +$12.87 | +$19.77 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 190 | 134 | +$2.32 | 173 | +$1.11 |  | +$6.65 | +$9.43 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 5934 | 2887 | -$527.58 |
| rest: favorite 70-90c | 3232 | 2289 | -$178.02 |
| rest: 3c under model | 5803 | 2755 | -$540.67 |
| rest: 15m at best bid | 2036 | 1017 | -$96.91 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 25117 | $121687.90 | -$9507.90 | 104750 | 101c |
| pair bot: bid and 2c under | 41769 | $206615.50 | -$16015.50 | 180850 | 103c |
| pair bot: tight balance | 20588 | $103908.60 | -$7618.60 | 91430 | 104c |
| pair bot: all window, no balancing | 131222 | $566226.10 | -$52136.10 | 498840 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 20 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$11.93 | 227 | +$5.23 | 181 | +$6.70 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$11.86 | 228 | +$5.60 | 182 | +$6.26 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$11.54 | 227 | +$5.04 | 181 | +$6.50 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$9.76 | 227 | +$1.75 | 181 | +$8.01 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$8.43 | 168 | +$6.27 | 129 | +$2.17 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$6.74 | 227 | +$1.15 | 181 | +$5.59 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$6.15 | 227 | +$1.22 | 181 | +$4.93 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$4.41 | 84 | -$0.50 | 90 | +$4.91 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$4.09 | 26 | +$1.85 | 26 | +$2.24 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.95 | 225 | +$3.47 | 233 | +$0.48 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$3.77 | 83 | -$0.96 | 90 | +$4.73 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$3.64 | 83 | +$0.36 | 90 | +$3.28 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.30 | 83 | -$1.09 | 90 | +$4.39 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$2.84 | 227 | +$0.21 | 181 | +$2.64 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$2.84 | 227 | +$0.21 | 181 | +$2.64 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.68 | 225 | +$3.38 | 233 | -$0.69 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.40 | 83 | -$0.03 | 90 | +$2.44 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$2.38 | 83 | -$0.34 | 90 | +$2.72 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.97 | 225 | +$0.88 | 233 | +$1.09 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$1.71 | 226 | +$0.57 | 234 | +$1.14 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.62 | 40 | +$2.25 | 44 | -$0.64 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.61 | 225 | +$1.35 | 233 | +$0.26 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.61 | 225 | +$1.35 | 233 | +$0.26 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.58 | 225 | +$1.21 | 233 | +$0.37 | holding up |
| JUMP, hold to end [No] | +$1.27 | 381 | -$0.08 | 392 | +$1.35 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$1.11 | 83 | -$0.30 | 90 | +$1.41 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$1.11 | 83 | -$0.30 | 90 | +$1.41 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.93 | 64 | -$0.17 | 82 | +$1.10 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$0.76 | 225 | +$1.16 | 233 | -$0.40 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.74 | 64 | +$0.67 | 82 | +$0.07 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.74 | 64 | +$0.67 | 82 | +$0.07 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.70 | 26 | +$0.10 | 21 | +$0.60 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.35 | 64 | -$0.48 | 82 | +$0.13 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.57 | 34 | +$1.67 | 25 | -$2.24 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.58 | 64 | -$0.33 | 82 | -$0.25 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.93 | 64 | -$0.72 | 82 | -$0.21 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.33 | 64 | -$0.74 | 82 | -$0.60 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.35 | 64 | -$0.60 | 82 | -$0.76 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.48 | 65 | -$2.24 | 65 | -$2.24 | losing |
| JUMP, sell +50% / -50% [No] | -$7.90 | 380 | -$5.33 | 390 | -$2.57 | losing |
| near close underdog 5m | -$8.53 | 4 | -$4.27 | 4 | -$4.26 | unproven: under 30 trades |
| 5m underdog, 2 min left, 25-40c | -$8.84 | 76 | +$3.74 | 77 | -$12.58 | losing |
| 15m momentum, 11 min left | -$11.40 | 328 | -$9.42 | 323 | -$1.98 | losing |
| JUMP, sell when bid beats model [No] | -$14.88 | 380 | -$0.78 | 390 | -$14.10 | losing |
| stream copy: lock at 92%+ | -$16.25 | 1312 | -$11.79 | 1269 | -$4.46 | losing |
| JUMP, sell when bid beats model [Up] | -$22.76 | 366 | -$25.36 | 377 | +$2.60 | losing |
| stream copy: 92%+ or call at 1:00 | -$23.90 | 1505 | -$9.12 | 1498 | -$14.79 | losing |
| JUMP, sell +50% / -50% [Both] | -$24.01 | 664 | -$23.72 | 699 | -$0.29 | losing |
| JUMP, sell when bid beats model [Both] | -$26.68 | 664 | -$19.83 | 699 | -$6.85 | losing |
| JUMP, sell +50% / -50% [Up] | -$27.04 | 366 | -$26.14 | 377 | -$0.90 | losing |
| JUMP, hold to end [Both] | -$28.24 | 665 | -$23.30 | 705 | -$4.95 | losing |
| 15m fade, 1 min left | -$31.31 | 27 | -$20.48 | 29 | -$10.83 | losing |
| JUMP, hold to end [Up] | -$39.19 | 366 | -$32.32 | 382 | -$6.87 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$43.88 | 60 | -$18.74 | 71 | -$25.15 | losing |
| JUMP any second, sell when bid beats model [Up] | -$68.48 | 1009 | -$50.82 | 998 | -$17.66 | losing |
| JUMP any second, sell when bid beats model [No] | -$76.46 | 996 | -$19.02 | 966 | -$57.44 | losing |
| JUMP any second, sell when bid beats model [Both] | -$87.99 | 1434 | -$46.95 | 1433 | -$41.04 | losing |
| 5m buy the 15c dip, sell +10% | -$435.70 | 1178 | -$220.70 | 1201 | -$215.00 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 599 | 396 | +$19.78 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 440 | 293 | +$1.46 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 589 | 393 | +$19.45 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 432 | 293 | +$7.45 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 551 | 388 | +$38.00 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 406 | 288 | +$19.90 | -$14.90 | -$1.62 |
