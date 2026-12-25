# Paper results

Updated 2026-12-25 22:20 UTC. 4521 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 113 | 106 | +$2.05 | 94 | +$1.35 |  | +$9.51 | +$9.66 |
| 15m, 3 min left, 90-95c, BTC $50+ | 84 | 77 | -$0.51 | 66 | -$1.08 |  | +$1.61 | -$2.95 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 68 | 63 | +$3.19 | 49 | +$0.94 |  | +$12.01 | +$14.03 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 216 | 143 | -$5.14 | 142 | -$7.70 |  | -$23.53 | -$30.56 |
| 5m underdog, 2 min left, 25-40c | 273 | 85 | +$11.54 | 175 | -$0.96 |  | +$9.65 | +$38.37 |
| 5m volatility gap 3 sigma, 4 min left | 75 | 71 | +$4.38 | 57 | +$3.41 |  | +$21.96 | +$24.42 |
| 15m momentum, 11 min left | 860 | 527 | +$2.68 | 726 | -$13.76 |  | -$14.99 | -$26.41 |
| 15m fade, 1 min left | 80 | 33 | +$15.40 | 60 | +$14.44 |  | -$13.29 | -$44.18 |
| 15m BTC-only model, 2 min left, 12c edge | 188 | 48 | -$32.98 | 141 | -$51.43 |  | -$56.14 | -$73.53 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 414 | 367 | +$14.58 | 326 | +$9.28 |  | +$54.30 | +$70.96 |
| 5m buy the 15c dip, sell +10% | 3093 | 2236 | -$369.84 | 2646 | -$507.81 |  | -$1051.83 | -$1592.76 |
| JUMP, sell when bid beats model [Up] | 1181 | 810 | -$19.97 | 829 | -$21.24 | -$55.41 | -$70.15 | -$89.88 |
| JUMP, sell when bid beats model [No] | 1190 | 753 | +$3.38 | 868 | -$13.28 | +$20.63 | +$17.55 | +$34.14 |
| JUMP, sell when bid beats model [Both] | 2053 | 1372 | -$17.57 | 1530 | -$25.10 | -$37.10 | -$63.52 | -$77.27 |
| JUMP, sell +50% / -50% [Up] | 1181 | 848 | -$12.65 | 829 | -$27.23 | -$50.53 | -$13.46 | -$40.37 |
| JUMP, sell +50% / -50% [No] | 1190 | 879 | +$5.42 | 868 | -$4.53 | +$20.41 | +$45.74 | +$36.29 |
| JUMP, sell +50% / -50% [Both] | 2053 | 1516 | -$3.66 | 1530 | -$21.45 | -$31.07 | +$31.22 | -$9.57 |
| JUMP, hold to end [Up] | 1187 | 926 | -$40.94 | 834 | -$40.03 | -$122.79 | -$164.56 | -$185.38 |
| JUMP, hold to end [No] | 1198 | 965 | +$5.77 | 871 | +$2.85 | +$47.05 | +$60.86 | +$25.70 |
| JUMP, hold to end [Both] | 2064 | 1665 | -$21.71 | 1537 | -$32.70 | -$65.97 | -$36.51 | -$91.32 |
| JUMP any second, sell when bid beats model [Up] | 2229 | 1236 | -$26.56 | 2218 | -$71.78 | -$33.62 | -$80.71 | -$98.64 |
| JUMP any second, sell when bid beats model [No] | 2200 | 1023 | -$19.05 | 2186 | -$75.22 | -$5.84 | -$75.64 | -$50.22 |
| JUMP any second, sell when bid beats model [Both] | 3202 | 1766 | -$34.24 | 3189 | -$92.88 | -$21.52 | -$156.80 | -$149.28 |
| stream copy: lock at 92%+ | 2882 | 2663 | -$13.28 | 2864 | -$19.18 |  | -$51.53 | -$64.08 |
| stream copy: 92%+ or call at 1:00 | 3368 | 3013 | -$20.36 | 3337 | -$20.38 |  | -$54.45 | -$86.55 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 636 | 598 | +$4.17 | 506 | +$4.70 |  | +$5.25 | +$18.14 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 633 | 447 | +$1.24 | 503 | +$0.33 |  | -$4.70 | +$2.51 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 633 | 524 | +$4.09 | 503 | +$0.97 |  | +$10.38 | +$17.88 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 633 | 592 | +$3.48 | 503 | +$3.67 |  | +$0.47 | +$14.23 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 633 | 540 | +$7.27 | 503 | +$4.24 |  | +$22.18 | +$32.96 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 633 | 574 | +$6.48 | 503 | +$3.98 |  | +$18.09 | +$30.11 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 633 | 595 | +$4.50 | 503 | +$4.88 |  | +$6.57 | +$19.79 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 633 | 447 | +$1.20 | 503 | +$0.33 |  | -$4.86 | +$2.34 |
| SL 5m, 3 min left, fav 90-97c, no stop | 518 | 491 | +$9.71 | 454 | +$9.54 |  | +$44.00 | +$45.94 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 514 | 364 | +$3.71 | 452 | +$3.18 |  | +$9.99 | +$14.95 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 514 | 429 | +$7.94 | 452 | +$5.94 |  | +$23.14 | +$36.11 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 514 | 484 | +$8.71 | 452 | +$9.61 |  | +$40.94 | +$41.44 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 514 | 419 | +$7.40 | 452 | +$6.33 |  | +$23.92 | +$33.35 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 514 | 459 | +$8.17 | 452 | +$7.96 |  | +$24.19 | +$37.53 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 514 | 486 | +$9.47 | 452 | +$9.22 |  | +$41.96 | +$44.63 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 514 | 364 | +$3.71 | 452 | +$3.18 |  | +$9.99 | +$14.95 |
| SL 15m, 3 min left, fav 90-97c, no stop | 189 | 176 | -$0.34 | 162 | -$0.52 |  | -$6.21 | -$2.45 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 189 | 132 | +$0.97 | 162 | +$1.19 |  | +$0.30 | +$1.82 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 189 | 153 | +$0.47 | 162 | -$0.10 |  | +$1.66 | +$0.84 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 189 | 175 | +$1.68 | 162 | +$1.63 |  | +$3.57 | +$7.45 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 189 | 149 | -$0.84 | 162 | -$1.27 |  | -$7.51 | -$6.89 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 189 | 164 | -$0.64 | 162 | -$0.69 |  | -$3.69 | -$4.27 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 189 | 175 | +$0.61 | 162 | +$0.13 |  | -$1.79 | +$2.18 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 189 | 132 | +$0.97 | 162 | +$1.19 |  | +$0.30 | +$1.82 |
| SL 15m, 5 min left, fav 90-97c, no stop | 215 | 206 | +$5.43 | 195 | +$4.64 |  | +$20.24 | +$25.80 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 213 | 149 | +$2.22 | 193 | +$0.75 |  | +$5.89 | +$8.56 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 213 | 176 | +$2.64 | 193 | +$1.85 |  | +$6.89 | +$13.27 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 213 | 200 | +$4.14 | 193 | +$3.26 |  | +$11.46 | +$19.00 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 213 | 168 | +$1.82 | 193 | +$1.32 |  | +$1.85 | +$7.05 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 213 | 190 | +$3.62 | 193 | +$2.71 |  | +$9.87 | +$16.07 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 213 | 200 | +$4.24 | 193 | +$2.91 |  | +$11.87 | +$19.49 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 213 | 149 | +$2.22 | 193 | +$0.75 |  | +$5.89 | +$8.56 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 6595 | 3211 | -$571.28 |
| rest: favorite 70-90c | 3578 | 2543 | -$181.88 |
| rest: 3c under model | 6450 | 3065 | -$590.59 |
| rest: 15m at best bid | 2262 | 1130 | -$112.44 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 27881 | $135084.50 | -$10364.50 | 116410 | 101c |
| pair bot: bid and 2c under | 46481 | $229912.20 | -$17452.20 | 201510 | 102c |
| pair bot: tight balance | 22898 | $115548.30 | -$8328.30 | 101760 | 104c |
| pair bot: all window, no balancing | 145855 | $629406.00 | -$56896.00 | 554770 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 24 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 15m fade, 1 min left | +$14.44 | 32 | -$21.88 | 28 | +$36.32 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$9.61 | 249 | +$6.91 | 203 | +$2.70 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$9.54 | 250 | +$7.28 | 204 | +$2.26 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$9.28 | 182 | +$6.36 | 144 | +$2.92 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$9.22 | 249 | +$6.72 | 203 | +$2.51 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$7.96 | 249 | +$3.43 | 203 | +$4.54 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$6.33 | 249 | +$2.28 | 203 | +$4.05 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$5.94 | 249 | +$2.29 | 203 | +$3.65 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.88 | 250 | +$2.72 | 253 | +$2.16 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$4.70 | 251 | +$2.40 | 255 | +$2.29 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$4.64 | 98 | +$0.57 | 97 | +$4.07 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.24 | 250 | +$4.24 | 253 | -$0.01 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.98 | 250 | +$3.35 | 253 | +$0.63 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$3.67 | 250 | +$2.68 | 253 | +$0.98 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.41 | 29 | +$2.11 | 28 | +$1.30 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$3.26 | 97 | +$0.11 | 96 | +$3.15 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.18 | 249 | +$0.76 | 203 | +$2.42 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.18 | 249 | +$0.76 | 203 | +$2.42 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.91 | 97 | -$0.02 | 96 | +$2.93 | watch: only one half is positive |
| JUMP, hold to end [No] | +$2.85 | 427 | -$4.05 | 444 | +$6.90 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.71 | 97 | +$1.43 | 96 | +$1.28 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.85 | 97 | +$0.73 | 96 | +$1.12 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.63 | 74 | -$0.68 | 88 | +$2.31 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.35 | 44 | +$1.46 | 50 | -$0.11 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.32 | 97 | +$0.82 | 96 | +$0.49 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.19 | 74 | +$0.78 | 88 | +$0.41 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$1.19 | 74 | +$0.78 | 88 | +$0.41 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.97 | 250 | +$1.30 | 253 | -$0.33 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.94 | 30 | +$0.54 | 19 | +$0.40 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.75 | 97 | +$0.36 | 96 | +$0.38 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.75 | 97 | +$0.36 | 96 | +$0.38 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.33 | 250 | +$1.60 | 253 | -$1.27 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.33 | 250 | +$1.60 | 253 | -$1.27 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.13 | 74 | -$0.99 | 88 | +$1.12 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.10 | 74 | -$0.36 | 88 | +$0.26 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.52 | 74 | -$1.24 | 88 | +$0.72 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.69 | 74 | -$0.85 | 88 | +$0.15 | losing |
| 5m underdog, 2 min left, 25-40c | -$0.96 | 82 | +$10.03 | 93 | -$10.99 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.08 | 36 | +$0.74 | 30 | -$1.82 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.27 | 74 | -$0.82 | 88 | -$0.45 | losing |
| JUMP, sell +50% / -50% [No] | -$4.53 | 426 | -$6.98 | 442 | +$2.45 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$7.70 | 65 | -$2.24 | 77 | -$5.46 | losing |
| near close underdog 5m | -$8.53 | 4 | -$4.27 | 4 | -$4.26 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$13.28 | 426 | -$6.57 | 442 | -$6.71 | losing |
| 15m momentum, 11 min left | -$13.76 | 364 | -$8.39 | 362 | -$5.37 | losing |
| stream copy: lock at 92%+ | -$19.18 | 1443 | -$15.06 | 1421 | -$4.13 | losing |
| stream copy: 92%+ or call at 1:00 | -$20.38 | 1668 | -$16.88 | 1669 | -$3.49 | losing |
| JUMP, sell when bid beats model [Up] | -$21.24 | 421 | -$27.95 | 408 | +$6.71 | losing |
| JUMP, sell +50% / -50% [Both] | -$21.45 | 752 | -$25.16 | 778 | +$3.71 | losing |
| JUMP, sell when bid beats model [Both] | -$25.10 | 752 | -$26.59 | 778 | +$1.50 | losing |
| JUMP, sell +50% / -50% [Up] | -$27.23 | 421 | -$25.74 | 408 | -$1.49 | losing |
| JUMP, hold to end [Both] | -$32.70 | 754 | -$27.63 | 783 | -$5.07 | losing |
| JUMP, hold to end [Up] | -$40.03 | 422 | -$35.58 | 412 | -$4.45 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$51.43 | 65 | -$21.50 | 76 | -$29.93 | losing |
| JUMP any second, sell when bid beats model [Up] | -$71.78 | 1128 | -$63.12 | 1090 | -$8.66 | losing |
| JUMP any second, sell when bid beats model [No] | -$75.22 | 1102 | -$27.45 | 1084 | -$47.77 | losing |
| JUMP any second, sell when bid beats model [Both] | -$92.88 | 1592 | -$59.11 | 1597 | -$33.76 | losing |
| 5m buy the 15c dip, sell +10% | -$507.81 | 1312 | -$242.17 | 1334 | -$265.65 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 666 | 439 | +$29.68 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 491 | 326 | +$10.19 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 656 | 436 | +$29.35 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 483 | 326 | +$16.18 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 614 | 429 | +$46.13 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 455 | 321 | +$30.72 | -$14.90 | -$1.62 |
