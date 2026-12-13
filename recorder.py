#!/usr/bin/env python3
"""Record Polymarket US BTC 5m and 15m prices every second. Places no trades, needs no keys.

  python recorder.py      writes data/YYYY-MM-DD.csv (UTC days), Ctrl+C to stop
"""
import csv
import json
import os
import time
import urllib.request
from datetime import datetime, timezone

GATEWAY = "https://gateway.polymarket.us"
FIELDS = ["time", "minutes", "slug", "seconds_left", "bid", "ask", "bid_depth", "ask_depth",
          "btc", "btc_time", "price_to_beat", "coinbase"]


def get(path):
    req = urllib.request.Request(GATEWAY + path, headers={"User-Agent": "btc-recorder"})
    with urllib.request.urlopen(req, timeout=3) as r:
        return json.load(r)


def utc(t, fmt):
    return datetime.fromtimestamp(t, timezone.utc).strftime(fmt)


def main():
    os.makedirs("data", exist_ok=True)
    targets = {}
    end = time.time() + float(os.environ.get("RUN_SECONDS", 10**9))
    print("recording... Ctrl+C to stop", flush=True)
    while time.time() < end:
        tick = time.time()
        btc, btc_time = "", ""
        try:
            s = get("/v1/asset-prices/history?assets=crypto:btc"
                    f"&from={int(tick) - 10}&bucket=ASSET_PRICE_BUCKET_1S")
            c = [c for c in s["series"][0]["candles"] if int(c.get("tickCount", 0)) > 0][-1]
            btc, btc_time = c["close"], c["timestamp"]
        except Exception:
            pass
        coinbase = ""  # exchange price, to test whether it moves before Polymarket does
        try:
            req = urllib.request.Request("https://api.exchange.coinbase.com/products/BTC-USD/ticker",
                                         headers={"User-Agent": "btc-recorder"})
            with urllib.request.urlopen(req, timeout=2) as r:
                coinbase = json.load(r)["price"]
        except Exception:
            pass
        rows = []
        for minutes in (5, 15):
            start = int(tick) // (minutes * 60) * minutes * 60
            slug = f"cpc-btc-updown-{minutes}m-{utc(start, '%Y-%m-%d-%H%Mz')}"
            row = dict(time=round(tick, 2), minutes=minutes, slug=slug,
                       seconds_left=round(start + minutes * 60 - tick, 1), btc=btc, btc_time=btc_time, coinbase=coinbase)
            try:
                if slug not in targets:
                    p = get(f"/v1/market/slug/{slug}?t={time.time_ns()}")["market"]["assetPriceTerms"].get("priceToBeat")
                    if p:
                        targets[slug] = p["value"]
                row["price_to_beat"] = targets.get(slug, "")
                b = get(f"/v1/markets/{slug}/bbo?t={time.time_ns()}")["marketData"]
                row.update(bid=(b.get("bestBid") or {}).get("value", ""),
                           ask=(b.get("bestAsk") or {}).get("value", ""),
                           bid_depth=b.get("bidDepth", ""), ask_depth=b.get("askDepth", ""))
            except Exception:
                pass  # a new market can take a while to appear; the gap stays blank
            rows.append(row)
        path = f"data/{utc(tick, '%Y-%m-%d')}.csv"
        new = not os.path.exists(path)
        with open(path, "a", newline="") as f:
            w = csv.DictWriter(f, FIELDS)
            if new:
                w.writeheader()
            w.writerows(rows)
        time.sleep(max(0, 1 - (time.time() - tick)))


if __name__ == "__main__":
    main()
