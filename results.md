# Paper results

Updated 2026-12-29 02:45 UTC. 5745 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 144 | 134 | +$1.40 | 123 | +$1.53 |  | +$4.12 | +$6.17 |
| 15m, 3 min left, 90-95c, BTC $50+ | 98 | 90 | -$0.54 | 80 | -$1.13 |  | +$0.75 | -$3.16 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 82 | 76 | +$3.87 | 61 | +$1.42 |  | +$14.02 | +$17.31 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 269 | 184 | +$3.16 | 180 | -$4.31 |  | +$13.48 | +$8.76 |
| 5m underdog, 2 min left, 25-40c | 339 | 104 | +$3.82 | 222 | -$8.04 |  | -$10.71 | +$16.43 |
| 5m volatility gap 3 sigma, 4 min left | 98 | 92 | +$5.30 | 76 | +$3.59 |  | +$27.45 | +$28.72 |
| 15m momentum, 11 min left | 1078 | 659 | +$3.06 | 911 | -$20.52 |  | -$22.72 | -$38.17 |
| 15m fade, 1 min left | 100 | 40 | +$7.55 | 74 | +$10.87 |  | -$27.24 | -$58.13 |
| 15m BTC-only model, 2 min left, 12c edge | 238 | 65 | +$14.47 | 174 | -$24.00 |  | +$33.17 | +$25.75 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 496 | 441 | +$18.67 | 396 | +$12.46 |  | +$73.01 | +$91.59 |
| 5m buy the 15c dip, sell +10% | 3938 | 2857 | -$445.26 | 3368 | -$663.91 |  | -$1282.09 | -$1930.66 |
| JUMP, sell when bid beats model [Up] | 1523 | 1051 | -$25.13 | 1080 | -$29.97 | -$71.67 | -$90.36 | -$113.23 |
| JUMP, sell when bid beats model [No] | 1511 | 956 | +$0.45 | 1121 | -$16.01 | +$20.55 | +$4.77 | +$21.49 |
| JUMP, sell when bid beats model [Both] | 2631 | 1767 | -$24.22 | 1981 | -$37.50 | -$47.84 | -$75.73 | -$102.07 |
| JUMP, sell +50% / -50% [Up] | 1523 | 1096 | -$21.76 | 1080 | -$39.97 | -$69.03 | -$45.30 | -$82.61 |
| JUMP, sell +50% / -50% [No] | 1511 | 1108 | -$1.88 | 1121 | -$7.63 | +$12.64 | +$12.28 | +$9.72 |
| JUMP, sell +50% / -50% [Both] | 2631 | 1939 | -$17.14 | 1981 | -$37.18 | -$46.13 | +$1.67 | -$73.66 |
| JUMP, hold to end [Up] | 1529 | 1195 | -$53.47 | 1085 | -$53.82 | -$158.12 | -$223.32 | -$239.90 |
| JUMP, hold to end [No] | 1520 | 1217 | -$0.35 | 1125 | +$0.18 | +$43.40 | +$49.20 | -$3.90 |
| JUMP, hold to end [Both] | 2643 | 2122 | -$45.53 | 1989 | -$52.55 | -$107.10 | -$124.63 | -$210.97 |
| JUMP any second, sell when bid beats model [Up] | 2840 | 1562 | -$42.96 | 2827 | -$102.70 | -$45.60 | -$99.27 | -$156.49 |
| JUMP any second, sell when bid beats model [No] | 2793 | 1294 | -$37.47 | 2775 | -$105.37 | -$34.00 | -$91.06 | -$88.02 |
| JUMP any second, sell when bid beats model [Both] | 4067 | 2227 | -$55.35 | 4051 | -$129.13 | -$47.47 | -$181.65 | -$197.09 |
| stream copy: lock at 92%+ | 3637 | 3367 | -$11.09 | 3613 | -$15.54 |  | -$42.43 | -$50.48 |
| stream copy: 92%+ or call at 1:00 | 4284 | 3827 | -$29.90 | 4240 | -$29.09 |  | -$79.99 | -$126.74 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 796 | 746 | +$2.81 | 636 | +$1.30 |  | -$5.40 | +$10.59 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 791 | 562 | +$2.11 | 632 | -$0.86 |  | -$0.78 | +$7.05 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 791 | 650 | +$4.10 | 632 | -$0.00 |  | +$12.53 | +$17.67 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 791 | 737 | +$1.56 | 632 | -$0.30 |  | -$14.70 | +$3.83 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 791 | 670 | +$8.30 | 632 | +$3.00 |  | +$27.93 | +$37.94 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 791 | 716 | +$7.33 | 632 | +$2.15 |  | +$19.10 | +$33.25 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 791 | 740 | +$2.28 | 632 | +$0.53 |  | -$9.42 | +$7.87 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 791 | 562 | +$2.08 | 632 | -$0.86 |  | -$0.95 | +$6.89 |
| SL 5m, 3 min left, fav 90-97c, no stop | 648 | 614 | +$12.38 | 573 | +$12.67 |  | +$50.86 | +$58.68 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 644 | 456 | +$5.20 | 571 | +$4.32 |  | +$15.17 | +$21.43 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 644 | 540 | +$11.32 | 571 | +$8.65 |  | +$35.60 | +$51.78 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 644 | 605 | +$10.72 | 571 | +$12.36 |  | +$44.14 | +$50.68 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 644 | 528 | +$10.81 | 571 | +$9.70 |  | +$37.64 | +$50.22 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 644 | 578 | +$11.18 | 571 | +$10.52 |  | +$35.18 | +$51.98 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 644 | 608 | +$11.70 | 571 | +$11.86 |  | +$46.00 | +$55.16 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 644 | 456 | +$5.20 | 571 | +$4.32 |  | +$15.17 | +$21.43 |
| SL 15m, 3 min left, fav 90-97c, no stop | 244 | 226 | -$1.60 | 212 | -$1.16 |  | -$16.18 | -$9.15 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 243 | 160 | -$1.25 | 212 | -$0.36 |  | -$5.08 | -$5.77 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 243 | 190 | -$1.65 | 212 | -$2.27 |  | -$6.44 | -$10.50 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 243 | 223 | -$0.17 | 212 | +$0.64 |  | -$6.67 | -$2.29 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 243 | 185 | -$4.11 | 212 | -$4.47 |  | -$20.02 | -$22.75 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 243 | 208 | -$2.40 | 212 | -$1.56 |  | -$10.77 | -$13.84 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 243 | 224 | -$0.58 | 212 | -$0.43 |  | -$11.39 | -$4.16 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 243 | 160 | -$1.25 | 212 | -$0.36 |  | -$5.08 | -$5.77 |
| SL 15m, 5 min left, fav 90-97c, no stop | 267 | 258 | +$9.18 | 243 | +$8.07 |  | +$38.16 | +$44.48 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 265 | 189 | +$3.50 | 241 | +$2.37 |  | +$8.96 | +$14.02 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 265 | 224 | +$5.10 | 241 | +$4.67 |  | +$16.86 | +$25.26 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 265 | 252 | +$7.89 | 241 | +$6.69 |  | +$29.38 | +$37.68 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 265 | 211 | +$3.18 | 241 | +$3.09 |  | +$6.52 | +$13.25 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 265 | 240 | +$6.64 | 241 | +$5.86 |  | +$22.76 | +$31.00 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 265 | 252 | +$7.99 | 241 | +$6.34 |  | +$29.78 | +$38.17 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 265 | 189 | +$3.50 | 241 | +$2.37 |  | +$8.96 | +$14.02 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 8395 | 4093 | -$715.37 |
| rest: favorite 70-90c | 4536 | 3224 | -$232.67 |
| rest: 3c under model | 8218 | 3915 | -$743.99 |
| rest: 15m at best bid | 2874 | 1436 | -$148.47 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 35310 | $171243.30 | -$13363.30 | 147130 | 101c |
| pair bot: bid and 2c under | 58771 | $291180.20 | -$22270.20 | 254640 | 103c |
| pair bot: tight balance | 29044 | $146675.60 | -$10555.60 | 129020 | 104c |
| pair bot: all window, no balancing | 184663 | $796489.70 | -$74059.70 | 700830 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 18 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$12.67 | 288 | +$8.13 | 285 | +$4.54 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$12.46 | 212 | +$6.54 | 184 | +$5.92 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$12.36 | 286 | +$7.88 | 285 | +$4.48 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$11.86 | 286 | +$7.62 | 285 | +$4.24 | holding up |
| 15m fade, 1 min left | +$10.87 | 40 | -$26.46 | 34 | +$37.33 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$10.52 | 286 | +$4.85 | 285 | +$5.68 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$9.70 | 286 | +$2.78 | 285 | +$6.92 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$8.65 | 286 | +$2.20 | 285 | +$6.46 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$8.07 | 122 | +$2.00 | 121 | +$6.07 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$6.69 | 121 | +$1.54 | 120 | +$5.15 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$6.34 | 121 | +$1.41 | 120 | +$4.93 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$5.86 | 121 | +$2.03 | 120 | +$3.83 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.67 | 121 | +$1.33 | 120 | +$3.35 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$4.32 | 286 | +$0.94 | 285 | +$3.38 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$4.32 | 286 | +$0.94 | 285 | +$3.38 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.59 | 38 | +$3.47 | 38 | +$0.12 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$3.09 | 121 | +$1.50 | 120 | +$1.59 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.00 | 327 | +$3.97 | 305 | -$0.97 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.37 | 121 | -$0.03 | 120 | +$2.40 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.37 | 121 | -$0.03 | 120 | +$2.40 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.15 | 327 | +$3.53 | 305 | -$1.39 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.53 | 61 | +$0.60 | 62 | +$0.92 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.42 | 34 | +$1.19 | 27 | +$0.22 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$1.30 | 328 | +$2.54 | 308 | -$1.24 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.64 | 100 | -$0.35 | 112 | +$0.98 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.53 | 327 | +$2.88 | 305 | -$2.35 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| JUMP, hold to end [No] | +$0.18 | 557 | +$0.72 | 568 | -$0.55 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.00 | 327 | +$1.60 | 305 | -$1.60 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$0.30 | 327 | +$2.11 | 305 | -$2.41 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.36 | 100 | -$0.63 | 112 | +$0.27 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.36 | 100 | -$0.63 | 112 | +$0.27 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.43 | 100 | -$1.56 | 112 | +$1.12 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$0.86 | 327 | +$1.95 | 305 | -$2.81 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$0.86 | 327 | +$1.95 | 305 | -$2.81 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.13 | 45 | -$0.81 | 35 | -$0.31 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.16 | 100 | -$2.54 | 112 | +$1.38 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.56 | 100 | -$2.12 | 112 | +$0.56 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.27 | 100 | -$1.10 | 112 | -$1.16 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.31 | 92 | -$2.97 | 88 | -$1.34 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$4.47 | 100 | -$1.56 | 112 | -$2.90 | losing |
| JUMP, sell +50% / -50% [No] | -$7.63 | 555 | -$1.45 | 566 | -$6.18 | losing |
| 5m underdog, 2 min left, 25-40c | -$8.04 | 103 | -$4.47 | 119 | -$3.57 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| stream copy: lock at 92%+ | -$15.54 | 1808 | -$18.38 | 1805 | +$2.83 | losing |
| JUMP, sell when bid beats model [No] | -$16.01 | 555 | -$5.24 | 566 | -$10.77 | losing |
| 15m momentum, 11 min left | -$20.52 | 457 | -$9.96 | 454 | -$10.56 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$24.00 | 91 | -$28.24 | 83 | +$4.24 | losing |
| stream copy: 92%+ or call at 1:00 | -$29.09 | 2115 | -$31.10 | 2125 | +$2.00 | losing |
| JUMP, sell when bid beats model [Up] | -$29.97 | 523 | -$25.98 | 557 | -$3.98 | losing |
| JUMP, sell +50% / -50% [Both] | -$37.18 | 963 | -$17.81 | 1018 | -$19.37 | losing |
| JUMP, sell when bid beats model [Both] | -$37.50 | 963 | -$19.98 | 1018 | -$17.53 | losing |
| JUMP, sell +50% / -50% [Up] | -$39.97 | 523 | -$27.17 | 557 | -$12.80 | losing |
| JUMP, hold to end [Both] | -$52.55 | 968 | -$18.69 | 1021 | -$33.87 | losing |
| JUMP, hold to end [Up] | -$53.82 | 527 | -$33.02 | 558 | -$20.80 | losing |
| JUMP any second, sell when bid beats model [Up] | -$102.70 | 1407 | -$82.17 | 1420 | -$20.53 | losing |
| JUMP any second, sell when bid beats model [No] | -$105.37 | 1407 | -$42.59 | 1368 | -$62.78 | losing |
| JUMP any second, sell when bid beats model [Both] | -$129.13 | 2020 | -$81.36 | 2031 | -$47.77 | losing |
| 5m buy the 15c dip, sell +10% | -$663.91 | 1674 | -$303.89 | 1694 | -$360.02 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 807 | 527 | +$26.74 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 601 | 397 | +$7.03 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 796 | 523 | +$25.15 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 593 | 397 | +$13.01 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 741 | 514 | +$46.55 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 556 | 390 | +$28.50 | -$14.90 | -$1.62 |
