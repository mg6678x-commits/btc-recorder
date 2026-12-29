# Paper results

Updated 2026-12-29 00:44 UTC. 5711 windows traded. No real money.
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
| 5m volatility gap 3 sigma, 4 min left | 97 | 91 | +$5.23 | 75 | +$3.53 |  | +$27.14 | +$28.41 |
| 15m momentum, 11 min left | 1071 | 657 | +$6.47 | 904 | -$16.93 |  | -$16.26 | -$23.88 |
| 15m fade, 1 min left | 100 | 40 | +$7.55 | 74 | +$10.87 |  | -$27.24 | -$58.13 |
| 15m BTC-only model, 2 min left, 12c edge | 237 | 65 | +$15.49 | 173 | -$22.93 |  | +$35.21 | +$27.79 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 495 | 440 | +$18.60 | 395 | +$12.40 |  | +$72.69 | +$91.27 |
| 5m buy the 15c dip, sell +10% | 3918 | 2843 | -$441.92 | 3351 | -$659.14 |  | -$1269.05 | -$1913.49 |
| JUMP, sell when bid beats model [Up] | 1519 | 1047 | -$25.68 | 1076 | -$30.52 | -$72.66 | -$93.15 | -$116.02 |
| JUMP, sell when bid beats model [No] | 1503 | 951 | +$0.47 | 1115 | -$16.69 | +$20.13 | +$4.53 | +$21.74 |
| JUMP, sell when bid beats model [Both] | 2619 | 1758 | -$24.76 | 1971 | -$38.73 | -$49.24 | -$79.82 | -$105.10 |
| JUMP, sell +50% / -50% [Up] | 1519 | 1092 | -$22.31 | 1076 | -$40.52 | -$70.01 | -$48.09 | -$85.40 |
| JUMP, sell +50% / -50% [No] | 1503 | 1102 | -$2.32 | 1115 | -$7.94 | +$12.27 | +$11.88 | +$8.53 |
| JUMP, sell +50% / -50% [Both] | 2619 | 1929 | -$18.14 | 1971 | -$38.04 | -$47.48 | -$2.04 | -$77.63 |
| JUMP, hold to end [Up] | 1525 | 1191 | -$54.02 | 1081 | -$54.37 | -$159.10 | -$226.11 | -$242.68 |
| JUMP, hold to end [No] | 1511 | 1210 | -$0.22 | 1118 | -$0.28 | +$41.93 | +$47.98 | -$4.03 |
| JUMP, hold to end [Both] | 2630 | 2111 | -$45.95 | 1978 | -$53.56 | -$109.55 | -$130.10 | -$213.88 |
| JUMP any second, sell when bid beats model [Up] | 2826 | 1557 | -$39.39 | 2813 | -$98.42 | -$40.58 | -$93.28 | -$145.24 |
| JUMP any second, sell when bid beats model [No] | 2778 | 1287 | -$37.72 | 2760 | -$105.13 | -$33.84 | -$91.71 | -$87.48 |
| JUMP any second, sell when bid beats model [Both] | 4045 | 2218 | -$52.95 | 4029 | -$125.96 | -$43.62 | -$176.28 | -$189.81 |
| stream copy: lock at 92%+ | 3619 | 3351 | -$10.17 | 3595 | -$14.64 |  | -$36.43 | -$45.75 |
| stream copy: 92%+ or call at 1:00 | 4259 | 3805 | -$31.76 | 4215 | -$30.85 |  | -$87.81 | -$135.86 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 791 | 742 | +$3.46 | 632 | +$2.01 |  | -$2.18 | +$13.81 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 786 | 559 | +$2.25 | 628 | -$0.60 |  | +$0.32 | +$7.83 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 786 | 646 | +$3.98 | 628 | -$0.05 |  | +$11.90 | +$17.05 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 786 | 733 | +$2.20 | 628 | +$0.41 |  | -$11.48 | +$7.05 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 786 | 667 | +$8.45 | 628 | +$3.16 |  | +$29.13 | +$38.76 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 786 | 712 | +$7.75 | 628 | +$2.64 |  | +$21.21 | +$35.35 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 786 | 736 | +$2.92 | 628 | +$1.23 |  | -$6.20 | +$11.08 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 786 | 559 | +$2.22 | 628 | -$0.60 |  | +$0.16 | +$7.67 |
| SL 5m, 3 min left, fav 90-97c, no stop | 645 | 611 | +$12.15 | 571 | +$12.47 |  | +$49.75 | +$57.56 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 641 | 454 | +$5.20 | 569 | +$4.11 |  | +$15.58 | +$21.49 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 641 | 537 | +$11.10 | 569 | +$8.45 |  | +$34.49 | +$50.66 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 641 | 602 | +$10.49 | 569 | +$12.16 |  | +$43.02 | +$49.57 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 641 | 525 | +$10.59 | 569 | +$9.49 |  | +$36.52 | +$49.11 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 641 | 575 | +$10.96 | 569 | +$10.32 |  | +$34.06 | +$50.86 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 641 | 605 | +$11.47 | 569 | +$11.65 |  | +$44.89 | +$54.04 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 641 | 454 | +$5.20 | 569 | +$4.11 |  | +$15.58 | +$21.49 |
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
| rest: at best bid | 8346 | 4069 | -$718.29 |
| rest: favorite 70-90c | 4507 | 3206 | -$228.09 |
| rest: 3c under model | 8170 | 3892 | -$742.85 |
| rest: 15m at best bid | 2856 | 1427 | -$147.94 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 35106 | $170218.40 | -$13258.40 | 146310 | 101c |
| pair bot: bid and 2c under | 58431 | $289449.60 | -$22129.60 | 253200 | 103c |
| pair bot: tight balance | 28880 | $145835.40 | -$10485.40 | 128310 | 104c |
| pair bot: all window, no balancing | 183563 | $791668.30 | -$73708.30 | 696520 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 18 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$12.47 | 287 | +$8.07 | 284 | +$4.40 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$12.40 | 211 | +$6.43 | 184 | +$5.98 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$12.16 | 285 | +$7.82 | 284 | +$4.33 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$11.65 | 285 | +$7.56 | 284 | +$4.09 | holding up |
| 15m fade, 1 min left | +$10.87 | 40 | -$26.46 | 34 | +$37.33 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$10.32 | 285 | +$4.79 | 284 | +$5.53 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$9.49 | 285 | +$2.72 | 284 | +$6.77 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$8.45 | 285 | +$2.14 | 284 | +$6.31 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$8.07 | 121 | +$1.96 | 122 | +$6.11 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$6.69 | 120 | +$1.50 | 121 | +$5.19 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$6.34 | 120 | +$1.37 | 121 | +$4.97 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$5.86 | 120 | +$1.99 | 121 | +$3.87 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.67 | 120 | +$1.29 | 121 | +$3.38 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$4.11 | 285 | +$0.88 | 284 | +$3.23 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$4.11 | 285 | +$0.88 | 284 | +$3.23 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.53 | 38 | +$3.47 | 37 | +$0.06 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.16 | 323 | +$4.16 | 305 | -$1.00 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$3.09 | 120 | +$1.46 | 121 | +$1.63 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.64 | 323 | +$3.78 | 305 | -$1.14 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.37 | 120 | -$0.07 | 121 | +$2.44 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.37 | 120 | -$0.07 | 121 | +$2.44 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$2.01 | 324 | +$2.28 | 308 | -$0.27 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.53 | 61 | +$0.60 | 62 | +$0.92 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.42 | 34 | +$1.19 | 27 | +$0.22 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.23 | 323 | +$2.61 | 305 | -$1.38 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.64 | 100 | -$0.35 | 112 | +$0.98 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$0.41 | 323 | +$1.85 | 305 | -$1.44 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.05 | 323 | +$1.71 | 305 | -$1.77 | losing |
| JUMP, hold to end [No] | -$0.28 | 553 | +$1.34 | 565 | -$1.63 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.36 | 100 | -$0.63 | 112 | +$0.27 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.36 | 100 | -$0.63 | 112 | +$0.27 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.43 | 100 | -$1.56 | 112 | +$1.12 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$0.60 | 323 | +$2.10 | 305 | -$2.71 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$0.60 | 323 | +$2.10 | 305 | -$2.71 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.13 | 45 | -$0.81 | 35 | -$0.31 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.16 | 100 | -$2.54 | 112 | +$1.38 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.56 | 100 | -$2.12 | 112 | +$0.56 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.27 | 100 | -$1.10 | 112 | -$1.16 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.31 | 92 | -$2.97 | 88 | -$1.34 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$4.47 | 100 | -$1.56 | 112 | -$2.90 | losing |
| JUMP, sell +50% / -50% [No] | -$7.94 | 551 | -$1.32 | 564 | -$6.61 | losing |
| 5m underdog, 2 min left, 25-40c | -$8.04 | 103 | -$4.47 | 119 | -$3.57 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| stream copy: lock at 92%+ | -$14.64 | 1797 | -$18.18 | 1798 | +$3.54 | losing |
| JUMP, sell when bid beats model [No] | -$16.69 | 551 | -$4.74 | 564 | -$11.95 | losing |
| 15m momentum, 11 min left | -$16.93 | 454 | -$11.39 | 450 | -$5.54 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$22.93 | 91 | -$28.24 | 82 | +$5.31 | losing |
| JUMP, sell when bid beats model [Up] | -$30.52 | 520 | -$26.06 | 556 | -$4.46 | losing |
| stream copy: 92%+ or call at 1:00 | -$30.85 | 2104 | -$30.90 | 2111 | +$0.05 | losing |
| JUMP, sell +50% / -50% [Both] | -$38.04 | 956 | -$18.44 | 1015 | -$19.59 | losing |
| JUMP, sell when bid beats model [Both] | -$38.73 | 956 | -$19.56 | 1015 | -$19.18 | losing |
| JUMP, sell +50% / -50% [Up] | -$40.52 | 520 | -$27.94 | 556 | -$12.58 | losing |
| JUMP, hold to end [Both] | -$53.56 | 961 | -$18.86 | 1017 | -$34.70 | losing |
| JUMP, hold to end [Up] | -$54.37 | 524 | -$33.81 | 557 | -$20.56 | losing |
| JUMP any second, sell when bid beats model [Up] | -$98.42 | 1398 | -$81.16 | 1415 | -$17.26 | losing |
| JUMP any second, sell when bid beats model [No] | -$105.13 | 1400 | -$41.85 | 1360 | -$63.28 | losing |
| JUMP any second, sell when bid beats model [Both] | -$125.96 | 2009 | -$80.56 | 2020 | -$45.41 | losing |
| 5m buy the 15c dip, sell +10% | -$659.14 | 1664 | -$305.76 | 1687 | -$353.38 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 806 | 526 | +$26.68 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 600 | 396 | +$6.97 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 795 | 522 | +$25.08 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 592 | 396 | +$12.95 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 740 | 513 | +$46.49 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 555 | 389 | +$28.44 | -$14.90 | -$1.62 |
