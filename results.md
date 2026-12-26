# Paper results

Updated 2026-12-26 02:21 UTC. 4586 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 114 | 107 | +$2.10 | 95 | +$1.41 |  | +$9.77 | +$9.91 |
| 15m, 3 min left, 90-95c, BTC $50+ | 84 | 77 | -$0.51 | 66 | -$1.08 |  | +$1.61 | -$2.95 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 68 | 63 | +$3.19 | 49 | +$0.94 |  | +$12.01 | +$14.03 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 216 | 143 | -$5.14 | 142 | -$7.70 |  | -$23.53 | -$30.56 |
| 5m underdog, 2 min left, 25-40c | 276 | 86 | +$11.19 | 177 | -$3.07 |  | +$8.29 | +$37.00 |
| 5m volatility gap 3 sigma, 4 min left | 75 | 71 | +$4.38 | 57 | +$3.41 |  | +$21.96 | +$24.42 |
| 15m momentum, 11 min left | 872 | 534 | +$1.13 | 737 | -$17.09 |  | -$23.38 | -$35.50 |
| 15m fade, 1 min left | 82 | 34 | +$14.87 | 61 | +$13.38 |  | -$13.82 | -$44.71 |
| 15m BTC-only model, 2 min left, 12c edge | 190 | 48 | -$35.00 | 143 | -$53.51 |  | -$60.19 | -$78.59 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 415 | 368 | +$14.64 | 327 | +$9.34 |  | +$54.61 | +$71.27 |
| 5m buy the 15c dip, sell +10% | 3139 | 2270 | -$376.63 | 2684 | -$519.28 |  | -$1080.48 | -$1627.56 |
| JUMP, sell when bid beats model [Up] | 1199 | 822 | -$21.67 | 844 | -$22.07 | -$59.89 | -$76.72 | -$98.62 |
| JUMP, sell when bid beats model [No] | 1207 | 764 | +$3.44 | 881 | -$12.48 | +$20.86 | +$15.64 | +$33.84 |
| JUMP, sell when bid beats model [Both] | 2082 | 1392 | -$18.69 | 1555 | -$25.06 | -$39.24 | -$67.81 | -$82.11 |
| JUMP, sell +50% / -50% [Up] | 1199 | 860 | -$14.49 | 844 | -$28.99 | -$55.04 | -$21.88 | -$50.37 |
| JUMP, sell +50% / -50% [No] | 1207 | 892 | +$5.72 | 881 | -$4.12 | +$19.87 | +$42.27 | +$36.84 |
| JUMP, sell +50% / -50% [Both] | 2082 | 1537 | -$4.92 | 1555 | -$22.76 | -$32.95 | +$24.13 | -$16.54 |
| JUMP, hold to end [Up] | 1205 | 941 | -$41.58 | 849 | -$40.12 | -$122.74 | -$169.77 | -$189.17 |
| JUMP, hold to end [No] | 1215 | 979 | +$6.69 | 884 | +$3.81 | +$45.71 | +$55.86 | +$29.15 |
| JUMP, hold to end [Both] | 2093 | 1690 | -$20.64 | 1562 | -$31.02 | -$60.53 | -$34.96 | -$86.99 |
| JUMP any second, sell when bid beats model [Up] | 2258 | 1251 | -$27.69 | 2247 | -$74.33 | -$35.17 | -$85.50 | -$107.01 |
| JUMP any second, sell when bid beats model [No] | 2234 | 1038 | -$20.56 | 2220 | -$77.37 | -$9.74 | -$80.13 | -$58.11 |
| JUMP any second, sell when bid beats model [Both] | 3250 | 1792 | -$35.24 | 3237 | -$95.11 | -$23.95 | -$160.31 | -$156.65 |
| stream copy: lock at 92%+ | 2924 | 2703 | -$12.12 | 2906 | -$18.04 |  | -$47.26 | -$58.44 |
| stream copy: 92%+ or call at 1:00 | 3417 | 3060 | -$17.28 | 3386 | -$19.69 |  | -$40.58 | -$71.29 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 645 | 607 | +$5.02 | 515 | +$5.53 |  | +$9.48 | +$22.37 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 642 | 453 | +$1.46 | 512 | +$0.78 |  | -$4.11 | +$3.43 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 642 | 531 | +$4.31 | 512 | +$1.13 |  | +$10.42 | +$18.74 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 642 | 601 | +$4.33 | 512 | +$4.50 |  | +$4.69 | +$18.46 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 642 | 547 | +$7.55 | 512 | +$4.51 |  | +$22.56 | +$34.15 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 642 | 582 | +$6.74 | 512 | +$4.23 |  | +$18.49 | +$31.28 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 642 | 604 | +$5.35 | 512 | +$5.71 |  | +$10.79 | +$24.02 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 642 | 453 | +$1.43 | 512 | +$0.78 |  | -$4.27 | +$3.27 |
| SL 5m, 3 min left, fav 90-97c, no stop | 525 | 497 | +$9.12 | 461 | +$8.94 |  | +$40.32 | +$42.88 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 521 | 369 | +$3.74 | 459 | +$3.23 |  | +$10.06 | +$15.05 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 521 | 434 | +$7.74 | 459 | +$5.73 |  | +$22.62 | +$35.24 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 521 | 490 | +$8.12 | 459 | +$9.01 |  | +$37.25 | +$38.38 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 521 | 424 | +$7.40 | 459 | +$6.30 |  | +$24.12 | +$33.40 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 521 | 465 | +$7.68 | 459 | +$7.43 |  | +$20.98 | +$34.95 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 521 | 492 | +$8.88 | 459 | +$8.62 |  | +$38.28 | +$41.57 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 521 | 369 | +$3.74 | 459 | +$3.23 |  | +$10.06 | +$15.05 |
| SL 15m, 3 min left, fav 90-97c, no stop | 190 | 177 | -$0.29 | 163 | -$0.46 |  | -$5.95 | -$2.19 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 190 | 132 | +$0.85 | 163 | +$1.05 |  | -$0.18 | +$1.23 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 190 | 153 | +$0.25 | 163 | -$0.29 |  | +$0.59 | -$0.24 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 190 | 176 | +$1.73 | 163 | +$1.69 |  | +$3.82 | +$7.71 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 190 | 149 | -$1.05 | 163 | -$1.46 |  | -$8.59 | -$7.97 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 190 | 164 | -$0.97 | 163 | -$1.03 |  | -$5.35 | -$5.94 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 190 | 176 | +$0.66 | 163 | +$0.19 |  | -$1.53 | +$2.43 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 190 | 132 | +$0.85 | 163 | +$1.05 |  | -$0.18 | +$1.23 |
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
| rest: at best bid | 6691 | 3258 | -$583.13 |
| rest: favorite 70-90c | 3629 | 2581 | -$182.27 |
| rest: 3c under model | 6546 | 3112 | -$598.21 |
| rest: 15m at best bid | 2294 | 1146 | -$116.57 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 28274 | $137016.80 | -$10616.80 | 118000 | 101c |
| pair bot: bid and 2c under | 47113 | $233103.20 | -$17793.20 | 204180 | 102c |
| pair bot: tight balance | 23220 | $117195.00 | -$8475.00 | 103190 | 104c |
| pair bot: all window, no balancing | 147948 | $638412.80 | -$57832.80 | 562770 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 25 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 15m fade, 1 min left | +$13.38 | 33 | -$21.87 | 28 | +$35.24 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$9.34 | 185 | +$5.85 | 142 | +$3.49 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$9.01 | 250 | +$6.94 | 209 | +$2.07 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$8.94 | 251 | +$7.31 | 210 | +$1.63 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$8.62 | 250 | +$6.74 | 209 | +$1.88 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$7.43 | 250 | +$3.46 | 209 | +$3.98 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$6.30 | 250 | +$2.31 | 209 | +$3.99 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$5.73 | 250 | +$2.32 | 209 | +$3.41 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.71 | 255 | +$3.07 | 257 | +$2.64 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$5.53 | 256 | +$2.76 | 259 | +$2.77 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$4.70 | 101 | +$0.86 | 95 | +$3.84 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.51 | 255 | +$4.60 | 257 | -$0.09 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$4.50 | 255 | +$3.04 | 257 | +$1.46 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$4.23 | 255 | +$3.71 | 257 | +$0.52 | holding up |
| JUMP, hold to end [No] | +$3.81 | 437 | -$4.15 | 447 | +$7.96 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$3.41 | 30 | +$2.29 | 27 | +$1.12 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$3.32 | 100 | +$0.40 | 94 | +$2.92 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.23 | 250 | +$0.79 | 209 | +$2.44 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.23 | 250 | +$0.79 | 209 | +$2.44 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.97 | 100 | +$0.27 | 94 | +$2.70 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.77 | 100 | +$1.72 | 94 | +$1.05 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.91 | 100 | +$1.02 | 94 | +$0.89 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.69 | 74 | -$0.68 | 89 | +$2.37 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.41 | 44 | +$1.46 | 51 | -$0.05 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.37 | 100 | +$1.01 | 94 | +$0.37 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.13 | 255 | +$1.65 | 257 | -$0.52 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.05 | 74 | +$0.78 | 89 | +$0.27 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$1.05 | 74 | +$0.78 | 89 | +$0.27 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.94 | 30 | +$0.54 | 19 | +$0.40 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.81 | 100 | +$0.42 | 94 | +$0.39 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.81 | 100 | +$0.42 | 94 | +$0.39 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.78 | 255 | +$1.73 | 257 | -$0.95 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.78 | 255 | +$1.73 | 257 | -$0.95 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.19 | 74 | -$0.99 | 89 | +$1.18 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.29 | 74 | -$0.36 | 89 | +$0.07 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.46 | 74 | -$1.24 | 89 | +$0.78 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.03 | 74 | -$0.85 | 89 | -$0.19 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.08 | 36 | +$0.74 | 30 | -$1.82 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.46 | 74 | -$0.82 | 89 | -$0.65 | losing |
| 5m underdog, 2 min left, 25-40c | -$3.07 | 83 | +$8.97 | 94 | -$12.05 | losing |
| JUMP, sell +50% / -50% [No] | -$4.12 | 436 | -$6.25 | 445 | +$2.13 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$7.70 | 65 | -$2.24 | 77 | -$5.46 | losing |
| near close underdog 5m | -$8.53 | 4 | -$4.27 | 4 | -$4.26 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$12.48 | 436 | -$5.64 | 445 | -$6.84 | losing |
| 15m momentum, 11 min left | -$17.09 | 371 | -$9.81 | 366 | -$7.28 | losing |
| stream copy: lock at 92%+ | -$18.04 | 1464 | -$14.69 | 1442 | -$3.34 | losing |
| stream copy: 92%+ or call at 1:00 | -$19.69 | 1693 | -$16.92 | 1693 | -$2.77 | losing |
| JUMP, sell when bid beats model [Up] | -$22.07 | 426 | -$27.17 | 418 | +$5.10 | losing |
| JUMP, sell +50% / -50% [Both] | -$22.76 | 767 | -$23.64 | 788 | +$0.88 | losing |
| JUMP, sell when bid beats model [Both] | -$25.06 | 767 | -$24.87 | 788 | -$0.18 | losing |
| JUMP, sell +50% / -50% [Up] | -$28.99 | 426 | -$24.96 | 418 | -$4.03 | losing |
| JUMP, hold to end [Both] | -$31.02 | 769 | -$26.95 | 793 | -$4.08 | losing |
| JUMP, hold to end [Up] | -$40.12 | 427 | -$34.80 | 422 | -$5.32 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$53.51 | 65 | -$21.50 | 78 | -$32.01 | losing |
| JUMP any second, sell when bid beats model [Up] | -$74.33 | 1142 | -$62.84 | 1105 | -$11.50 | losing |
| JUMP any second, sell when bid beats model [No] | -$77.37 | 1122 | -$27.60 | 1098 | -$49.77 | losing |
| JUMP any second, sell when bid beats model [Both] | -$95.11 | 1617 | -$59.48 | 1620 | -$35.63 | losing |
| 5m buy the 15c dip, sell +10% | -$519.28 | 1335 | -$245.17 | 1349 | -$274.11 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 670 | 441 | +$29.40 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 494 | 327 | +$8.14 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 660 | 438 | +$29.06 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 486 | 327 | +$14.12 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 618 | 431 | +$45.84 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 458 | 322 | +$28.67 | -$14.90 | -$1.62 |
