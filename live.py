#!/usr/bin/env python3
"""Live BTC 5-minute bot on Polymarket US: COMBO early exit first, else favourite + stop.

LIVE_MODE (GitHub repo variable, default off):
  off      no orders and no keys needed: logs what it WOULD do (paper, same rules)
  preview  orders go to /v1/order/preview: Polymarket checks them, nothing is placed
  live     real immediate-or-cancel limit orders

Rules (the paper results in results.md, "realistic" fills):
  A  early exit: 4 min left (first second of the minute), side ask 85-95c and BTC on that
     side of the price to beat -> buy. Sell if that side's bid drops to 30c or less.
  B  only if A did not trade this window. 3 min left, side ask 90-97c -> buy.
     Sell if the bid is 10c+ under what we paid AND the model values the side at or under the bid.
  Otherwise hold to the end (the market settles to $1 or $0).
Buys are limit orders 1c over the ask we saw (the paper "realistic" setting).

Settings (repo variables): BTC_STAKE $ per trade (default 1), BTC_DAILY_STOP (default 10):
no new trades for the rest of the UTC day once the day's P/L is down that much.
Keys: secrets PM_US_KEY_ID / PM_US_SECRET (created by the account owner; never printed).
Log: data/live/trades.csv, data/live/log.txt
"""
import base64
import csv
import json
import math
import os
import statistics
import time
import urllib.request
from datetime import datetime, timezone

import requests

GATEWAY = "https://gateway.polymarket.us"
API = "https://api.polymarket.us"
MODE = os.environ.get("LIVE_MODE", "off").strip().lower()
# Dec 29 2026 (user OK): real orders while the file BTC_LIVE_ON exists (a LIVE_MODE variable of
# "preview" still wins). Delete the file to go back to paper.
if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "BTC_LIVE_ON")) and MODE in ("", "off"):
    MODE = "live"
STAKE = float(os.environ.get("BTC_STAKE", "1") or 1)
DAILY_STOP = float(os.environ.get("BTC_DAILY_STOP", "5") or 5)
KEY_ID, SECRET = os.environ.get("PM_US_KEY_ID", ""), os.environ.get("PM_US_SECRET", "")
RUN_SECONDS = float(os.environ.get("RUN_SECONDS", 10**9))
W = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "model.json")))["full5"]
FEE = 0.0695
LOG_DIR = "data/live"
TRADES = f"{LOG_DIR}/trades.csv"
COLS = ["time_utc", "slug", "rule", "side", "event", "seen_ask", "limit", "shares", "price",
        "btc_gap", "model_p", "result", "mode", "note"]
S = requests.Session()
S.headers["User-Agent"] = "btc-live"


def log(*a):
    line = datetime.now(timezone.utc).strftime("%H:%M:%S ") + " ".join(str(x) for x in a)
    print(line, flush=True)
    os.makedirs(LOG_DIR, exist_ok=True)
    with open(f"{LOG_DIR}/log.txt", "a") as f:
        f.write(line + "\n")


def record(**row):
    os.makedirs(LOG_DIR, exist_ok=True)
    new = not os.path.exists(TRADES)
    with open(TRADES, "a", newline="") as f:
        w = csv.DictWriter(f, COLS)
        if new:
            w.writeheader()
        w.writerow({"time_utc": datetime.now(timezone.utc).isoformat(), "mode": MODE, **row})


# Dec 30 2026 (user OK): rule B is paper only. Live, its stop sold 3 dips that came back (about -$1.58)
# and over 16 days of replay it was only break-even (+0.4%) while rule A made +2.5%. Paper B rows are
# written with mode "off" and don't count toward the daily stop. BTC_RULE_B_LIVE=1 puts it back.
RULE_B_LIVE = os.environ.get("BTC_RULE_B_LIVE", "0") == "1"
# Dec 30 2026 (user OK): very calm markets (BTC moving under $1.50 per sqrt-second over the last 30 min) are
# paper only: -0.6% in the 16-day replay, while medium-busy markets made +5.0% at every price and in both
# halves. BTC_CALM_SIGMA=0 turns it off.
CALM_SIGMA = float(os.environ.get("BTC_CALM_SIGMA", "") or 1.5)
STOP_FILE = ".stop_requested"   # Dec 29 2026: autosave.py asks for a restart (new code); we stop only when flat


def day_pl_so_far():
    """Today's realised P/L from earlier runs in this mode, so a restart can't reset the daily stop."""
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    tot = 0.0
    try:
        with open(TRADES) as f:
            for r in csv.DictReader(f):
                if r.get("mode") == MODE and r.get("event") in ("sell", "settle") \
                        and (r.get("time_utc") or "")[:10] == today and r.get("result"):
                    tot += float(r["result"])
    except (FileNotFoundError, ValueError):
        pass
    return {today: round(tot, 4)} if tot else {}


def window_end(slug):
    """End of a market's 5 minutes, from its name (cpc-btc-updown-5m-2026-12-30-0740z)."""
    d = datetime.strptime(slug[-16:], "%Y-%m-%d-%H%Mz").replace(tzinfo=timezone.utc)
    return d.timestamp() + 300


def unfinished():
    """Dec 31 2026 (user OK): bets an earlier run bought but never wrote a result for, because the run ended
    first. Only the result gets recorded (at the time the market ended); nothing is bought or sold."""
    held = {}
    try:
        with open(TRADES) as f:
            for r in csv.DictReader(f):
                k = (r.get("mode"), r.get("slug"))
                try:
                    if r["event"] == "buy" and float(r["shares"] or 0) > 0 and r["price"]:
                        held[k] = dict(slug=r["slug"], side=r["side"], shares=float(r["shares"]), cost=float(r["price"]),
                                       rule=r["rule"], mode=r["mode"], ended=window_end(r["slug"]))
                    elif r["event"] == "sell" and k in held:
                        held[k]["shares"] = round(held[k]["shares"] - float(r["shares"] or 0), 2)
                    elif r["event"] == "settle":
                        held.pop(k, None)
                except (KeyError, ValueError):
                    continue
    except FileNotFoundError:
        pass
    return [p for p in held.values() if p["shares"] > 0.001 and p["mode"] in ("live", "off")]


def gw(path, timeout=3):
    r = S.get(GATEWAY + path, timeout=timeout)
    r.raise_for_status()
    return r.json()


# ---------------------------------------------------------------- orders
_signer = None


def enabled():
    return MODE in ("preview", "live") and bool(KEY_ID and SECRET)


def _headers(method, path):
    global _signer
    if _signer is None:
        from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
        _signer = Ed25519PrivateKey.from_private_bytes(base64.b64decode(SECRET)[:32])
    ts = str(int(time.time() * 1000))
    sig = base64.b64encode(_signer.sign(f"{ts}{method}{path}".encode())).decode()
    return {"X-PM-Access-Key": KEY_ID, "X-PM-Timestamp": ts, "X-PM-Signature": sig,
            "Content-Type": "application/json"}


def long_price(side, our_price, buy):
    """Book is quoted for the long side (Up). A Down (short) order is sent at the LONG price
    1 - our price, rounded so we never pay more (buy) or accept less (sell) than our price."""
    if side == "Up":
        v = math.floor(our_price * 100 + 1e-9) if buy else math.ceil(our_price * 100 - 1e-9)
    else:
        v = math.ceil((1 - our_price) * 100 - 1e-9) if buy else math.floor((1 - our_price) * 100 + 1e-9)
    return f"{min(max(v, 1), 99) / 100:.2f}"


def send(slug, side, buy, our_price, qty):
    """IOC limit order. Returns (filled_shares, avg_price_for_our_side, note)."""
    intent = {("Up", True): "ORDER_INTENT_BUY_LONG", ("Down", True): "ORDER_INTENT_BUY_SHORT",
              ("Up", False): "ORDER_INTENT_SELL_LONG", ("Down", False): "ORDER_INTENT_SELL_SHORT"}[(side, buy)]
    body = {"marketSlug": slug, "type": "ORDER_TYPE_LIMIT", "intent": intent,
            "price": {"value": long_price(side, our_price, buy), "currency": "USD"}, "quantity": qty,
            "tif": "TIME_IN_FORCE_IMMEDIATE_OR_CANCEL", "manualOrderIndicator": "MANUAL_ORDER_INDICATOR_AUTOMATIC",
            "synchronousExecution": True, "maxBlockTime": "5"}
    if not enabled():
        return None, None, "paper (no order sent)"
    path = "/v1/order/preview" if MODE == "preview" else "/v1/orders"
    payload = {"request": body} if MODE == "preview" else body
    try:
        r = requests.post(API + path, headers=_headers("POST", path), data=json.dumps(payload), timeout=8)
        data = r.json() if r.content else {}
        if MODE == "live" and 400 <= r.status_code < 500 and int(qty) >= 1 and qty != int(qty):
            body["quantity"] = int(qty)          # whole shares if partial shares are refused
            r = requests.post(API + path, headers=_headers("POST", path), data=json.dumps(body), timeout=8)
            data = r.json() if r.content else {}
    except Exception as e:  # noqa
        return 0, None, f"error {type(e).__name__}"
    if MODE == "preview":
        return None, None, f"preview {r.status_code} px={body['price']['value']} qty={qty} {json.dumps(data)[:300]}"
    tot = cost = 0.0
    for e in data.get("executions") or []:
        if "FILL" not in str(e.get("type", "")) and "TRADE" not in str(e.get("type", "")):
            continue
        sh = float(e.get("lastShares") or 0)
        px = e.get("lastPx") or e.get("avgPx") or e.get("px")
        px = px.get("value") if isinstance(px, dict) else px
        try:
            px = float(px)
        except (TypeError, ValueError):
            continue
        if side == "Down":
            px = 1 - px
        tot += sh
        cost += sh * px
    return tot, (round(cost / tot, 4) if tot else None), f"live {r.status_code} px={body['price']['value']} qty={qty}"


# ---------------------------------------------------------------- market data
def btc_now():
    s = gw(f"/v1/asset-prices/history?assets=crypto:btc&from={int(time.time()) - 10}&bucket=ASSET_PRICE_BUCKET_1S")
    c = [c for c in s["series"][0]["candles"] if int(c.get("tickCount", 0)) > 0][-1]
    return float(c["close"]), int(c["timestamp"])


def sigma_for(start):
    """BTC volatility ($ per sqrt second) over the 30 minutes before the window (as paper.py)."""
    d = gw(f"/v1/asset-prices/history?assets=crypto:btc&from={start - 1800}&to={start - 1}"
           "&bucket=ASSET_PRICE_BUCKET_1S", timeout=10)
    c = {int(x["timestamp"]): float(x["close"]) for x in d["series"][0]["candles"]}
    past = [c[t] for t in range(start - 1800, start, 10) if t in c]
    diffs = [b - a for a, b in zip(past, past[1:])]
    return max(statistics.pstdev(diffs) / math.sqrt(10), 0.3)


def model_p_up(mid, gap, left, move, sigma):
    zz = max(-6, min(6, gap / (sigma * math.sqrt(max(left - 40, 5)))))
    mid = min(max(mid, .01), .99)
    lm, frac = math.log(mid / (1 - mid)), left / 300
    x = [1, lm, zz, move or 0, lm * frac, zz * frac]
    return 1 / (1 + math.exp(-sum(a * b for a, b in zip(W, x))))


def side_view(side, bid, ask):
    """(ask, bid) for one side; Down is the short side of an Up-quoted book."""
    return (ask, bid) if side == "Up" else (round(1 - bid, 4), round(1 - ask, 4))


# ---------------------------------------------------------------- main loop
def qty_for(price):
    q = math.floor(STAKE / price * 100 + 1e-9) / 100
    return q


def settle_value(slug):
    try:
        return float(gw(f"/v1/markets/{slug}/settlement?t={time.time_ns()}")["settlement"])
    except Exception:
        return None


def main():
    log(f"start mode={MODE} keys={'yes' if KEY_ID and SECRET else 'no'} stake=${STAKE} daily_stop=${DAILY_STOP}")
    t_end = time.time() + RUN_SECONDS
    win = None            # current window state
    hist = []             # (t, mid, btc) for the 60 s move
    pending = unfinished()   # held positions waiting for settlement: dict(slug, side, shares, cost, rule)
    if pending:
        log("bets from earlier runs still missing a result:", ", ".join(p["slug"][-16:] for p in pending))
    day_pl = day_pl_so_far()   # UTC day -> realised P/L ($), including earlier runs today
    if day_pl:
        log("today's P/L so far", day_pl)
    first = True
    while time.time() < t_end:
        if os.path.exists(STOP_FILE) and not (win and win.get("pos")) and all("ended" in p for p in pending):
            log("restart asked for and no open position: stopping")
            break
        tick = time.time()
        start = int(tick) // 300 * 300
        slug = f"cpc-btc-updown-5m-{datetime.fromtimestamp(start, timezone.utc):%Y-%m-%d-%H%Mz}"
        elapsed, left = tick - start, start + 300 - tick
        try:
            if win is None or win["slug"] != slug:
                if win and win.get("pos"):
                    pending.append(win["pos"])
                win = dict(slug=slug, start=start, target=None, sigma=None, tried_a=False, tried_b=False, pos=None)
                if first and elapsed > 55:      # started mid-window (e.g. a restart): sit this window out
                    win["tried_a"] = win["tried_b"] = True
                first = False
                hist = []
            if win["target"] is None:
                p = gw(f"/v1/market/slug/{slug}?t={time.time_ns()}")["market"]["assetPriceTerms"].get("priceToBeat")
                if p:
                    win["target"] = float(p["value"])
            if win["sigma"] is None and elapsed > 2:
                win["sigma"] = sigma_for(start)
            b = gw(f"/v1/markets/{slug}/bbo?t={time.time_ns()}")["marketData"]
            bid = float((b.get("bestBid") or {}).get("value") or 0)
            ask = float((b.get("bestAsk") or {}).get("value") or 1)
            btc, btc_t = btc_now()
            # an empty side of the book reads as bid 0 / ask 1, as in paper.py
            if win["target"] is None or tick - btc_t > 6 or not (bid > 0 or ask < 1) or bid >= ask:
                raise ValueError(f"no usable quote (target {win['target']}, btc age {tick - btc_t:.0f}s, {bid}/{ask})")
            gap = btc - win["target"]
            mid = (bid + ask) / 2
            hist.append((tick, mid, btc))
            old = [h for h in hist if tick - h[0] >= 55]
            move = mid - old[-1][1] if old and tick - old[-1][0] <= 65 else None
            hist = [h for h in hist if tick - h[0] <= 70]
            p_up = model_p_up(mid, gap, left, move, win["sigma"]) if win["sigma"] else None
            today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
            stopped = day_pl.get(today, 0) <= -DAILY_STOP

            pos = win["pos"]
            if pos is None and not stopped:
                rule = None
                if not win["tried_a"] and 60 <= elapsed < 66:          # 4 min left
                    win["tried_a"] = True
                    for side in ("Up", "Down"):
                        s_ask, _ = side_view(side, bid, ask)
                        s_gap = gap if side == "Up" else -gap
                        if .85 <= s_ask < .95 and s_gap >= 0:
                            rule = ("A", side, s_ask)
                            break
                elif not win["tried_b"] and 120 <= elapsed < 126:      # 3 min left
                    win["tried_b"] = True
                    for side in ("Up", "Down"):
                        s_ask, _ = side_view(side, bid, ask)
                        if .90 <= s_ask < .97:
                            rule = ("B", side, s_ask)
                            break
                if (60 <= elapsed < 66 and win["tried_a"] and not win.get("logged_a")) or \
                        (120 <= elapsed < 126 and win["tried_b"] and not win.get("logged_b")):
                    win["logged_a" if elapsed < 100 else "logged_b"] = True
                    log("CHECK", "A" if elapsed < 100 else "B", slug[-6:], f"up ask {ask:.2f} down ask {1 - bid:.2f}",
                        f"gap {gap:+.1f}", "->", rule[0] + " " + rule[1] if rule else "no trade")
                if rule:
                    name, side, s_ask = rule
                    limit = round(s_ask + .01, 2)
                    qty = qty_for(limit)
                    calm = win["sigma"] is not None and win["sigma"] < CALM_SIGMA
                    paper = MODE == "live" and ((name == "B" and not RULE_B_LIVE) or calm)
                    if paper:
                        filled, px, note = None, None, ("paper (calm market, sigma %.2f)" % win["sigma"]) if calm \
                            else "paper (rule B is paper only)"
                    else:
                        filled, px, note = send(slug, side, True, limit, qty)
                    if filled is None:          # paper or preview: assume the paper fill at the seen ask
                        filled, px = qty, s_ask
                    record(slug=slug, rule=name, side=side, event="buy", seen_ask=s_ask, limit=limit, shares=filled,
                           price=px, btc_gap=round(gap, 2), model_p=round(p_up, 3) if p_up else "", note=note,
                           **({"mode": "off"} if paper else {}))
                    log("BUY", name, side, f"ask {s_ask:.2f} limit {limit:.2f} filled {filled} @ {px}", note[:120])
                    if filled and px:
                        win["pos"] = dict(slug=slug, side=side, shares=filled, cost=px, rule=name, paper=paper)
                        win["tried_b"] = True       # one trade per window
            elif pos:
                s_ask, s_bid = side_view(pos["side"], bid, ask)
                s_p = (p_up if pos["side"] == "Up" else 1 - p_up) if p_up is not None else None
                exit_now = (pos["rule"] == "A" and s_bid <= .30) or \
                           (pos["rule"] == "B" and s_bid <= pos["cost"] - .10 and s_p is not None and s_p <= s_bid)
                if exit_now and s_bid > 0:
                    floor = max(.01, round(s_bid - .03, 2))     # accept up to 3c under the bid to get out
                    if pos.get("paper"):
                        filled, px, note = None, None, "paper (rule B is paper only)"
                    else:
                        filled, px, note = send(slug, pos["side"], False, floor, pos["shares"])
                    if filled is None:
                        filled, px = pos["shares"], s_bid
                    pl = 0.0
                    if filled and px:
                        pl = filled * (px - pos["cost"]) - FEE * filled * (pos["cost"] * (1 - pos["cost"]) + px * (1 - px))
                        if not pos.get("paper"):
                            day_pl[today] = day_pl.get(today, 0) + pl
                        pos["shares"] = round(pos["shares"] - filled, 2)
                    record(slug=slug, rule=pos["rule"], side=pos["side"], event="sell", seen_ask=s_bid, limit=floor,
                           shares=filled, price=px, btc_gap=round(gap, 2), model_p=round(p_up, 3) if p_up else "",
                           result=round(pl, 4), note=note, **({"mode": "off"} if pos.get("paper") else {}))
                    log("SELL", pos["rule"], pos["side"], f"bid {s_bid:.2f} filled {filled} @ {px} P/L {pl:+.2f}", note[:120])
                    if pos["shares"] <= 0.001:
                        win["pos"] = None
        except Exception as e:  # noqa
            if int(tick) % 30 == 0:
                log("skip", repr(e)[:120])
        # settle held positions once their window has a result
        for pos in list(pending):
            if time.time() < pos.get("next_check", 0):
                continue
            pos["next_check"] = time.time() + 15
            v = settle_value(pos["slug"])
            if v is None:
                continue
            won = v if pos["side"] == "Up" else 1 - v
            pl = pos["shares"] * (won - pos["cost"]) - FEE * pos["shares"] * pos["cost"] * (1 - pos["cost"])
            when = datetime.fromtimestamp(pos["ended"], timezone.utc) if "ended" in pos else datetime.now(timezone.utc)
            day = when.strftime("%Y-%m-%d")
            if pos.get("mode", MODE) == MODE and not pos.get("paper"):
                day_pl[day] = day_pl.get(day, 0) + pl
            extra = {"mode": pos["mode"], "time_utc": when.isoformat(), "note": "result added after a restart"} \
                if "ended" in pos else {"mode": "off"} if pos.get("paper") else {}
            record(slug=pos["slug"], rule=pos["rule"], side=pos["side"], event="settle", shares=pos["shares"],
                   price=won, result=round(pl, 4), **extra)
            log("SETTLE", pos["rule"], pos["side"], f"{'WON' if won else 'LOST'} P/L {pl:+.2f} day {day_pl.get(day, 0):+.2f}")
            pending.remove(pos)
        time.sleep(max(0.05, 1 - (time.time() - tick)))
    if win and win.get("pos"):
        log("run ending with an open position; it settles on its own:", win["pos"])


if __name__ == "__main__":
    main()
