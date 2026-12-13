# btc-recorder

Records Polymarket US BTC 5 and 15 minute prices every second. It places no trades and uses no keys.

GitHub Actions runs it four times a day for 13 minutes, to stay inside the free minutes for a private repo.
Each run saves a compressed CSV in `data/`, then `paper.py` paper trades every model type on all the data so far.
**Results are in `results.md`** (every trade is in `paper_trades.csv`). No real orders are placed. To run it by hand: Actions tab, "record", "Run workflow".

Columns: time, minutes (5 or 15), slug, seconds_left, bid, ask, bid_depth, ask_depth, btc, btc_time, price_to_beat.
Bid and ask are for the Up side; Down = 1 - Up.
