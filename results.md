# Paper results

Updated 2026-12-29 12:49 UTC. 5905 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 150 | 138 | -$0.19 | 127 | -$0.28 |  | +$0.91 | -$1.16 |
| 15m, 3 min left, 90-95c, BTC $50+ | 100 | 92 | -$0.34 | 81 | -$1.07 |  | +$1.72 | -$2.18 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 83 | 76 | +$2.87 | 62 | +$0.41 |  | +$9.01 | +$12.30 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 282 | 191 | +$0.33 | 188 | -$6.24 |  | +$11.86 | +$4.92 |
| 5m underdog, 2 min left, 25-40c | 344 | 106 | +$4.89 | 225 | -$7.75 |  | -$10.65 | +$16.49 |
| 5m volatility gap 3 sigma, 4 min left | 98 | 92 | +$5.30 | 76 | +$3.59 |  | +$27.45 | +$28.72 |
| 15m momentum, 11 min left | 1107 | 677 | +$1.90 | 935 | -$22.89 |  | -$18.96 | -$43.32 |
| 15m fade, 1 min left | 103 | 42 | +$6.69 | 76 | +$9.85 |  | -$30.09 | -$60.86 |
| 15m BTC-only model, 2 min left, 12c edge | 244 | 67 | +$15.31 | 178 | -$23.45 |  | +$33.16 | +$24.72 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 508 | 452 | +$19.12 | 406 | +$12.53 |  | +$75.01 | +$93.81 |
| 5m buy the 15c dip, sell +10% | 4050 | 2944 | -$445.85 | 3460 | -$681.13 |  | -$1276.82 | -$1928.53 |
| JUMP, sell when bid beats model [Up] | 1568 | 1080 | -$27.48 | 1119 | -$33.08 | -$80.80 | -$99.15 | -$121.77 |
| JUMP, sell when bid beats model [No] | 1562 | 982 | -$4.17 | 1155 | -$19.55 | +$7.62 | -$2.03 | +$6.68 |
| JUMP, sell when bid beats model [Both] | 2713 | 1817 | -$26.74 | 2043 | -$39.89 | -$54.40 | -$71.15 | -$102.07 |
| JUMP, sell +50% / -50% [Up] | 1568 | 1126 | -$24.93 | 1119 | -$44.93 | -$82.02 | -$51.10 | -$92.47 |
| JUMP, sell +50% / -50% [No] | 1562 | 1137 | -$9.98 | 1155 | -$10.63 | -$8.82 | -$3.65 | -$21.09 |
| JUMP, sell +50% / -50% [Both] | 2713 | 1992 | -$25.11 | 2043 | -$42.43 | -$66.07 | -$7.17 | -$97.08 |
| JUMP, hold to end [Up] | 1574 | 1230 | -$56.03 | 1124 | -$55.29 | -$164.55 | -$229.16 | -$247.56 |
| JUMP, hold to end [No] | 1571 | 1254 | -$4.22 | 1159 | +$0.12 | +$32.50 | +$38.42 | -$16.12 |
| JUMP, hold to end [Both] | 2725 | 2184 | -$51.81 | 2051 | -$52.60 | -$123.49 | -$137.10 | -$240.15 |
| JUMP any second, sell when bid beats model [Up] | 2921 | 1602 | -$48.07 | 2908 | -$110.73 | -$51.85 | -$114.17 | -$173.35 |
| JUMP any second, sell when bid beats model [No] | 2876 | 1327 | -$41.90 | 2858 | -$112.27 | -$41.02 | -$93.36 | -$92.11 |
| JUMP any second, sell when bid beats model [Both] | 4183 | 2289 | -$56.50 | 4167 | -$133.05 | -$49.51 | -$182.05 | -$189.96 |
| stream copy: lock at 92%+ | 3739 | 3463 | -$9.74 | 3714 | -$14.84 |  | -$38.88 | -$44.18 |
| stream copy: 92%+ or call at 1:00 | 4403 | 3931 | -$32.52 | 4358 | -$29.25 |  | -$92.97 | -$140.52 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 817 | 766 | +$3.24 | 652 | +$1.44 |  | +$0.04 | +$13.47 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 812 | 572 | +$0.58 | 648 | -$2.37 |  | -$3.35 | +$3.50 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 812 | 664 | +$2.94 | 648 | -$1.51 |  | +$9.33 | +$11.77 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 812 | 756 | +$1.34 | 648 | -$0.24 |  | -$12.95 | +$3.40 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 812 | 685 | +$7.65 | 648 | +$2.15 |  | +$26.72 | +$34.88 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 812 | 734 | +$6.88 | 648 | +$1.69 |  | +$17.26 | +$31.10 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 812 | 760 | +$2.70 | 648 | +$0.67 |  | -$3.98 | +$10.75 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 812 | 572 | +$0.55 | 648 | -$2.37 |  | -$3.51 | +$3.33 |
| SL 5m, 3 min left, fav 90-97c, no stop | 661 | 626 | +$12.22 | 583 | +$12.37 |  | +$50.07 | +$57.88 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 657 | 465 | +$5.30 | 581 | +$4.69 |  | +$14.46 | +$21.74 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 657 | 551 | +$11.53 | 581 | +$8.74 |  | +$35.68 | +$52.78 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 657 | 617 | +$10.66 | 581 | +$12.22 |  | +$43.87 | +$50.42 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 657 | 539 | +$11.09 | 581 | +$9.81 |  | +$38.07 | +$51.58 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 657 | 590 | +$11.69 | 581 | +$10.85 |  | +$37.74 | +$54.55 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 657 | 620 | +$11.54 | 581 | +$11.55 |  | +$45.21 | +$54.36 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 657 | 465 | +$5.30 | 581 | +$4.69 |  | +$14.46 | +$21.74 |
| SL 15m, 3 min left, fav 90-97c, no stop | 252 | 232 | -$3.03 | 218 | -$2.81 |  | -$20.02 | -$16.56 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 251 | 164 | -$1.47 | 218 | -$0.72 |  | -$5.82 | -$6.66 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 251 | 195 | -$2.01 | 218 | -$2.50 |  | -$7.99 | -$12.51 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 251 | 229 | -$0.93 | 218 | -$0.51 |  | -$9.15 | -$6.34 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 251 | 190 | -$4.78 | 218 | -$4.83 |  | -$22.46 | -$25.85 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 251 | 214 | -$2.53 | 218 | -$1.99 |  | -$11.43 | -$14.74 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 251 | 230 | -$1.81 | 218 | -$1.88 |  | -$14.85 | -$10.62 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 251 | 164 | -$1.47 | 218 | -$0.72 |  | -$5.82 | -$6.66 |
| SL 15m, 5 min left, fav 90-97c, no stop | 274 | 265 | +$9.72 | 250 | +$8.61 |  | +$40.88 | +$47.20 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 272 | 192 | +$3.21 | 248 | +$2.08 |  | +$8.61 | +$12.85 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 272 | 229 | +$5.04 | 248 | +$4.52 |  | +$16.68 | +$24.94 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 272 | 259 | +$8.44 | 248 | +$7.23 |  | +$32.09 | +$40.40 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 272 | 215 | +$2.75 | 248 | +$2.53 |  | +$5.06 | +$11.20 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 272 | 246 | +$6.78 | 248 | +$5.98 |  | +$22.95 | +$31.54 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 272 | 259 | +$8.53 | 248 | +$6.88 |  | +$32.50 | +$40.89 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 272 | 192 | +$3.21 | 248 | +$2.08 |  | +$8.61 | +$12.85 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 8631 | 4209 | -$739.32 |
| rest: favorite 70-90c | 4665 | 3311 | -$246.22 |
| rest: 3c under model | 8447 | 4024 | -$770.49 |
| rest: 15m at best bid | 2954 | 1476 | -$153.29 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 36288 | $175929.70 | -$13669.70 | 151190 | 101c |
| pair bot: bid and 2c under | 60476 | $299492.10 | -$22822.10 | 262060 | 103c |
| pair bot: tight balance | 29866 | $150775.30 | -$10835.30 | 132680 | 104c |
| pair bot: all window, no balancing | 189805 | $818803.50 | -$75963.50 | 720090 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 18 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m early exit, 4 min left, 85-95c, stop 30c | +$12.53 | 220 | +$6.77 | 186 | +$5.76 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$12.37 | 293 | +$7.41 | 290 | +$4.96 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$12.22 | 291 | +$7.21 | 290 | +$5.01 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$11.55 | 291 | +$6.90 | 290 | +$4.66 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$10.85 | 291 | +$4.69 | 290 | +$6.16 | holding up |
| 15m fade, 1 min left | +$9.85 | 41 | -$26.41 | 35 | +$36.26 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$9.81 | 291 | +$2.76 | 290 | +$7.05 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$8.74 | 291 | +$1.87 | 290 | +$6.87 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$8.61 | 124 | +$2.21 | 126 | +$6.41 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.23 | 123 | +$1.74 | 125 | +$5.49 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$6.88 | 123 | +$1.62 | 125 | +$5.27 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$5.98 | 123 | +$2.23 | 125 | +$3.75 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$4.69 | 291 | +$0.88 | 290 | +$3.82 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$4.69 | 291 | +$0.88 | 290 | +$3.82 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.52 | 123 | +$1.53 | 125 | +$2.99 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.59 | 39 | +$3.63 | 37 | -$0.04 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.53 | 123 | +$1.70 | 125 | +$0.83 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$2.15 | 337 | +$2.32 | 311 | -$0.17 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.08 | 123 | +$0.17 | 125 | +$1.92 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.08 | 123 | +$0.17 | 125 | +$1.92 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$1.69 | 337 | +$1.71 | 311 | -$0.01 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$1.44 | 338 | +$0.98 | 314 | +$0.46 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.67 | 337 | +$1.31 | 311 | -$0.65 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.41 | 34 | +$1.19 | 28 | -$0.79 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| JUMP, hold to end [No] | +$0.12 | 571 | +$0.26 | 588 | -$0.14 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$0.24 | 337 | +$0.55 | 311 | -$0.79 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$0.28 | 61 | +$0.60 | 66 | -$0.88 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.51 | 102 | -$0.21 | 116 | -$0.30 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.72 | 102 | -$0.50 | 116 | -$0.22 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.72 | 102 | -$0.50 | 116 | -$0.22 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.07 | 45 | -$0.81 | 36 | -$0.25 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$1.51 | 337 | +$0.45 | 311 | -$1.96 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.88 | 102 | -$1.42 | 116 | -$0.46 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.99 | 102 | -$1.99 | 116 | -$0.00 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$2.37 | 337 | +$1.54 | 311 | -$3.92 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$2.37 | 337 | +$1.54 | 311 | -$3.92 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.50 | 102 | -$0.97 | 116 | -$1.53 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.81 | 102 | -$2.41 | 116 | -$0.40 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$4.83 | 102 | -$1.43 | 116 | -$3.39 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$6.24 | 92 | -$2.97 | 96 | -$3.26 | losing |
| 5m underdog, 2 min left, 25-40c | -$7.75 | 109 | +$0.61 | 116 | -$8.36 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$10.63 | 569 | -$1.64 | 586 | -$8.99 | losing |
| stream copy: lock at 92%+ | -$14.84 | 1854 | -$22.70 | 1860 | +$7.87 | losing |
| JUMP, sell when bid beats model [No] | -$19.55 | 569 | -$5.02 | 586 | -$14.53 | losing |
| 15m momentum, 11 min left | -$22.89 | 466 | +$0.21 | 469 | -$23.10 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$23.45 | 94 | -$26.15 | 84 | +$2.70 | losing |
| stream copy: 92%+ or call at 1:00 | -$29.25 | 2173 | -$36.12 | 2185 | +$6.87 | losing |
| JUMP, sell when bid beats model [Up] | -$33.08 | 538 | -$28.75 | 581 | -$4.33 | losing |
| JUMP, sell when bid beats model [Both] | -$39.89 | 988 | -$22.97 | 1055 | -$16.92 | losing |
| JUMP, sell +50% / -50% [Both] | -$42.43 | 988 | -$21.18 | 1055 | -$21.25 | losing |
| JUMP, sell +50% / -50% [Up] | -$44.93 | 538 | -$30.23 | 581 | -$14.70 | losing |
| JUMP, hold to end [Both] | -$52.60 | 993 | -$22.26 | 1058 | -$30.33 | losing |
| JUMP, hold to end [Up] | -$55.29 | 542 | -$36.54 | 582 | -$18.74 | losing |
| JUMP any second, sell when bid beats model [Up] | -$110.73 | 1445 | -$90.42 | 1463 | -$20.30 | losing |
| JUMP any second, sell when bid beats model [No] | -$112.27 | 1450 | -$46.60 | 1408 | -$65.66 | losing |
| JUMP any second, sell when bid beats model [Both] | -$133.05 | 2074 | -$87.17 | 2093 | -$45.88 | losing |
| 5m buy the 15c dip, sell +10% | -$681.13 | 1721 | -$316.54 | 1739 | -$364.59 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 824 | 540 | +$28.28 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 614 | 407 | +$7.39 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 813 | 536 | +$26.68 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 606 | 407 | +$13.37 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 756 | 527 | +$50.11 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 568 | 400 | +$29.90 | -$14.90 | -$1.62 |
