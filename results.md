# Paper results

Updated 2026-12-25 08:15 UTC. 4297 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 109 | 102 | +$1.80 | 91 | +$1.16 |  | +$8.26 | +$8.40 |
| 15m, 3 min left, 90-95c, BTC $50+ | 82 | 75 | -$0.62 | 65 | -$1.13 |  | +$1.04 | -$3.52 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 65 | 60 | +$2.77 | 47 | +$0.70 |  | +$9.87 | +$11.90 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 216 | 143 | -$5.14 | 142 | -$7.70 |  | -$23.53 | -$30.56 |
| 5m underdog, 2 min left, 25-40c | 254 | 79 | +$9.72 | 161 | +$1.15 |  | +$10.40 | +$39.61 |
| 5m volatility gap 3 sigma, 4 min left | 74 | 71 | +$5.39 | 56 | +$4.42 |  | +$26.98 | +$29.45 |
| 15m momentum, 11 min left | 812 | 501 | +$8.61 | 686 | -$9.64 |  | -$3.65 | -$7.95 |
| 15m fade, 1 min left | 77 | 32 | -$31.54 | 57 | -$32.37 |  | -$59.21 | -$90.11 |
| 15m BTC-only model, 2 min left, 12c edge | 178 | 44 | -$40.88 | 135 | -$48.14 |  | -$61.43 | -$78.82 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 399 | 352 | +$12.50 | 314 | +$7.62 |  | +$43.94 | +$60.61 |
| 5m buy the 15c dip, sell +10% | 2936 | 2125 | -$345.75 | 2512 | -$474.09 |  | -$977.39 | -$1484.52 |
| JUMP, sell when bid beats model [Up] | 1128 | 771 | -$22.65 | 791 | -$21.51 | -$59.30 | -$78.76 | -$103.21 |
| JUMP, sell when bid beats model [No] | 1133 | 710 | +$1.09 | 823 | -$15.42 | +$14.64 | +$11.27 | +$21.37 |
| JUMP, sell when bid beats model [Both] | 1951 | 1297 | -$21.75 | 1451 | -$27.66 | -$44.06 | -$82.78 | -$98.62 |
| JUMP, sell +50% / -50% [Up] | 1128 | 808 | -$13.11 | 791 | -$26.25 | -$52.97 | -$20.09 | -$44.95 |
| JUMP, sell +50% / -50% [No] | 1133 | 830 | +$1.81 | 823 | -$9.27 | +$13.74 | +$26.21 | +$14.69 |
| JUMP, sell +50% / -50% [Both] | 1951 | 1434 | -$7.05 | 1451 | -$25.51 | -$37.81 | +$15.52 | -$27.22 |
| JUMP, hold to end [Up] | 1134 | 882 | -$43.22 | 796 | -$39.20 | -$127.93 | -$183.99 | -$199.72 |
| JUMP, hold to end [No] | 1140 | 912 | +$1.01 | 826 | -$2.06 | +$31.13 | +$36.34 | +$0.99 |
| JUMP, hold to end [Both] | 1961 | 1576 | -$27.13 | 1458 | -$36.11 | -$79.90 | -$64.89 | -$120.15 |
| JUMP any second, sell when bid beats model [Up] | 2126 | 1172 | -$31.53 | 2116 | -$73.64 | -$42.09 | -$91.65 | -$108.07 |
| JUMP any second, sell when bid beats model [No] | 2090 | 959 | -$26.74 | 2077 | -$79.93 | -$17.76 | -$84.24 | -$86.87 |
| JUMP any second, sell when bid beats model [Both] | 3039 | 1662 | -$43.01 | 3026 | -$96.82 | -$38.90 | -$162.14 | -$174.64 |
| stream copy: lock at 92%+ | 2738 | 2529 | -$14.40 | 2722 | -$19.80 |  | -$48.52 | -$68.80 |
| stream copy: 92%+ or call at 1:00 | 3200 | 2860 | -$22.21 | 3171 | -$23.17 |  | -$51.96 | -$94.51 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 602 | 565 | +$2.63 | 478 | +$3.21 |  | -$1.79 | +$10.50 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 600 | 428 | +$2.14 | 476 | +$1.76 |  | -$3.83 | +$5.80 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 600 | 500 | +$4.80 | 476 | +$2.38 |  | +$12.04 | +$20.72 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 600 | 560 | +$1.99 | 476 | +$2.26 |  | -$6.35 | +$6.85 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 600 | 516 | +$7.79 | 476 | +$4.99 |  | +$23.44 | +$35.08 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 600 | 544 | +$5.51 | 476 | +$3.51 |  | +$12.87 | +$25.15 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 600 | 563 | +$3.01 | 476 | +$3.47 |  | -$0.25 | +$12.41 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 600 | 428 | +$2.11 | 476 | +$1.76 |  | -$3.99 | +$5.64 |
| SL 5m, 3 min left, fav 90-97c, no stop | 492 | 467 | +$10.19 | 431 | +$10.10 |  | +$44.60 | +$48.43 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 488 | 347 | +$3.86 | 429 | +$3.44 |  | +$10.26 | +$15.83 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 488 | 407 | +$7.67 | 429 | +$6.09 |  | +$20.88 | +$34.28 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 488 | 460 | +$9.19 | 429 | +$10.17 |  | +$41.54 | +$43.92 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 488 | 398 | +$7.36 | 429 | +$6.31 |  | +$22.90 | +$32.91 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 488 | 437 | +$8.51 | 429 | +$9.10 |  | +$23.80 | +$38.25 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 488 | 462 | +$9.94 | 429 | +$9.78 |  | +$42.56 | +$47.11 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 488 | 347 | +$3.86 | 429 | +$3.44 |  | +$10.26 | +$15.83 |
| SL 15m, 3 min left, fav 90-97c, no stop | 181 | 168 | -$0.85 | 155 | -$1.06 |  | -$8.73 | -$4.97 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 181 | 127 | +$1.03 | 155 | +$1.32 |  | +$0.42 | +$2.12 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 181 | 146 | +$0.22 | 155 | -$0.30 |  | +$0.75 | -$0.36 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 181 | 167 | +$1.17 | 155 | +$1.10 |  | +$1.37 | +$4.93 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 181 | 143 | -$0.80 | 155 | -$1.13 |  | -$7.73 | -$6.67 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 181 | 156 | -$1.14 | 155 | -$1.23 |  | -$5.88 | -$6.79 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 181 | 167 | +$0.10 | 155 | -$0.40 |  | -$3.98 | -$0.34 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 181 | 127 | +$1.03 | 155 | +$1.32 |  | +$0.42 | +$2.12 |
| SL 15m, 5 min left, fav 90-97c, no stop | 205 | 197 | +$5.86 | 186 | +$5.18 |  | +$22.37 | +$27.92 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 203 | 143 | +$2.36 | 184 | +$0.74 |  | +$6.40 | +$9.45 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 203 | 169 | +$2.95 | 184 | +$1.99 |  | +$8.41 | +$14.84 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 203 | 191 | +$4.53 | 184 | +$3.77 |  | +$14.19 | +$21.01 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 203 | 161 | +$2.42 | 184 | +$1.82 |  | +$4.93 | +$10.22 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 203 | 181 | +$3.53 | 184 | +$2.89 |  | +$10.26 | +$15.73 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 203 | 191 | +$4.67 | 184 | +$3.45 |  | +$14.81 | +$21.71 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 203 | 143 | +$2.36 | 184 | +$0.74 |  | +$6.40 | +$9.45 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 6267 | 3051 | -$556.36 |
| rest: favorite 70-90c | 3406 | 2413 | -$184.16 |
| rest: 3c under model | 6126 | 2909 | -$568.04 |
| rest: 15m at best bid | 2150 | 1074 | -$105.55 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 26499 | $128375.60 | -$9915.60 | 110550 | 101c |
| pair bot: bid and 2c under | 44134 | $218227.10 | -$16627.10 | 191160 | 102c |
| pair bot: tight balance | 21716 | $109556.30 | -$7956.30 | 96430 | 104c |
| pair bot: all window, no balancing | 138644 | $598381.20 | -$54151.20 | 527620 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 27 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$10.17 | 235 | +$5.81 | 194 | +$4.37 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$10.10 | 236 | +$6.18 | 195 | +$3.93 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$9.78 | 235 | +$5.61 | 194 | +$4.17 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$9.10 | 235 | +$2.33 | 194 | +$6.78 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$7.62 | 177 | +$6.45 | 137 | +$1.16 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$6.31 | 235 | +$1.73 | 194 | +$4.58 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$6.09 | 235 | +$1.80 | 194 | +$4.29 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$5.18 | 94 | +$0.35 | 92 | +$4.82 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.99 | 238 | +$4.14 | 238 | +$0.85 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$4.42 | 28 | +$2.07 | 28 | +$2.35 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$3.77 | 93 | -$0.11 | 91 | +$3.88 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.51 | 238 | +$3.70 | 238 | -$0.19 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.47 | 238 | +$1.90 | 238 | +$1.57 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.45 | 93 | -$0.23 | 91 | +$3.68 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.44 | 235 | +$0.57 | 194 | +$2.87 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.44 | 235 | +$0.57 | 194 | +$2.87 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$3.21 | 239 | +$1.59 | 239 | +$1.62 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.89 | 93 | +$1.21 | 91 | +$1.67 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$2.38 | 238 | +$1.48 | 238 | +$0.90 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$2.26 | 238 | +$1.86 | 238 | +$0.40 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.99 | 93 | +$0.51 | 91 | +$1.48 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.82 | 93 | +$0.60 | 91 | +$1.22 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.76 | 238 | +$1.60 | 238 | +$0.16 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.76 | 238 | +$1.60 | 238 | +$0.16 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.32 | 68 | +$0.68 | 87 | +$0.65 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$1.32 | 68 | +$0.68 | 87 | +$0.65 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.16 | 41 | +$2.32 | 50 | -$1.17 | watch: only one half is positive |
| 5m underdog, 2 min left, 25-40c | +$1.15 | 81 | +$11.08 | 80 | -$9.93 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.10 | 68 | +$0.06 | 87 | +$1.04 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.74 | 93 | +$0.15 | 91 | +$0.59 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.74 | 93 | +$0.15 | 91 | +$0.59 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.70 | 30 | +$0.54 | 17 | +$0.16 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.30 | 68 | -$0.10 | 87 | -$0.20 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.40 | 68 | -$0.25 | 87 | -$0.15 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.06 | 68 | -$0.51 | 87 | -$0.55 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.13 | 34 | +$1.67 | 31 | -$2.80 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.13 | 68 | -$0.49 | 87 | -$0.64 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.23 | 68 | -$0.36 | 87 | -$0.86 | losing |
| JUMP, hold to end [No] | -$2.06 | 400 | +$0.30 | 426 | -$2.36 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$7.70 | 65 | -$2.24 | 77 | -$5.46 | losing |
| near close underdog 5m | -$8.53 | 4 | -$4.27 | 4 | -$4.26 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$9.27 | 399 | -$5.46 | 424 | -$3.81 | losing |
| 15m momentum, 11 min left | -$9.64 | 347 | -$12.10 | 339 | +$2.46 | losing |
| JUMP, sell when bid beats model [No] | -$15.42 | 399 | -$1.92 | 424 | -$13.49 | losing |
| stream copy: lock at 92%+ | -$19.80 | 1379 | -$13.17 | 1343 | -$6.63 | losing |
| JUMP, sell when bid beats model [Up] | -$21.51 | 393 | -$26.70 | 398 | +$5.19 | losing |
| stream copy: 92%+ or call at 1:00 | -$23.17 | 1585 | -$13.22 | 1586 | -$9.96 | losing |
| JUMP, sell +50% / -50% [Both] | -$25.51 | 705 | -$22.69 | 746 | -$2.82 | losing |
| JUMP, sell +50% / -50% [Up] | -$26.25 | 393 | -$25.46 | 398 | -$0.79 | losing |
| JUMP, sell when bid beats model [Both] | -$27.66 | 705 | -$21.17 | 746 | -$6.48 | losing |
| 15m fade, 1 min left | -$32.37 | 30 | -$21.17 | 27 | -$11.20 | losing |
| JUMP, hold to end [Both] | -$36.11 | 707 | -$24.12 | 751 | -$11.99 | losing |
| JUMP, hold to end [Up] | -$39.20 | 394 | -$34.96 | 402 | -$4.24 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$48.14 | 63 | -$19.40 | 72 | -$28.74 | losing |
| JUMP any second, sell when bid beats model [Up] | -$73.64 | 1068 | -$57.33 | 1048 | -$16.31 | losing |
| JUMP any second, sell when bid beats model [No] | -$79.93 | 1049 | -$21.51 | 1028 | -$58.43 | losing |
| JUMP any second, sell when bid beats model [Both] | -$96.82 | 1512 | -$52.12 | 1514 | -$44.70 | losing |
| 5m buy the 15c dip, sell +10% | -$474.09 | 1243 | -$224.69 | 1269 | -$249.40 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 632 | 418 | +$25.80 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 465 | 311 | +$10.64 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 622 | 415 | +$25.46 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 457 | 311 | +$16.62 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 583 | 410 | +$45.03 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 430 | 306 | +$30.12 | -$14.90 | -$1.62 |
