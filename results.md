# Paper results

Updated 2026-12-28 08:38 UTC. 5454 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 135 | 126 | +$1.64 | 114 | +$1.85 |  | +$6.35 | +$7.46 |
| 15m, 3 min left, 90-95c, BTC $50+ | 94 | 86 | -$0.85 | 76 | -$1.42 |  | -$0.79 | -$4.69 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 78 | 72 | +$3.36 | 57 | +$0.91 |  | +$11.45 | +$14.74 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 269 | 184 | +$3.16 | 180 | -$4.31 |  | +$13.48 | +$8.76 |
| 5m underdog, 2 min left, 25-40c | 323 | 99 | +$4.34 | 212 | -$4.20 |  | -$7.44 | +$20.75 |
| 5m volatility gap 3 sigma, 4 min left | 93 | 87 | +$4.84 | 71 | +$3.13 |  | +$25.41 | +$26.42 |
| 15m momentum, 11 min left | 1026 | 623 | -$4.13 | 865 | -$25.43 |  | -$42.98 | -$67.83 |
| 15m fade, 1 min left | 95 | 37 | +$7.39 | 72 | +$9.76 |  | -$25.36 | -$56.26 |
| 15m BTC-only model, 2 min left, 12c edge | 227 | 60 | -$14.13 | 166 | -$52.12 |  | -$22.65 | -$28.64 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 470 | 417 | +$17.16 | 373 | +$11.35 |  | +$68.35 | +$84.38 |
| 5m buy the 15c dip, sell +10% | 3736 | 2711 | -$420.01 | 3190 | -$626.10 |  | -$1213.32 | -$1819.87 |
| JUMP, sell when bid beats model [Up] | 1439 | 990 | -$23.39 | 1018 | -$26.93 | -$66.21 | -$88.95 | -$106.94 |
| JUMP, sell when bid beats model [No] | 1431 | 902 | +$1.65 | 1063 | -$15.54 | +$22.66 | +$11.40 | +$31.05 |
| JUMP, sell when bid beats model [Both] | 2484 | 1663 | -$20.69 | 1871 | -$32.99 | -$36.21 | -$71.10 | -$82.79 |
| JUMP, sell +50% / -50% [Up] | 1439 | 1033 | -$20.55 | 1018 | -$36.42 | -$66.17 | -$44.63 | -$78.30 |
| JUMP, sell +50% / -50% [No] | 1431 | 1049 | -$0.59 | 1063 | -$8.60 | +$14.78 | +$24.20 | +$20.65 |
| JUMP, sell +50% / -50% [Both] | 2484 | 1828 | -$14.99 | 1871 | -$33.83 | -$40.00 | +$8.23 | -$59.45 |
| JUMP, hold to end [Up] | 1445 | 1128 | -$49.01 | 1023 | -$48.08 | -$147.06 | -$207.43 | -$218.44 |
| JUMP, hold to end [No] | 1439 | 1152 | +$1.89 | 1066 | +$0.27 | +$38.66 | +$52.92 | +$9.00 |
| JUMP, hold to end [Both] | 2495 | 2004 | -$37.20 | 1878 | -$45.10 | -$90.19 | -$103.96 | -$170.33 |
| JUMP any second, sell when bid beats model [Up] | 2697 | 1488 | -$32.77 | 2684 | -$88.52 | -$35.98 | -$90.08 | -$137.36 |
| JUMP any second, sell when bid beats model [No] | 2653 | 1227 | -$32.11 | 2637 | -$97.65 | -$32.07 | -$86.53 | -$75.02 |
| JUMP any second, sell when bid beats model [Both] | 3862 | 2118 | -$44.08 | 3847 | -$114.25 | -$34.20 | -$166.01 | -$171.57 |
| stream copy: lock at 92%+ | 3457 | 3204 | -$6.20 | 3433 | -$10.09 |  | -$14.87 | -$26.69 |
| stream copy: 92%+ or call at 1:00 | 4067 | 3636 | -$27.82 | 4025 | -$25.02 |  | -$71.80 | -$119.31 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 757 | 711 | +$4.26 | 600 | +$3.03 |  | +$5.07 | +$18.14 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 752 | 533 | +$1.58 | 596 | -$0.50 |  | -$0.36 | +$5.26 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 752 | 618 | +$3.67 | 596 | -$0.23 |  | +$12.39 | +$16.16 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 752 | 702 | +$2.99 | 596 | +$1.43 |  | -$4.29 | +$11.33 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 752 | 638 | +$8.23 | 596 | +$3.44 |  | +$29.67 | +$38.17 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 752 | 682 | +$7.63 | 596 | +$3.04 |  | +$22.20 | +$35.17 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 752 | 705 | +$3.72 | 596 | +$2.25 |  | +$1.05 | +$15.42 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 752 | 533 | +$1.55 | 596 | -$0.50 |  | -$0.52 | +$5.10 |
| SL 5m, 3 min left, fav 90-97c, no stop | 611 | 579 | +$11.85 | 540 | +$11.37 |  | +$49.51 | +$56.19 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 607 | 427 | +$4.18 | 538 | +$3.25 |  | +$11.94 | +$17.30 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 607 | 506 | +$9.73 | 538 | +$6.87 |  | +$30.36 | +$44.26 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 607 | 570 | +$10.19 | 538 | +$11.06 |  | +$42.78 | +$48.20 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 607 | 494 | +$9.39 | 538 | +$8.20 |  | +$32.89 | +$43.39 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 607 | 544 | +$10.21 | 538 | +$9.39 |  | +$32.21 | +$47.32 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 607 | 573 | +$11.17 | 538 | +$10.55 |  | +$44.65 | +$52.67 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 607 | 427 | +$4.18 | 538 | +$3.25 |  | +$11.94 | +$17.30 |
| SL 15m, 3 min left, fav 90-97c, no stop | 230 | 213 | -$1.68 | 198 | -$1.15 |  | -$15.69 | -$9.51 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 229 | 154 | -$0.58 | 198 | +$0.48 |  | -$3.55 | -$3.78 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 229 | 181 | -$0.96 | 198 | -$0.77 |  | -$3.98 | -$7.01 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 229 | 210 | -$0.41 | 198 | +$0.53 |  | -$6.90 | -$3.38 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 229 | 178 | -$2.80 | 198 | -$2.89 |  | -$17.31 | -$17.58 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 229 | 198 | -$1.35 | 198 | -$0.56 |  | -$6.54 | -$8.31 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 229 | 211 | -$0.76 | 198 | -$0.49 |  | -$11.36 | -$4.98 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 229 | 154 | -$0.58 | 198 | +$0.48 |  | -$3.55 | -$3.78 |
| SL 15m, 5 min left, fav 90-97c, no stop | 255 | 246 | +$8.32 | 232 | +$7.33 |  | +$33.88 | +$40.20 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 253 | 181 | +$3.48 | 230 | +$2.10 |  | +$9.73 | +$14.21 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 253 | 215 | +$5.24 | 230 | +$4.53 |  | +$18.24 | +$26.12 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 253 | 240 | +$7.04 | 230 | +$5.94 |  | +$25.09 | +$33.39 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 253 | 203 | +$3.54 | 230 | +$3.32 |  | +$8.48 | +$15.34 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 253 | 230 | +$6.51 | 230 | +$5.40 |  | +$23.51 | +$30.46 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 253 | 240 | +$7.13 | 230 | +$5.60 |  | +$25.50 | +$33.89 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 253 | 181 | +$3.48 | 230 | +$2.10 |  | +$9.73 | +$14.21 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 7971 | 3887 | -$679.53 |
| rest: favorite 70-90c | 4312 | 3071 | -$211.78 |
| rest: 3c under model | 7798 | 3713 | -$700.37 |
| rest: 15m at best bid | 2728 | 1363 | -$141.05 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 33597 | $162930.50 | -$12800.50 | 140070 | 101c |
| pair bot: bid and 2c under | 55917 | $276999.40 | -$21319.40 | 242280 | 103c |
| pair bot: tight balance | 27626 | $139517.40 | -$10127.40 | 122750 | 104c |
| pair bot: all window, no balancing | 175509 | $757020.90 | -$70870.90 | 665680 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 24 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$11.37 | 281 | +$8.64 | 259 | +$2.72 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$11.35 | 207 | +$5.81 | 166 | +$5.54 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$11.06 | 279 | +$8.36 | 259 | +$2.70 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$10.55 | 279 | +$8.13 | 259 | +$2.42 | holding up |
| 15m fade, 1 min left | +$9.76 | 39 | -$25.44 | 33 | +$35.20 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$9.39 | 279 | +$4.93 | 259 | +$4.46 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$8.20 | 279 | +$2.66 | 259 | +$5.54 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$7.33 | 115 | +$1.63 | 117 | +$5.70 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$6.87 | 279 | +$2.67 | 259 | +$4.20 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$5.94 | 114 | +$1.16 | 116 | +$4.78 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.60 | 114 | +$1.04 | 116 | +$4.56 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$5.40 | 114 | +$2.48 | 116 | +$2.91 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.53 | 114 | +$1.79 | 116 | +$2.75 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.44 | 304 | +$3.24 | 292 | +$0.20 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$3.32 | 114 | +$1.77 | 116 | +$1.56 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.25 | 279 | +$1.24 | 259 | +$2.01 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.25 | 279 | +$1.24 | 259 | +$2.01 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.13 | 37 | +$3.27 | 34 | -$0.15 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.04 | 304 | +$3.15 | 292 | -$0.11 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$3.03 | 305 | +$2.10 | 295 | +$0.92 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.25 | 304 | +$2.44 | 292 | -$0.19 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.10 | 114 | +$0.85 | 116 | +$1.26 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.10 | 114 | +$0.85 | 116 | +$1.26 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.85 | 55 | +$1.31 | 59 | +$0.54 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$1.43 | 304 | +$1.67 | 292 | -$0.24 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.91 | 31 | +$0.72 | 26 | +$0.19 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.53 | 92 | +$0.22 | 106 | +$0.31 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.48 | 92 | +$0.36 | 106 | +$0.12 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.48 | 92 | +$0.36 | 106 | +$0.12 | holding up |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| JUMP, hold to end [No] | +$0.27 | 533 | -$2.37 | 533 | +$2.63 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.23 | 304 | +$0.89 | 292 | -$1.13 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.49 | 92 | -$0.64 | 106 | +$0.14 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$0.50 | 304 | +$1.48 | 292 | -$1.98 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$0.50 | 304 | +$1.48 | 292 | -$1.98 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.56 | 92 | -$0.51 | 106 | -$0.06 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.77 | 92 | -$0.08 | 106 | -$0.69 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.15 | 92 | -$0.89 | 106 | -$0.26 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.42 | 40 | -$0.03 | 36 | -$1.39 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$2.89 | 92 | -$0.39 | 106 | -$2.50 | losing |
| 5m underdog, 2 min left, 25-40c | -$4.20 | 99 | -$0.27 | 113 | -$3.93 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.31 | 78 | -$0.67 | 102 | -$3.64 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$8.60 | 531 | -$2.95 | 532 | -$5.65 | losing |
| stream copy: lock at 92%+ | -$10.09 | 1717 | -$14.16 | 1716 | +$4.07 | losing |
| JUMP, sell when bid beats model [No] | -$15.54 | 531 | -$5.28 | 532 | -$10.26 | losing |
| stream copy: 92%+ or call at 1:00 | -$25.02 | 2012 | -$25.76 | 2013 | +$0.75 | losing |
| 15m momentum, 11 min left | -$25.43 | 438 | -$13.25 | 427 | -$12.19 | losing |
| JUMP, sell when bid beats model [Up] | -$26.93 | 498 | -$27.70 | 520 | +$0.76 | losing |
| JUMP, sell when bid beats model [Both] | -$32.99 | 917 | -$22.06 | 954 | -$10.93 | losing |
| JUMP, sell +50% / -50% [Both] | -$33.83 | 917 | -$19.20 | 954 | -$14.63 | losing |
| JUMP, sell +50% / -50% [Up] | -$36.42 | 498 | -$26.74 | 520 | -$9.68 | losing |
| JUMP, hold to end [Both] | -$45.10 | 921 | -$22.68 | 957 | -$22.42 | losing |
| JUMP, hold to end [Up] | -$48.08 | 501 | -$33.08 | 522 | -$15.00 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$52.12 | 86 | -$34.41 | 80 | -$17.71 | losing |
| JUMP any second, sell when bid beats model [Up] | -$88.52 | 1345 | -$79.34 | 1339 | -$9.18 | losing |
| JUMP any second, sell when bid beats model [No] | -$97.65 | 1344 | -$40.36 | 1293 | -$57.29 | losing |
| JUMP any second, sell when bid beats model [Both] | -$114.25 | 1922 | -$80.57 | 1925 | -$33.69 | losing |
| 5m buy the 15c dip, sell +10% | -$626.10 | 1596 | -$285.72 | 1594 | -$340.38 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 767 | 500 | +$26.01 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 570 | 376 | +$9.99 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 756 | 496 | +$24.42 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 562 | 376 | +$15.97 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 705 | 488 | +$44.09 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 528 | 369 | +$28.31 | -$14.90 | -$1.62 |
