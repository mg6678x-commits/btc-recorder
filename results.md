# Paper results

Updated 2026-12-29 10:48 UTC. 5873 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 149 | 137 | -$0.31 | 127 | -$0.28 |  | +$0.55 | -$1.76 |
| 15m, 3 min left, 90-95c, BTC $50+ | 99 | 91 | -$0.47 | 81 | -$1.07 |  | +$1.12 | -$2.79 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 83 | 76 | +$2.87 | 62 | +$0.41 |  | +$9.01 | +$12.30 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 282 | 191 | +$0.33 | 188 | -$6.24 |  | +$11.86 | +$4.92 |
| 5m underdog, 2 min left, 25-40c | 342 | 105 | +$4.22 | 224 | -$6.70 |  | -$11.32 | +$15.82 |
| 5m volatility gap 3 sigma, 4 min left | 98 | 92 | +$5.30 | 76 | +$3.59 |  | +$27.45 | +$28.72 |
| 15m momentum, 11 min left | 1102 | 673 | -$0.23 | 931 | -$24.62 |  | -$23.18 | -$50.30 |
| 15m fade, 1 min left | 103 | 42 | +$6.69 | 76 | +$9.85 |  | -$30.09 | -$60.86 |
| 15m BTC-only model, 2 min left, 12c edge | 243 | 67 | +$16.33 | 177 | -$22.39 |  | +$34.18 | +$25.74 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 507 | 451 | +$19.05 | 405 | +$12.44 |  | +$74.93 | +$93.51 |
| 5m buy the 15c dip, sell +10% | 4028 | 2925 | -$446.81 | 3443 | -$676.60 |  | -$1276.81 | -$1932.86 |
| JUMP, sell when bid beats model [Up] | 1557 | 1073 | -$26.40 | 1110 | -$32.56 | -$77.16 | -$97.25 | -$119.86 |
| JUMP, sell when bid beats model [No] | 1555 | 980 | -$2.31 | 1148 | -$17.70 | +$11.33 | -$0.06 | +$10.92 |
| JUMP, sell when bid beats model [Both] | 2699 | 1809 | -$25.73 | 2030 | -$38.73 | -$53.22 | -$70.21 | -$100.92 |
| JUMP, sell +50% / -50% [Up] | 1557 | 1119 | -$23.98 | 1110 | -$44.38 | -$78.54 | -$49.45 | -$90.82 |
| JUMP, sell +50% / -50% [No] | 1555 | 1135 | -$6.98 | 1148 | -$7.90 | -$3.63 | +$1.56 | -$10.25 |
| JUMP, sell +50% / -50% [Both] | 2699 | 1984 | -$22.89 | 2030 | -$40.16 | -$63.19 | -$2.65 | -$89.17 |
| JUMP, hold to end [Up] | 1563 | 1221 | -$55.32 | 1115 | -$55.57 | -$163.04 | -$224.76 | -$244.26 |
| JUMP, hold to end [No] | 1564 | 1249 | -$3.66 | 1152 | +$0.51 | +$30.20 | +$44.29 | -$12.51 |
| JUMP, hold to end [Both] | 2711 | 2174 | -$49.79 | 2038 | -$52.33 | -$121.88 | -$128.94 | -$229.53 |
| JUMP any second, sell when bid beats model [Up] | 2903 | 1595 | -$46.49 | 2890 | -$108.19 | -$49.61 | -$111.15 | -$171.97 |
| JUMP any second, sell when bid beats model [No] | 2859 | 1324 | -$38.51 | 2841 | -$108.52 | -$37.24 | -$89.52 | -$88.28 |
| JUMP any second, sell when bid beats model [Both] | 4160 | 2281 | -$53.80 | 4144 | -$129.92 | -$45.99 | -$178.57 | -$185.66 |
| stream copy: lock at 92%+ | 3719 | 3444 | -$10.13 | 3695 | -$14.99 |  | -$40.13 | -$46.04 |
| stream copy: 92%+ or call at 1:00 | 4379 | 3910 | -$32.72 | 4335 | -$29.62 |  | -$87.82 | -$141.23 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 815 | 764 | +$3.04 | 650 | +$1.23 |  | -$0.94 | +$12.49 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 810 | 571 | +$0.72 | 646 | -$2.25 |  | -$2.94 | +$4.33 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 810 | 663 | +$3.08 | 646 | -$1.39 |  | +$9.74 | +$12.61 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 810 | 755 | +$1.79 | 646 | -$0.36 |  | -$10.24 | +$5.74 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 810 | 684 | +$7.74 | 646 | +$2.23 |  | +$27.65 | +$35.44 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 810 | 733 | +$7.34 | 646 | +$2.17 |  | +$20.03 | +$33.50 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 810 | 758 | +$2.51 | 646 | +$0.46 |  | -$4.96 | +$9.77 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 810 | 571 | +$0.69 | 646 | -$2.25 |  | -$3.10 | +$4.17 |
| SL 5m, 3 min left, fav 90-97c, no stop | 658 | 624 | +$13.12 | 580 | +$13.27 |  | +$54.56 | +$62.37 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 654 | 463 | +$5.32 | 578 | +$4.70 |  | +$14.70 | +$21.84 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 654 | 549 | +$11.76 | 578 | +$8.87 |  | +$36.81 | +$53.91 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 654 | 615 | +$11.46 | 578 | +$12.97 |  | +$47.83 | +$54.38 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 654 | 537 | +$11.33 | 578 | +$10.06 |  | +$39.26 | +$52.77 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 654 | 588 | +$11.92 | 578 | +$11.13 |  | +$38.87 | +$55.68 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 654 | 618 | +$12.44 | 578 | +$12.46 |  | +$49.70 | +$58.85 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 654 | 463 | +$5.32 | 578 | +$4.70 |  | +$14.70 | +$21.84 |
| SL 15m, 3 min left, fav 90-97c, no stop | 251 | 231 | -$3.15 | 218 | -$2.81 |  | -$20.50 | -$17.16 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 250 | 164 | -$1.33 | 218 | -$0.72 |  | -$5.68 | -$6.37 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 250 | 195 | -$1.75 | 218 | -$2.50 |  | -$6.92 | -$11.18 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 250 | 228 | -$1.05 | 218 | -$0.51 |  | -$9.64 | -$6.94 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 250 | 190 | -$4.37 | 218 | -$4.83 |  | -$20.81 | -$23.79 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 250 | 213 | -$2.65 | 218 | -$1.99 |  | -$11.92 | -$15.35 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 250 | 229 | -$1.94 | 218 | -$1.88 |  | -$15.33 | -$11.22 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 250 | 164 | -$1.33 | 218 | -$0.72 |  | -$5.68 | -$6.37 |
| SL 15m, 5 min left, fav 90-97c, no stop | 273 | 264 | +$9.65 | 249 | +$8.52 |  | +$40.51 | +$46.83 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 271 | 192 | +$3.32 | 247 | +$2.14 |  | +$9.05 | +$13.30 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 271 | 229 | +$5.27 | 247 | +$4.81 |  | +$17.83 | +$26.10 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 271 | 258 | +$8.36 | 247 | +$7.14 |  | +$31.72 | +$40.03 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 271 | 215 | +$3.13 | 247 | +$2.94 |  | +$6.98 | +$13.12 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 271 | 245 | +$6.70 | 247 | +$5.89 |  | +$22.58 | +$31.18 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 271 | 258 | +$8.46 | 247 | +$6.79 |  | +$32.13 | +$40.52 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 271 | 192 | +$3.32 | 247 | +$2.14 |  | +$9.05 | +$13.30 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 8583 | 4185 | -$737.44 |
| rest: favorite 70-90c | 4635 | 3293 | -$239.79 |
| rest: 3c under model | 8400 | 4001 | -$768.50 |
| rest: 15m at best bid | 2938 | 1468 | -$153.19 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 36071 | $174897.10 | -$13597.10 | 150280 | 101c |
| pair bot: bid and 2c under | 60082 | $297561.30 | -$22701.30 | 260330 | 103c |
| pair bot: tight balance | 29673 | $149815.60 | -$10785.60 | 131810 | 104c |
| pair bot: all window, no balancing | 188664 | $813696.80 | -$75636.80 | 715620 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 17 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$13.27 | 292 | +$7.29 | 288 | +$5.98 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$12.97 | 290 | +$7.10 | 288 | +$5.87 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$12.46 | 290 | +$6.78 | 288 | +$5.68 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$12.44 | 220 | +$6.77 | 185 | +$5.67 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$11.13 | 290 | +$4.57 | 288 | +$6.55 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$10.06 | 290 | +$2.64 | 288 | +$7.42 | holding up |
| 15m fade, 1 min left | +$9.85 | 41 | -$26.41 | 35 | +$36.26 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$8.87 | 290 | +$1.75 | 288 | +$7.12 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$8.52 | 124 | +$2.21 | 125 | +$6.32 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.14 | 123 | +$1.74 | 124 | +$5.40 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$6.79 | 123 | +$1.62 | 124 | +$5.17 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$5.89 | 123 | +$2.23 | 124 | +$3.66 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.81 | 123 | +$1.53 | 124 | +$3.28 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$4.70 | 290 | +$0.76 | 288 | +$3.94 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$4.70 | 290 | +$0.76 | 288 | +$3.94 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.59 | 39 | +$3.63 | 37 | -$0.04 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.94 | 123 | +$1.70 | 124 | +$1.24 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$2.23 | 335 | +$3.10 | 311 | -$0.87 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.17 | 335 | +$2.49 | 311 | -$0.32 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.14 | 123 | +$0.17 | 124 | +$1.97 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.14 | 123 | +$0.17 | 124 | +$1.97 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$1.23 | 336 | +$1.94 | 314 | -$0.70 | watch: only one half is positive |
| JUMP, hold to end [No] | +$0.51 | 567 | -$0.10 | 585 | +$0.61 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.46 | 335 | +$2.27 | 311 | -$1.81 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.41 | 34 | +$1.19 | 28 | -$0.79 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| 15m, 3 min left, 90-95c, BTC $30+ | -$0.28 | 61 | +$0.60 | 66 | -$0.88 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$0.36 | 335 | +$1.50 | 311 | -$1.87 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.51 | 102 | -$0.21 | 116 | -$0.30 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.72 | 102 | -$0.50 | 116 | -$0.22 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.72 | 102 | -$0.50 | 116 | -$0.22 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.07 | 45 | -$0.81 | 36 | -$0.25 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$1.39 | 335 | +$0.77 | 311 | -$2.16 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.88 | 102 | -$1.42 | 116 | -$0.46 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.99 | 102 | -$1.99 | 116 | -$0.00 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$2.25 | 335 | +$1.57 | 311 | -$3.81 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$2.25 | 335 | +$1.57 | 311 | -$3.81 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.50 | 102 | -$0.97 | 116 | -$1.53 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.81 | 102 | -$2.41 | 116 | -$0.40 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$4.83 | 102 | -$1.43 | 116 | -$3.39 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$6.24 | 92 | -$2.97 | 96 | -$3.26 | losing |
| 5m underdog, 2 min left, 25-40c | -$6.70 | 107 | -$1.13 | 117 | -$5.57 | losing |
| JUMP, sell +50% / -50% [No] | -$7.90 | 565 | -$2.01 | 583 | -$5.89 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| stream copy: lock at 92%+ | -$14.99 | 1846 | -$22.22 | 1849 | +$7.23 | losing |
| JUMP, sell when bid beats model [No] | -$17.70 | 565 | -$5.39 | 583 | -$12.30 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$22.39 | 94 | -$26.15 | 83 | +$3.76 | losing |
| 15m momentum, 11 min left | -$24.62 | 464 | -$1.37 | 467 | -$23.25 | losing |
| stream copy: 92%+ or call at 1:00 | -$29.62 | 2161 | -$35.80 | 2174 | +$6.18 | losing |
| JUMP, sell when bid beats model [Up] | -$32.56 | 536 | -$28.42 | 574 | -$4.14 | losing |
| JUMP, sell when bid beats model [Both] | -$38.73 | 982 | -$23.01 | 1048 | -$15.71 | losing |
| JUMP, sell +50% / -50% [Both] | -$40.16 | 982 | -$21.22 | 1048 | -$18.93 | losing |
| JUMP, sell +50% / -50% [Up] | -$44.38 | 536 | -$29.90 | 574 | -$14.48 | losing |
| JUMP, hold to end [Both] | -$52.33 | 987 | -$21.72 | 1051 | -$30.61 | losing |
| JUMP, hold to end [Up] | -$55.57 | 540 | -$35.64 | 575 | -$19.94 | losing |
| JUMP any second, sell when bid beats model [Up] | -$108.19 | 1437 | -$88.35 | 1453 | -$19.84 | losing |
| JUMP any second, sell when bid beats model [No] | -$108.52 | 1440 | -$44.45 | 1401 | -$64.07 | losing |
| JUMP any second, sell when bid beats model [Both] | -$129.92 | 2063 | -$84.39 | 2081 | -$45.54 | losing |
| 5m buy the 15c dip, sell +10% | -$676.60 | 1711 | -$312.49 | 1732 | -$364.11 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 821 | 538 | +$27.53 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 612 | 406 | +$8.34 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 810 | 534 | +$25.93 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 604 | 406 | +$14.33 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 754 | 525 | +$48.35 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 567 | 399 | +$29.81 | -$14.90 | -$1.62 |
