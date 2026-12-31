#!/usr/bin/env python3
"""Record Polymarket US up/down prices for the other coins (Dec 29 2026; 15-minute and 1-hour added Dec 31).
Places no trades, needs no keys. Same idea as recorder.py (BTC).

Coins: ETH, SOL, XRP, BNB, DOGE, HYPE, ZEC: 5-minute (every 2 s), 15-minute (every 4 s), 1-hour (every 10 s).
BTC: 1-hour only (recorder.py already has BTC 5m and 15m).
Writes data/alts/multi-YYYY-MM-DD.csv (before Dec 31: data/alts/YYYY-MM-DD.csv, 5-minute only, no minutes column):
  time, coin, minutes, slug, seconds_left, bid, ask, bid_depth, ask_depth, price, price_time, price_to_beat
"""
import csv
import json
import os
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

GATEWAY = "https://gateway.polymarket.us"
COINS = os.environ.get("ALT_COINS", "eth,sol,xrp,bnb,doge,hype,zec").split(",")
WINDOWS = {5: 1, 15: 2, 60: 5}      # minutes -> record every Nth 2-second tick
BTC_WINDOWS = (60,)
FIELDS = ["time", "coin", "minutes", "slug", "seconds_left", "bid", "ask", "bid_depth", "ask_depth", "price", "price_time",
          "price_to_beat"]
STEP = float(os.environ.get("ALT_STEP", "2"))


def get(path):
    req = urllib.request.Request(GATEWAY + path, headers={"User-Agent": "alt-recorder"})
    with urllib.request.urlopen(req, timeout=4) as r:
        return json.load(r)


def utc(t, fmt):
    return datetime.fromtimestamp(t, timezone.utc).strftime(fmt)


targets = {}
prices = {}          # coin -> (price, time) latest 1-second close
last_price_pull = {}


def coin_row(coin, tick, minutes=5):
    secs = minutes * 60
    start = int(tick) // secs * secs
    prefix = "cpc-btc" if coin == "btc" else f"cpc{coin}-{coin}"
    label = "1h" if minutes == 60 else f"{minutes}m"
    slug = f"{prefix}-updown-{label}-{utc(start, '%Y-%m-%d-%H%Mz')}"
    row = dict(time=round(tick, 2), coin=coin, minutes=minutes, slug=slug, seconds_left=round(start + secs - tick, 1))
    try:
        if tick - last_price_pull.get(coin, 0) >= 2:
            s = get(f"/v1/asset-prices/history?assets=crypto:{coin}&from={int(tick) - 8}&bucket=ASSET_PRICE_BUCKET_1S")
            c = [c for c in s["series"][0]["candles"] if int(c.get("tickCount", 0)) > 0]
            if c:
                prices[coin] = (c[-1]["close"], c[-1]["timestamp"])
            last_price_pull[coin] = tick
    except Exception:
        pass
    row["price"], row["price_time"] = prices.get(coin, ("", ""))
    try:
        if slug not in targets:
            p = get(f"/v1/market/slug/{slug}?t={time.time_ns()}")["market"]["assetPriceTerms"].get("priceToBeat")
            if p:
                targets[slug] = p["value"]
        row["price_to_beat"] = targets.get(slug, "")
        b = get(f"/v1/markets/{slug}/bbo?t={time.time_ns()}")["marketData"]
        row.update(bid=(b.get("bestBid") or {}).get("value", ""), ask=(b.get("bestAsk") or {}).get("value", ""),
                   bid_depth=b.get("bidDepth", ""), ask_depth=b.get("askDepth", ""))
    except Exception:
        pass
    return row


def main():
    os.makedirs("data/alts", exist_ok=True)
    end = time.time() + float(os.environ.get("RUN_SECONDS", 10**9))
    pool = ThreadPoolExecutor(32)
    print("recording", COINS, WINDOWS, "+ btc", BTC_WINDOWS, flush=True)
    i = 0
    while time.time() < end:
        tick = time.time()
        tasks = [(c, m) for m, every in WINDOWS.items() if i % every == 0 for c in COINS]
        tasks += [("btc", m) for m in BTC_WINDOWS if i % WINDOWS.get(m, 1) == 0]
        i += 1
        rows = list(pool.map(lambda cm: coin_row(cm[0], tick, cm[1]), tasks))
        path = f"data/alts/multi-{utc(tick, '%Y-%m-%d')}.csv"
        new = not os.path.exists(path)
        with open(path, "a", newline="") as f:
            w = csv.DictWriter(f, FIELDS)
            if new:
                w.writeheader()
            w.writerows(rows)
        if len(targets) > 2000:
            for k in list(targets)[:1000]:
                targets.pop(k, None)
        time.sleep(max(0, STEP - (time.time() - tick)))


if __name__ == "__main__":
    main()
