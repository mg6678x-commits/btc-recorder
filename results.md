# Paper results

Updated 2026-12-28 12:40 UTC. 5518 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 137 | 128 | +$1.86 | 116 | +$2.08 |  | +$6.86 | +$8.57 |
| 15m, 3 min left, 90-95c, BTC $50+ | 95 | 87 | -$0.78 | 77 | -$1.34 |  | -$0.48 | -$4.38 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 82 | 76 | +$3.87 | 61 | +$1.42 |  | +$14.02 | +$17.31 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 269 | 184 | +$3.16 | 180 | -$4.31 |  | +$13.48 | +$8.76 |
| 5m underdog, 2 min left, 25-40c | 327 | 100 | +$2.61 | 215 | -$7.34 |  | -$10.18 | +$18.00 |
| 5m volatility gap 3 sigma, 4 min left | 95 | 89 | +$5.02 | 73 | +$3.31 |  | +$26.07 | +$27.34 |
| 15m momentum, 11 min left | 1039 | 632 | -$2.07 | 876 | -$25.07 |  | -$30.84 | -$57.70 |
| 15m fade, 1 min left | 96 | 38 | +$7.52 | 72 | +$9.76 |  | -$25.23 | -$56.12 |
| 15m BTC-only model, 2 min left, 12c edge | 229 | 61 | -$14.62 | 168 | -$52.68 |  | -$24.16 | -$30.15 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 475 | 422 | +$17.89 | 378 | +$12.05 |  | +$72.00 | +$88.03 |
| 5m buy the 15c dip, sell +10% | 3783 | 2742 | -$429.67 | 3232 | -$632.73 |  | -$1230.85 | -$1854.43 |
| JUMP, sell when bid beats model [Up] | 1457 | 1004 | -$22.95 | 1031 | -$27.70 | -$65.90 | -$89.90 | -$105.20 |
| JUMP, sell when bid beats model [No] | 1449 | 915 | +$1.53 | 1077 | -$14.57 | +$23.33 | +$13.46 | +$31.08 |
| JUMP, sell when bid beats model [Both] | 2517 | 1688 | -$20.06 | 1896 | -$32.48 | -$35.21 | -$67.25 | -$79.97 |
| JUMP, sell +50% / -50% [Up] | 1457 | 1048 | -$19.77 | 1031 | -$37.16 | -$63.80 | -$43.28 | -$74.78 |
| JUMP, sell +50% / -50% [No] | 1449 | 1063 | -$0.45 | 1077 | -$6.77 | +$16.47 | +$24.30 | +$21.10 |
| JUMP, sell +50% / -50% [Both] | 2517 | 1855 | -$13.74 | 1896 | -$32.76 | -$35.88 | +$12.70 | -$53.88 |
| JUMP, hold to end [Up] | 1463 | 1144 | -$47.79 | 1036 | -$47.99 | -$141.87 | -$201.27 | -$212.63 |
| JUMP, hold to end [No] | 1457 | 1168 | +$2.76 | 1080 | +$2.95 | +$43.47 | +$56.26 | +$13.21 |
| JUMP, hold to end [Both] | 2528 | 2033 | -$35.45 | 1903 | -$42.72 | -$81.47 | -$94.87 | -$161.45 |
| JUMP any second, sell when bid beats model [Up] | 2729 | 1504 | -$35.43 | 2716 | -$92.22 | -$42.69 | -$94.55 | -$144.33 |
| JUMP any second, sell when bid beats model [No] | 2685 | 1241 | -$34.85 | 2668 | -$100.13 | -$33.25 | -$88.65 | -$79.11 |
| JUMP any second, sell when bid beats model [Both] | 3908 | 2143 | -$46.62 | 3893 | -$117.16 | -$37.26 | -$172.48 | -$178.05 |
| stream copy: lock at 92%+ | 3497 | 3241 | -$6.16 | 3473 | -$10.21 |  | -$16.91 | -$26.78 |
| stream copy: 92%+ or call at 1:00 | 4115 | 3679 | -$27.67 | 4073 | -$24.69 |  | -$70.73 | -$117.99 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 764 | 718 | +$4.73 | 607 | +$3.47 |  | +$6.76 | +$20.46 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 759 | 539 | +$1.72 | 603 | -$0.37 |  | -$0.26 | +$5.72 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 759 | 624 | +$3.81 | 603 | -$0.10 |  | +$12.50 | +$16.75 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 759 | 709 | +$3.47 | 603 | +$1.87 |  | -$2.60 | +$13.66 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 759 | 645 | +$8.70 | 603 | +$3.88 |  | +$31.36 | +$40.50 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 759 | 689 | +$8.11 | 603 | +$3.48 |  | +$23.89 | +$37.50 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 759 | 712 | +$4.20 | 603 | +$2.69 |  | +$2.74 | +$17.74 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 759 | 539 | +$1.69 | 603 | -$0.37 |  | -$0.42 | +$5.56 |
| SL 5m, 3 min left, fav 90-97c, no stop | 619 | 587 | +$12.41 | 548 | +$11.98 |  | +$52.31 | +$58.99 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 615 | 435 | +$4.74 | 546 | +$3.87 |  | +$13.93 | +$19.29 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 615 | 514 | +$10.29 | 546 | +$7.48 |  | +$32.35 | +$46.83 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 615 | 578 | +$10.75 | 546 | +$11.67 |  | +$45.58 | +$51.00 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 615 | 502 | +$9.95 | 546 | +$8.81 |  | +$35.22 | +$46.11 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 615 | 552 | +$10.77 | 546 | +$10.00 |  | +$35.01 | +$50.12 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 615 | 581 | +$11.73 | 546 | +$11.16 |  | +$47.45 | +$55.47 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 615 | 435 | +$4.74 | 546 | +$3.87 |  | +$13.93 | +$19.29 |
| SL 15m, 3 min left, fav 90-97c, no stop | 234 | 217 | -$1.35 | 202 | -$0.79 |  | -$14.64 | -$7.82 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 233 | 156 | -$0.68 | 202 | +$0.38 |  | -$3.90 | -$4.37 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 233 | 184 | -$0.99 | 202 | -$0.74 |  | -$4.62 | -$7.35 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 233 | 214 | -$0.07 | 202 | +$0.88 |  | -$5.85 | -$1.70 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 233 | 180 | -$2.91 | 202 | -$3.10 |  | -$17.64 | -$17.97 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 233 | 201 | -$1.54 | 202 | -$0.72 |  | -$7.82 | -$9.30 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 233 | 215 | -$0.42 | 202 | -$0.14 |  | -$10.31 | -$3.30 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 233 | 156 | -$0.68 | 202 | +$0.38 |  | -$3.90 | -$4.37 |
| SL 15m, 5 min left, fav 90-97c, no stop | 258 | 249 | +$8.53 | 235 | +$7.52 |  | +$34.93 | +$41.25 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 256 | 183 | +$3.53 | 233 | +$2.15 |  | +$9.63 | +$14.30 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 256 | 217 | +$5.12 | 233 | +$4.40 |  | +$17.30 | +$25.44 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 256 | 243 | +$7.25 | 233 | +$6.13 |  | +$26.14 | +$34.45 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 256 | 205 | +$3.53 | 233 | +$3.26 |  | +$8.19 | +$15.11 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 256 | 232 | +$6.37 | 233 | +$5.30 |  | +$22.46 | +$29.67 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 256 | 243 | +$7.35 | 233 | +$5.79 |  | +$26.55 | +$34.94 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 256 | 183 | +$3.53 | 233 | +$2.15 |  | +$9.63 | +$14.30 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 8063 | 3931 | -$688.84 |
| rest: favorite 70-90c | 4365 | 3108 | -$216.29 |
| rest: 3c under model | 7890 | 3757 | -$712.83 |
| rest: 15m at best bid | 2760 | 1379 | -$143.98 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 33971 | $164740.60 | -$12970.60 | 141560 | 101c |
| pair bot: bid and 2c under | 56517 | $279989.60 | -$21579.60 | 244800 | 103c |
| pair bot: tight balance | 27937 | $141100.30 | -$10230.30 | 124120 | 104c |
| pair bot: all window, no balancing | 177581 | $765848.60 | -$71758.60 | 673390 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 24 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m early exit, 4 min left, 85-95c, stop 30c | +$12.05 | 208 | +$5.95 | 170 | +$6.10 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$11.98 | 285 | +$7.94 | 263 | +$4.04 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$11.67 | 283 | +$7.69 | 263 | +$3.98 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$11.16 | 283 | +$7.43 | 263 | +$3.74 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$10.00 | 283 | +$4.66 | 263 | +$5.35 | holding up |
| 15m fade, 1 min left | +$9.76 | 39 | -$25.44 | 33 | +$35.20 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$8.81 | 283 | +$2.59 | 263 | +$6.23 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$7.52 | 117 | +$1.74 | 118 | +$5.78 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$7.48 | 283 | +$2.01 | 263 | +$5.48 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$6.13 | 116 | +$1.27 | 117 | +$4.86 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.79 | 116 | +$1.15 | 117 | +$4.64 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$5.30 | 116 | +$2.59 | 117 | +$2.70 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.40 | 116 | +$1.89 | 117 | +$2.51 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.88 | 310 | +$3.65 | 293 | +$0.23 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.87 | 283 | +$0.75 | 263 | +$3.12 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.87 | 283 | +$0.75 | 263 | +$3.12 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.48 | 310 | +$3.55 | 293 | -$0.08 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$3.47 | 311 | +$2.51 | 296 | +$0.95 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.31 | 37 | +$3.27 | 36 | +$0.04 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$3.26 | 116 | +$1.88 | 117 | +$1.38 | holding up |
| JUMP, hold to end [No] | +$2.95 | 536 | -$1.85 | 544 | +$4.80 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.69 | 310 | +$2.85 | 293 | -$0.15 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.15 | 116 | +$0.76 | 117 | +$1.39 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.15 | 116 | +$0.76 | 117 | +$1.39 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.08 | 58 | +$0.41 | 58 | +$1.67 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$1.87 | 310 | +$2.08 | 293 | -$0.21 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.42 | 31 | +$0.72 | 30 | +$0.70 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.88 | 96 | -$0.07 | 106 | +$0.95 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.38 | 96 | +$0.30 | 106 | +$0.08 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.38 | 96 | +$0.30 | 106 | +$0.08 | holding up |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.10 | 310 | +$1.30 | 293 | -$1.41 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.14 | 96 | -$1.29 | 106 | +$1.15 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$0.37 | 310 | +$1.89 | 293 | -$2.26 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$0.37 | 310 | +$1.89 | 293 | -$2.26 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.72 | 96 | -$0.89 | 106 | +$0.17 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.74 | 96 | -$0.20 | 106 | -$0.54 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.79 | 96 | -$1.73 | 106 | +$0.93 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.34 | 43 | -$0.93 | 34 | -$0.41 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$3.10 | 96 | -$0.78 | 106 | -$2.32 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.31 | 84 | -$2.25 | 96 | -$2.05 | losing |
| JUMP, sell +50% / -50% [No] | -$6.77 | 534 | -$2.43 | 543 | -$4.34 | losing |
| 5m underdog, 2 min left, 25-40c | -$7.34 | 99 | -$0.27 | 116 | -$7.07 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| stream copy: lock at 92%+ | -$10.21 | 1734 | -$14.95 | 1739 | +$4.74 | losing |
| JUMP, sell when bid beats model [No] | -$14.57 | 534 | -$5.36 | 543 | -$9.22 | losing |
| stream copy: 92%+ or call at 1:00 | -$24.69 | 2033 | -$27.15 | 2040 | +$2.46 | losing |
| 15m momentum, 11 min left | -$25.07 | 442 | -$13.15 | 434 | -$11.92 | losing |
| JUMP, sell when bid beats model [Up] | -$27.70 | 501 | -$27.34 | 530 | -$0.36 | losing |
| JUMP, sell when bid beats model [Both] | -$32.48 | 923 | -$21.78 | 973 | -$10.70 | losing |
| JUMP, sell +50% / -50% [Both] | -$32.76 | 923 | -$18.32 | 973 | -$14.44 | losing |
| JUMP, sell +50% / -50% [Up] | -$37.16 | 501 | -$26.38 | 530 | -$10.78 | losing |
| JUMP, hold to end [Both] | -$42.72 | 927 | -$21.80 | 976 | -$20.92 | losing |
| JUMP, hold to end [Up] | -$47.99 | 504 | -$32.72 | 532 | -$15.27 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$52.68 | 87 | -$31.76 | 81 | -$20.92 | losing |
| JUMP any second, sell when bid beats model [Up] | -$92.22 | 1358 | -$76.89 | 1358 | -$15.33 | losing |
| JUMP any second, sell when bid beats model [No] | -$100.13 | 1357 | -$41.70 | 1311 | -$58.43 | losing |
| JUMP any second, sell when bid beats model [Both] | -$117.16 | 1942 | -$79.73 | 1951 | -$37.43 | losing |
| 5m buy the 15c dip, sell +10% | -$632.73 | 1611 | -$289.65 | 1621 | -$343.08 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 776 | 506 | +$25.02 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 578 | 381 | +$7.54 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 765 | 502 | +$23.42 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 570 | 381 | +$13.53 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 710 | 493 | +$44.82 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 533 | 374 | +$29.01 | -$14.90 | -$1.62 |
