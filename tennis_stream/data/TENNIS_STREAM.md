# New tennis model on the live price stream (paper, no orders)

Since 2027-01-01T21:26:13+00:00. $1 a bet, full fee, Polymarket US prices. Same model and rule as the locked version.

## Any time

6 signals: 2 finished, 4 still playing.

| Bet arrives after | Bought | Got away | Won | Avg price | Profit | Return | Range |
|---|---|---|---|---|---|---|---|
| 0.2 s | 6 | 0 | 100% of 2 | 0.74 | +0.74 | +37.0% | too few days yet |
| 1 s | 6 | 0 | 100% of 2 | 0.74 | +0.74 | +37.0% | too few days yet |
| 5 s | 6 | 0 | 100% of 2 | 0.74 | +0.74 | +37.0% | too few days yet |
| 60 s | 3 | 3 | - | - | - | - | - |

## Only when a game just ended

1 signals: 0 finished, 1 still playing.

| Bet arrives after | Bought | Got away | Won | Avg price | Profit | Return | Range |
|---|---|---|---|---|---|---|---|
| 0.2 s | 1 | 0 | - | - | - | - | - |
| 1 s | 1 | 0 | - | - | - | - | - |
| 5 s | 0 | 1 | - | - | - | - | - |
| 60 s | 0 | 1 | - | - | - | - | - |

## Any time, without W15, W35 and set 3

6 signals: 2 finished, 4 still playing.

| Bet arrives after | Bought | Got away | Won | Avg price | Profit | Return | Range |
|---|---|---|---|---|---|---|---|
| 0.2 s | 6 | 0 | 100% of 2 | 0.74 | +0.74 | +37.0% | too few days yet |
| 1 s | 6 | 0 | 100% of 2 | 0.74 | +0.74 | +37.0% | too few days yet |
| 5 s | 6 | 0 | 100% of 2 | 0.74 | +0.74 | +37.0% | too few days yet |
| 60 s | 3 | 3 | - | - | - | - | - |

## Taught on our own data

8 signals: 2 finished, 6 still playing.

| Bet arrives after | Bought | Got away | Won | Avg price | Profit | Return | Range |
|---|---|---|---|---|---|---|---|
| 0.2 s | 8 | 0 | 100% of 2 | 0.78 | +0.56 | +27.8% | too few days yet |
| 1 s | 8 | 0 | 100% of 2 | 0.78 | +0.56 | +27.8% | too few days yet |
| 5 s | 8 | 0 | 100% of 2 | 0.78 | +0.56 | +27.8% | too few days yet |
| 60 s | 5 | 3 | 100% of 1 | 0.70 | +0.41 | +40.8% | too few days yet |

## Edge still there after 20 quiet seconds

3 signals: 0 finished, 3 still playing.

| Bet arrives after | Bought | Got away | Won | Avg price | Profit | Return | Range |
|---|---|---|---|---|---|---|---|
| 0.2 s | 2 | 1 | - | - | - | - | - |
| 1 s | 2 | 1 | - | - | - | - | - |
| 5 s | 2 | 1 | - | - | - | - | - |
| 60 s | 2 | 1 | - | - | - | - | - |

## After 20 quiet seconds, without W15, W35 and set 3

3 signals: 0 finished, 3 still playing.

| Bet arrives after | Bought | Got away | Won | Avg price | Profit | Return | Range |
|---|---|---|---|---|---|---|---|
| 0.2 s | 2 | 1 | - | - | - | - | - |
| 1 s | 2 | 1 | - | - | - | - | - |
| 5 s | 2 | 1 | - | - | - | - | - |
| 60 s | 2 | 1 | - | - | - | - | - |

## With the points and the server

1 signals: 0 finished, 1 still playing.

| Bet arrives after | Bought | Got away | Won | Avg price | Profit | Return | Range |
|---|---|---|---|---|---|---|---|
| 0.2 s | 0 | 1 | - | - | - | - | - |
| 1 s | 0 | 1 | - | - | - | - | - |
| 5 s | 0 | 1 | - | - | - | - | - |
| 60 s | 1 | 0 | - | - | - | - | - |

## With points and server, without W15, W35 and set 3

1 signals: 0 finished, 1 still playing.

| Bet arrives after | Bought | Got away | Won | Avg price | Profit | Return | Range |
|---|---|---|---|---|---|---|---|
| 0.2 s | 0 | 1 | - | - | - | - | - |
| 1 s | 0 | 1 | - | - | - | - | - |
| 5 s | 0 | 1 | - | - | - | - | - |
| 60 s | 1 | 0 | - | - | - | - | - |

## Our own data, without W15, W35 and set 3

8 signals: 2 finished, 6 still playing.

| Bet arrives after | Bought | Got away | Won | Avg price | Profit | Return | Range |
|---|---|---|---|---|---|---|---|
| 0.2 s | 8 | 0 | 100% of 2 | 0.78 | +0.56 | +27.8% | too few days yet |
| 1 s | 8 | 0 | 100% of 2 | 0.78 | +0.56 | +27.8% | too few days yet |
| 5 s | 8 | 0 | 100% of 2 | 0.78 | +0.56 | +27.8% | too few days yet |
| 60 s | 5 | 3 | 100% of 1 | 0.70 | +0.41 | +40.8% | too few days yet |

Matches watched: 24. 117242 price updates, typically 100 ms after the exchange's own time stamp.
Price check against the ordinary page at each signal: within 1c on 11 of 18.
Problems: scores WebSocketTimeoutException x2
