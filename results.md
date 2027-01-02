# Paper results

Updated 2027-01-02 13:45 UTC. 7423 windows traded. No real money.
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
| 5m volatility gap 3 sigma, 4 min left | 129 | 119 | +$4.49 | 103 | +$3.10 |  | +$24.09 | +$25.39 |
| 15m momentum, 11 min left | 1362 | 837 | -$30.95 | 1156 | -$24.39 |  | -$82.61 | -$163.13 |
| 15m fade, 1 min left | 127 | 53 | -$2.45 | 94 | +$9.72 |  | -$48.58 | -$90.15 |
| 15m BTC-only model, 2 min left, 12c edge | 297 | 77 | -$25.03 | 216 | -$42.36 |  | -$16.71 | -$25.20 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.20 | 1 | +$0.32 |  | -$0.38 | -$0.38 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 631 | 555 | +$13.19 | 507 | +$10.45 |  | +$52.75 | +$64.71 |
| 5m buy the 15c dip, sell +10% | 5060 | 3501 | -$876.76 | 4351 | -$856.96 |  | -$2366.71 | -$3725.44 |
| JUMP, sell when bid beats model [Up] | 1958 | 1346 | -$60.32 | 1392 | -$36.18 | -$186.80 | -$172.26 | -$239.92 |
| JUMP, sell when bid beats model [No] | 1944 | 1223 | -$27.57 | 1427 | -$12.12 | -$31.13 | -$59.93 | -$77.54 |
| JUMP, sell when bid beats model [Both] | 3388 | 2266 | -$73.75 | 2543 | -$35.18 | -$173.25 | -$192.07 | -$297.87 |
| JUMP, sell +50% / -50% [Up] | 1958 | 1403 | -$62.68 | 1392 | -$51.64 | -$191.25 | -$144.15 | -$244.74 |
| JUMP, sell +50% / -50% [No] | 1944 | 1424 | -$32.37 | 1427 | -$7.65 | -$41.03 | -$71.03 | -$119.83 |
| JUMP, sell +50% / -50% [Both] | 3388 | 2494 | -$69.09 | 2543 | -$41.95 | -$167.23 | -$149.60 | -$286.48 |
| JUMP, hold to end [Up] | 1970 | 1538 | -$86.97 | 1401 | -$66.59 | -$261.16 | -$311.83 | -$383.83 |
| JUMP, hold to end [No] | 1958 | 1568 | -$19.43 | 1433 | +$0.27 | +$9.42 | -$18.24 | -$86.13 |
| JUMP, hold to end [Both] | 3409 | 2732 | -$93.39 | 2556 | -$61.51 | -$239.82 | -$296.60 | -$430.89 |
| JUMP any second, sell when bid beats model [Up] | 3643 | 1989 | -$154.99 | 3628 | -$157.66 | -$180.23 | -$317.73 | -$521.61 |
| JUMP any second, sell when bid beats model [No] | 3604 | 1661 | -$132.69 | 3580 | -$125.95 | -$166.61 | -$259.49 | -$337.68 |
| JUMP any second, sell when bid beats model [Both] | 5249 | 2878 | -$176.09 | 5230 | -$169.81 | -$196.07 | -$432.35 | -$581.24 |
| stream copy: lock at 92%+ | 4691 | 4343 | -$32.20 | 4664 | -$22.94 |  | -$146.80 | -$158.02 |
| stream copy: 92%+ or call at 1:00 | 5535 | 4936 | -$60.81 | 5486 | -$32.77 |  | -$209.42 | -$282.36 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 1001 | 939 | +$1.50 | 808 | +$5.55 |  | -$0.79 | +$6.01 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 995 | 702 | -$4.89 | 804 | -$1.19 |  | -$16.37 | -$20.23 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 995 | 814 | -$1.30 | 804 | +$0.64 |  | -$6.73 | -$9.34 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 995 | 927 | -$0.53 | 804 | +$3.81 |  | -$16.78 | -$5.73 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 995 | 840 | +$4.96 | 804 | +$4.93 |  | +$15.37 | +$21.36 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 995 | 896 | +$2.23 | 804 | +$1.83 |  | +$3.41 | +$9.02 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 995 | 932 | +$0.86 | 804 | +$4.78 |  | -$5.29 | +$2.76 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 995 | 702 | -$4.92 | 804 | -$1.19 |  | -$16.52 | -$20.38 |
| SL 5m, 3 min left, fav 90-97c, no stop | 841 | 790 | +$5.23 | 734 | +$9.53 |  | +$23.11 | +$23.84 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 835 | 577 | -$1.27 | 731 | +$2.81 |  | -$1.07 | -$3.74 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 835 | 682 | +$2.19 | 731 | +$4.24 |  | +$11.44 | +$20.61 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 835 | 775 | +$2.17 | 731 | +$7.30 |  | +$15.24 | +$8.55 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 835 | 671 | +$1.98 | 731 | +$5.81 |  | +$16.14 | +$21.82 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 835 | 732 | +$0.99 | 731 | +$4.64 |  | +$11.36 | +$14.13 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 835 | 781 | +$3.75 | 731 | +$7.95 |  | +$19.13 | +$16.24 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 835 | 577 | -$1.27 | 731 | +$2.81 |  | -$1.07 | -$3.74 |
| SL 15m, 3 min left, fav 90-97c, no stop | 312 | 288 | -$4.20 | 268 | -$3.63 |  | -$27.30 | -$22.54 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 310 | 206 | -$4.25 | 267 | -$1.28 |  | -$12.31 | -$17.48 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 310 | 241 | -$5.01 | 267 | -$3.22 |  | -$17.26 | -$26.91 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 310 | 283 | -$2.49 | 267 | -$1.64 |  | -$18.95 | -$14.34 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 310 | 238 | -$7.06 | 267 | -$5.55 |  | -$30.34 | -$37.10 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 310 | 265 | -$4.51 | 267 | -$3.03 |  | -$21.11 | -$24.87 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 310 | 285 | -$3.01 | 267 | -$2.68 |  | -$22.16 | -$16.70 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 310 | 206 | -$4.25 | 267 | -$1.28 |  | -$12.31 | -$17.48 |
| SL 15m, 5 min left, fav 90-97c, no stop | 334 | 321 | +$8.31 | 308 | +$9.01 |  | +$31.50 | +$39.86 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 332 | 233 | +$1.36 | 306 | +$1.30 |  | +$3.97 | +$6.26 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 332 | 277 | +$2.82 | 306 | +$4.14 |  | +$8.65 | +$14.52 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 332 | 314 | +$7.08 | 306 | +$7.60 |  | +$22.45 | +$33.27 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 332 | 260 | +$0.31 | 306 | +$1.63 |  | -$1.91 | +$1.79 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 332 | 299 | +$5.49 | 306 | +$6.20 |  | +$17.42 | +$25.62 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 332 | 314 | +$7.19 | 306 | +$7.19 |  | +$22.94 | +$33.85 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 332 | 233 | +$1.36 | 306 | +$1.30 |  | +$3.97 | +$6.26 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 10850 | 5290 | -$959.37 |
| rest: favorite 70-90c | 5844 | 4149 | -$313.99 |
| rest: 3c under model | 10614 | 5053 | -$1013.48 |
| rest: 15m at best bid | 3713 | 1855 | -$197.22 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 45408 | $220075.40 | -$17295.40 | 188760 | 102c |
| pair bot: bid and 2c under | 75542 | $374263.60 | -$28983.60 | 326950 | 103c |
| pair bot: tight balance | 37377 | $188702.80 | -$13802.80 | 165900 | 104c |
| pair bot: all window, no balancing | 237715 | $1025193.40 | -$97653.40 | 898570 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 16 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m early exit, 4 min left, 85-95c, stop 30c | +$10.45 | 263 | +$9.37 | 244 | +$1.08 | holding up |
| 15m fade, 1 min left | +$9.72 | 51 | -$29.92 | 43 | +$39.63 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, no stop | +$9.53 | 363 | +$11.75 | 371 | -$2.22 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$9.01 | 155 | +$3.06 | 153 | +$5.95 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.95 | 361 | +$11.23 | 370 | -$3.28 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.60 | 154 | +$2.41 | 152 | +$5.19 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$7.30 | 361 | +$11.64 | 370 | -$4.34 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.19 | 154 | +$1.94 | 152 | +$5.25 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$6.20 | 154 | +$2.49 | 152 | +$3.71 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$5.81 | 361 | +$5.69 | 370 | +$0.12 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$5.55 | 429 | +$0.61 | 379 | +$4.94 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.93 | 427 | +$3.08 | 377 | +$1.85 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.78 | 427 | +$0.87 | 377 | +$3.91 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$4.64 | 361 | +$8.75 | 370 | -$4.10 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$4.24 | 361 | +$4.72 | 370 | -$0.48 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.14 | 154 | +$1.59 | 152 | +$2.55 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$3.81 | 427 | -$0.34 | 377 | +$4.15 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$3.10 | 45 | +$3.32 | 58 | -$0.22 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$2.81 | 361 | +$1.81 | 370 | +$1.01 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$2.81 | 361 | +$1.81 | 370 | +$1.01 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$1.83 | 427 | +$1.46 | 377 | +$0.37 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.63 | 154 | +$1.54 | 152 | +$0.09 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$1.30 | 154 | +$0.56 | 152 | +$0.74 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$1.30 | 154 | +$0.56 | 152 | +$0.74 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.64 | 427 | +$0.86 | 377 | -$0.22 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| JUMP, hold to end [No] | +$0.27 | 710 | +$0.97 | 723 | -$0.70 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | -$0.49 | 75 | +$0.76 | 75 | -$1.26 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.53 | 38 | +$1.81 | 43 | -$2.34 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.17 | 54 | -$1.08 | 39 | -$0.09 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$1.19 | 427 | +$2.13 | 377 | -$3.32 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$1.19 | 427 | +$2.13 | 377 | -$3.32 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$1.28 | 128 | -$0.10 | 139 | -$1.18 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$1.28 | 128 | -$0.10 | 139 | -$1.18 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$1.64 | 128 | -$0.34 | 139 | -$1.30 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.68 | 128 | -$1.61 | 139 | -$1.06 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$3.03 | 128 | -$2.62 | 139 | -$0.41 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$3.22 | 128 | -$1.33 | 139 | -$1.89 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.63 | 128 | -$2.60 | 140 | -$1.03 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.06 | 122 | -$8.11 | 107 | +$4.04 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.55 | 128 | -$1.79 | 139 | -$3.76 | losing |
| JUMP, sell +50% / -50% [No] | -$7.65 | 707 | -$6.28 | 720 | -$1.37 | losing |
| near close underdog 5m | -$10.66 | 7 | -$7.46 | 3 | -$3.19 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$12.12 | 707 | -$11.12 | 720 | -$1.00 | losing |
| stream copy: lock at 92%+ | -$22.94 | 2321 | -$17.17 | 2343 | -$5.77 | losing |
| 15m momentum, 11 min left | -$24.39 | 585 | +$0.69 | 571 | -$25.08 | losing |
| 5m underdog, 2 min left, 25-40c | -$30.81 | 143 | -$7.06 | 130 | -$23.75 | losing |
| stream copy: 92%+ or call at 1:00 | -$32.77 | 2708 | -$26.96 | 2778 | -$5.81 | losing |
| JUMP, sell when bid beats model [Both] | -$35.18 | 1228 | -$28.27 | 1315 | -$6.91 | losing |
| JUMP, sell when bid beats model [Up] | -$36.18 | 660 | -$27.74 | 732 | -$8.43 | losing |
| JUMP, sell +50% / -50% [Both] | -$41.95 | 1228 | -$24.93 | 1315 | -$17.03 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$42.36 | 114 | -$32.31 | 102 | -$10.04 | losing |
| JUMP, sell +50% / -50% [Up] | -$51.64 | 660 | -$28.21 | 732 | -$23.43 | losing |
| JUMP, hold to end [Both] | -$61.51 | 1235 | -$29.46 | 1321 | -$32.05 | losing |
| JUMP, hold to end [Up] | -$66.59 | 665 | -$40.22 | 736 | -$26.37 | losing |
| JUMP any second, sell when bid beats model [No] | -$125.95 | 1792 | -$63.40 | 1788 | -$62.56 | losing |
| JUMP any second, sell when bid beats model [Up] | -$157.66 | 1805 | -$72.51 | 1823 | -$85.15 | losing |
| JUMP any second, sell when bid beats model [Both] | -$169.81 | 2588 | -$88.93 | 2642 | -$80.88 | losing |
| 5m buy the 15c dip, sell +10% | -$856.96 | 2136 | -$371.80 | 2215 | -$485.17 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 1017 | 658 | -$8.43 | -$39.70 | -$10.09 |
| COMBO: 5m underdog, else early exit | realistic | 760 | 495 | -$18.15 | -$41.98 | -$20.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 1003 | 653 | -$8.87 | -$40.31 | -$10.53 |
| COMBO + pause underdog 1h after 6 losses | realistic | 750 | 494 | -$13.64 | -$41.79 | -$13.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 936 | 643 | +$20.91 | -$18.83 | -$2.73 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 703 | 487 | +$12.36 | -$23.32 | -$1.62 |

## Live vs paper, same dates only

Dec 29 17:17 UTC (first real bet) to Jan 02 10:40 UTC. About $1 a bet, full fee everywhere. Paper also covers windows live skipped (calm markets, rule B after Dec 30, downtime).

| Rule | Real bets | Real $ | Paper, same bets $ | Orders missed | Paper $ on missed | Paper, all windows | Paper $, all windows |
|---|---|---|---|---|---|---|---|
| A | 42 | +$0.61 | +$0.61 | 10 | +$0.38 | 115 | -$0.96 |
| B | 22 | -$1.22 | -$1.40 | 1 | +$0.05 | 161 | -$7.73 |

Real total: -$0.62.

## Rule A buy limit test: 1c vs 2c over the price seen (paper only)

Realistic fills. 'Extra' = trades only the 2c limit caught.

| Period | 1c trades | 1c $ | 2c trades | 2c $ | Extra trades | Extra wins | Extra $ |
|---|---|---|---|---|---|---|---|
| All data | 507 | +$10.45 | 571 | +$12.41 | 64 | 59 | +$1.96 |
| Since live | 96 | -$1.21 | 105 | -$1.38 | 9 | 8 | -$0.17 |
