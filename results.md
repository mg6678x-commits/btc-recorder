# Paper results

Updated 2027-01-01 13:33 UTC. 7037 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 12 | 0 | -$12.23 | 9 | -$9.59 |  | -$12.23 | -$12.23 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 175 | 161 | -$0.36 | 145 | -$0.90 |  | -$0.34 | -$2.13 |
| 15m, 3 min left, 90-95c, BTC $50+ | 114 | 105 | -$0.36 | 92 | -$1.26 |  | +$0.93 | -$2.29 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 105 | 95 | +$2.22 | 78 | -$0.92 |  | +$5.76 | +$8.63 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 330 | 224 | +$0.12 | 221 | -$6.46 |  | +$10.46 | +$5.07 |
| 5m underdog, 2 min left, 25-40c | 396 | 118 | -$10.43 | 258 | -$32.23 |  | -$30.89 | -$7.81 |
| 5m volatility gap 3 sigma, 4 min left | 123 | 115 | +$6.36 | 98 | +$4.49 |  | +$28.94 | +$33.64 |
| 15m momentum, 11 min left | 1301 | 804 | +$8.55 | 1104 | -$10.88 |  | +$2.56 | -$14.59 |
| 15m fade, 1 min left | 120 | 50 | +$3.87 | 88 | +$12.61 |  | -$38.13 | -$72.43 |
| 15m BTC-only model, 2 min left, 12c edge | 284 | 76 | -$2.78 | 204 | -$31.12 |  | +$10.02 | +$3.40 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 604 | 534 | +$19.22 | 484 | +$12.87 |  | +$77.09 | +$94.15 |
| 5m buy the 15c dip, sell +10% | 4807 | 3488 | -$519.46 | 4129 | -$825.74 |  | -$1508.65 | -$2265.25 |
| JUMP, sell when bid beats model [Up] | 1860 | 1279 | -$33.14 | 1333 | -$37.28 | -$115.06 | -$112.66 | -$140.85 |
| JUMP, sell when bid beats model [No] | 1849 | 1170 | +$4.55 | 1369 | -$11.79 | +$37.68 | +$13.32 | +$43.32 |
| JUMP, sell when bid beats model [Both] | 3220 | 2159 | -$24.92 | 2433 | -$38.09 | -$55.95 | -$72.58 | -$98.47 |
| JUMP, sell +50% / -50% [Up] | 1860 | 1333 | -$33.34 | 1333 | -$52.60 | -$116.48 | -$70.23 | -$128.92 |
| JUMP, sell +50% / -50% [No] | 1849 | 1351 | -$8.84 | 1369 | -$10.81 | +$13.85 | -$8.88 | -$15.96 |
| JUMP, sell +50% / -50% [Both] | 3220 | 2367 | -$27.25 | 2433 | -$49.53 | -$63.97 | -$32.42 | -$108.07 |
| JUMP, hold to end [Up] | 1870 | 1462 | -$65.55 | 1342 | -$66.84 | -$205.37 | -$250.93 | -$291.88 |
| JUMP, hold to end [No] | 1863 | 1493 | +$1.59 | 1375 | +$0.64 | +$56.08 | +$46.60 | +$8.27 |
| JUMP, hold to end [Both] | 3239 | 2600 | -$55.83 | 2446 | -$65.01 | -$143.84 | -$179.78 | -$263.74 |
| JUMP any second, sell when bid beats model [Up] | 3461 | 1898 | -$72.26 | 3445 | -$149.71 | -$75.29 | -$163.78 | -$262.30 |
| JUMP any second, sell when bid beats model [No] | 3411 | 1589 | -$41.65 | 3389 | -$118.79 | -$39.93 | -$90.02 | -$87.86 |
| JUMP any second, sell when bid beats model [Both] | 4981 | 2742 | -$65.32 | 4961 | -$156.04 | -$49.99 | -$208.00 | -$229.94 |
| stream copy: lock at 92%+ | 4449 | 4127 | -$6.54 | 4423 | -$13.69 |  | -$41.44 | -$30.15 |
| stream copy: 92%+ or call at 1:00 | 5247 | 4687 | -$28.92 | 5200 | -$26.08 |  | -$84.90 | -$124.71 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 951 | 895 | +$7.59 | 769 | +$7.00 |  | +$21.66 | +$34.90 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 946 | 670 | +$1.16 | 765 | -$0.70 |  | +$0.67 | +$6.39 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 946 | 777 | +$4.48 | 765 | +$0.75 |  | +$14.04 | +$18.49 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 946 | 884 | +$4.77 | 765 | +$4.70 |  | +$5.16 | +$20.12 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 946 | 800 | +$9.63 | 765 | +$4.82 |  | +$32.90 | +$43.93 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 946 | 855 | +$8.50 | 765 | +$3.23 |  | +$25.34 | +$38.86 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 946 | 889 | +$7.06 | 765 | +$6.23 |  | +$17.64 | +$32.18 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 946 | 670 | +$1.12 | 765 | -$0.70 |  | +$0.50 | +$6.22 |
| SL 5m, 3 min left, fav 90-97c, no stop | 784 | 743 | +$14.49 | 688 | +$13.51 |  | +$59.75 | +$68.70 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 778 | 546 | +$5.26 | 685 | +$5.17 |  | +$14.80 | +$20.42 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 778 | 649 | +$11.76 | 685 | +$8.80 |  | +$36.43 | +$53.76 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 778 | 731 | +$12.40 | 685 | +$12.82 |  | +$50.05 | +$58.44 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 778 | 639 | +$12.30 | 685 | +$10.22 |  | +$43.03 | +$56.96 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 778 | 695 | +$11.02 | 685 | +$9.54 |  | +$36.54 | +$51.55 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 778 | 735 | +$13.83 | 685 | +$12.73 |  | +$54.99 | +$65.28 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 778 | 546 | +$5.26 | 685 | +$5.17 |  | +$14.80 | +$20.42 |
| SL 15m, 3 min left, fav 90-97c, no stop | 299 | 276 | -$3.12 | 258 | -$3.34 |  | -$22.45 | -$17.25 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 297 | 195 | -$2.78 | 257 | -$1.50 |  | -$8.56 | -$11.68 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 297 | 230 | -$3.41 | 257 | -$3.18 |  | -$11.53 | -$19.40 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 297 | 271 | -$1.30 | 257 | -$1.37 |  | -$13.68 | -$8.49 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 297 | 226 | -$5.87 | 257 | -$6.00 |  | -$27.34 | -$31.81 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 297 | 253 | -$3.30 | 257 | -$3.05 |  | -$16.76 | -$19.04 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 297 | 273 | -$1.86 | 257 | -$2.39 |  | -$17.04 | -$11.07 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 297 | 195 | -$2.78 | 257 | -$1.50 |  | -$8.56 | -$11.68 |
| SL 15m, 5 min left, fav 90-97c, no stop | 320 | 308 | +$9.55 | 294 | +$9.23 |  | +$38.10 | +$46.09 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 318 | 225 | +$3.66 | 292 | +$2.17 |  | +$9.02 | +$14.71 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 318 | 267 | +$5.10 | 292 | +$4.78 |  | +$16.59 | +$25.18 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 318 | 301 | +$8.24 | 292 | +$7.58 |  | +$28.52 | +$39.14 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 318 | 251 | +$2.70 | 292 | +$2.18 |  | +$4.44 | +$10.92 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 318 | 288 | +$7.63 | 292 | +$6.88 |  | +$24.63 | +$35.53 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 318 | 301 | +$8.42 | 292 | +$7.23 |  | +$29.33 | +$40.02 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 318 | 225 | +$3.66 | 292 | +$2.17 |  | +$9.02 | +$14.71 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 10281 | 5011 | -$916.12 |
| rest: favorite 70-90c | 5539 | 3936 | -$288.67 |
| rest: 3c under model | 10055 | 4784 | -$962.33 |
| rest: 15m at best bid | 3521 | 1759 | -$189.62 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 43100 | $208889.00 | -$16509.00 | 179240 | 102c |
| pair bot: bid and 2c under | 71728 | $355314.30 | -$27514.30 | 310410 | 103c |
| pair bot: tight balance | 35496 | $179177.70 | -$13127.70 | 157560 | 104c |
| pair bot: all window, no balancing | 225609 | $973204.90 | -$92644.90 | 853590 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 22 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$13.51 | 340 | +$11.03 | 348 | +$2.48 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$12.87 | 255 | +$9.11 | 229 | +$3.75 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$12.82 | 338 | +$10.84 | 347 | +$1.99 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$12.73 | 338 | +$10.52 | 347 | +$2.21 | holding up |
| 15m fade, 1 min left | +$12.61 | 49 | -$29.17 | 39 | +$41.78 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$10.22 | 338 | +$5.24 | 347 | +$4.99 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$9.54 | 338 | +$7.39 | 347 | +$2.14 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$9.23 | 149 | +$2.66 | 145 | +$6.57 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$8.80 | 338 | +$4.57 | 347 | +$4.22 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.58 | 148 | +$2.69 | 144 | +$4.90 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.23 | 148 | +$2.19 | 144 | +$5.04 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$7.00 | 409 | +$1.50 | 360 | +$5.50 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$6.88 | 148 | +$3.13 | 144 | +$3.75 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$6.23 | 407 | +$1.77 | 358 | +$4.46 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$5.17 | 338 | +$2.09 | 347 | +$3.08 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$5.17 | 338 | +$2.09 | 347 | +$3.08 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.82 | 407 | +$3.36 | 358 | +$1.46 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.78 | 148 | +$2.02 | 144 | +$2.76 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$4.70 | 407 | +$0.46 | 358 | +$4.23 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$4.49 | 44 | +$3.13 | 54 | +$1.37 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.23 | 407 | +$2.05 | 358 | +$1.18 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.18 | 148 | +$2.19 | 144 | -$0.01 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.17 | 148 | +$0.82 | 144 | +$1.35 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.17 | 148 | +$0.82 | 144 | +$1.35 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.75 | 407 | +$1.29 | 358 | -$0.53 | watch: only one half is positive |
| JUMP, hold to end [No] | +$0.64 | 680 | +$4.02 | 695 | -$3.38 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$0.70 | 407 | +$2.34 | 358 | -$3.04 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$0.70 | 407 | +$2.34 | 358 | -$3.04 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$0.90 | 70 | +$0.33 | 75 | -$1.23 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.92 | 35 | +$1.31 | 43 | -$2.22 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.26 | 53 | -$1.15 | 39 | -$0.10 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$1.37 | 121 | -$0.87 | 136 | -$0.50 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$1.50 | 121 | -$0.18 | 136 | -$1.32 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$1.50 | 121 | -$0.18 | 136 | -$1.32 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.39 | 121 | -$2.15 | 136 | -$0.25 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$3.05 | 121 | -$2.00 | 136 | -$1.05 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$3.18 | 121 | -$1.23 | 136 | -$1.95 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.34 | 121 | -$3.13 | 137 | -$0.21 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$6.00 | 121 | -$1.74 | 136 | -$4.26 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$6.46 | 110 | -$5.00 | 111 | -$1.46 | losing |
| near close underdog 5m | -$9.59 | 7 | -$7.46 | 2 | -$2.13 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$10.81 | 677 | -$1.71 | 692 | -$9.09 | losing |
| 15m momentum, 11 min left | -$10.88 | 558 | -$2.39 | 546 | -$8.49 | losing |
| JUMP, sell when bid beats model [No] | -$11.79 | 677 | -$7.38 | 692 | -$4.41 | losing |
| stream copy: lock at 92%+ | -$13.69 | 2204 | -$17.24 | 2219 | +$3.55 | losing |
| stream copy: 92%+ or call at 1:00 | -$26.08 | 2575 | -$27.61 | 2625 | +$1.52 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$31.12 | 107 | -$28.26 | 97 | -$2.86 | losing |
| 5m underdog, 2 min left, 25-40c | -$32.23 | 134 | -$1.20 | 124 | -$31.03 | losing |
| JUMP, sell when bid beats model [Up] | -$37.28 | 632 | -$28.29 | 701 | -$8.99 | losing |
| JUMP, sell when bid beats model [Both] | -$38.09 | 1174 | -$25.28 | 1259 | -$12.81 | losing |
| JUMP, sell +50% / -50% [Both] | -$49.53 | 1174 | -$20.40 | 1259 | -$29.13 | losing |
| JUMP, sell +50% / -50% [Up] | -$52.60 | 632 | -$28.77 | 701 | -$23.83 | losing |
| JUMP, hold to end [Both] | -$65.01 | 1180 | -$26.48 | 1266 | -$38.53 | losing |
| JUMP, hold to end [Up] | -$66.84 | 636 | -$43.55 | 706 | -$23.29 | losing |
| JUMP any second, sell when bid beats model [No] | -$118.79 | 1709 | -$53.17 | 1680 | -$65.62 | losing |
| JUMP any second, sell when bid beats model [Up] | -$149.71 | 1717 | -$82.68 | 1728 | -$67.03 | losing |
| JUMP any second, sell when bid beats model [Both] | -$156.04 | 2462 | -$89.43 | 2499 | -$66.61 | losing |
| 5m buy the 15c dip, sell +10% | -$825.74 | 2028 | -$370.21 | 2101 | -$455.53 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 968 | 630 | +$12.52 | -$23.43 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 722 | 473 | -$17.15 | -$39.41 | -$17.80 |
| COMBO + pause underdog 1h after 6 losses | simple | 955 | 625 | +$10.57 | -$25.34 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 713 | 473 | -$10.12 | -$38.92 | -$10.76 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 891 | 616 | +$38.22 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 669 | 466 | +$12.72 | -$21.43 | -$1.62 |
