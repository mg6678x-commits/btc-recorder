# Paper results

Updated 2026-12-24 22:11 UTC. 4135 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 102 | 96 | +$2.18 | 85 | +$1.69 |  | +$11.03 | +$10.37 |
| 15m, 3 min left, 90-95c, BTC $50+ | 76 | 70 | -$0.14 | 60 | -$0.50 |  | +$4.35 | -$1.01 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 65 | 60 | +$2.77 | 47 | +$0.70 |  | +$9.87 | +$11.90 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 197 | 132 | -$1.87 | 130 | -$4.48 |  | -$12.40 | -$13.35 |
| 5m underdog, 2 min left, 25-40c | 243 | 73 | +$2.07 | 154 | -$9.89 |  | -$5.06 | +$23.58 |
| 5m volatility gap 3 sigma, 4 min left | 72 | 69 | +$5.22 | 54 | +$4.22 |  | +$26.12 | +$28.58 |
| 15m momentum, 11 min left | 784 | 482 | +$7.85 | 660 | -$10.52 |  | -$6.68 | -$7.49 |
| 15m fade, 1 min left | 76 | 32 | -$30.52 | 56 | -$31.31 |  | -$58.19 | -$88.07 |
| 15m BTC-only model, 2 min left, 12c edge | 174 | 43 | -$42.36 | 132 | -$44.94 |  | -$62.91 | -$80.30 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 385 | 341 | +$13.48 | 302 | +$7.91 |  | +$46.26 | +$65.46 |
| 5m buy the 15c dip, sell +10% | 2826 | 2045 | -$329.68 | 2419 | -$448.64 |  | -$925.99 | -$1415.58 |
| JUMP, sell when bid beats model [Up] | 1087 | 745 | -$20.69 | 759 | -$20.71 | -$59.62 | -$70.92 | -$92.68 |
| JUMP, sell when bid beats model [No] | 1088 | 683 | +$0.47 | 788 | -$16.23 | +$13.06 | +$11.70 | +$15.23 |
| JUMP, sell when bid beats model [Both] | 1880 | 1255 | -$18.97 | 1392 | -$26.69 | -$40.98 | -$70.06 | -$82.37 |
| JUMP, sell +50% / -50% [Up] | 1087 | 780 | -$11.66 | 759 | -$25.51 | -$55.46 | -$14.79 | -$39.00 |
| JUMP, sell +50% / -50% [No] | 1088 | 799 | +$1.50 | 788 | -$9.16 | +$11.99 | +$24.83 | +$12.99 |
| JUMP, sell +50% / -50% [Both] | 1880 | 1386 | -$5.29 | 1392 | -$24.97 | -$39.50 | +$28.74 | -$14.62 |
| JUMP, hold to end [Up] | 1093 | 853 | -$38.91 | 764 | -$34.88 | -$125.47 | -$167.99 | -$182.59 |
| JUMP, hold to end [No] | 1094 | 878 | +$1.82 | 791 | -$1.83 | +$32.09 | +$34.73 | +$3.89 |
| JUMP, hold to end [Both] | 1889 | 1525 | -$20.27 | 1399 | -$28.86 | -$69.17 | -$35.61 | -$83.75 |
| JUMP any second, sell when bid beats model [Up] | 2045 | 1130 | -$26.28 | 2036 | -$65.95 | -$38.28 | -$83.99 | -$96.35 |
| JUMP any second, sell when bid beats model [No] | 2008 | 919 | -$30.44 | 1996 | -$81.72 | -$23.37 | -$81.93 | -$91.41 |
| JUMP any second, sell when bid beats model [Both] | 2923 | 1599 | -$41.19 | 2912 | -$91.37 | -$37.40 | -$153.16 | -$159.01 |
| stream copy: lock at 92%+ | 2638 | 2436 | -$14.29 | 2622 | -$19.65 |  | -$44.42 | -$67.73 |
| stream copy: 92%+ or call at 1:00 | 3079 | 2749 | -$27.06 | 3051 | -$27.89 |  | -$69.14 | -$117.78 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 588 | 551 | +$1.55 | 468 | +$2.41 |  | -$7.21 | +$5.09 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 586 | 418 | +$1.87 | 466 | +$1.67 |  | -$3.60 | +$4.60 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 586 | 487 | +$3.99 | 466 | +$1.82 |  | +$8.87 | +$16.72 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 586 | 546 | +$0.91 | 466 | +$1.46 |  | -$11.76 | +$1.44 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 586 | 503 | +$6.87 | 466 | +$4.19 |  | +$19.60 | +$30.56 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 586 | 530 | +$4.43 | 466 | +$2.71 |  | +$7.58 | +$19.74 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 586 | 549 | +$1.93 | 466 | +$2.67 |  | -$5.66 | +$7.00 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 586 | 418 | +$1.84 | 466 | +$1.67 |  | -$3.77 | +$4.43 |
| SL 5m, 3 min left, fav 90-97c, no stop | 477 | 455 | +$12.33 | 416 | +$12.31 |  | +$55.03 | +$59.37 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 473 | 336 | +$3.52 | 414 | +$3.30 |  | +$9.30 | +$14.34 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 473 | 396 | +$7.83 | 414 | +$6.60 |  | +$21.68 | +$35.20 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 473 | 448 | +$11.32 | 414 | +$12.38 |  | +$51.97 | +$54.86 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 473 | 387 | +$7.78 | 414 | +$7.19 |  | +$25.07 | +$35.10 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 473 | 425 | +$9.38 | 414 | +$10.21 |  | +$29.24 | +$42.90 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 473 | 450 | +$12.08 | 414 | +$11.99 |  | +$52.99 | +$58.05 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 473 | 336 | +$3.52 | 414 | +$3.30 |  | +$9.30 | +$14.34 |
| SL 15m, 3 min left, fav 90-97c, no stop | 173 | 161 | -$0.51 | 148 | -$0.57 |  | -$6.15 | -$3.20 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 173 | 121 | +$0.95 | 148 | +$1.19 |  | +$1.18 | +$2.11 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 173 | 140 | +$0.23 | 148 | -$0.15 |  | +$1.80 | +$0.11 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 173 | 161 | +$1.87 | 148 | +$1.69 |  | +$5.43 | +$8.61 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 173 | 137 | -$0.53 | 148 | -$0.67 |  | -$5.59 | -$4.93 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 173 | 150 | -$1.08 | 148 | -$1.10 |  | -$4.58 | -$6.31 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 173 | 161 | +$0.58 | 148 | +$0.42 |  | -$0.72 | +$2.23 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 173 | 121 | +$0.95 | 148 | +$1.19 |  | +$1.18 | +$2.11 |
| SL 15m, 5 min left, fav 90-97c, no stop | 192 | 184 | +$5.05 | 175 | +$4.51 |  | +$18.33 | +$23.89 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 191 | 135 | +$2.42 | 174 | +$1.20 |  | +$6.94 | +$9.92 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 191 | 160 | +$3.13 | 174 | +$2.47 |  | +$9.31 | +$15.85 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 191 | 180 | +$4.52 | 174 | +$3.86 |  | +$14.15 | +$20.96 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 191 | 153 | +$2.65 | 174 | +$2.50 |  | +$5.81 | +$11.50 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 191 | 172 | +$4.25 | 174 | +$3.73 |  | +$13.27 | +$19.44 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 191 | 180 | +$4.38 | 174 | +$3.39 |  | +$13.36 | +$20.25 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 191 | 135 | +$2.42 | 174 | +$1.20 |  | +$6.94 | +$9.92 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 6028 | 2933 | -$536.91 |
| rest: favorite 70-90c | 3279 | 2324 | -$177.96 |
| rest: 3c under model | 5891 | 2795 | -$551.58 |
| rest: 15m at best bid | 2068 | 1033 | -$100.18 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 25517 | $123627.00 | -$9607.00 | 106430 | 101c |
| pair bot: bid and 2c under | 42445 | $209924.80 | -$16184.80 | 183760 | 102c |
| pair bot: tight balance | 20917 | $105538.70 | -$7688.70 | 92870 | 104c |
| pair bot: all window, no balancing | 133421 | $575833.00 | -$52793.00 | 507380 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 22 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$12.38 | 230 | +$5.45 | 184 | +$6.93 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$12.31 | 231 | +$5.82 | 185 | +$6.49 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$11.99 | 230 | +$5.26 | 184 | +$6.73 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$10.21 | 230 | +$1.97 | 184 | +$8.24 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$7.91 | 172 | +$6.71 | 130 | +$1.20 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$7.19 | 230 | +$1.37 | 184 | +$5.82 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$6.60 | 230 | +$1.45 | 184 | +$5.15 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$4.51 | 87 | -$0.26 | 88 | +$4.77 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$4.22 | 28 | +$2.07 | 26 | +$2.15 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.19 | 227 | +$3.59 | 239 | +$0.59 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$3.86 | 86 | -$0.72 | 88 | +$4.59 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$3.73 | 86 | +$0.60 | 88 | +$3.14 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.39 | 86 | -$0.85 | 88 | +$4.24 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.30 | 230 | +$0.21 | 184 | +$3.09 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.30 | 230 | +$0.21 | 184 | +$3.09 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.71 | 227 | +$3.50 | 239 | -$0.79 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.67 | 227 | +$1.00 | 239 | +$1.66 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.50 | 86 | +$0.20 | 88 | +$2.30 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$2.47 | 86 | -$0.10 | 88 | +$2.58 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$2.41 | 228 | +$0.69 | 240 | +$1.71 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.82 | 227 | +$1.33 | 239 | +$0.49 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.69 | 65 | -$0.08 | 83 | +$1.77 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.69 | 40 | +$2.25 | 45 | -$0.57 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.67 | 227 | +$1.31 | 239 | +$0.37 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.67 | 227 | +$1.31 | 239 | +$0.37 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$1.46 | 227 | +$1.28 | 239 | +$0.18 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$1.20 | 86 | -$0.07 | 88 | +$1.27 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$1.20 | 86 | -$0.07 | 88 | +$1.27 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.19 | 65 | +$0.54 | 83 | +$0.65 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$1.19 | 65 | +$0.54 | 83 | +$0.65 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.70 | 30 | +$0.54 | 17 | +$0.16 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.42 | 65 | -$0.39 | 83 | +$0.81 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.15 | 65 | -$0.24 | 83 | +$0.09 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.50 | 34 | +$1.67 | 26 | -$2.17 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.57 | 65 | -$0.64 | 83 | +$0.08 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.67 | 65 | -$0.63 | 83 | -$0.04 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.10 | 65 | -$0.50 | 83 | -$0.60 | losing |
| JUMP, hold to end [No] | -$1.83 | 388 | -$0.67 | 403 | -$1.16 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.48 | 65 | -$2.24 | 65 | -$2.24 | losing |
| near close underdog 5m | -$8.53 | 4 | -$4.27 | 4 | -$4.26 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$9.16 | 387 | -$5.40 | 401 | -$3.76 | losing |
| 5m underdog, 2 min left, 25-40c | -$9.89 | 77 | +$2.69 | 77 | -$12.58 | losing |
| 15m momentum, 11 min left | -$10.52 | 332 | -$13.56 | 328 | +$3.04 | losing |
| JUMP, sell when bid beats model [No] | -$16.23 | 387 | -$0.49 | 401 | -$15.75 | losing |
| stream copy: lock at 92%+ | -$19.65 | 1333 | -$11.20 | 1289 | -$8.45 | losing |
| JUMP, sell when bid beats model [Up] | -$20.71 | 372 | -$26.29 | 387 | +$5.58 | losing |
| JUMP, sell +50% / -50% [Both] | -$24.97 | 675 | -$24.72 | 717 | -$0.25 | losing |
| JUMP, sell +50% / -50% [Up] | -$25.51 | 372 | -$27.55 | 387 | +$2.03 | losing |
| JUMP, sell when bid beats model [Both] | -$26.69 | 675 | -$20.35 | 717 | -$6.34 | losing |
| stream copy: 92%+ or call at 1:00 | -$27.89 | 1531 | -$9.54 | 1520 | -$18.35 | losing |
| JUMP, hold to end [Both] | -$28.86 | 676 | -$23.87 | 723 | -$4.99 | losing |
| 15m fade, 1 min left | -$31.31 | 29 | -$21.35 | 27 | -$9.96 | losing |
| JUMP, hold to end [Up] | -$34.88 | 372 | -$33.30 | 392 | -$1.58 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$44.94 | 61 | -$17.34 | 71 | -$27.61 | losing |
| JUMP any second, sell when bid beats model [Up] | -$65.95 | 1026 | -$52.13 | 1010 | -$13.82 | losing |
| JUMP any second, sell when bid beats model [No] | -$81.72 | 1012 | -$18.01 | 984 | -$63.71 | losing |
| JUMP any second, sell when bid beats model [Both] | -$91.37 | 1458 | -$47.82 | 1454 | -$43.55 | losing |
| 5m buy the 15c dip, sell +10% | -$448.64 | 1198 | -$220.03 | 1221 | -$228.61 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 607 | 401 | +$19.11 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 446 | 296 | -$0.11 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 597 | 398 | +$18.78 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 438 | 296 | +$5.88 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 559 | 393 | +$37.34 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 412 | 291 | +$18.33 | -$14.90 | -$1.62 |
