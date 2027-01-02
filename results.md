# Paper results

Updated 2027-01-02 11:44 UTC. 7391 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), and every column charges the full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 13 | 0 | -$13.84 | 10 | -$10.66 |  | -$13.84 | -$13.84 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 180 | 166 | -$0.61 | 150 | -$0.49 |  | -$1.05 | -$3.27 |
| 15m, 3 min left, 90-95c, BTC $50+ | 115 | 106 | -$0.70 | 93 | -$1.17 |  | -$0.45 | -$3.92 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 109 | 99 | +$2.15 | 81 | -$0.53 |  | +$5.99 | +$8.39 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 342 | 235 | -$0.94 | 229 | -$4.06 |  | +$11.34 | +$3.70 |
| 5m underdog, 2 min left, 25-40c | 418 | 125 | -$25.65 | 273 | -$30.81 |  | -$55.08 | -$36.15 |
| 5m volatility gap 3 sigma, 4 min left | 128 | 119 | +$5.50 | 102 | +$4.11 |  | +$25.10 | +$29.43 |
| 15m momentum, 11 min left | 1356 | 835 | -$27.85 | 1150 | -$21.24 |  | -$75.39 | -$149.52 |
| 15m fade, 1 min left | 127 | 53 | -$2.45 | 94 | +$9.72 |  | -$48.58 | -$90.15 |
| 15m BTC-only model, 2 min left, 12c edge | 297 | 77 | -$25.03 | 216 | -$42.36 |  | -$16.71 | -$25.20 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.20 | 1 | +$0.32 |  | -$0.38 | -$0.38 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 630 | 555 | +$13.89 | 506 | +$11.13 |  | +$56.25 | +$68.21 |
| 5m buy the 15c dip, sell +10% | 5038 | 3484 | -$874.52 | 4329 | -$852.35 |  | -$2364.49 | -$3720.02 |
| JUMP, sell when bid beats model [Up] | 1948 | 1338 | -$60.57 | 1385 | -$35.75 | -$187.14 | -$173.03 | -$240.84 |
| JUMP, sell when bid beats model [No] | 1937 | 1217 | -$29.02 | 1423 | -$12.77 | -$35.99 | -$63.47 | -$82.33 |
| JUMP, sell when bid beats model [Both] | 3372 | 2253 | -$74.78 | 2532 | -$35.40 | -$175.11 | -$197.13 | -$303.01 |
| JUMP, sell +50% / -50% [Up] | 1948 | 1394 | -$63.79 | 1385 | -$51.91 | -$195.98 | -$146.40 | -$249.85 |
| JUMP, sell +50% / -50% [No] | 1937 | 1417 | -$33.98 | 1423 | -$8.30 | -$45.27 | -$78.04 | -$127.41 |
| JUMP, sell +50% / -50% [Both] | 3372 | 2479 | -$71.34 | 2532 | -$42.87 | -$173.86 | -$158.12 | -$297.30 |
| JUMP, hold to end [Up] | 1960 | 1529 | -$87.67 | 1394 | -$66.42 | -$265.08 | -$312.03 | -$386.90 |
| JUMP, hold to end [No] | 1951 | 1561 | -$21.23 | 1429 | -$0.38 | +$4.20 | -$25.84 | -$94.50 |
| JUMP, hold to end [Both] | 3393 | 2717 | -$95.24 | 2545 | -$61.99 | -$245.63 | -$303.07 | -$439.67 |
| JUMP any second, sell when bid beats model [Up] | 3629 | 1979 | -$156.60 | 3614 | -$159.75 | -$183.51 | -$321.18 | -$527.32 |
| JUMP any second, sell when bid beats model [No] | 3588 | 1652 | -$133.80 | 3564 | -$127.52 | -$167.94 | -$259.92 | -$338.32 |
| JUMP any second, sell when bid beats model [Both] | 5225 | 2860 | -$180.12 | 5206 | -$174.24 | -$202.00 | -$440.01 | -$596.77 |
| stream copy: lock at 92%+ | 4668 | 4322 | -$31.71 | 4641 | -$22.72 |  | -$145.70 | -$155.39 |
| stream copy: 92%+ or call at 1:00 | 5511 | 4914 | -$61.41 | 5462 | -$33.60 |  | -$208.79 | -$284.25 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 996 | 935 | +$2.23 | 803 | +$6.30 |  | +$3.38 | +$9.67 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 990 | 700 | -$4.49 | 799 | -$0.88 |  | -$15.44 | -$18.61 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 990 | 811 | -$0.98 | 799 | +$0.91 |  | -$5.17 | -$7.69 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 990 | 923 | +$0.13 | 799 | +$4.48 |  | -$12.92 | -$2.39 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 990 | 836 | +$4.92 | 799 | +$4.95 |  | +$15.75 | +$21.22 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 990 | 892 | +$2.51 | 799 | +$2.07 |  | +$5.37 | +$10.48 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 990 | 928 | +$1.58 | 799 | +$5.52 |  | -$1.12 | +$6.42 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 990 | 700 | -$4.52 | 799 | -$0.88 |  | -$15.59 | -$18.77 |
| SL 5m, 3 min left, fav 90-97c, no stop | 837 | 786 | +$4.93 | 730 | +$9.19 |  | +$22.43 | +$22.42 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 831 | 574 | -$1.27 | 727 | +$2.71 |  | -$0.52 | -$3.20 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 831 | 679 | +$2.19 | 727 | +$4.14 |  | +$11.99 | +$21.15 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 831 | 771 | +$1.86 | 727 | +$6.95 |  | +$14.56 | +$7.12 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 831 | 668 | +$1.87 | 727 | +$5.62 |  | +$16.26 | +$21.93 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 831 | 728 | +$0.69 | 727 | +$4.30 |  | +$10.68 | +$13.45 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 831 | 777 | +$3.44 | 727 | +$7.61 |  | +$18.45 | +$14.81 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 831 | 574 | -$1.27 | 727 | +$2.71 |  | -$0.52 | -$3.20 |
| SL 15m, 3 min left, fav 90-97c, no stop | 312 | 288 | -$4.20 | 268 | -$3.63 |  | -$27.30 | -$22.54 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 310 | 206 | -$4.25 | 267 | -$1.28 |  | -$12.31 | -$17.48 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 310 | 241 | -$5.01 | 267 | -$3.22 |  | -$17.26 | -$26.91 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 310 | 283 | -$2.49 | 267 | -$1.64 |  | -$18.95 | -$14.34 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 310 | 238 | -$7.06 | 267 | -$5.55 |  | -$30.34 | -$37.10 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 310 | 265 | -$4.51 | 267 | -$3.03 |  | -$21.11 | -$24.87 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 310 | 285 | -$3.01 | 267 | -$2.68 |  | -$22.16 | -$16.70 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 310 | 206 | -$4.25 | 267 | -$1.28 |  | -$12.31 | -$17.48 |
| SL 15m, 5 min left, fav 90-97c, no stop | 332 | 319 | +$8.23 | 306 | +$8.94 |  | +$31.11 | +$39.47 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 330 | 231 | +$1.28 | 304 | +$1.23 |  | +$3.78 | +$6.07 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 330 | 275 | +$2.74 | 304 | +$4.08 |  | +$8.45 | +$14.17 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 330 | 312 | +$7.00 | 304 | +$7.54 |  | +$22.06 | +$32.88 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 330 | 258 | +$0.23 | 304 | +$1.56 |  | -$2.10 | +$1.59 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 330 | 297 | +$5.41 | 304 | +$6.13 |  | +$17.22 | +$25.27 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 330 | 312 | +$7.11 | 304 | +$7.12 |  | +$22.55 | +$33.46 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 330 | 231 | +$1.28 | 304 | +$1.23 |  | +$3.78 | +$6.07 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 10802 | 5266 | -$956.74 |
| rest: favorite 70-90c | 5820 | 4130 | -$314.30 |
| rest: 3c under model | 10566 | 5029 | -$1010.95 |
| rest: 15m at best bid | 3697 | 1847 | -$197.04 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 45200 | $219093.70 | -$17183.70 | 187910 | 102c |
| pair bot: bid and 2c under | 75210 | $372621.40 | -$28801.40 | 325510 | 103c |
| pair bot: tight balance | 37211 | $187863.90 | -$13703.90 | 165170 | 104c |
| pair bot: all window, no balancing | 236724 | $1021143.10 | -$97163.10 | 895300 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 17 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m early exit, 4 min left, 85-95c, stop 30c | +$11.13 | 262 | +$10.14 | 244 | +$0.99 | holding up |
| 15m fade, 1 min left | +$9.72 | 51 | -$29.92 | 43 | +$39.63 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, no stop | +$9.19 | 363 | +$11.75 | 367 | -$2.56 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$8.94 | 155 | +$3.06 | 151 | +$5.88 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.61 | 361 | +$11.23 | 366 | -$3.62 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.54 | 154 | +$2.41 | 150 | +$5.12 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.12 | 154 | +$1.94 | 150 | +$5.18 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$6.95 | 361 | +$11.64 | 366 | -$4.68 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$6.30 | 427 | +$0.47 | 376 | +$5.83 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$6.13 | 154 | +$2.49 | 150 | +$3.64 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$5.62 | 361 | +$5.69 | 366 | -$0.07 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.52 | 425 | +$0.73 | 374 | +$4.79 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.95 | 425 | +$2.94 | 374 | +$2.01 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$4.48 | 425 | -$0.48 | 374 | +$4.96 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$4.30 | 361 | +$8.75 | 366 | -$4.45 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$4.14 | 361 | +$4.72 | 366 | -$0.59 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$4.11 | 45 | +$3.32 | 57 | +$0.79 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.08 | 154 | +$1.59 | 150 | +$2.48 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$2.71 | 361 | +$1.81 | 366 | +$0.91 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$2.71 | 361 | +$1.81 | 366 | +$0.91 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.07 | 425 | +$1.32 | 374 | +$0.75 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.56 | 154 | +$1.54 | 150 | +$0.03 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$1.23 | 154 | +$0.56 | 150 | +$0.67 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$1.23 | 154 | +$0.56 | 150 | +$0.67 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.91 | 425 | +$0.72 | 374 | +$0.20 | holding up |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| JUMP, hold to end [No] | -$0.38 | 708 | +$1.90 | 721 | -$2.27 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$0.49 | 75 | +$0.76 | 75 | -$1.26 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.53 | 38 | +$1.81 | 43 | -$2.34 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$0.88 | 425 | +$1.99 | 374 | -$2.87 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$0.88 | 425 | +$1.99 | 374 | -$2.87 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.17 | 54 | -$1.08 | 39 | -$0.09 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$1.28 | 128 | -$0.10 | 139 | -$1.18 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$1.28 | 128 | -$0.10 | 139 | -$1.18 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$1.64 | 128 | -$0.34 | 139 | -$1.30 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.68 | 128 | -$1.61 | 139 | -$1.06 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$3.03 | 128 | -$2.62 | 139 | -$0.41 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$3.22 | 128 | -$1.33 | 139 | -$1.89 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.63 | 128 | -$2.60 | 140 | -$1.03 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.06 | 122 | -$8.11 | 107 | +$4.04 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.55 | 128 | -$1.79 | 139 | -$3.76 | losing |
| JUMP, sell +50% / -50% [No] | -$8.30 | 705 | -$5.02 | 718 | -$3.28 | losing |
| near close underdog 5m | -$10.66 | 7 | -$7.46 | 3 | -$3.19 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$12.77 | 705 | -$10.62 | 718 | -$2.15 | losing |
| 15m momentum, 11 min left | -$21.24 | 582 | +$2.24 | 568 | -$23.48 | losing |
| stream copy: lock at 92%+ | -$22.72 | 2310 | -$17.99 | 2331 | -$4.73 | losing |
| 5m underdog, 2 min left, 25-40c | -$30.81 | 141 | -$4.96 | 132 | -$25.84 | losing |
| stream copy: 92%+ or call at 1:00 | -$33.60 | 2697 | -$27.78 | 2765 | -$5.82 | losing |
| JUMP, sell when bid beats model [Both] | -$35.40 | 1222 | -$28.42 | 1310 | -$6.98 | losing |
| JUMP, sell when bid beats model [Up] | -$35.75 | 656 | -$28.40 | 729 | -$7.35 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$42.36 | 114 | -$32.31 | 102 | -$10.04 | losing |
| JUMP, sell +50% / -50% [Both] | -$42.87 | 1222 | -$24.32 | 1310 | -$18.55 | losing |
| JUMP, sell +50% / -50% [Up] | -$51.91 | 656 | -$28.86 | 729 | -$23.04 | losing |
| JUMP, hold to end [Both] | -$61.99 | 1229 | -$29.20 | 1316 | -$32.80 | losing |
| JUMP, hold to end [Up] | -$66.42 | 661 | -$40.88 | 733 | -$25.54 | losing |
| JUMP any second, sell when bid beats model [No] | -$127.52 | 1787 | -$62.81 | 1777 | -$64.71 | losing |
| JUMP any second, sell when bid beats model [Up] | -$159.75 | 1796 | -$75.47 | 1818 | -$84.28 | losing |
| JUMP any second, sell when bid beats model [Both] | -$174.24 | 2576 | -$90.23 | 2630 | -$84.01 | losing |
| 5m buy the 15c dip, sell +10% | -$852.35 | 2127 | -$370.62 | 2202 | -$481.73 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 1016 | 658 | -$7.73 | -$39.70 | -$10.09 |
| COMBO: 5m underdog, else early exit | realistic | 759 | 495 | -$17.47 | -$41.98 | -$20.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 1002 | 653 | -$8.17 | -$40.31 | -$10.53 |
| COMBO + pause underdog 1h after 6 losses | realistic | 749 | 494 | -$12.95 | -$41.50 | -$13.34 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 935 | 643 | +$21.61 | -$18.83 | -$2.73 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 702 | 487 | +$13.04 | -$23.32 | -$1.62 |

## Live vs paper, same dates only

Dec 29 17:17 UTC (first real bet) to Jan 02 09:00 UTC. About $1 a bet, full fee everywhere. Paper also covers windows live skipped (calm markets, rule B after Dec 30, downtime).

| Rule | Real bets | Real $ | Paper, same bets $ | Orders missed | Paper $ on missed | Paper, all windows | Paper $, all windows |
|---|---|---|---|---|---|---|---|
| A | 42 | +$0.61 | +$0.61 | 10 | +$0.38 | 114 | -$1.11 |
| B | 22 | -$1.22 | -$1.40 | 1 | +$0.05 | 160 | -$7.36 |

Real total: -$0.62.

## Rule A buy limit test: 1c vs 2c over the price seen (paper only)

Realistic fills. 'Extra' = trades only the 2c limit caught.

| Period | 1c trades | 1c $ | 2c trades | 2c $ | Extra trades | Extra wins | Extra $ |
|---|---|---|---|---|---|---|---|
| All data | 506 | +$11.13 | 570 | +$13.09 | 64 | 59 | +$1.96 |
| Since live | 95 | -$0.53 | 104 | -$0.70 | 9 | 8 | -$0.17 |
