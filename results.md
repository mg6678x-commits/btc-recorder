# Paper results

Updated 2026-12-25 16:18 UTC. 4425 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 111 | 104 | +$1.91 | 92 | +$1.21 |  | +$8.83 | +$8.97 |
| 15m, 3 min left, 90-95c, BTC $50+ | 84 | 77 | -$0.51 | 66 | -$1.08 |  | +$1.61 | -$2.95 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 68 | 63 | +$3.19 | 49 | +$0.94 |  | +$12.01 | +$14.03 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 216 | 143 | -$5.14 | 142 | -$7.70 |  | -$23.53 | -$30.56 |
| 5m underdog, 2 min left, 25-40c | 262 | 83 | +$14.37 | 166 | +$0.44 |  | +$16.54 | +$46.27 |
| 5m volatility gap 3 sigma, 4 min left | 74 | 71 | +$5.39 | 56 | +$4.42 |  | +$26.98 | +$29.45 |
| 15m momentum, 11 min left | 837 | 513 | +$1.70 | 708 | -$15.26 |  | -$23.11 | -$36.48 |
| 15m fade, 1 min left | 78 | 32 | -$32.56 | 58 | -$33.44 |  | -$60.23 | -$91.13 |
| 15m BTC-only model, 2 min left, 12c edge | 185 | 46 | -$43.89 | 139 | -$50.79 |  | -$67.49 | -$84.88 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 409 | 362 | +$13.89 | 322 | +$8.77 |  | +$50.87 | +$67.54 |
| 5m buy the 15c dip, sell +10% | 3026 | 2187 | -$365.18 | 2585 | -$495.65 |  | -$1027.08 | -$1572.64 |
| JUMP, sell when bid beats model [Up] | 1160 | 796 | -$19.29 | 815 | -$19.00 | -$59.09 | -$68.18 | -$86.12 |
| JUMP, sell when bid beats model [No] | 1163 | 733 | +$2.12 | 847 | -$13.82 | +$16.31 | +$12.99 | +$27.31 |
| JUMP, sell when bid beats model [Both] | 2009 | 1341 | -$17.70 | 1497 | -$23.69 | -$43.77 | -$66.06 | -$79.85 |
| JUMP, sell +50% / -50% [Up] | 1160 | 834 | -$10.99 | 815 | -$24.45 | -$52.89 | -$9.60 | -$32.75 |
| JUMP, sell +50% / -50% [No] | 1163 | 854 | +$1.34 | 847 | -$7.72 | +$12.54 | +$27.50 | +$16.15 |
| JUMP, sell +50% / -50% [Both] | 2009 | 1480 | -$5.74 | 1497 | -$22.31 | -$40.52 | +$22.22 | -$20.59 |
| JUMP, hold to end [Up] | 1166 | 910 | -$39.48 | 820 | -$37.42 | -$125.32 | -$162.22 | -$179.86 |
| JUMP, hold to end [No] | 1170 | 938 | +$1.07 | 850 | -$1.53 | +$34.42 | +$39.16 | +$2.26 |
| JUMP, hold to end [Both] | 2019 | 1626 | -$23.66 | 1504 | -$33.94 | -$75.59 | -$52.12 | -$102.66 |
| JUMP any second, sell when bid beats model [Up] | 2190 | 1214 | -$26.90 | 2179 | -$69.88 | -$38.05 | -$82.41 | -$96.31 |
| JUMP any second, sell when bid beats model [No] | 2150 | 991 | -$25.58 | 2136 | -$80.44 | -$17.70 | -$85.35 | -$78.63 |
| JUMP any second, sell when bid beats model [Both] | 3134 | 1723 | -$37.98 | 3121 | -$93.66 | -$32.32 | -$158.98 | -$161.94 |
| stream copy: lock at 92%+ | 2825 | 2610 | -$13.78 | 2808 | -$19.52 |  | -$50.52 | -$66.23 |
| stream copy: 92%+ or call at 1:00 | 3296 | 2947 | -$22.81 | 3266 | -$24.18 |  | -$60.89 | -$98.22 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 621 | 584 | +$4.02 | 494 | +$4.51 |  | +$5.17 | +$17.47 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 619 | 439 | +$1.81 | 492 | +$1.27 |  | -$3.88 | +$4.43 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 619 | 515 | +$4.72 | 492 | +$1.94 |  | +$12.00 | +$20.45 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 619 | 579 | +$3.38 | 492 | +$3.56 |  | +$0.62 | +$13.82 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 619 | 531 | +$7.70 | 492 | +$4.48 |  | +$23.05 | +$34.73 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 619 | 562 | +$6.36 | 492 | +$4.34 |  | +$16.28 | +$29.24 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 619 | 582 | +$4.41 | 492 | +$4.77 |  | +$6.72 | +$19.38 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 619 | 439 | +$1.78 | 492 | +$1.27 |  | -$4.05 | +$4.27 |
| SL 5m, 3 min left, fav 90-97c, no stop | 506 | 481 | +$11.17 | 443 | +$11.05 |  | +$49.02 | +$53.29 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 502 | 358 | +$4.23 | 441 | +$3.72 |  | +$11.07 | +$17.50 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 502 | 420 | +$8.30 | 441 | +$6.57 |  | +$23.00 | +$37.30 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 502 | 474 | +$10.16 | 441 | +$11.12 |  | +$45.95 | +$48.79 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 502 | 410 | +$7.75 | 441 | +$6.63 |  | +$23.83 | +$34.74 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 502 | 450 | +$9.06 | 441 | +$9.57 |  | +$25.53 | +$40.93 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 502 | 476 | +$10.92 | 441 | +$10.73 |  | +$46.97 | +$51.98 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 502 | 358 | +$4.23 | 441 | +$3.72 |  | +$11.07 | +$17.50 |
| SL 15m, 3 min left, fav 90-97c, no stop | 185 | 172 | -$0.64 | 158 | -$0.91 |  | -$7.69 | -$3.93 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 185 | 129 | +$0.88 | 158 | +$0.99 |  | +$0.08 | +$1.42 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 185 | 149 | +$0.17 | 158 | -$0.49 |  | +$0.39 | -$0.64 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 185 | 171 | +$1.38 | 158 | +$1.25 |  | +$2.08 | +$5.96 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 185 | 145 | -$1.13 | 158 | -$1.65 |  | -$8.60 | -$8.30 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 185 | 160 | -$0.93 | 158 | -$1.08 |  | -$5.17 | -$5.76 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 185 | 171 | +$0.31 | 158 | -$0.26 |  | -$3.27 | +$0.69 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 185 | 129 | +$0.88 | 158 | +$0.99 |  | +$0.08 | +$1.42 |
| SL 15m, 5 min left, fav 90-97c, no stop | 211 | 203 | +$6.26 | 191 | +$5.48 |  | +$24.36 | +$29.92 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 209 | 147 | +$2.38 | 189 | +$0.84 |  | +$6.31 | +$9.47 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 209 | 173 | +$2.76 | 189 | +$2.00 |  | +$7.68 | +$13.88 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 209 | 197 | +$4.93 | 189 | +$4.07 |  | +$15.37 | +$22.91 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 209 | 165 | +$2.27 | 189 | +$1.71 |  | +$3.98 | +$9.34 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 209 | 187 | +$3.93 | 189 | +$3.19 |  | +$11.44 | +$17.63 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 209 | 197 | +$5.07 | 189 | +$3.75 |  | +$15.99 | +$23.61 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 209 | 147 | +$2.38 | 189 | +$0.84 |  | +$6.31 | +$9.47 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 6454 | 3142 | -$571.84 |
| rest: favorite 70-90c | 3504 | 2490 | -$178.21 |
| rest: 3c under model | 6311 | 2998 | -$583.24 |
| rest: 15m at best bid | 2214 | 1106 | -$110.93 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 27284 | $132202.90 | -$10122.90 | 113920 | 101c |
| pair bot: bid and 2c under | 45496 | $224962.80 | -$17102.80 | 197140 | 102c |
| pair bot: tight balance | 22388 | $112945.90 | -$8135.90 | 99460 | 104c |
| pair bot: all window, no balancing | 142777 | $616127.50 | -$55537.50 | 543310 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 27 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$11.12 | 244 | +$6.59 | 197 | +$4.53 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$11.05 | 245 | +$6.96 | 198 | +$4.09 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$10.73 | 244 | +$6.39 | 197 | +$4.33 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$9.57 | 244 | +$3.11 | 197 | +$6.46 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$8.77 | 181 | +$6.19 | 141 | +$2.57 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$6.63 | 244 | +$2.29 | 197 | +$4.34 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$6.57 | 244 | +$2.28 | 197 | +$4.29 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$5.48 | 98 | +$0.57 | 93 | +$4.91 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.77 | 243 | +$2.22 | 249 | +$2.55 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$4.51 | 244 | +$1.91 | 250 | +$2.60 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.48 | 243 | +$4.46 | 249 | +$0.02 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$4.42 | 28 | +$2.07 | 28 | +$2.35 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$4.34 | 243 | +$4.02 | 249 | +$0.31 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$4.07 | 97 | +$0.11 | 92 | +$3.96 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.75 | 97 | -$0.02 | 92 | +$3.76 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.72 | 244 | +$0.93 | 197 | +$2.78 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.72 | 244 | +$0.93 | 197 | +$2.78 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$3.56 | 243 | +$2.18 | 249 | +$1.38 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$3.19 | 97 | +$1.43 | 92 | +$1.76 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$2.00 | 97 | +$0.73 | 92 | +$1.26 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.94 | 243 | +$1.80 | 249 | +$0.14 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.71 | 97 | +$0.82 | 92 | +$0.89 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.27 | 243 | +$1.92 | 249 | -$0.66 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.27 | 243 | +$1.92 | 249 | -$0.66 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.25 | 71 | +$0.20 | 87 | +$1.05 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.21 | 42 | +$2.39 | 50 | -$1.19 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.99 | 71 | +$0.82 | 87 | +$0.17 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.99 | 71 | +$0.82 | 87 | +$0.17 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.94 | 30 | +$0.54 | 19 | +$0.40 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.84 | 97 | +$0.36 | 92 | +$0.47 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.84 | 97 | +$0.36 | 92 | +$0.47 | holding up |
| 5m underdog, 2 min left, 25-40c | +$0.44 | 81 | +$11.08 | 85 | -$10.64 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.26 | 71 | -$0.12 | 87 | -$0.14 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.49 | 71 | +$0.04 | 87 | -$0.52 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.91 | 71 | -$0.37 | 87 | -$0.54 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.08 | 71 | -$0.23 | 87 | -$0.85 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.08 | 34 | +$1.67 | 32 | -$2.75 | losing |
| JUMP, hold to end [No] | -$1.53 | 416 | -$2.02 | 434 | +$0.49 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.65 | 71 | -$0.35 | 87 | -$1.30 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$7.70 | 65 | -$2.24 | 77 | -$5.46 | losing |
| JUMP, sell +50% / -50% [No] | -$7.72 | 415 | -$6.34 | 432 | -$1.38 | losing |
| near close underdog 5m | -$8.53 | 4 | -$4.27 | 4 | -$4.26 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$13.82 | 415 | -$4.47 | 432 | -$9.35 | losing |
| 15m momentum, 11 min left | -$15.26 | 357 | -$10.85 | 351 | -$4.41 | losing |
| JUMP, sell when bid beats model [Up] | -$19.00 | 410 | -$27.79 | 405 | +$8.79 | losing |
| stream copy: lock at 92%+ | -$19.52 | 1414 | -$13.90 | 1394 | -$5.62 | losing |
| JUMP, sell +50% / -50% [Both] | -$22.31 | 734 | -$24.51 | 763 | +$2.20 | losing |
| JUMP, sell when bid beats model [Both] | -$23.69 | 734 | -$24.00 | 763 | +$0.30 | losing |
| stream copy: 92%+ or call at 1:00 | -$24.18 | 1632 | -$15.31 | 1634 | -$8.87 | losing |
| JUMP, sell +50% / -50% [Up] | -$24.45 | 410 | -$26.08 | 405 | +$1.63 | losing |
| 15m fade, 1 min left | -$33.44 | 30 | -$21.17 | 28 | -$12.27 | losing |
| JUMP, hold to end [Both] | -$33.94 | 736 | -$25.67 | 768 | -$8.27 | losing |
| JUMP, hold to end [Up] | -$37.42 | 411 | -$35.61 | 409 | -$1.81 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$50.79 | 64 | -$20.45 | 75 | -$30.34 | losing |
| JUMP any second, sell when bid beats model [Up] | -$69.88 | 1102 | -$61.55 | 1077 | -$8.33 | losing |
| JUMP any second, sell when bid beats model [No] | -$80.44 | 1078 | -$24.58 | 1058 | -$55.86 | losing |
| JUMP any second, sell when bid beats model [Both] | -$93.66 | 1558 | -$55.63 | 1563 | -$38.03 | losing |
| 5m buy the 15c dip, sell +10% | -$495.65 | 1282 | -$237.48 | 1303 | -$258.16 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 650 | 432 | +$31.83 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 478 | 320 | +$11.08 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 640 | 429 | +$31.49 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 470 | 320 | +$17.06 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 598 | 422 | +$48.27 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 442 | 315 | +$31.61 | -$14.90 | -$1.62 |
