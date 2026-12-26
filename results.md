# Paper results

Updated 2026-12-26 00:20 UTC. 4554 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 113 | 106 | +$2.05 | 94 | +$1.35 |  | +$9.51 | +$9.66 |
| 15m, 3 min left, 90-95c, BTC $50+ | 84 | 77 | -$0.51 | 66 | -$1.08 |  | +$1.61 | -$2.95 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 68 | 63 | +$3.19 | 49 | +$0.94 |  | +$12.01 | +$14.03 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 216 | 143 | -$5.14 | 142 | -$7.70 |  | -$23.53 | -$30.56 |
| 5m underdog, 2 min left, 25-40c | 275 | 86 | +$12.21 | 176 | -$2.02 |  | +$10.33 | +$39.04 |
| 5m volatility gap 3 sigma, 4 min left | 75 | 71 | +$4.38 | 57 | +$3.41 |  | +$21.96 | +$24.42 |
| 15m momentum, 11 min left | 865 | 530 | +$1.81 | 731 | -$14.71 |  | -$17.48 | -$29.77 |
| 15m fade, 1 min left | 80 | 33 | +$15.40 | 60 | +$14.44 |  | -$13.29 | -$44.18 |
| 15m BTC-only model, 2 min left, 12c edge | 189 | 48 | -$33.99 | 142 | -$52.48 |  | -$59.18 | -$76.57 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 414 | 367 | +$14.58 | 326 | +$9.28 |  | +$54.30 | +$70.96 |
| 5m buy the 15c dip, sell +10% | 3115 | 2254 | -$371.16 | 2665 | -$513.93 |  | -$1063.98 | -$1600.32 |
| JUMP, sell when bid beats model [Up] | 1190 | 815 | -$21.70 | 836 | -$22.02 | -$59.70 | -$75.29 | -$98.26 |
| JUMP, sell when bid beats model [No] | 1201 | 760 | +$3.31 | 876 | -$12.62 | +$21.00 | +$15.96 | +$33.54 |
| JUMP, sell when bid beats model [Both] | 2069 | 1381 | -$19.16 | 1543 | -$25.45 | -$39.97 | -$67.71 | -$84.16 |
| JUMP, sell +50% / -50% [Up] | 1190 | 854 | -$13.61 | 836 | -$28.24 | -$53.82 | -$17.73 | -$45.30 |
| JUMP, sell +50% / -50% [No] | 1201 | 887 | +$5.27 | 876 | -$4.29 | +$20.71 | +$43.37 | +$35.21 |
| JUMP, sell +50% / -50% [Both] | 2069 | 1527 | -$4.49 | 1543 | -$22.45 | -$32.65 | +$27.73 | -$13.94 |
| JUMP, hold to end [Up] | 1196 | 933 | -$42.13 | 841 | -$40.58 | -$125.26 | -$169.13 | -$191.46 |
| JUMP, hold to end [No] | 1209 | 974 | +$6.32 | 879 | +$4.41 | +$47.89 | +$58.43 | +$28.21 |
| JUMP, hold to end [Both] | 2080 | 1678 | -$21.63 | 1550 | -$31.93 | -$63.96 | -$38.04 | -$91.81 |
| JUMP any second, sell when bid beats model [Up] | 2245 | 1243 | -$27.81 | 2234 | -$73.99 | -$35.37 | -$84.14 | -$106.39 |
| JUMP any second, sell when bid beats model [No] | 2219 | 1031 | -$19.87 | 2205 | -$76.58 | -$8.82 | -$78.18 | -$55.80 |
| JUMP any second, sell when bid beats model [Both] | 3226 | 1777 | -$35.89 | 3213 | -$95.30 | -$24.97 | -$161.15 | -$158.75 |
| stream copy: lock at 92%+ | 2902 | 2682 | -$12.84 | 2884 | -$18.78 |  | -$50.12 | -$61.96 |
| stream copy: 92%+ or call at 1:00 | 3393 | 3037 | -$18.15 | 3362 | -$20.49 |  | -$44.19 | -$75.57 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 638 | 600 | +$4.37 | 508 | +$4.88 |  | +$6.23 | +$19.11 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 635 | 449 | +$1.43 | 505 | +$0.52 |  | -$3.72 | +$3.48 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 635 | 526 | +$4.29 | 505 | +$1.15 |  | +$11.35 | +$18.85 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 635 | 594 | +$3.68 | 505 | +$3.85 |  | +$1.44 | +$15.21 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 635 | 542 | +$7.47 | 505 | +$4.42 |  | +$23.16 | +$33.94 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 635 | 576 | +$6.67 | 505 | +$4.17 |  | +$19.06 | +$31.08 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 635 | 597 | +$4.70 | 505 | +$5.07 |  | +$7.54 | +$20.77 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 635 | 449 | +$1.40 | 505 | +$0.52 |  | -$3.88 | +$3.32 |
| SL 5m, 3 min left, fav 90-97c, no stop | 520 | 493 | +$9.85 | 456 | +$9.66 |  | +$44.68 | +$46.62 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 516 | 366 | +$3.85 | 454 | +$3.30 |  | +$10.20 | +$15.57 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 516 | 431 | +$8.07 | 454 | +$6.06 |  | +$23.82 | +$36.80 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 516 | 486 | +$8.85 | 454 | +$9.73 |  | +$41.62 | +$42.12 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 516 | 421 | +$7.53 | 454 | +$6.45 |  | +$24.60 | +$34.03 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 516 | 461 | +$8.31 | 454 | +$8.08 |  | +$24.87 | +$38.21 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 516 | 488 | +$9.60 | 454 | +$9.34 |  | +$42.64 | +$45.31 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 516 | 366 | +$3.85 | 454 | +$3.30 |  | +$10.20 | +$15.57 |
| SL 15m, 3 min left, fav 90-97c, no stop | 189 | 176 | -$0.34 | 162 | -$0.52 |  | -$6.21 | -$2.45 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 189 | 132 | +$0.97 | 162 | +$1.19 |  | +$0.30 | +$1.82 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 189 | 153 | +$0.47 | 162 | -$0.10 |  | +$1.66 | +$0.84 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 189 | 175 | +$1.68 | 162 | +$1.63 |  | +$3.57 | +$7.45 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 189 | 149 | -$0.84 | 162 | -$1.27 |  | -$7.51 | -$6.89 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 189 | 164 | -$0.64 | 162 | -$0.69 |  | -$3.69 | -$4.27 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 189 | 175 | +$0.61 | 162 | +$0.13 |  | -$1.79 | +$2.18 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 189 | 132 | +$0.97 | 162 | +$1.19 |  | +$0.30 | +$1.82 |
| SL 15m, 5 min left, fav 90-97c, no stop | 216 | 207 | +$5.49 | 196 | +$4.70 |  | +$20.31 | +$26.05 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 214 | 150 | +$2.29 | 194 | +$0.81 |  | +$5.95 | +$8.81 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 214 | 177 | +$2.71 | 194 | +$1.91 |  | +$6.96 | +$13.52 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 214 | 201 | +$4.21 | 194 | +$3.32 |  | +$11.52 | +$19.25 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 214 | 169 | +$1.88 | 194 | +$1.37 |  | +$1.91 | +$7.30 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 214 | 191 | +$3.68 | 194 | +$2.77 |  | +$9.94 | +$16.32 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 214 | 201 | +$4.31 | 194 | +$2.97 |  | +$11.93 | +$19.74 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 214 | 150 | +$2.29 | 194 | +$0.81 |  | +$5.95 | +$8.81 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 6644 | 3235 | -$577.39 |
| rest: favorite 70-90c | 3607 | 2565 | -$181.60 |
| rest: 3c under model | 6499 | 3089 | -$594.13 |
| rest: 15m at best bid | 2278 | 1138 | -$113.39 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 28071 | $136018.40 | -$10498.40 | 117170 | 101c |
| pair bot: bid and 2c under | 46792 | $231472.60 | -$17662.60 | 202800 | 102c |
| pair bot: tight balance | 23054 | $116346.40 | -$8416.40 | 102450 | 104c |
| pair bot: all window, no balancing | 146924 | $633985.50 | -$57425.50 | 558810 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 25 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 15m fade, 1 min left | +$14.44 | 32 | -$21.88 | 28 | +$36.32 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$9.73 | 250 | +$6.94 | 204 | +$2.79 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$9.66 | 251 | +$7.31 | 205 | +$2.35 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$9.34 | 250 | +$6.74 | 204 | +$2.60 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$9.28 | 184 | +$6.68 | 142 | +$2.60 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.08 | 250 | +$3.46 | 204 | +$4.63 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$6.45 | 250 | +$2.31 | 204 | +$4.14 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$6.06 | 250 | +$2.32 | 204 | +$3.74 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.07 | 253 | +$2.99 | 252 | +$2.08 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$4.88 | 254 | +$2.67 | 254 | +$2.21 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$4.70 | 99 | +$0.68 | 97 | +$4.03 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.42 | 253 | +$4.51 | 252 | -$0.09 | watch: only one half is positive |
| JUMP, hold to end [No] | +$4.41 | 432 | -$4.40 | 447 | +$8.80 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$4.17 | 253 | +$3.62 | 252 | +$0.55 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$3.85 | 253 | +$2.95 | 252 | +$0.90 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.41 | 30 | +$2.29 | 27 | +$1.12 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$3.32 | 98 | +$0.21 | 96 | +$3.11 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.30 | 250 | +$0.79 | 204 | +$2.51 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.30 | 250 | +$0.79 | 204 | +$2.51 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.97 | 98 | +$0.09 | 96 | +$2.89 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.77 | 98 | +$1.54 | 96 | +$1.24 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.91 | 98 | +$0.84 | 96 | +$1.07 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.63 | 74 | -$0.68 | 88 | +$2.31 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.37 | 98 | +$0.93 | 96 | +$0.45 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.35 | 44 | +$1.46 | 50 | -$0.11 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.19 | 74 | +$0.78 | 88 | +$0.41 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$1.19 | 74 | +$0.78 | 88 | +$0.41 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.15 | 253 | +$1.56 | 252 | -$0.41 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.94 | 30 | +$0.54 | 19 | +$0.40 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.81 | 98 | +$0.47 | 96 | +$0.34 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.81 | 98 | +$0.47 | 96 | +$0.34 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.52 | 253 | +$1.64 | 252 | -$1.12 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.52 | 253 | +$1.64 | 252 | -$1.12 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.13 | 74 | -$0.99 | 88 | +$1.12 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.10 | 74 | -$0.36 | 88 | +$0.26 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.52 | 74 | -$1.24 | 88 | +$0.72 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.69 | 74 | -$0.85 | 88 | +$0.15 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.08 | 36 | +$0.74 | 30 | -$1.82 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.27 | 74 | -$0.82 | 88 | -$0.45 | losing |
| 5m underdog, 2 min left, 25-40c | -$2.02 | 82 | +$10.03 | 94 | -$12.05 | losing |
| JUMP, sell +50% / -50% [No] | -$4.29 | 431 | -$6.88 | 445 | +$2.59 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$7.70 | 65 | -$2.24 | 77 | -$5.46 | losing |
| near close underdog 5m | -$8.53 | 4 | -$4.27 | 4 | -$4.26 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$12.62 | 431 | -$6.74 | 445 | -$5.87 | losing |
| 15m momentum, 11 min left | -$14.71 | 368 | -$9.65 | 363 | -$5.06 | losing |
| stream copy: lock at 92%+ | -$18.78 | 1456 | -$14.16 | 1428 | -$4.62 | losing |
| stream copy: 92%+ or call at 1:00 | -$20.49 | 1682 | -$15.83 | 1680 | -$4.66 | losing |
| JUMP, sell when bid beats model [Up] | -$22.02 | 424 | -$27.52 | 412 | +$5.50 | losing |
| JUMP, sell +50% / -50% [Both] | -$22.45 | 760 | -$24.63 | 783 | +$2.18 | losing |
| JUMP, sell when bid beats model [Both] | -$25.45 | 760 | -$26.34 | 783 | +$0.89 | losing |
| JUMP, sell +50% / -50% [Up] | -$28.24 | 424 | -$25.32 | 412 | -$2.92 | losing |
| JUMP, hold to end [Both] | -$31.93 | 762 | -$27.55 | 788 | -$4.38 | losing |
| JUMP, hold to end [Up] | -$40.58 | 425 | -$35.15 | 416 | -$5.43 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$52.48 | 65 | -$21.50 | 77 | -$30.98 | losing |
| JUMP any second, sell when bid beats model [Up] | -$73.99 | 1135 | -$62.18 | 1099 | -$11.81 | losing |
| JUMP any second, sell when bid beats model [No] | -$76.58 | 1111 | -$27.16 | 1094 | -$49.43 | losing |
| JUMP any second, sell when bid beats model [Both] | -$95.30 | 1606 | -$58.45 | 1607 | -$36.85 | losing |
| 5m buy the 15c dip, sell +10% | -$513.93 | 1323 | -$244.83 | 1342 | -$269.11 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 668 | 440 | +$30.35 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 492 | 326 | +$9.13 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 658 | 437 | +$30.02 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 484 | 326 | +$15.12 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 616 | 430 | +$46.80 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 456 | 321 | +$29.66 | -$14.90 | -$1.62 |
