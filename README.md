# btc-recorder

Records Polymarket US BTC 5 and 15 minute prices every second. It places no trades and uses no keys.

GitHub Actions runs it four times a day for 14 minutes, to stay inside the free minutes for a private repo.
Each run saves a compressed CSV in `data/`. To run it by hand: Actions tab, "record", "Run workflow".

Columns: time, minutes (5 or 15), slug, seconds_left, bid, ask, bid_depth, ask_depth, btc, btc_time, price_to_beat.
Bid and ask are for the Up side; Down = 1 - Up.
