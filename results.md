# Paper results

Updated 2026-12-28 22:44 UTC. 5679 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 142 | 133 | +$2.33 | 121 | +$2.46 |  | +$9.05 | +$10.88 |
| 15m, 3 min left, 90-95c, BTC $50+ | 97 | 89 | -$0.61 | 79 | -$1.20 |  | +$0.38 | -$3.53 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 82 | 76 | +$3.87 | 61 | +$1.42 |  | +$14.02 | +$17.31 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 269 | 184 | +$3.16 | 180 | -$4.31 |  | +$13.48 | +$8.76 |
| 5m underdog, 2 min left, 25-40c | 335 | 103 | +$3.53 | 220 | -$5.94 |  | -$9.98 | +$17.16 |
| 5m volatility gap 3 sigma, 4 min left | 97 | 91 | +$5.23 | 75 | +$3.53 |  | +$27.14 | +$28.41 |
| 15m momentum, 11 min left | 1066 | 653 | +$4.37 | 899 | -$19.04 |  | -$17.16 | -$32.11 |
| 15m fade, 1 min left | 100 | 40 | +$7.55 | 74 | +$10.87 |  | -$27.24 | -$58.13 |
| 15m BTC-only model, 2 min left, 12c edge | 237 | 65 | +$15.49 | 173 | -$22.93 |  | +$35.21 | +$27.79 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 492 | 437 | +$18.25 | 393 | +$12.23 |  | +$71.59 | +$89.49 |
| 5m buy the 15c dip, sell +10% | 3895 | 2825 | -$440.64 | 3331 | -$651.25 |  | -$1264.89 | -$1906.69 |
| JUMP, sell when bid beats model [Up] | 1508 | 1036 | -$28.15 | 1068 | -$32.05 | -$78.13 | -$102.72 | -$128.28 |
| JUMP, sell when bid beats model [No] | 1497 | 947 | +$1.17 | 1110 | -$15.67 | +$20.52 | +$7.39 | +$25.36 |
| JUMP, sell when bid beats model [Both] | 2603 | 1744 | -$25.94 | 1959 | -$38.59 | -$52.01 | -$84.64 | -$110.90 |
| JUMP, sell +50% / -50% [Up] | 1508 | 1081 | -$24.71 | 1068 | -$41.90 | -$75.23 | -$57.40 | -$97.34 |
| JUMP, sell +50% / -50% [No] | 1497 | 1098 | -$1.40 | 1110 | -$6.95 | +$12.88 | +$15.85 | +$13.25 |
| JUMP, sell +50% / -50% [Both] | 2603 | 1915 | -$19.10 | 1959 | -$37.92 | -$50.03 | -$6.42 | -$82.33 |
| JUMP, hold to end [Up] | 1514 | 1180 | -$56.49 | 1073 | -$55.91 | -$164.58 | -$235.68 | -$254.95 |
| JUMP, hold to end [No] | 1505 | 1206 | +$1.47 | 1113 | +$1.43 | +$43.74 | +$54.46 | +$4.51 |
| JUMP, hold to end [Both] | 2614 | 2097 | -$46.15 | 1966 | -$52.72 | -$110.90 | -$132.08 | -$214.76 |
| JUMP any second, sell when bid beats model [Up] | 2808 | 1542 | -$41.91 | 2795 | -$100.95 | -$45.88 | -$103.62 | -$157.23 |
| JUMP any second, sell when bid beats model [No] | 2765 | 1281 | -$37.28 | 2748 | -$103.97 | -$33.78 | -$94.60 | -$85.82 |
| JUMP any second, sell when bid beats model [Both] | 4021 | 2201 | -$55.61 | 4006 | -$127.69 | -$48.61 | -$188.10 | -$202.25 |
| stream copy: lock at 92%+ | 3598 | 3332 | -$9.52 | 3574 | -$13.82 |  | -$31.71 | -$42.37 |
| stream copy: 92%+ or call at 1:00 | 4235 | 3783 | -$31.97 | 4191 | -$30.78 |  | -$87.42 | -$136.81 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 786 | 737 | +$3.19 | 627 | +$1.78 |  | -$3.48 | +$12.50 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 781 | 554 | +$1.99 | 623 | -$0.83 |  | -$0.75 | +$6.53 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 781 | 641 | +$3.71 | 623 | -$0.28 |  | +$10.60 | +$15.74 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 781 | 728 | +$1.94 | 623 | +$0.18 |  | -$12.79 | +$5.75 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 781 | 662 | +$8.19 | 623 | +$2.93 |  | +$27.83 | +$37.46 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 781 | 707 | +$7.49 | 623 | +$2.41 |  | +$19.90 | +$34.05 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 781 | 731 | +$2.66 | 623 | +$1.01 |  | -$7.50 | +$9.78 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 781 | 554 | +$1.96 | 623 | -$0.83 |  | -$0.91 | +$6.37 |
| SL 5m, 3 min left, fav 90-97c, no stop | 639 | 605 | +$11.81 | 565 | +$12.11 |  | +$48.03 | +$55.84 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 635 | 448 | +$4.85 | 563 | +$3.76 |  | +$14.36 | +$19.81 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 635 | 531 | +$10.75 | 563 | +$8.10 |  | +$32.77 | +$48.94 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 635 | 596 | +$10.15 | 563 | +$11.81 |  | +$41.30 | +$47.85 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 635 | 519 | +$10.25 | 563 | +$9.14 |  | +$34.80 | +$47.39 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 635 | 569 | +$10.61 | 563 | +$9.97 |  | +$32.34 | +$49.14 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 635 | 599 | +$11.13 | 563 | +$11.30 |  | +$43.17 | +$52.32 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 635 | 448 | +$4.85 | 563 | +$3.76 |  | +$14.36 | +$19.81 |
| SL 15m, 3 min left, fav 90-97c, no stop | 241 | 224 | -$0.71 | 209 | -$0.25 |  | -$11.46 | -$4.64 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 240 | 159 | -$1.01 | 209 | -$0.17 |  | -$4.66 | -$5.35 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 240 | 189 | -$0.98 | 209 | -$1.25 |  | -$5.35 | -$7.41 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 240 | 221 | +$0.57 | 209 | +$1.42 |  | -$2.67 | +$1.48 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 240 | 184 | -$3.07 | 209 | -$3.39 |  | -$18.24 | -$18.89 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 240 | 206 | -$1.68 | 209 | -$0.96 |  | -$9.21 | -$10.13 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 240 | 222 | +$0.22 | 209 | +$0.40 |  | -$7.14 | -$0.12 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 240 | 159 | -$1.01 | 209 | -$0.17 |  | -$4.66 | -$5.35 |
| SL 15m, 5 min left, fav 90-97c, no stop | 265 | 256 | +$9.01 | 241 | +$7.91 |  | +$37.30 | +$43.62 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 263 | 188 | +$3.58 | 239 | +$2.36 |  | +$9.25 | +$14.41 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 263 | 223 | +$5.30 | 239 | +$4.79 |  | +$17.52 | +$26.28 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 263 | 250 | +$7.72 | 239 | +$6.53 |  | +$28.51 | +$36.81 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 263 | 210 | +$3.53 | 239 | +$3.41 |  | +$7.62 | +$15.00 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 263 | 238 | +$6.47 | 239 | +$5.69 |  | +$22.30 | +$30.13 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 263 | 250 | +$7.82 | 239 | +$6.18 |  | +$28.92 | +$37.30 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 263 | 188 | +$3.58 | 239 | +$2.36 |  | +$9.25 | +$14.41 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 8299 | 4046 | -$714.74 |
| rest: favorite 70-90c | 4488 | 3192 | -$227.72 |
| rest: 3c under model | 8124 | 3870 | -$738.04 |
| rest: 15m at best bid | 2840 | 1419 | -$147.40 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 34929 | $169356.90 | -$13246.90 | 145580 | 101c |
| pair bot: bid and 2c under | 58144 | $288061.10 | -$22051.10 | 251990 | 103c |
| pair bot: tight balance | 28730 | $145096.10 | -$10456.10 | 127660 | 104c |
| pair bot: all window, no balancing | 182668 | $787841.80 | -$73411.80 | 693240 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 20 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m early exit, 4 min left, 85-95c, stop 30c | +$12.23 | 210 | +$6.30 | 183 | +$5.93 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$12.11 | 287 | +$8.07 | 278 | +$4.04 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$11.81 | 285 | +$7.82 | 278 | +$3.98 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$11.30 | 285 | +$7.56 | 278 | +$3.74 | holding up |
| 15m fade, 1 min left | +$10.87 | 39 | -$25.44 | 35 | +$36.31 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$9.97 | 285 | +$4.79 | 278 | +$5.18 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$9.14 | 285 | +$2.72 | 278 | +$6.42 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$8.10 | 285 | +$2.14 | 278 | +$5.96 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$7.91 | 120 | +$1.92 | 121 | +$5.99 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$6.53 | 119 | +$1.45 | 120 | +$5.07 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$6.18 | 119 | +$1.33 | 120 | +$4.85 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$5.69 | 119 | +$1.94 | 120 | +$3.75 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.79 | 119 | +$1.24 | 120 | +$3.55 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.76 | 285 | +$0.88 | 278 | +$2.88 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.76 | 285 | +$0.88 | 278 | +$2.88 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.53 | 38 | +$3.47 | 37 | +$0.06 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$3.41 | 119 | +$1.41 | 120 | +$2.00 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$2.93 | 321 | +$4.09 | 302 | -$1.16 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.46 | 61 | +$0.60 | 60 | +$1.86 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.41 | 321 | +$3.71 | 302 | -$1.30 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.36 | 119 | -$0.12 | 120 | +$2.48 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.36 | 119 | -$0.12 | 120 | +$2.48 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$1.78 | 322 | +$2.21 | 305 | -$0.43 | watch: only one half is positive |
| JUMP, hold to end [No] | +$1.43 | 551 | +$1.05 | 562 | +$0.39 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.42 | 99 | +$0.12 | 110 | +$1.30 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.42 | 33 | +$1.06 | 28 | +$0.35 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.01 | 321 | +$2.54 | 302 | -$1.54 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.40 | 99 | -$1.10 | 110 | +$1.50 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$0.18 | 321 | +$1.78 | 302 | -$1.60 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.17 | 99 | -$0.40 | 110 | +$0.23 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.17 | 99 | -$0.40 | 110 | +$0.23 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.25 | 99 | -$1.54 | 110 | +$1.28 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.28 | 321 | +$1.65 | 302 | -$1.93 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$0.83 | 321 | +$2.03 | 302 | -$2.86 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$0.83 | 321 | +$2.03 | 302 | -$2.86 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.96 | 99 | -$1.53 | 110 | +$0.57 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.20 | 45 | -$0.81 | 34 | -$0.38 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$1.25 | 99 | -$0.84 | 110 | -$0.41 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$3.39 | 99 | -$1.22 | 110 | -$2.16 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.31 | 92 | -$2.97 | 88 | -$1.34 | losing |
| 5m underdog, 2 min left, 25-40c | -$5.94 | 103 | -$4.47 | 117 | -$1.47 | losing |
| JUMP, sell +50% / -50% [No] | -$6.95 | 549 | -$1.62 | 561 | -$5.33 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| stream copy: lock at 92%+ | -$13.82 | 1786 | -$18.90 | 1788 | +$5.08 | losing |
| JUMP, sell when bid beats model [No] | -$15.67 | 549 | -$4.59 | 561 | -$11.08 | losing |
| 15m momentum, 11 min left | -$19.04 | 453 | -$10.37 | 446 | -$8.67 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$22.93 | 90 | -$27.19 | 83 | +$4.26 | losing |
| stream copy: 92%+ or call at 1:00 | -$30.78 | 2092 | -$31.70 | 2099 | +$0.92 | losing |
| JUMP, sell when bid beats model [Up] | -$32.05 | 517 | -$27.83 | 551 | -$4.23 | losing |
| JUMP, sell +50% / -50% [Both] | -$37.92 | 951 | -$19.72 | 1008 | -$18.19 | losing |
| JUMP, sell when bid beats model [Both] | -$38.59 | 951 | -$21.17 | 1008 | -$17.41 | losing |
| JUMP, sell +50% / -50% [Up] | -$41.90 | 517 | -$28.92 | 551 | -$12.97 | losing |
| JUMP, hold to end [Both] | -$52.72 | 956 | -$20.92 | 1010 | -$31.79 | losing |
| JUMP, hold to end [Up] | -$55.91 | 521 | -$35.58 | 552 | -$20.33 | losing |
| JUMP any second, sell when bid beats model [Up] | -$100.95 | 1392 | -$82.58 | 1403 | -$18.37 | losing |
| JUMP any second, sell when bid beats model [No] | -$103.97 | 1394 | -$42.09 | 1354 | -$61.88 | losing |
| JUMP any second, sell when bid beats model [Both] | -$127.69 | 1998 | -$82.99 | 2008 | -$44.70 | losing |
| 5m buy the 15c dip, sell +10% | -$651.25 | 1654 | -$300.17 | 1677 | -$351.07 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 799 | 522 | +$26.03 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 596 | 394 | +$8.89 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 788 | 518 | +$24.44 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 588 | 394 | +$14.88 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 733 | 509 | +$45.84 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 551 | 387 | +$30.36 | -$14.90 | -$1.62 |
