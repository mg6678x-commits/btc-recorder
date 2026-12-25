# Paper results

Updated 2026-12-25 14:17 UTC. 4393 windows traded. No real money.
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
| 5m underdog, 2 min left, 25-40c | 259 | 81 | +$10.48 | 164 | -$2.00 |  | +$9.13 | +$39.87 |
| 5m volatility gap 3 sigma, 4 min left | 74 | 71 | +$5.39 | 56 | +$4.42 |  | +$26.98 | +$29.45 |
| 15m momentum, 11 min left | 830 | 509 | +$2.87 | 703 | -$14.76 |  | -$18.25 | -$29.02 |
| 15m fade, 1 min left | 78 | 32 | -$32.56 | 58 | -$33.44 |  | -$60.23 | -$91.13 |
| 15m BTC-only model, 2 min left, 12c edge | 182 | 45 | -$43.40 | 138 | -$49.72 |  | -$65.98 | -$83.37 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 407 | 360 | +$13.62 | 320 | +$8.45 |  | +$49.53 | +$66.20 |
| 5m buy the 15c dip, sell +10% | 3003 | 2170 | -$361.15 | 2567 | -$489.70 |  | -$1019.50 | -$1554.35 |
| JUMP, sell when bid beats model [Up] | 1154 | 791 | -$20.73 | 811 | -$19.09 | -$59.26 | -$74.35 | -$93.17 |
| JUMP, sell when bid beats model [No] | 1151 | 723 | +$1.29 | 837 | -$14.48 | +$15.93 | +$12.69 | +$23.54 |
| JUMP, sell when bid beats model [Both] | 1992 | 1327 | -$19.95 | 1483 | -$24.44 | -$44.22 | -$73.66 | -$91.00 |
| JUMP, sell +50% / -50% [Up] | 1154 | 829 | -$11.97 | 811 | -$24.53 | -$52.61 | -$13.49 | -$37.53 |
| JUMP, sell +50% / -50% [No] | 1151 | 844 | +$0.96 | 837 | -$9.49 | +$13.42 | +$27.49 | +$14.57 |
| JUMP, sell +50% / -50% [Both] | 1992 | 1466 | -$7.09 | 1483 | -$24.16 | -$39.25 | +$17.07 | -$27.22 |
| JUMP, hold to end [Up] | 1160 | 905 | -$40.54 | 816 | -$37.02 | -$124.37 | -$166.52 | -$185.04 |
| JUMP, hold to end [No] | 1158 | 927 | +$0.09 | 840 | -$3.62 | +$30.90 | +$36.35 | -$2.34 |
| JUMP, hold to end [Both] | 2002 | 1611 | -$25.69 | 1490 | -$35.63 | -$78.06 | -$57.22 | -$112.34 |
| JUMP any second, sell when bid beats model [Up] | 2175 | 1204 | -$29.91 | 2164 | -$72.88 | -$41.24 | -$92.44 | -$106.96 |
| JUMP any second, sell when bid beats model [No] | 2134 | 981 | -$26.91 | 2120 | -$81.23 | -$19.07 | -$86.11 | -$81.94 |
| JUMP any second, sell when bid beats model [Both] | 3110 | 1708 | -$39.34 | 3097 | -$94.69 | -$33.92 | -$162.56 | -$165.41 |
| stream copy: lock at 92%+ | 2803 | 2591 | -$12.30 | 2786 | -$18.16 |  | -$40.65 | -$58.56 |
| stream copy: 92%+ or call at 1:00 | 3272 | 2927 | -$20.79 | 3242 | -$22.23 |  | -$51.03 | -$87.78 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 619 | 582 | +$3.89 | 493 | +$4.46 |  | +$4.49 | +$16.79 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 617 | 437 | +$1.68 | 491 | +$1.22 |  | -$4.57 | +$3.75 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 617 | 513 | +$4.58 | 491 | +$1.90 |  | +$11.32 | +$19.76 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 617 | 577 | +$3.25 | 491 | +$3.51 |  | -$0.07 | +$13.14 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 617 | 529 | +$7.57 | 491 | +$4.43 |  | +$22.36 | +$34.04 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 617 | 560 | +$6.22 | 491 | +$4.29 |  | +$15.59 | +$28.56 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 617 | 580 | +$4.27 | 491 | +$4.72 |  | +$6.03 | +$18.70 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 617 | 437 | +$1.64 | 491 | +$1.22 |  | -$4.73 | +$3.58 |
| SL 5m, 3 min left, fav 90-97c, no stop | 504 | 479 | +$11.05 | 442 | +$11.01 |  | +$48.44 | +$52.72 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 500 | 357 | +$4.27 | 440 | +$3.83 |  | +$11.23 | +$17.67 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 500 | 418 | +$8.18 | 440 | +$6.53 |  | +$22.42 | +$36.73 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 500 | 472 | +$10.05 | 440 | +$11.08 |  | +$45.38 | +$48.22 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 500 | 409 | +$7.79 | 440 | +$6.75 |  | +$24.00 | +$34.91 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 500 | 448 | +$8.94 | 440 | +$9.53 |  | +$24.95 | +$40.36 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 500 | 474 | +$10.80 | 440 | +$10.69 |  | +$46.40 | +$51.41 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 500 | 357 | +$4.27 | 440 | +$3.83 |  | +$11.23 | +$17.67 |
| SL 15m, 3 min left, fav 90-97c, no stop | 185 | 172 | -$0.64 | 158 | -$0.91 |  | -$7.69 | -$3.93 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 185 | 129 | +$0.88 | 158 | +$0.99 |  | +$0.08 | +$1.42 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 185 | 149 | +$0.17 | 158 | -$0.49 |  | +$0.39 | -$0.64 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 185 | 171 | +$1.38 | 158 | +$1.25 |  | +$2.08 | +$5.96 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 185 | 145 | -$1.13 | 158 | -$1.65 |  | -$8.60 | -$8.30 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 185 | 160 | -$0.93 | 158 | -$1.08 |  | -$5.17 | -$5.76 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 185 | 171 | +$0.31 | 158 | -$0.26 |  | -$3.27 | +$0.69 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 185 | 129 | +$0.88 | 158 | +$0.99 |  | +$0.08 | +$1.42 |
| SL 15m, 5 min left, fav 90-97c, no stop | 207 | 199 | +$6.04 | 187 | +$5.26 |  | +$23.28 | +$28.83 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 205 | 144 | +$2.33 | 185 | +$0.82 |  | +$6.37 | +$9.25 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 205 | 170 | +$2.81 | 185 | +$2.08 |  | +$8.27 | +$14.19 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 205 | 193 | +$4.71 | 185 | +$3.85 |  | +$14.46 | +$21.82 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 205 | 162 | +$2.38 | 185 | +$1.90 |  | +$4.89 | +$9.97 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 205 | 183 | +$3.71 | 185 | +$2.97 |  | +$10.53 | +$16.55 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 205 | 193 | +$4.85 | 185 | +$3.53 |  | +$15.08 | +$22.52 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 205 | 144 | +$2.33 | 185 | +$0.82 |  | +$6.37 | +$9.25 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 6407 | 3119 | -$570.32 |
| rest: favorite 70-90c | 3476 | 2470 | -$177.60 |
| rest: 3c under model | 6264 | 2975 | -$583.14 |
| rest: 15m at best bid | 2198 | 1098 | -$108.85 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 27104 | $131355.90 | -$10085.90 | 113170 | 101c |
| pair bot: bid and 2c under | 45192 | $223472.20 | -$16962.20 | 195840 | 102c |
| pair bot: tight balance | 22227 | $112152.60 | -$8102.60 | 98760 | 104c |
| pair bot: all window, no balancing | 141726 | $611689.70 | -$55509.70 | 539120 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 27 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$11.08 | 243 | +$6.52 | 197 | +$4.56 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$11.01 | 244 | +$6.89 | 198 | +$4.12 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$10.69 | 243 | +$6.32 | 197 | +$4.36 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$9.53 | 243 | +$3.04 | 197 | +$6.49 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$8.45 | 180 | +$6.09 | 140 | +$2.36 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$6.75 | 243 | +$2.44 | 197 | +$4.31 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$6.53 | 243 | +$2.51 | 197 | +$4.02 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$5.26 | 98 | +$0.57 | 89 | +$4.69 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.72 | 242 | +$2.14 | 249 | +$2.58 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$4.46 | 243 | +$1.83 | 250 | +$2.63 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.43 | 242 | +$4.38 | 249 | +$0.05 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$4.42 | 28 | +$2.07 | 28 | +$2.35 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$4.29 | 242 | +$3.94 | 249 | +$0.35 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$3.85 | 97 | +$0.11 | 88 | +$3.74 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.83 | 243 | +$1.03 | 197 | +$2.80 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.83 | 243 | +$1.03 | 197 | +$2.80 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.53 | 97 | -$0.02 | 88 | +$3.55 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$3.51 | 242 | +$2.10 | 249 | +$1.41 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.97 | 97 | +$1.43 | 88 | +$1.54 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$2.08 | 97 | +$0.73 | 88 | +$1.34 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.90 | 97 | +$0.82 | 88 | +$1.08 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.90 | 242 | +$1.72 | 249 | +$0.18 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.25 | 71 | +$0.20 | 87 | +$1.05 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.22 | 242 | +$1.84 | 249 | -$0.63 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.22 | 242 | +$1.84 | 249 | -$0.63 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.21 | 42 | +$2.39 | 50 | -$1.19 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.99 | 71 | +$0.82 | 87 | +$0.17 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.99 | 71 | +$0.82 | 87 | +$0.17 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.94 | 30 | +$0.54 | 19 | +$0.40 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.82 | 97 | +$0.36 | 88 | +$0.45 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.82 | 97 | +$0.36 | 88 | +$0.45 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.26 | 71 | -$0.12 | 87 | -$0.14 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.49 | 71 | +$0.04 | 87 | -$0.52 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.91 | 71 | -$0.37 | 87 | -$0.54 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.08 | 71 | -$0.23 | 87 | -$0.85 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.08 | 34 | +$1.67 | 32 | -$2.75 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.65 | 71 | -$0.35 | 87 | -$1.30 | losing |
| 5m underdog, 2 min left, 25-40c | -$2.00 | 81 | +$11.08 | 83 | -$13.08 | losing |
| JUMP, hold to end [No] | -$3.62 | 412 | -$1.60 | 428 | -$2.02 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$7.70 | 65 | -$2.24 | 77 | -$5.46 | losing |
| near close underdog 5m | -$8.53 | 4 | -$4.27 | 4 | -$4.26 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$9.49 | 411 | -$5.64 | 426 | -$3.84 | losing |
| JUMP, sell when bid beats model [No] | -$14.48 | 411 | -$4.11 | 426 | -$10.37 | losing |
| 15m momentum, 11 min left | -$14.76 | 354 | -$11.76 | 349 | -$2.99 | losing |
| stream copy: lock at 92%+ | -$18.16 | 1404 | -$14.63 | 1382 | -$3.53 | losing |
| JUMP, sell when bid beats model [Up] | -$19.09 | 404 | -$27.84 | 407 | +$8.75 | losing |
| stream copy: 92%+ or call at 1:00 | -$22.23 | 1620 | -$15.52 | 1622 | -$6.71 | losing |
| JUMP, sell +50% / -50% [Both] | -$24.16 | 725 | -$24.64 | 758 | +$0.48 | losing |
| JUMP, sell when bid beats model [Both] | -$24.44 | 725 | -$23.66 | 758 | -$0.78 | losing |
| JUMP, sell +50% / -50% [Up] | -$24.53 | 404 | -$26.92 | 407 | +$2.39 | losing |
| 15m fade, 1 min left | -$33.44 | 30 | -$21.17 | 28 | -$12.27 | losing |
| JUMP, hold to end [Both] | -$35.63 | 727 | -$24.59 | 763 | -$11.03 | losing |
| JUMP, hold to end [Up] | -$37.02 | 405 | -$34.98 | 411 | -$2.04 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$49.72 | 63 | -$19.40 | 75 | -$30.32 | losing |
| JUMP any second, sell when bid beats model [Up] | -$72.88 | 1094 | -$59.63 | 1070 | -$13.26 | losing |
| JUMP any second, sell when bid beats model [No] | -$81.23 | 1071 | -$23.41 | 1049 | -$57.81 | losing |
| JUMP any second, sell when bid beats model [Both] | -$94.69 | 1547 | -$54.22 | 1550 | -$40.46 | losing |
| 5m buy the 15c dip, sell +10% | -$489.70 | 1271 | -$231.79 | 1296 | -$257.91 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 645 | 428 | +$27.67 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 474 | 317 | +$8.32 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 635 | 425 | +$27.34 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 466 | 317 | +$14.30 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 593 | 418 | +$44.12 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 438 | 312 | +$28.84 | -$14.90 | -$1.62 |
