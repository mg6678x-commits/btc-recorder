# Paper results

Updated 2026-12-28 04:37 UTC. 5390 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 133 | 125 | +$2.55 | 113 | +$1.76 |  | +$11.26 | +$12.08 |
| 15m, 3 min left, 90-95c, BTC $50+ | 94 | 86 | -$0.85 | 76 | -$1.42 |  | -$0.79 | -$4.69 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 77 | 71 | +$3.16 | 56 | +$0.73 |  | +$10.65 | +$13.74 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 252 | 173 | +$3.10 | 167 | -$3.97 |  | +$9.27 | +$9.08 |
| 5m underdog, 2 min left, 25-40c | 321 | 98 | +$3.42 | 211 | -$6.19 |  | -$7.33 | +$20.85 |
| 5m volatility gap 3 sigma, 4 min left | 91 | 85 | +$4.62 | 69 | +$2.95 |  | +$25.15 | +$25.52 |
| 15m momentum, 11 min left | 1012 | 617 | -$3.27 | 853 | -$25.06 |  | -$33.84 | -$53.44 |
| 15m fade, 1 min left | 92 | 36 | +$9.40 | 69 | +$11.87 |  | -$22.33 | -$53.23 |
| 15m BTC-only model, 2 min left, 12c edge | 222 | 59 | -$10.73 | 163 | -$48.96 |  | -$18.22 | -$24.22 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 464 | 411 | +$16.36 | 368 | +$10.70 |  | +$64.34 | +$80.37 |
| 5m buy the 15c dip, sell +10% | 3692 | 2683 | -$410.21 | 3149 | -$608.43 |  | -$1183.72 | -$1777.01 |
| JUMP, sell when bid beats model [Up] | 1422 | 974 | -$25.94 | 1010 | -$28.43 | -$73.30 | -$97.97 | -$119.12 |
| JUMP, sell when bid beats model [No] | 1419 | 893 | +$1.27 | 1054 | -$15.77 | +$22.33 | +$11.64 | +$29.95 |
| JUMP, sell when bid beats model [Both] | 2455 | 1638 | -$23.62 | 1854 | -$34.71 | -$43.63 | -$79.04 | -$96.48 |
| JUMP, sell +50% / -50% [Up] | 1422 | 1017 | -$23.14 | 1010 | -$37.91 | -$73.34 | -$53.80 | -$90.67 |
| JUMP, sell +50% / -50% [No] | 1419 | 1039 | -$1.36 | 1054 | -$8.11 | +$14.48 | +$24.36 | +$17.50 |
| JUMP, sell +50% / -50% [Both] | 2455 | 1802 | -$18.35 | 1854 | -$34.84 | -$47.47 | -$2.38 | -$75.35 |
| JUMP, hold to end [Up] | 1428 | 1112 | -$51.21 | 1015 | -$49.58 | -$153.45 | -$215.06 | -$228.87 |
| JUMP, hold to end [No] | 1427 | 1143 | +$3.52 | 1057 | +$1.40 | +$41.74 | +$61.51 | +$18.00 |
| JUMP, hold to end [Both] | 2466 | 1979 | -$37.76 | 1861 | -$45.46 | -$93.51 | -$101.78 | -$172.17 |
| JUMP any second, sell when bid beats model [Up] | 2669 | 1470 | -$34.78 | 2656 | -$90.48 | -$40.07 | -$93.14 | -$143.32 |
| JUMP any second, sell when bid beats model [No] | 2620 | 1210 | -$30.37 | 2604 | -$95.45 | -$29.63 | -$84.89 | -$68.05 |
| JUMP any second, sell when bid beats model [Both] | 3816 | 2086 | -$48.03 | 3801 | -$117.78 | -$41.79 | -$173.72 | -$186.62 |
| stream copy: lock at 92%+ | 3414 | 3162 | -$8.52 | 3390 | -$12.42 |  | -$25.71 | -$38.19 |
| stream copy: 92%+ or call at 1:00 | 4019 | 3593 | -$26.76 | 3978 | -$24.91 |  | -$61.18 | -$113.04 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 754 | 709 | +$5.11 | 597 | +$3.89 |  | +$9.44 | +$22.40 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 749 | 532 | +$1.72 | 593 | -$0.38 |  | -$0.03 | +$5.83 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 749 | 616 | +$3.75 | 593 | -$0.12 |  | +$12.90 | +$16.56 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 749 | 700 | +$3.77 | 593 | +$2.15 |  | -$0.30 | +$15.21 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 749 | 636 | +$8.42 | 593 | +$3.53 |  | +$30.73 | +$39.13 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 749 | 680 | +$7.89 | 593 | +$3.35 |  | +$23.60 | +$36.46 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 749 | 703 | +$4.54 | 593 | +$3.09 |  | +$5.26 | +$19.51 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 749 | 532 | +$1.68 | 593 | -$0.38 |  | -$0.20 | +$5.67 |
| SL 5m, 3 min left, fav 90-97c, no stop | 605 | 573 | +$11.49 | 535 | +$11.11 |  | +$47.67 | +$54.36 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 601 | 425 | +$4.52 | 533 | +$3.44 |  | +$12.47 | +$18.35 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 601 | 502 | +$9.91 | 533 | +$7.15 |  | +$31.09 | +$45.03 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 601 | 564 | +$9.83 | 533 | +$10.80 |  | +$40.94 | +$46.36 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 601 | 490 | +$9.55 | 533 | +$8.24 |  | +$33.31 | +$44.08 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 601 | 538 | +$9.84 | 533 | +$9.13 |  | +$30.37 | +$45.48 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 601 | 567 | +$10.80 | 533 | +$10.29 |  | +$42.81 | +$50.83 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 601 | 425 | +$4.52 | 533 | +$3.44 |  | +$12.47 | +$18.35 |
| SL 15m, 3 min left, fav 90-97c, no stop | 226 | 210 | -$0.93 | 196 | -$1.29 |  | -$11.52 | -$5.63 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 225 | 153 | -$0.26 | 196 | +$0.71 |  | -$3.06 | -$2.45 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 225 | 179 | -$0.67 | 196 | -$0.71 |  | -$3.47 | -$5.51 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 225 | 207 | +$0.35 | 196 | +$0.39 |  | -$2.73 | +$0.49 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 225 | 175 | -$2.59 | 196 | -$3.04 |  | -$16.23 | -$16.32 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 225 | 195 | -$0.95 | 196 | -$0.70 |  | -$4.12 | -$6.19 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 225 | 208 | -$0.00 | 196 | -$0.63 |  | -$7.20 | -$1.11 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 225 | 153 | -$0.26 | 196 | +$0.71 |  | -$3.06 | -$2.45 |
| SL 15m, 5 min left, fav 90-97c, no stop | 253 | 244 | +$8.17 | 230 | +$7.16 |  | +$33.13 | +$39.45 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 251 | 180 | +$3.56 | 228 | +$2.16 |  | +$9.80 | +$14.55 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 251 | 213 | +$5.09 | 228 | +$4.36 |  | +$17.49 | +$25.37 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 251 | 238 | +$6.89 | 228 | +$5.77 |  | +$24.34 | +$32.65 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 251 | 202 | +$3.63 | 228 | +$3.16 |  | +$8.57 | +$15.73 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 251 | 228 | +$6.36 | 228 | +$5.23 |  | +$22.76 | +$29.71 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 251 | 238 | +$6.98 | 228 | +$5.43 |  | +$24.75 | +$33.14 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 251 | 180 | +$3.56 | 228 | +$2.16 |  | +$9.80 | +$14.55 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 7878 | 3842 | -$666.29 |
| rest: favorite 70-90c | 4265 | 3035 | -$212.03 |
| rest: 3c under model | 7709 | 3672 | -$685.09 |
| rest: 15m at best bid | 2696 | 1347 | -$140.53 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 33225 | $161109.80 | -$12599.80 | 138530 | 101c |
| pair bot: bid and 2c under | 55311 | $274001.40 | -$21041.40 | 239670 | 103c |
| pair bot: tight balance | 27327 | $138022.10 | -$10002.10 | 121420 | 104c |
| pair bot: all window, no balancing | 173555 | $748574.50 | -$69954.50 | 658210 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 22 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 15m fade, 1 min left | +$11.87 | 39 | -$25.44 | 30 | +$37.31 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, no stop | +$11.11 | 279 | +$8.48 | 256 | +$2.63 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$10.80 | 277 | +$8.19 | 256 | +$2.60 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$10.70 | 206 | +$5.66 | 162 | +$5.04 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$10.29 | 277 | +$7.97 | 256 | +$2.33 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$9.13 | 277 | +$4.77 | 256 | +$4.37 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$8.24 | 277 | +$2.50 | 256 | +$5.74 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$7.16 | 114 | +$1.59 | 116 | +$5.57 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$7.15 | 277 | +$2.51 | 256 | +$4.64 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$5.77 | 113 | +$1.13 | 115 | +$4.65 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.43 | 113 | +$1.00 | 115 | +$4.43 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$5.23 | 113 | +$2.45 | 115 | +$2.78 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.36 | 113 | +$1.75 | 115 | +$2.62 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$3.89 | 303 | +$3.06 | 294 | +$0.83 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.53 | 302 | +$3.96 | 291 | -$0.43 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.44 | 277 | +$1.08 | 256 | +$2.36 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.44 | 277 | +$1.08 | 256 | +$2.36 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.35 | 302 | +$3.71 | 291 | -$0.35 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$3.16 | 113 | +$1.73 | 115 | +$1.42 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.09 | 302 | +$3.39 | 291 | -$0.30 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$2.95 | 36 | +$3.12 | 33 | -$0.17 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.16 | 113 | +$0.81 | 115 | +$1.36 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.16 | 113 | +$0.81 | 115 | +$1.36 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$2.15 | 302 | +$2.60 | 291 | -$0.45 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.76 | 54 | +$1.23 | 59 | +$0.53 | holding up |
| JUMP, hold to end [No] | +$1.40 | 522 | -$1.96 | 535 | +$3.37 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.73 | 31 | +$0.72 | 25 | +$0.02 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.71 | 90 | +$0.66 | 106 | +$0.05 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.71 | 90 | +$0.66 | 106 | +$0.05 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.39 | 90 | -$0.03 | 106 | +$0.42 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.12 | 302 | +$1.28 | 291 | -$1.40 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$0.38 | 302 | +$1.54 | 291 | -$1.93 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$0.38 | 302 | +$1.54 | 291 | -$1.93 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.63 | 90 | -$0.88 | 106 | +$0.25 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.70 | 90 | -$0.76 | 106 | +$0.05 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.71 | 90 | -$0.10 | 106 | -$0.61 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.29 | 90 | -$1.13 | 106 | -$0.15 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.42 | 40 | -$0.03 | 36 | -$1.39 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$3.04 | 90 | -$0.47 | 106 | -$2.57 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$3.97 | 76 | -$0.28 | 91 | -$3.68 | losing |
| 5m underdog, 2 min left, 25-40c | -$6.19 | 97 | +$1.83 | 114 | -$8.02 | losing |
| JUMP, sell +50% / -50% [No] | -$8.11 | 520 | -$1.70 | 534 | -$6.41 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| stream copy: lock at 92%+ | -$12.42 | 1704 | -$12.90 | 1686 | +$0.48 | losing |
| JUMP, sell when bid beats model [No] | -$15.77 | 520 | -$3.28 | 534 | -$12.49 | losing |
| stream copy: 92%+ or call at 1:00 | -$24.91 | 1993 | -$23.60 | 1985 | -$1.30 | losing |
| 15m momentum, 11 min left | -$25.06 | 433 | -$13.54 | 420 | -$11.52 | losing |
| JUMP, sell when bid beats model [Up] | -$28.43 | 492 | -$26.60 | 518 | -$1.83 | losing |
| JUMP, sell when bid beats model [Both] | -$34.71 | 902 | -$20.30 | 952 | -$14.41 | losing |
| JUMP, sell +50% / -50% [Both] | -$34.84 | 902 | -$18.13 | 952 | -$16.70 | losing |
| JUMP, sell +50% / -50% [Up] | -$37.91 | 492 | -$25.54 | 518 | -$12.37 | losing |
| JUMP, hold to end [Both] | -$45.46 | 906 | -$23.47 | 955 | -$22.00 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$48.96 | 85 | -$33.35 | 78 | -$15.61 | losing |
| JUMP, hold to end [Up] | -$49.58 | 495 | -$32.21 | 520 | -$17.36 | losing |
| JUMP any second, sell when bid beats model [Up] | -$90.48 | 1332 | -$76.45 | 1324 | -$14.03 | losing |
| JUMP any second, sell when bid beats model [No] | -$95.45 | 1329 | -$39.39 | 1275 | -$56.06 | losing |
| JUMP any second, sell when bid beats model [Both] | -$117.78 | 1903 | -$78.38 | 1898 | -$39.40 | losing |
| 5m buy the 15c dip, sell +10% | -$608.43 | 1578 | -$282.07 | 1571 | -$326.37 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 759 | 493 | +$24.30 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 564 | 370 | +$7.34 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 748 | 489 | +$22.71 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 556 | 370 | +$13.33 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 698 | 481 | +$41.36 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 522 | 363 | +$25.67 | -$14.90 | -$1.62 |
