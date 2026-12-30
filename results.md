# Paper results

Updated 2026-12-30 08:57 UTC. 6227 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 157 | 144 | -$0.78 | 132 | -$0.99 |  | -$2.67 | -$4.18 |
| 15m, 3 min left, 90-95c, BTC $50+ | 105 | 97 | +$0.00 | 85 | -$0.77 |  | +$3.46 | -$0.45 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 86 | 78 | +$2.15 | 64 | -$0.44 |  | +$6.44 | +$8.57 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 296 | 200 | -$0.41 | 198 | -$6.10 |  | +$13.02 | +$4.44 |
| 5m underdog, 2 min left, 25-40c | 363 | 111 | +$1.85 | 237 | -$12.91 |  | -$13.82 | +$13.31 |
| 5m volatility gap 3 sigma, 4 min left | 102 | 96 | +$5.65 | 80 | +$3.94 |  | +$29.25 | +$30.51 |
| 15m momentum, 11 min left | 1159 | 710 | +$0.50 | 979 | -$22.83 |  | -$23.04 | -$55.01 |
| 15m fade, 1 min left | 106 | 43 | +$4.77 | 79 | +$7.85 |  | -$34.04 | -$66.73 |
| 15m BTC-only model, 2 min left, 12c edge | 256 | 70 | +$9.70 | 187 | -$26.31 |  | +$25.26 | +$15.81 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 535 | 473 | +$17.53 | 429 | +$10.85 |  | +$71.03 | +$86.82 |
| 5m buy the 15c dip, sell +10% | 4267 | 3097 | -$470.26 | 3653 | -$721.19 |  | -$1346.02 | -$2026.85 |
| JUMP, sell when bid beats model [Up] | 1659 | 1144 | -$26.67 | 1184 | -$32.13 | -$82.83 | -$88.54 | -$114.24 |
| JUMP, sell when bid beats model [No] | 1634 | 1027 | -$4.74 | 1213 | -$21.47 | +$13.62 | -$1.24 | +$6.78 |
| JUMP, sell when bid beats model [Both] | 2859 | 1918 | -$25.89 | 2156 | -$39.61 | -$49.92 | -$70.53 | -$98.52 |
| JUMP, sell +50% / -50% [Up] | 1659 | 1191 | -$26.11 | 1184 | -$44.81 | -$89.32 | -$46.16 | -$95.66 |
| JUMP, sell +50% / -50% [No] | 1634 | 1189 | -$12.71 | 1213 | -$15.25 | -$5.82 | -$13.74 | -$32.27 |
| JUMP, sell +50% / -50% [Both] | 2859 | 2101 | -$25.74 | 2156 | -$43.82 | -$64.43 | -$4.71 | -$96.70 |
| JUMP, hold to end [Up] | 1667 | 1307 | -$52.63 | 1191 | -$55.87 | -$160.56 | -$200.56 | -$227.43 |
| JUMP, hold to end [No] | 1644 | 1313 | -$5.36 | 1218 | -$2.40 | +$37.93 | +$39.97 | -$23.71 |
| JUMP, hold to end [Both] | 2873 | 2309 | -$47.51 | 2166 | -$52.92 | -$110.13 | -$119.36 | -$219.19 |
| JUMP any second, sell when bid beats model [Up] | 3076 | 1693 | -$50.52 | 3062 | -$118.47 | -$55.57 | -$112.77 | -$177.85 |
| JUMP any second, sell when bid beats model [No] | 3019 | 1392 | -$47.39 | 3000 | -$116.01 | -$45.86 | -$103.38 | -$111.76 |
| JUMP any second, sell when bid beats model [Both] | 4410 | 2421 | -$58.76 | 4393 | -$140.31 | -$48.85 | -$187.03 | -$201.04 |
| stream copy: lock at 92%+ | 3937 | 3647 | -$9.94 | 3912 | -$15.34 |  | -$41.21 | -$45.72 |
| stream copy: 92%+ or call at 1:00 | 4644 | 4143 | -$35.40 | 4599 | -$32.41 |  | -$103.42 | -$155.00 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 851 | 799 | +$4.81 | 684 | +$2.94 |  | +$7.91 | +$21.34 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 846 | 596 | +$0.90 | 680 | -$1.44 |  | -$1.39 | +$4.81 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 846 | 693 | +$3.75 | 680 | -$0.96 |  | +$13.05 | +$15.82 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 846 | 789 | +$2.92 | 680 | +$1.26 |  | -$5.46 | +$11.27 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 846 | 714 | +$7.68 | 680 | +$2.54 |  | +$26.28 | +$35.01 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 846 | 765 | +$7.85 | 680 | +$2.54 |  | +$20.58 | +$35.82 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 846 | 793 | +$4.28 | 680 | +$2.17 |  | +$3.89 | +$18.62 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 846 | 596 | +$0.87 | 680 | -$1.44 |  | -$1.55 | +$4.65 |
| SL 5m, 3 min left, fav 90-97c, no stop | 700 | 664 | +$13.87 | 612 | +$13.34 |  | +$57.14 | +$66.08 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 695 | 491 | +$5.34 | 609 | +$5.00 |  | +$15.42 | +$22.20 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 695 | 580 | +$10.65 | 609 | +$7.84 |  | +$34.15 | +$48.95 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 695 | 654 | +$12.20 | 609 | +$13.08 |  | +$50.33 | +$58.01 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 695 | 569 | +$10.54 | 609 | +$9.14 |  | +$38.02 | +$49.11 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 695 | 622 | +$11.04 | 609 | +$10.24 |  | +$37.57 | +$52.21 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 695 | 657 | +$13.07 | 609 | +$12.41 |  | +$51.67 | +$61.95 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 695 | 491 | +$5.34 | 609 | +$5.00 |  | +$15.42 | +$22.20 |
| SL 15m, 3 min left, fav 90-97c, no stop | 265 | 244 | -$3.37 | 229 | -$3.28 |  | -$22.29 | -$18.35 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 264 | 174 | -$1.38 | 229 | -$0.81 |  | -$5.46 | -$6.24 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 264 | 206 | -$1.99 | 229 | -$2.59 |  | -$8.43 | -$12.58 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 264 | 241 | -$1.25 | 229 | -$0.96 |  | -$11.32 | -$8.03 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 264 | 201 | -$5.11 | 229 | -$5.21 |  | -$23.86 | -$27.65 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 264 | 225 | -$2.80 | 229 | -$2.39 |  | -$12.62 | -$16.24 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 264 | 242 | -$2.15 | 229 | -$2.34 |  | -$17.07 | -$12.36 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 264 | 174 | -$1.38 | 229 | -$0.81 |  | -$5.46 | -$6.24 |
| SL 15m, 5 min left, fav 90-97c, no stop | 291 | 282 | +$10.77 | 267 | +$9.62 |  | +$46.13 | +$52.45 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 289 | 204 | +$3.25 | 265 | +$2.25 |  | +$7.94 | +$12.71 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 289 | 245 | +$5.67 | 265 | +$5.04 |  | +$18.95 | +$27.96 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 289 | 275 | +$8.65 | 265 | +$7.42 |  | +$32.93 | +$41.42 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 289 | 229 | +$2.80 | 265 | +$2.52 |  | +$4.41 | +$11.28 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 289 | 262 | +$7.03 | 265 | +$6.13 |  | +$23.95 | +$32.73 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 289 | 275 | +$8.89 | 265 | +$7.29 |  | +$34.03 | +$42.61 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 289 | 204 | +$3.25 | 265 | +$2.25 |  | +$7.94 | +$12.71 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 9095 | 4431 | -$799.47 |
| rest: favorite 70-90c | 4913 | 3488 | -$258.72 |
| rest: 3c under model | 8898 | 4233 | -$832.95 |
| rest: 15m at best bid | 3114 | 1556 | -$165.72 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 38250 | $185326.00 | -$14256.00 | 159230 | 101c |
| pair bot: bid and 2c under | 63707 | $315359.10 | -$23919.10 | 275930 | 103c |
| pair bot: tight balance | 31477 | $158834.40 | -$11374.40 | 139770 | 104c |
| pair bot: all window, no balancing | 200272 | $864003.50 | -$80013.50 | 760080 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 22 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$13.34 | 308 | +$8.52 | 304 | +$4.82 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$13.08 | 306 | +$8.33 | 303 | +$4.75 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$12.41 | 306 | +$8.01 | 303 | +$4.40 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$10.85 | 234 | +$8.00 | 195 | +$2.85 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$10.24 | 306 | +$5.20 | 303 | +$5.05 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$9.62 | 130 | +$2.50 | 137 | +$7.12 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$9.14 | 306 | +$3.19 | 303 | +$5.95 | holding up |
| 15m fade, 1 min left | +$7.85 | 43 | -$27.09 | 36 | +$34.93 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$7.84 | 306 | +$2.38 | 303 | +$5.47 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.42 | 129 | +$2.04 | 136 | +$5.38 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.29 | 129 | +$1.91 | 136 | +$5.37 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$6.13 | 129 | +$2.53 | 136 | +$3.60 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$5.04 | 129 | +$1.83 | 136 | +$3.21 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$5.00 | 306 | +$0.77 | 303 | +$4.23 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$5.00 | 306 | +$0.77 | 303 | +$4.23 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.94 | 39 | +$3.63 | 41 | +$0.31 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$2.94 | 362 | +$0.67 | 322 | +$2.27 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.54 | 361 | +$1.93 | 319 | +$0.62 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$2.54 | 361 | +$3.24 | 319 | -$0.69 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.52 | 129 | +$2.00 | 136 | +$0.52 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.25 | 129 | +$0.32 | 136 | +$1.93 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.25 | 129 | +$0.32 | 136 | +$1.93 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.17 | 361 | +$1.00 | 319 | +$1.17 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$1.26 | 361 | +$0.23 | 319 | +$1.03 | holding up |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.44 | 34 | +$1.19 | 30 | -$1.63 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.77 | 48 | -$1.65 | 37 | +$0.88 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.81 | 110 | -$0.66 | 119 | -$0.16 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.81 | 110 | -$0.66 | 119 | -$0.16 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.96 | 361 | +$0.55 | 319 | -$1.51 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.96 | 110 | -$0.73 | 119 | -$0.23 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$0.99 | 65 | -$0.17 | 67 | -$0.82 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$1.44 | 361 | +$0.91 | 319 | -$2.35 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$1.44 | 361 | +$0.91 | 319 | -$2.35 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.34 | 110 | -$1.93 | 119 | -$0.41 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.39 | 110 | -$2.35 | 119 | -$0.04 | losing |
| JUMP, hold to end [No] | -$2.40 | 597 | -$1.32 | 621 | -$1.08 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.59 | 110 | -$1.66 | 119 | -$0.93 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.28 | 110 | -$2.92 | 119 | -$0.36 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.21 | 110 | -$2.07 | 119 | -$3.14 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$6.10 | 92 | -$2.97 | 106 | -$3.13 | losing |
| near close underdog 5m | -$9.59 | 6 | -$6.40 | 3 | -$3.20 | unproven: under 30 trades |
| 5m underdog, 2 min left, 25-40c | -$12.91 | 115 | -$2.13 | 122 | -$10.78 | losing |
| JUMP, sell +50% / -50% [No] | -$15.25 | 595 | -$2.28 | 618 | -$12.97 | losing |
| stream copy: lock at 92%+ | -$15.34 | 1956 | -$22.59 | 1956 | +$7.25 | losing |
| JUMP, sell when bid beats model [No] | -$21.47 | 595 | -$5.29 | 618 | -$16.17 | losing |
| 15m momentum, 11 min left | -$22.83 | 493 | -$3.75 | 486 | -$19.08 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$26.31 | 97 | -$27.18 | 90 | +$0.86 | losing |
| JUMP, sell when bid beats model [Up] | -$32.13 | 572 | -$29.45 | 612 | -$2.68 | losing |
| stream copy: 92%+ or call at 1:00 | -$32.41 | 2289 | -$38.16 | 2310 | +$5.76 | losing |
| JUMP, sell when bid beats model [Both] | -$39.61 | 1041 | -$23.97 | 1115 | -$15.64 | losing |
| JUMP, sell +50% / -50% [Both] | -$43.82 | 1041 | -$20.31 | 1115 | -$23.51 | losing |
| JUMP, sell +50% / -50% [Up] | -$44.81 | 572 | -$29.42 | 612 | -$15.39 | losing |
| JUMP, hold to end [Both] | -$52.92 | 1046 | -$25.01 | 1120 | -$27.90 | losing |
| JUMP, hold to end [Up] | -$55.87 | 576 | -$39.30 | 615 | -$16.57 | losing |
| JUMP any second, sell when bid beats model [No] | -$116.01 | 1522 | -$50.56 | 1478 | -$65.45 | losing |
| JUMP any second, sell when bid beats model [Up] | -$118.47 | 1528 | -$85.04 | 1534 | -$33.43 | losing |
| JUMP any second, sell when bid beats model [Both] | -$140.31 | 2185 | -$88.17 | 2208 | -$52.13 | losing |
| 5m buy the 15c dip, sell +10% | -$721.19 | 1812 | -$331.46 | 1841 | -$389.73 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 868 | 564 | +$23.41 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 648 | 425 | +$0.43 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 856 | 560 | +$22.83 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 640 | 425 | +$6.41 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 799 | 551 | +$44.37 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 601 | 418 | +$23.99 | -$14.90 | -$1.62 |
