# Paper results

Updated 2026-12-25 10:16 UTC. 4329 windows traded. No real money.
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
| 5m, 4 min left, 85-95c, 08-12 UTC | 66 | 61 | +$2.91 | 47 | +$0.70 |  | +$10.60 | +$12.63 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 216 | 143 | -$5.14 | 142 | -$7.70 |  | -$23.53 | -$30.56 |
| 5m underdog, 2 min left, 25-40c | 255 | 80 | +$11.21 | 161 | +$1.15 |  | +$11.89 | +$44.08 |
| 5m volatility gap 3 sigma, 4 min left | 74 | 71 | +$5.39 | 56 | +$4.42 |  | +$26.98 | +$29.45 |
| 15m momentum, 11 min left | 819 | 502 | +$2.84 | 693 | -$15.57 |  | -$14.45 | -$26.26 |
| 15m fade, 1 min left | 78 | 32 | -$32.56 | 58 | -$33.44 |  | -$60.23 | -$91.13 |
| 15m BTC-only model, 2 min left, 12c edge | 181 | 45 | -$42.38 | 137 | -$48.66 |  | -$64.97 | -$82.36 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 400 | 353 | +$12.65 | 314 | +$7.62 |  | +$44.68 | +$61.34 |
| 5m buy the 15c dip, sell +10% | 2957 | 2140 | -$349.97 | 2531 | -$477.95 |  | -$987.92 | -$1504.33 |
| JUMP, sell when bid beats model [Up] | 1137 | 779 | -$21.71 | 797 | -$21.18 | -$57.72 | -$75.89 | -$98.76 |
| JUMP, sell when bid beats model [No] | 1135 | 710 | +$0.57 | 825 | -$15.96 | +$13.31 | +$10.74 | +$20.85 |
| JUMP, sell when bid beats model [Both] | 1961 | 1304 | -$21.38 | 1458 | -$27.93 | -$44.07 | -$81.66 | -$97.82 |
| JUMP, sell +50% / -50% [Up] | 1137 | 817 | -$11.51 | 797 | -$25.32 | -$49.39 | -$12.91 | -$36.93 |
| JUMP, sell +50% / -50% [No] | 1135 | 830 | +$0.41 | 825 | -$10.40 | +$10.20 | +$24.81 | +$11.15 |
| JUMP, sell +50% / -50% [Both] | 1961 | 1442 | -$6.90 | 1458 | -$25.77 | -$38.03 | +$15.74 | -$26.48 |
| JUMP, hold to end [Up] | 1143 | 891 | -$41.62 | 802 | -$38.27 | -$124.35 | -$176.81 | -$191.70 |
| JUMP, hold to end [No] | 1142 | 912 | -$1.01 | 828 | -$4.12 | +$26.09 | +$34.32 | -$6.07 |
| JUMP, hold to end [Both] | 1971 | 1584 | -$27.60 | 1465 | -$37.30 | -$81.62 | -$66.34 | -$122.15 |
| JUMP any second, sell when bid beats model [Up] | 2145 | 1186 | -$29.32 | 2134 | -$71.72 | -$39.95 | -$85.51 | -$100.25 |
| JUMP any second, sell when bid beats model [No] | 2103 | 963 | -$28.73 | 2090 | -$82.85 | -$21.34 | -$87.01 | -$89.90 |
| JUMP any second, sell when bid beats model [Both] | 3062 | 1676 | -$42.71 | 3049 | -$97.05 | -$39.06 | -$163.08 | -$177.14 |
| stream copy: lock at 92%+ | 2759 | 2549 | -$13.72 | 2742 | -$19.40 |  | -$45.76 | -$65.50 |
| stream copy: 92%+ or call at 1:00 | 3224 | 2882 | -$22.30 | 3194 | -$23.63 |  | -$54.20 | -$95.10 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 607 | 570 | +$2.99 | 483 | +$3.55 |  | +$0.02 | +$12.32 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 605 | 431 | +$2.08 | 481 | +$1.64 |  | -$4.21 | +$5.27 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 605 | 504 | +$4.78 | 481 | +$2.20 |  | +$11.09 | +$20.47 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 605 | 565 | +$2.35 | 481 | +$2.60 |  | -$4.53 | +$8.67 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 605 | 520 | +$7.62 | 481 | +$4.66 |  | +$21.80 | +$34.13 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 605 | 548 | +$5.33 | 481 | +$3.38 |  | +$11.13 | +$24.09 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 605 | 568 | +$3.38 | 481 | +$3.82 |  | +$1.57 | +$14.23 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 605 | 431 | +$2.05 | 481 | +$1.64 |  | -$4.37 | +$5.11 |
| SL 5m, 3 min left, fav 90-97c, no stop | 496 | 471 | +$10.49 | 434 | +$10.39 |  | +$45.63 | +$49.91 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 492 | 350 | +$3.93 | 432 | +$3.46 |  | +$10.15 | +$16.06 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 492 | 411 | +$7.97 | 432 | +$6.38 |  | +$21.91 | +$35.72 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 492 | 464 | +$9.49 | 432 | +$10.46 |  | +$42.57 | +$45.41 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 492 | 402 | +$7.66 | 432 | +$6.60 |  | +$23.93 | +$34.34 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 492 | 441 | +$8.81 | 432 | +$9.40 |  | +$24.83 | +$39.74 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 492 | 466 | +$10.24 | 432 | +$10.07 |  | +$43.59 | +$48.60 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 492 | 350 | +$3.93 | 432 | +$3.46 |  | +$10.15 | +$16.06 |
| SL 15m, 3 min left, fav 90-97c, no stop | 184 | 171 | -$0.69 | 157 | -$0.97 |  | -$7.95 | -$4.19 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 184 | 128 | +$0.83 | 157 | +$0.93 |  | +$0.03 | +$1.27 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 184 | 148 | +$0.12 | 157 | -$0.55 |  | +$0.29 | -$0.90 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 184 | 170 | +$1.33 | 157 | +$1.19 |  | +$1.82 | +$5.70 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 184 | 144 | -$1.19 | 157 | -$1.71 |  | -$8.65 | -$8.45 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 184 | 159 | -$0.98 | 157 | -$1.14 |  | -$5.43 | -$6.02 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 184 | 170 | +$0.26 | 157 | -$0.32 |  | -$3.53 | +$0.43 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 184 | 128 | +$0.83 | 157 | +$0.93 |  | +$0.03 | +$1.27 |
| SL 15m, 5 min left, fav 90-97c, no stop | 205 | 197 | +$5.86 | 186 | +$5.18 |  | +$22.37 | +$27.92 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 203 | 143 | +$2.36 | 184 | +$0.74 |  | +$6.40 | +$9.45 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 203 | 169 | +$2.95 | 184 | +$1.99 |  | +$8.41 | +$14.84 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 203 | 191 | +$4.53 | 184 | +$3.77 |  | +$14.19 | +$21.01 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 203 | 161 | +$2.42 | 184 | +$1.82 |  | +$4.93 | +$10.22 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 203 | 181 | +$3.53 | 184 | +$2.89 |  | +$10.26 | +$15.73 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 203 | 191 | +$4.67 | 184 | +$3.45 |  | +$14.81 | +$21.71 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 203 | 143 | +$2.36 | 184 | +$0.74 |  | +$6.40 | +$9.45 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 6314 | 3074 | -$564.34 |
| rest: favorite 70-90c | 3431 | 2433 | -$182.84 |
| rest: 3c under model | 6173 | 2932 | -$574.33 |
| rest: 15m at best bid | 2166 | 1082 | -$108.15 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 26708 | $129422.80 | -$9972.80 | 111470 | 101c |
| pair bot: bid and 2c under | 44503 | $220079.30 | -$16709.30 | 192810 | 102c |
| pair bot: tight balance | 21888 | $110442.80 | -$8002.80 | 97220 | 104c |
| pair bot: all window, no balancing | 139713 | $603137.90 | -$54517.90 | 531820 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 25 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$10.46 | 238 | +$6.07 | 194 | +$4.40 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$10.39 | 239 | +$6.43 | 195 | +$3.96 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$10.07 | 238 | +$5.87 | 194 | +$4.20 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$9.40 | 238 | +$2.58 | 194 | +$6.81 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$7.62 | 180 | +$6.09 | 134 | +$1.53 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$6.60 | 238 | +$1.98 | 194 | +$4.62 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$6.38 | 238 | +$2.06 | 194 | +$4.32 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$5.18 | 94 | +$0.35 | 92 | +$4.82 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.66 | 240 | +$4.25 | 241 | +$0.41 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$4.42 | 28 | +$2.07 | 28 | +$2.35 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.82 | 240 | +$2.01 | 241 | +$1.81 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$3.77 | 93 | -$0.11 | 91 | +$3.88 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$3.55 | 241 | +$1.70 | 242 | +$1.86 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.46 | 238 | +$0.82 | 194 | +$2.63 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.46 | 238 | +$0.82 | 194 | +$2.63 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.45 | 93 | -$0.23 | 91 | +$3.68 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.38 | 240 | +$3.81 | 241 | -$0.43 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.89 | 93 | +$1.21 | 91 | +$1.67 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$2.60 | 240 | +$1.97 | 241 | +$0.63 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$2.20 | 240 | +$1.59 | 241 | +$0.61 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.99 | 93 | +$0.51 | 91 | +$1.48 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.82 | 93 | +$0.60 | 91 | +$1.22 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.64 | 240 | +$1.71 | 241 | -$0.07 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.64 | 240 | +$1.71 | 241 | -$0.07 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.21 | 42 | +$2.39 | 50 | -$1.19 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.19 | 69 | +$0.13 | 88 | +$1.06 | holding up |
| 5m underdog, 2 min left, 25-40c | +$1.15 | 81 | +$11.08 | 80 | -$9.93 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.93 | 69 | +$0.75 | 88 | +$0.18 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.93 | 69 | +$0.75 | 88 | +$0.18 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.74 | 93 | +$0.15 | 91 | +$0.59 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.74 | 93 | +$0.15 | 91 | +$0.59 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.70 | 30 | +$0.54 | 17 | +$0.16 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.32 | 69 | -$0.18 | 88 | -$0.13 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.55 | 69 | -$0.03 | 88 | -$0.52 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.97 | 69 | -$0.44 | 88 | -$0.53 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.08 | 34 | +$1.67 | 32 | -$2.75 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.14 | 69 | -$0.29 | 88 | -$0.84 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.71 | 69 | -$0.42 | 88 | -$1.29 | losing |
| JUMP, hold to end [No] | -$4.12 | 405 | +$0.25 | 423 | -$4.37 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$7.70 | 65 | -$2.24 | 77 | -$5.46 | losing |
| near close underdog 5m | -$8.53 | 4 | -$4.27 | 4 | -$4.26 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$10.40 | 404 | -$7.12 | 421 | -$3.28 | losing |
| 15m momentum, 11 min left | -$15.57 | 350 | -$13.07 | 343 | -$2.49 | losing |
| JUMP, sell when bid beats model [No] | -$15.96 | 404 | -$3.09 | 421 | -$12.87 | losing |
| stream copy: lock at 92%+ | -$19.40 | 1388 | -$13.63 | 1354 | -$5.77 | losing |
| JUMP, sell when bid beats model [Up] | -$21.18 | 395 | -$26.60 | 402 | +$5.42 | losing |
| stream copy: 92%+ or call at 1:00 | -$23.63 | 1598 | -$13.81 | 1596 | -$9.82 | losing |
| JUMP, sell +50% / -50% [Up] | -$25.32 | 395 | -$25.36 | 402 | +$0.04 | losing |
| JUMP, sell +50% / -50% [Both] | -$25.77 | 712 | -$24.25 | 746 | -$1.52 | losing |
| JUMP, sell when bid beats model [Both] | -$27.93 | 712 | -$22.24 | 746 | -$5.68 | losing |
| 15m fade, 1 min left | -$33.44 | 30 | -$21.17 | 28 | -$12.27 | losing |
| JUMP, hold to end [Both] | -$37.30 | 714 | -$24.07 | 751 | -$13.23 | losing |
| JUMP, hold to end [Up] | -$38.27 | 396 | -$34.86 | 406 | -$3.41 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$48.66 | 63 | -$19.40 | 74 | -$29.27 | losing |
| JUMP any second, sell when bid beats model [Up] | -$71.72 | 1077 | -$60.51 | 1057 | -$11.21 | losing |
| JUMP any second, sell when bid beats model [No] | -$82.85 | 1057 | -$21.03 | 1033 | -$61.82 | losing |
| JUMP any second, sell when bid beats model [Both] | -$97.05 | 1524 | -$53.76 | 1525 | -$43.30 | losing |
| 5m buy the 15c dip, sell +10% | -$477.95 | 1253 | -$226.59 | 1278 | -$251.35 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 634 | 420 | +$27.43 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 465 | 311 | +$10.64 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 624 | 417 | +$27.10 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 457 | 311 | +$16.62 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 584 | 411 | +$45.18 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 430 | 306 | +$30.12 | -$14.90 | -$1.62 |
