# Paper results

Updated 2026-12-26 04:22 UTC. 4618 windows traded. No real money.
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
| 5m, 4 min left, 60-75c, 04-08 UTC | 217 | 144 | -$4.56 | 142 | -$7.70 |  | -$22.37 | -$28.24 |
| 5m underdog, 2 min left, 25-40c | 277 | 87 | +$13.30 | 178 | -$1.00 |  | +$10.40 | +$39.11 |
| 5m volatility gap 3 sigma, 4 min left | 76 | 72 | +$4.44 | 58 | +$3.46 |  | +$22.01 | +$24.63 |
| 15m momentum, 11 min left | 876 | 537 | +$1.00 | 740 | -$17.70 |  | -$24.86 | -$36.55 |
| 15m fade, 1 min left | 82 | 34 | +$14.87 | 61 | +$13.38 |  | -$13.82 | -$44.71 |
| 15m BTC-only model, 2 min left, 12c edge | 191 | 48 | -$36.02 | 144 | -$54.57 |  | -$61.21 | -$79.61 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 417 | 370 | +$14.96 | 329 | +$9.64 |  | +$56.21 | +$72.87 |
| 5m buy the 15c dip, sell +10% | 3159 | 2286 | -$378.51 | 2703 | -$525.73 |  | -$1091.87 | -$1637.84 |
| JUMP, sell when bid beats model [Up] | 1209 | 828 | -$23.61 | 848 | -$23.55 | -$64.28 | -$81.54 | -$107.94 |
| JUMP, sell when bid beats model [No] | 1216 | 770 | +$3.51 | 888 | -$12.03 | +$18.01 | +$15.24 | +$34.00 |
| JUMP, sell when bid beats model [Both] | 2098 | 1403 | -$19.68 | 1566 | -$26.08 | -$42.07 | -$68.31 | -$86.22 |
| JUMP, sell +50% / -50% [Up] | 1209 | 866 | -$16.53 | 848 | -$30.50 | -$59.54 | -$27.03 | -$60.20 |
| JUMP, sell +50% / -50% [No] | 1216 | 898 | +$5.31 | 888 | -$4.02 | +$15.89 | +$39.95 | +$34.71 |
| JUMP, sell +50% / -50% [Both] | 2098 | 1548 | -$6.42 | 1566 | -$24.18 | -$36.69 | +$21.67 | -$23.14 |
| JUMP, hold to end [Up] | 1215 | 947 | -$45.06 | 853 | -$42.08 | -$128.77 | -$178.70 | -$205.72 |
| JUMP, hold to end [No] | 1224 | 987 | +$7.25 | 891 | +$4.44 | +$47.64 | +$58.68 | +$31.89 |
| JUMP, hold to end [Both] | 2109 | 1701 | -$23.94 | 1573 | -$32.36 | -$66.54 | -$42.06 | -$101.64 |
| JUMP any second, sell when bid beats model [Up] | 2272 | 1257 | -$29.16 | 2261 | -$76.22 | -$36.79 | -$88.57 | -$114.52 |
| JUMP any second, sell when bid beats model [No] | 2252 | 1045 | -$21.47 | 2238 | -$79.08 | -$10.86 | -$80.13 | -$58.74 |
| JUMP any second, sell when bid beats model [Both] | 3272 | 1802 | -$36.27 | 3259 | -$96.68 | -$24.11 | -$161.10 | -$159.83 |
| stream copy: lock at 92%+ | 2944 | 2722 | -$11.69 | 2925 | -$17.65 |  | -$45.85 | -$56.38 |
| stream copy: 92%+ or call at 1:00 | 3441 | 3081 | -$18.54 | 3409 | -$21.04 |  | -$43.37 | -$76.91 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 649 | 611 | +$5.42 | 518 | +$5.84 |  | +$11.46 | +$24.34 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 646 | 456 | +$1.45 | 515 | +$0.68 |  | -$3.87 | +$3.45 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 646 | 534 | +$4.17 | 515 | +$0.93 |  | +$9.90 | +$18.03 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 646 | 604 | +$3.60 | 515 | +$3.70 |  | +$0.58 | +$14.78 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 646 | 550 | +$7.46 | 515 | +$4.28 |  | +$22.15 | +$33.61 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 646 | 585 | +$6.58 | 515 | +$4.00 |  | +$17.90 | +$30.44 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 646 | 607 | +$4.75 | 515 | +$5.03 |  | +$7.34 | +$21.00 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 646 | 456 | +$1.42 | 515 | +$0.68 |  | -$4.04 | +$3.29 |
| SL 5m, 3 min left, fav 90-97c, no stop | 529 | 501 | +$9.45 | 465 | +$9.26 |  | +$41.92 | +$44.49 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 525 | 371 | +$3.66 | 463 | +$3.18 |  | +$10.01 | +$14.77 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 525 | 438 | +$8.06 | 463 | +$6.05 |  | +$24.12 | +$36.84 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 525 | 494 | +$8.44 | 463 | +$9.33 |  | +$38.86 | +$39.98 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 525 | 428 | +$7.72 | 463 | +$6.61 |  | +$25.62 | +$35.01 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 525 | 469 | +$8.00 | 463 | +$7.75 |  | +$22.59 | +$36.55 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 525 | 496 | +$9.20 | 463 | +$8.94 |  | +$39.88 | +$43.17 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 525 | 371 | +$3.66 | 463 | +$3.18 |  | +$10.01 | +$14.77 |
| SL 15m, 3 min left, fav 90-97c, no stop | 191 | 178 | -$0.25 | 164 | -$0.43 |  | -$5.75 | -$1.99 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 191 | 133 | +$0.90 | 164 | +$1.08 |  | -$0.14 | +$1.39 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 191 | 154 | +$0.29 | 164 | -$0.26 |  | +$0.63 | -$0.07 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 191 | 177 | +$1.77 | 164 | +$1.72 |  | +$4.03 | +$7.91 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 191 | 150 | -$1.01 | 164 | -$1.44 |  | -$8.55 | -$7.80 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 191 | 165 | -$0.93 | 164 | -$1.00 |  | -$5.31 | -$5.77 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 191 | 177 | +$0.70 | 164 | +$0.22 |  | -$1.32 | +$2.64 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 191 | 133 | +$0.90 | 164 | +$1.08 |  | -$0.14 | +$1.39 |
| SL 15m, 5 min left, fav 90-97c, no stop | 217 | 208 | +$5.58 | 197 | +$4.81 |  | +$20.48 | +$26.47 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 215 | 150 | +$2.17 | 195 | +$0.68 |  | +$5.72 | +$8.24 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 215 | 178 | +$2.79 | 195 | +$2.01 |  | +$7.13 | +$13.95 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 215 | 202 | +$4.29 | 195 | +$3.43 |  | +$11.69 | +$19.67 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 215 | 170 | +$1.97 | 195 | +$1.48 |  | +$2.08 | +$7.73 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 215 | 192 | +$3.76 | 195 | +$2.88 |  | +$10.11 | +$16.74 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 215 | 202 | +$4.39 | 195 | +$3.08 |  | +$12.10 | +$20.16 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 215 | 150 | +$2.17 | 195 | +$0.68 |  | +$5.72 | +$8.24 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 6738 | 3281 | -$588.60 |
| rest: favorite 70-90c | 3656 | 2600 | -$183.59 |
| rest: 3c under model | 6591 | 3133 | -$606.18 |
| rest: 15m at best bid | 2310 | 1154 | -$116.52 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 28489 | $138077.30 | -$10647.30 | 118940 | 101c |
| pair bot: bid and 2c under | 47470 | $234912.30 | -$17892.30 | 205770 | 102c |
| pair bot: tight balance | 23393 | $118090.20 | -$8520.20 | 103970 | 104c |
| pair bot: all window, no balancing | 149069 | $643421.90 | -$58441.90 | 567160 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 25 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 15m fade, 1 min left | +$13.38 | 33 | -$21.87 | 28 | +$35.24 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$9.64 | 187 | +$6.23 | 142 | +$3.41 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$9.33 | 253 | +$7.12 | 210 | +$2.21 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$9.26 | 254 | +$7.49 | 211 | +$1.77 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$8.94 | 253 | +$6.92 | 210 | +$2.01 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$7.75 | 253 | +$3.64 | 210 | +$4.11 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$6.61 | 253 | +$2.49 | 210 | +$4.12 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$6.05 | 253 | +$2.50 | 210 | +$3.55 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$5.84 | 258 | +$2.90 | 260 | +$2.93 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.03 | 257 | +$3.22 | 258 | +$1.81 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$4.81 | 102 | +$0.91 | 95 | +$3.90 | holding up |
| JUMP, hold to end [No] | +$4.44 | 443 | -$2.16 | 448 | +$6.60 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.28 | 257 | +$4.74 | 258 | -$0.46 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$4.00 | 257 | +$3.85 | 258 | +$0.15 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$3.70 | 257 | +$3.18 | 258 | +$0.52 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.46 | 30 | +$2.29 | 28 | +$1.17 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$3.43 | 101 | +$0.45 | 94 | +$2.98 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.18 | 253 | +$0.97 | 210 | +$2.20 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.18 | 253 | +$0.97 | 210 | +$2.20 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.08 | 101 | +$0.32 | 94 | +$2.76 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.88 | 101 | +$1.77 | 94 | +$1.11 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$2.01 | 101 | +$1.07 | 94 | +$0.94 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.72 | 74 | -$0.68 | 90 | +$2.40 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.48 | 101 | +$1.05 | 94 | +$0.42 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.41 | 44 | +$1.46 | 51 | -$0.05 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.08 | 74 | +$0.78 | 90 | +$0.30 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$1.08 | 74 | +$0.78 | 90 | +$0.30 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.94 | 30 | +$0.54 | 19 | +$0.40 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.93 | 257 | +$1.79 | 258 | -$0.87 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.68 | 101 | +$0.47 | 94 | +$0.21 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.68 | 101 | +$0.47 | 94 | +$0.21 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.68 | 257 | +$1.87 | 258 | -$1.19 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.68 | 257 | +$1.87 | 258 | -$1.19 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.22 | 74 | -$0.99 | 90 | +$1.21 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.26 | 74 | -$0.36 | 90 | +$0.10 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.43 | 74 | -$1.24 | 90 | +$0.81 | losing |
| 5m underdog, 2 min left, 25-40c | -$1.00 | 83 | +$8.97 | 95 | -$9.97 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.00 | 74 | -$0.85 | 90 | -$0.16 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.08 | 36 | +$0.74 | 30 | -$1.82 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.44 | 74 | -$0.82 | 90 | -$0.62 | losing |
| JUMP, sell +50% / -50% [No] | -$4.02 | 442 | -$5.78 | 446 | +$1.76 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$7.70 | 65 | -$2.24 | 77 | -$5.46 | losing |
| near close underdog 5m | -$8.53 | 4 | -$4.27 | 4 | -$4.26 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$12.03 | 442 | -$4.83 | 446 | -$7.21 | losing |
| stream copy: lock at 92%+ | -$17.65 | 1475 | -$13.93 | 1450 | -$3.73 | losing |
| 15m momentum, 11 min left | -$17.70 | 374 | -$9.92 | 366 | -$7.77 | losing |
| stream copy: 92%+ or call at 1:00 | -$21.04 | 1707 | -$17.83 | 1702 | -$3.21 | losing |
| JUMP, sell when bid beats model [Up] | -$23.55 | 427 | -$27.79 | 421 | +$4.24 | losing |
| JUMP, sell +50% / -50% [Both] | -$24.18 | 773 | -$23.18 | 793 | -$1.00 | losing |
| JUMP, sell when bid beats model [Both] | -$26.08 | 773 | -$24.06 | 793 | -$2.02 | losing |
| JUMP, sell +50% / -50% [Up] | -$30.50 | 427 | -$25.41 | 421 | -$5.09 | losing |
| JUMP, hold to end [Both] | -$32.36 | 775 | -$24.95 | 798 | -$7.40 | losing |
| JUMP, hold to end [Up] | -$42.08 | 428 | -$35.80 | 425 | -$6.27 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$54.57 | 65 | -$21.50 | 79 | -$33.07 | losing |
| JUMP any second, sell when bid beats model [Up] | -$76.22 | 1148 | -$62.74 | 1113 | -$13.48 | losing |
| JUMP any second, sell when bid beats model [No] | -$79.08 | 1134 | -$26.08 | 1104 | -$53.00 | losing |
| JUMP any second, sell when bid beats model [Both] | -$96.68 | 1630 | -$58.97 | 1629 | -$37.71 | losing |
| 5m buy the 15c dip, sell +10% | -$525.73 | 1345 | -$244.13 | 1358 | -$281.60 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 673 | 444 | +$31.83 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 497 | 330 | +$10.51 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 663 | 441 | +$31.50 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 489 | 330 | +$16.49 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 621 | 434 | +$48.27 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 461 | 325 | +$31.04 | -$14.90 | -$1.62 |
