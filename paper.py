#!/usr/bin/env python3
"""Paper trade every model type on the recorded per-second prices. No real orders.

Reads data/*.csv.gz, replays each window second by second (a rule only sees the
past), fills at the quote one second after the signal, and writes
paper_trades.csv and results.md. Weights in model.json come from the backtest.
"""
import bisect
import csv
import glob
import gzip
import json
import math
import os
import statistics
import time
import urllib.request
from datetime import datetime, timezone

GATEWAY = "https://gateway.polymarket.us"
WEIGHTS = json.load(open("model.json"))


def load_json(path):
    return json.load(open(path)) if os.path.exists(path) else {}


SETTLED, SIGMA = load_json("settled.json"), load_json("sigma.json")


def get(path):
    req = urllib.request.Request(GATEWAY + path, headers={"User-Agent": "btc-paper"})
    time.sleep(0.1)
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.load(r)


def settlement(slug):
    if slug not in SETTLED:
        try:
            SETTLED[slug] = float(get(f"/v1/markets/{slug}/settlement?t={time.time_ns()}")["settlement"])
        except Exception:
            return None
    return SETTLED[slug]


def sigma_for(start):
    """BTC volatility ($ per sqrt second) over the 30 minutes before the window."""
    key = str(start)
    if key not in SIGMA:
        try:
            d = get("/v1/asset-prices/history?assets=crypto:btc"
                    f"&from={start - 1800}&to={start - 1}&bucket=ASSET_PRICE_BUCKET_1S")
            c = {int(x["timestamp"]): float(x["close"]) for x in d["series"][0]["candles"]}
            past = [c[t] for t in range(start - 1800, start, 10) if t in c]
            diffs = [b - a for a, b in zip(past, past[1:])]
            SIGMA[key] = max(statistics.pstdev(diffs) / math.sqrt(10), 0.3)
        except Exception:
            return None
    return SIGMA[key]


def load_windows(files=6):
    windows = {}
    for f in sorted(glob.glob("data/*.gz"))[-files:]:  # newest files only
        with gzip.open(f, "rt", newline="") as h:
            for r in csv.DictReader(h):
                try:
                    if not (r["bid"] or r["ask"]):
                        continue
                    # an empty side of the book means nothing to trade there
                    bid, ask = float(r["bid"] or 0), float(r["ask"] or 1)
                    btc, target = float(r["btc"]), float(r["price_to_beat"])
                    t, left, m = float(r["time"]), float(r["seconds_left"]), int(r["minutes"])
                    if t - int(r["btc_time"]) > 6:
                        continue
                except (ValueError, KeyError):
                    continue
                windows.setdefault((m, r["slug"]), []).append(
                    dict(t=t, left=left, bid=bid, ask=ask, btc=btc, gap=btc - target))
    for rows in windows.values():
        rows.sort(key=lambda r: r["t"])
    return windows


def features(m, slug, rows):
    """Add what the rules look at to every second of a window."""
    start = int(round(rows[0]["t"] + rows[0]["left"])) - m * 60
    sigma = sigma_for(start)
    times = [r["t"] for r in rows]
    last_minute = None
    for n, r in enumerate(rows):
        mid = min(max((r["bid"] + r["ask"]) / 2, .01), .99)
        r["mid"] = mid
        j = bisect.bisect_right(times, r["t"] - 60) - 1
        old = rows[j] if j >= 0 and r["t"] - times[j] <= 65 else None
        r["move"] = mid - old["mid"] if old else None
        r["btc_move"] = r["btc"] - old["btc"] if old else None
        minute = int((m * 60 - r["left"]) // 60)
        r["on_minute"] = minute != last_minute and minute >= 1 and (m * 60 - r["left"]) % 60 < 5
        if r["on_minute"]:
            last_minute = minute
        recent = [x["gap"] for x in rows[max(0, n - 75):n + 1] if x["left"] <= 60]
        r["avg_gap"] = sum(recent) / len(recent) if recent else r["gap"]
        r["hour"] = datetime.fromtimestamp(r["t"], timezone.utc).hour
        r["sigma"] = sigma
        r["z"] = r["gap"] / (sigma * math.sqrt(max(r["left"] - 40, 5))) if sigma else None
        r["p"] = r["p_btc"] = None
        if sigma:
            zz = max(-6, min(6, r["z"]))
            lm, frac = math.log(mid / (1 - mid)), r["left"] / (m * 60)
            x = [1, lm, zz, r["move"] or 0, lm * frac, zz * frac]
            r["p"] = 1 / (1 + math.exp(-sum(a * b for a, b in zip(WEIGHTS[f"full{m}"], x))))
            w = WEIGHTS[f"btc{m}"]
            r["p_btc"] = 1 / (1 + math.exp(-(w[0] + w[1] * zz)))


def view(r, up):
    """The same second seen from one side (Up or Down)."""
    s = 1 if up else -1
    return dict(
        ask=r["ask"] if up else round(1 - r["bid"], 4),
        bid=r["bid"] if up else round(1 - r["ask"], 4),
        gap=s * r["gap"], avg_gap=s * r["avg_gap"], left=r["left"], hour=r["hour"], on_minute=r["on_minute"],
        move=None if r["move"] is None else s * r["move"],
        btc_move=None if r["btc_move"] is None else s * r["btc_move"],
        z=None if r["z"] is None else s * r["z"], sigma=r["sigma"],
        p=None if r["p"] is None else (r["p"] if up else 1 - r["p"]),
        p_btc=None if r["p_btc"] is None else (r["p_btc"] if up else 1 - r["p_btc"]))


def late(s, lo=5, hi=20):
    return lo <= s["left"] <= hi


def at(s, minutes_left):
    return s["on_minute"] and abs(s["left"] - minutes_left * 60) < 30


def near(s, g):
    return late(s) and .90 <= s["ask"] <= .95 and min(s["gap"], s["avg_gap"]) >= g


def jumped(s, size=.25):
    return s["move"] is not None and s["move"] >= size


# name: (window minutes, entry test, exit settings, sides allowed)
RULES = {}


def rule(name, m, entry, sides=("Up", "Down"), **exit_):
    RULES[name] = (m, entry, exit_, sides)


for m, g in ((5, 30), (15, 50)):
    rule(f"near close leader {m}m (your idea, Up only)", m, lambda s, g=g: near(s, g), ("Up",))
    rule(f"near close leader {m}m (both sides)", m, lambda s, g=g: near(s, g))
    rule(f"near close underdog {m}m", m,
         lambda s, g=g: late(s) and .02 <= s["ask"] <= .12 and -min(s["gap"], s["avg_gap"]) >= g)
for g in (30, 50):
    rule(f"15m, 3 min left, 90-95c, BTC ${g}+", 15,
         lambda s, g=g: at(s, 3) and .90 <= s["ask"] < .95 and s["gap"] >= g)
rule("5m, 4 min left, 85-95c, 08-12 UTC", 5,
     lambda s: at(s, 4) and .85 <= s["ask"] < .95 and s["gap"] >= 0 and 8 <= s["hour"] < 12)
rule("5m, 4 min left, 60-75c, 04-08 UTC", 5,
     lambda s: at(s, 4) and .60 <= s["ask"] < .75 and s["gap"] >= 0 and 4 <= s["hour"] < 8)
rule("5m underdog, 2 min left, 25-40c", 5,
     lambda s: at(s, 2) and .25 <= s["ask"] < .40 and s["gap"] <= -15)
rule("5m volatility gap 3 sigma, 4 min left", 5,
     lambda s: at(s, 4) and s["z"] is not None and s["z"] >= 3 and s["ask"] <= .95)
rule("15m momentum, 11 min left", 15,
     lambda s: at(s, 11) and s["btc_move"] is not None and s["sigma"]
     and s["btc_move"] >= .5 * s["sigma"] * math.sqrt(60))
rule("15m fade, 1 min left", 15,
     lambda s: at(s, 1) and s["btc_move"] is not None and s["sigma"]
     and s["btc_move"] <= -2 * s["sigma"] * math.sqrt(60))
rule("15m BTC-only model, 2 min left, 12c edge", 15,
     lambda s: at(s, 2) and s["p_btc"] is not None and s["p_btc"] - s["ask"] >= .12)
rule("5m full model 2c edge, sell +50% / -50%", 5,
     lambda s: s["on_minute"] and s["p"] is not None and s["p"] - s["ask"] >= .02, pct=.5, stop=.5)
rule("5m early exit, 4 min left, 85-95c, stop 30c", 5,
     lambda s: at(s, 4) and .85 <= s["ask"] < .95 and s["gap"] >= 0, floor=.30)
rule("5m buy the 15c dip, sell +10%", 5,
     lambda s: s["on_minute"] and s["move"] is not None and s["move"] <= -.15, pct=.10)
rule("JUMP, sell when bid beats model", 5, lambda s: s["on_minute"] and jumped(s), margin=0)
rule("JUMP, sell +50% / -50%", 5, lambda s: s["on_minute"] and jumped(s), pct=.5, stop=.5)
rule("JUMP, hold to end", 5, lambda s: s["on_minute"] and jumped(s))
rule("JUMP any second, sell when bid beats model", 5, lambda s: s["left"] > 60 and jumped(s), margin=0)


# Copies of a public stream bot: call a side once the model is 92% sure.
def sure(s):
    return s["left"] > 60 and s["p"] is not None and s["p"] >= .92


rule("stream copy: lock at 92%+", 5, sure)
rule("stream copy: 92%+ or call at 1:00", 5,
     lambda s: sure(s) or (55 <= s["left"] <= 60 and s["p"] is not None and s["p"] > .5))
rule("stream copy: 92%+ and 2c under model", 5, lambda s: sure(s) and s["p"] - s["ask"] >= .02)


# Stop-loss tests on late favorite buys. A stop sells when the bid falls `drop` under the price
# paid. The picky versions also need: BTC back on the wrong side of the line (cross), the drop
# lasting `hold` seconds, and/or the model valuing the position at or under the bid (model).
def stop_ok(v, cost, x):
    if v["bid"] > cost - x["drop"] or v["left"] < x.get("min_left", 0):
        return False
    if x.get("cross") and not v["gap"] < 0:
        return False
    if x.get("model") and not (v["p"] is not None and v["p"] <= v["bid"]):
        return False
    return True


def picky_stop(rows, k, j, up, cost, x):
    if not stop_ok(view(rows[j], up), cost, x):
        return False
    hold = x.get("hold", 0)
    if not hold:
        return True
    if rows[j]["t"] - rows[k]["t"] < hold:
        return False
    i = j
    while i > k and rows[j]["t"] - rows[i]["t"] <= hold:
        if not stop_ok(view(rows[i], up), cost, x):
            return False
        i -= 1
    return True


STOP_RULES = {}
STOPS = [("no stop", {}),
         ("stop -10c", dict(drop=.10)),
         ("stop -20c", dict(drop=.20)),
         ("stop -10c + BTC crossed", dict(drop=.10, cross=True)),
         ("stop -10c held 10s", dict(drop=.10, hold=10)),
         ("stop -10c + model agrees", dict(drop=.10, model=True)),
         ("stop -10c + crossed + held 10s + model", dict(drop=.10, cross=True, hold=10, model=True)),
         ("stop -10c, not in last 20s", dict(drop=.10, min_left=20))]
for m, k in ((5, 2), (5, 3), (15, 3), (15, 5)):
    for label, x in STOPS:
        STOP_RULES[f"SL {m}m, {k} min left, fav 90-97c, {label}"] = (
            m, lambda s, k=k: at(s, k) and .90 <= s["ask"] < .97, x, ("Up", "Down"))


# "Realistic" trading: the order lands 2s late, is a limit order at most 1c worse than the
# price we saw (otherwise it misses), sells are late too, and there is no fee rebate.
DELAY, SLIP = 2.0, .01


def arrives(rows, n):
    """Index of the first quote an order sent at row n could hit, or None if there is a gap."""
    for k in range(n + 1, len(rows)):
        wait = rows[k]["t"] - rows[n]["t"]
        if wait >= DELAY - .5:
            return k if wait <= DELAY + 2 else None
    return None


def trade(m, slug, rows, entry, exit_, sides, real=False, slip=SLIP):
    """First signal in the window that fills. None if no usable trade."""
    for n, r in enumerate(rows[:-1]):
        for side in sides:
            s = view(r, side == "Up")
            if not entry(s):
                continue
            k = arrives(rows, n) if real else n + 1
            if k is None:
                continue
            fill_row = rows[k]
            cost = view(fill_row, side == "Up")["ask"]
            if fill_row["t"] - r["t"] > DELAY + 2 or not .02 <= cost <= .98:
                continue
            if real and cost > s["ask"] + slip + 1e-9:
                continue  # price ran away: limit order not filled
            sale = None
            if exit_:
                if rows[-1]["left"] > 10:
                    return None  # recording stopped mid-window: exit unknown, skip
                for j in range(k + 1, len(rows)):
                    v = view(rows[j], side == "Up")
                    hit = (("pct" in exit_ and v["bid"] >= cost * (1 + exit_["pct"]))
                           or ("stop" in exit_ and v["bid"] <= cost * (1 - exit_["stop"]))
                           or ("floor" in exit_ and v["bid"] <= exit_["floor"])
                           or ("margin" in exit_ and v["p"] is not None and v["bid"] - v["p"] >= exit_["margin"])
                           or ("drop" in exit_ and picky_stop(rows, k, j, side == "Up", cost, exit_)))
                    if hit and v["bid"] > 0:
                        if real:
                            late_k = arrives(rows, j)
                            sold = view(rows[late_k], side == "Up")["bid"] if late_k else 0
                            if sold <= 0:
                                continue
                            sale = sold
                        else:
                            sale = v["bid"]
                        break
            won = None
            if sale is None:
                value = settlement(slug)
                if value is None:
                    return None  # not settled yet; picked up next run
                won = value if side == "Up" else 1 - value
            # the 70% rebate written to older rows is taken back out by full_fee() when results are made
            fee = .0695 * (.3 if fill_row["t"] < 1798779600 and not real else 1.0)
            out = sale if sale is not None else won
            per_dollar = (out - cost - fee * cost * (1 - cost)
                          - (fee * sale * (1 - sale) if sale is not None else 0)) / cost
            return dict(t=fill_row["t"], slug=slug, side=side, cost=cost,
                        sale="" if sale is None else sale, unit=per_dollar, jump=abs(r["move"] or 0))
    return None


# Resting orders: we post our own price and wait. Counted as filled only if the market later
# offers 1c BETTER than our price, so the lucky fills at exactly our price are left out.
# No maker fee on Polymarket US, and no rebate at small volume.
def post_at_bid(s):
    return s["bid"]


MAKERS = {  # name: (window minutes, price to post or None)
    "rest: at best bid": (5, lambda s: post_at_bid(s) if .03 <= s["bid"] <= .97 else None),
    "rest: favorite 70-90c": (5, lambda s: post_at_bid(s) if .70 <= s["bid"] <= .90 else None),
    "rest: 3c under model": (5, lambda s: None if s["p"] is None else
                             min(s["bid"], math.floor((s["p"] - .03) * 100) / 100)),
    "rest: 15m at best bid": (15, lambda s: post_at_bid(s) if .03 <= s["bid"] <= .97 else None),
}
LIFE = 30  # seconds before an unfilled order is cancelled and reposted


def rest(rows, price_for, side):
    """First fill of a resting buy on one side, or None."""
    up, order, stop = side == "Up", None, None
    for n, r in enumerate(rows):
        s = view(r, up)
        if order:
            live_at, price = order
            if live_at is None:  # still travelling to the exchange
                if r["t"] - sent >= DELAY - .5:
                    order = (r["t"], price) if price < s["ask"] else None  # would cross: rejected
                continue
            if 0 < s["ask"] <= price - .01 + 1e-9:
                return dict(t=r["t"], cost=price)
            if stop is None and (r["t"] - live_at >= LIFE or r["left"] < 10):
                stop = r["t"] + DELAY  # cancel sent
            if stop is not None and r["t"] >= stop:
                order, stop = None, None
        elif r["left"] >= 30 and r["t"] - rows[0]["t"] >= 10:
            price = price_for(s)
            if price is not None and .02 <= price <= .98:
                order, sent = (None, round(price, 2)), r["t"]
    return None


# Copy of the profitable pair bots (mo-money, bosona, almach): resting bids on BOTH sides from
# 60s to 200s into a 5m window, about 10 shares a fill, and no more buying of a side that is ahead.
PAIR_BOTS = {  # name: (bids this far under the best bid, how many fills one side may lead by)
    "pair bot: at best bid": ((0,), 2),
    "pair bot: bid and 2c under": ((0, .02), 2),
    "pair bot: tight balance": ((0,), 1),
    # closer to what the wallets really do: the whole window, no balancing
    "pair bot: all window, no balancing": ((0, .02, .05), 10**9, 5, 285),
}
SHARES, REQUOTE = 10, 10


def pair_fills(rows, offsets, lead, first=60, last=200):
    """Every fill of the two-sided quoting in one window, with the same strict fill test."""
    fills, held, orders = [], {"Up": 0, "Down": 0}, {}
    for r in rows:
        age = 300 - r["left"]
        for side, other in (("Up", "Down"), ("Down", "Up")):
            s = view(r, side == "Up")
            for off in offsets:
                key = (side, off)
                o = orders.get(key)
                if o and o["live"] is None:  # still travelling
                    if r["t"] - o["sent"] >= DELAY - .5:
                        if o["price"] < s["ask"]:
                            o["live"] = r["t"]
                        else:
                            del orders[key]
                    continue
                if o and 0 < s["ask"] <= o["price"] - .01 + 1e-9:
                    fills.append(dict(t=r["t"], side=side, cost=o["price"]))
                    held[side] += 1
                    del orders[key]
                    continue
                if o and "stop" not in o and (r["t"] - o["live"] >= REQUOTE or age > last):
                    o["stop"] = r["t"] + DELAY  # cancel sent, still fillable until it arrives
                if o and r["t"] >= o.get("stop", float("inf")):
                    del orders[key]
                    o = None
                if not o and first <= age <= last and held[side] - held[other] < lead:
                    price = round(s["bid"] - off, 2)
                    if .03 <= price <= .97:
                        orders[key] = dict(price=price, sent=r["t"], live=None)
    return fills


def sizes(trades, kind):
    if kind == "flat":
        return [1.0] * len(trades)
    if kind == "jump":
        return [min(5, max(1, 1 + math.floor((t["jump"] - .25) / .05 + 1e-6))) for t in trades]
    size, out = 1, []
    for t in trades:
        out.append(size)
        size = min(size + 1, 5) if t["unit"] > 0 else (max(size - 1, 1) if kind == "step" else 1)
    return out


REAL = " ~real"
FIELDS = ["rule", "t", "slug", "side", "cost", "sale", "unit", "jump"]


def variants(name, sides):
    if name.startswith("JUMP"):
        return [(f"{name} [{label}]", allowed) for label, allowed in
                (("Up", ("Up",)), ("No", ("Down",)), ("Both", ("Up", "Down")))]
    return [(name, sides)]


MIN_TRADES = 30   # a rule needs this many realistic trades before it counts as proven


def verdict_section(all_trades, money):
    """Realistic results by first and second half of the data, with a trust flag."""
    times = sorted(t["t"] for t in all_trades)
    if not times:
        return ""
    mid = times[len(times) // 2]
    by = {}
    for t in all_trades:
        if t["rule"].endswith(REAL):
            by.setdefault(t["rule"][:-len(REAL)], []).append(t)
    rows = []
    for name, ts in by.items():
        a = [t["unit"] for t in ts if t["t"] < mid]
        b = [t["unit"] for t in ts if t["t"] >= mid]
        tot = sum(a) + sum(b)
        if len(ts) >= MIN_TRADES and min(len(a), len(b)) >= 10 and sum(a) > 0 and sum(b) > 0:
            flag = "holding up"
        elif len(ts) >= MIN_TRADES and tot > 0:
            flag = "watch: only one half is positive" if min(sum(a), sum(b)) <= 0 else "watch: few trades in one half"
        elif len(ts) >= MIN_TRADES:
            flag = "losing"
        else:
            flag = f"unproven: under {MIN_TRADES} trades"
        rows.append((tot, name, len(a), sum(a), len(b), sum(b), flag))
    rows.sort(reverse=True)
    proven = [r[1] for r in rows if r[6] == "holding up"]
    out = ["\n## Which results to trust (realistic fills, split by time)\n\n",
           "Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. "
           f"Holding up needs {MIN_TRADES}+ realistic trades, 10+ in each half of the data, and profit in both halves. "
           "Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.\n\n",
           f"Holding up so far: {len(proven)} rule(s)" + (", all in the 'SL 5m, 3 min left' group" if proven and all(p.startswith("SL 5m, 3 min") for p in proven) else "") + ".\n\n",
           "| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |\n"
           "|---|---|---|---|---|---|---|\n"]
    for tot, name, na, sa, nb, sb, flag in rows:
        out.append(f"| {name} | {money(tot)} | {na} | {money(sa)} | {nb} | {money(sb)} | {flag} |\n")
    return "".join(out)


# Combos: several rules at once, one bet per window, first rule listed wins the window.
COMBOS = {
    "COMBO: 5m underdog, else early exit": dict(
        rules=["5m underdog, 2 min left, 25-40c", "5m early exit, 4 min left, 85-95c, stop 30c"]),
    # Added Dec 20 2026 (picked after seeing the data: these are the forward tests)
    "COMBO + pause underdog 1h after 6 losses": dict(
        rules=["5m underdog, 2 min left, 25-40c", "5m early exit, 4 min left, 85-95c, stop 30c"],
        pause_after=6, pause_s=3600),
    "COMBO + no underdog 06-12 UTC (1-7 AM ET)": dict(
        rules=["5m underdog, 2 min left, 25-40c", "5m early exit, 4 min left, 85-95c, stop 30c"],
        skip_hours=range(6, 12)),
}


def combo_section(all_trades, money):
    out = ["\n## Combos (several rules at once, one bet per window)\n\n"
           "The first rule listed gets the window when more than one fires. Biggest drop = largest fall "
           "from a high point; lowest = lowest running total.\n\n"
           "| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |\n|---|---|---|---|---|---|---|\n"]
    for name, cfg in COMBOS.items():
        rules = cfg["rules"]
        first = rules[0]                     # the rule that pauses / skips hours
        for tag, suffix in (("simple", ""), ("realistic", REAL)):
            by_rule = {r: {} for r in rules}
            for t in all_trades:
                for rname in rules:
                    if t["rule"] == rname + suffix:
                        by_rule[rname].setdefault(t["slug"], t)
            slugs = sorted({sl for d in by_rule.values() for sl in d},
                           key=lambda sl: min(d[sl]["t"] for d in by_rule.values() if sl in d))
            units, run, peak, drop, low = [], 0.0, 0.0, 0.0, 0.0
            streak, until = 0, 0.0
            for sl in slugs:
                pick = None
                for rname in rules:
                    t = by_rule[rname].get(sl)
                    if not t:
                        continue
                    if rname == first:
                        hour = datetime.fromtimestamp(t["t"], timezone.utc).hour
                        if hour in cfg.get("skip_hours", ()) or t["t"] < until:
                            continue
                    pick = (rname, t)
                    break
                if not pick:
                    continue
                rname, t = pick
                u = t["unit"]
                if rname == first and cfg.get("pause_after"):
                    streak = streak + 1 if u < 0 else 0
                    if streak >= cfg["pause_after"]:
                        until, streak = t["t"] + cfg["pause_s"], 0
                units.append(u)
                run += u
                peak = max(peak, run)
                drop = max(drop, peak - run)
                low = min(low, run)
            out.append(f"| {name} | {tag} | {len(units)} | {sum(u > 0 for u in units)} | {money(sum(units))} | "
                       f"-${drop:.2f} | {money(low)} |\n")
    return "".join(out)


REBATE_END = 1798779600   # simple-fill rows before this were saved with a 70% fee rebate


def full_fee(t):
    """Jan 1 2027 (user OK): every result charges the full fee, like the live log. Saved rows stay as they are."""
    if t["t"] >= REBATE_END or t["rule"].endswith(REAL) or t["rule"] in MAKERS or t["rule"] in PAIR_BOTS:
        return t
    cost, sale = float(t["cost"]), float(t["sale"]) if t["sale"] != "" else 0.0
    t["unit"] -= .7 * .0695 * (cost * (1 - cost) + sale * (1 - sale)) / cost
    return t


RULE_A = "5m early exit, 4 min left, 85-95c, stop 30c"
RULE_B = "SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees"
LIMIT_FILE = "data/limit_test/rule_a.csv"   # under data/ so the record workflow saves it
LIMIT_FIELDS = ["limit_c", "t", "slug", "side", "cost", "sale", "unit"]


def limit_test(windows, latest):
    """Jan 1 2027 (user OK), paper only: rule A with a buy limit 1c vs 2c over the price seen (realistic fills)."""
    rows_out = []
    if os.path.exists(LIMIT_FILE):
        with open(LIMIT_FILE, newline="") as f:
            rows_out = list(csv.DictReader(f))
    have = {(r["slug"], int(r["limit_c"])) for r in rows_out}
    m, entry, exit_, sides = RULES[RULE_A]
    for (mm, slug), rows in windows.items():
        if mm != m or rows[0]["t"] + rows[0]["left"] > latest:
            continue
        if "on_minute" not in rows[0]:
            features(mm, slug, rows)
        for c in (1, 2):
            if (slug, c) not in have:
                t = trade(mm, slug, rows, entry, exit_, sides, real=True, slip=c / 100)
                if t:
                    rows_out.append({"limit_c": c, **{k: t[k] for k in LIMIT_FIELDS[1:]}})
    rows_out.sort(key=lambda r: (float(r["t"]), int(r["limit_c"])))
    os.makedirs(os.path.dirname(LIMIT_FILE), exist_ok=True)
    with open(LIMIT_FILE, "w", newline="") as f:
        w = csv.DictWriter(f, LIMIT_FIELDS)
        w.writeheader()
        w.writerows(rows_out)
    return rows_out


def live_section(all_trades, limits, money):
    """Paper next to the real bets, for the same dates only, then the 1c vs 2c limit test."""
    try:
        with open("data/live/trades.csv", newline="") as f:
            log = list(csv.DictReader(f))
    except FileNotFoundError:
        return ""
    stamp = lambda r: datetime.fromisoformat(r["time_utc"]).timestamp()
    buys = [r for r in log if r["mode"] == "live" and r["event"] == "buy"]
    if not buys:
        return ""
    begin, end = min(map(stamp, buys)), max(map(stamp, log))
    pl = {}
    for r in log:
        if r["mode"] == "live" and r["event"] in ("sell", "settle") and r["result"]:
            pl[r["slug"]] = pl.get(r["slug"], 0.0) + float(r["result"])
    day = lambda x: datetime.fromtimestamp(x, timezone.utc).strftime("%b %d %H:%M UTC")
    out = [f"\n## Live vs paper, same dates only\n\n{day(begin)} (first real bet) to {day(end)}. About $1 a bet, full fee everywhere. "
           "Paper also covers windows live skipped (calm markets, rule B after Dec 30, downtime).\n\n"
           "| Rule | Real bets | Real $ | Paper, same bets $ | Orders missed | Paper $ on missed | Paper, all windows | Paper $, all windows |\n"
           "|---|---|---|---|---|---|---|---|\n"]
    for label, name in (("A", RULE_A), ("B", RULE_B)):
        paper = {t["slug"]: t["unit"] for t in all_trades if t["rule"] == name and begin <= t["t"] <= end}
        mine = [b for b in buys if b["rule"] == label]
        got = [b["slug"] for b in mine if float(b["shares"] or 0) > 0 and b["slug"] in pl]
        missed = [b["slug"] for b in mine if float(b["shares"] or 0) == 0]
        out.append(f"| {label} | {len(got)} | {money(sum(pl[x] for x in got))} | {money(sum(paper.get(x, 0) for x in got))} | "
                   f"{len(missed)} | {money(sum(paper.get(x, 0) for x in missed))} | {len(paper)} | {money(sum(paper.values()))} |\n")
    out.append(f"\nReal total: {money(sum(pl.values()))}.\n")
    out.append("\n## Rule A buy limit test: 1c vs 2c over the price seen (paper only)\n\n"
               "Realistic fills. 'Extra' = trades only the 2c limit caught.\n\n"
               "| Period | 1c trades | 1c $ | 2c trades | 2c $ | Extra trades | Extra wins | Extra $ |\n|---|---|---|---|---|---|---|---|\n")
    for label, since in (("All data", 0), ("Since live", begin)):
        by = {c: {r["slug"]: float(r["unit"]) for r in limits if int(r["limit_c"]) == c and float(r["t"]) >= since} for c in (1, 2)}
        extra = [u for x, u in by[2].items() if x not in by[1]]
        out.append(f"| {label} | {len(by[1])} | {money(sum(by[1].values()))} | {len(by[2])} | {money(sum(by[2].values()))} | "
                   f"{len(extra)} | {sum(u > 0 for u in extra)} | {money(sum(extra))} |\n")
    return "".join(out)


def main():
    done = set(load_json("done.json") or [])
    windows = load_windows()
    latest = max((rows[-1]["t"] for rows in windows.values()), default=0)
    # finished and settled windows that have not been paper traded yet
    new = [(key, rows) for key, rows in windows.items()
           if key[1] not in done and rows[0]["t"] + rows[0]["left"] <= latest
           and settlement(key[1]) is not None]
    new.sort(key=lambda kv: kv[1][0]["t"])
    added = []
    # the realistic version keeps its own "already done" marks, so it also covers recent windows
    real_new = [(key, rows) for key, rows in windows.items()
                if "real:" + key[1] not in done and rows[0]["t"] + rows[0]["left"] <= latest
                and settlement(key[1]) is not None]
    real_new.sort(key=lambda kv: kv[1][0]["t"])
    for (m, slug), rows in real_new:
        features(m, slug, rows)
        for name, (mm, entry, exit_, sides) in RULES.items():
            if mm == m:
                for full, allowed in variants(name, sides):
                    t = trade(m, slug, rows, entry, exit_, allowed, real=True)
                    if t:
                        added.append(dict(rule=full + REAL, **t))
        done.add("real:" + slug)
    for (m, slug), rows in windows.items():
        if ("rest:" + slug in done or rows[0]["t"] + rows[0]["left"] > latest
                or settlement(slug) is None):
            continue
        features(m, slug, rows)
        for name, (mm, price_for) in MAKERS.items():
            for side in ("Up", "Down"):
                f = rest(rows, price_for, side) if mm == m else None
                if f:
                    value = settlement(slug)
                    won = value if side == "Up" else 1 - value
                    added.append(dict(rule=name, t=f["t"], slug=slug, side=side, cost=f["cost"],
                                      sale="", unit=(won - f["cost"]) / f["cost"], jump=0))
        done.add("rest:" + slug)
    for (m, slug), rows in windows.items():
        if (m != 5 or "pair:" + slug in done or rows[0]["t"] + rows[0]["left"] > latest
                or settlement(slug) is None):
            continue
        features(m, slug, rows)
        for name, cfg in PAIR_BOTS.items():
            for f in pair_fills(rows, *cfg):
                value = settlement(slug)
                won = value if f["side"] == "Up" else 1 - value
                added.append(dict(rule=name, t=f["t"], slug=slug, side=f["side"], cost=f["cost"],
                                  sale="", unit=won - f["cost"], jump=0))  # profit per share
        done.add("pair:" + slug)
    for (m, slug), rows in windows.items():
        if ("stop:" + slug in done or rows[0]["t"] + rows[0]["left"] > latest
                or settlement(slug) is None):
            continue
        features(m, slug, rows)
        for name, (mm, entry, exit_, sides) in STOP_RULES.items():
            if mm == m:
                for real in (False, True):
                    t = trade(m, slug, rows, entry, exit_, sides, real=real)
                    if t:
                        added.append(dict(rule=name + (REAL if real else ""), **t))
        done.add("stop:" + slug)
    for (m, slug), rows in new:
        features(m, slug, rows)
        for name, (mm, entry, exit_, sides) in RULES.items():
            if mm != m:
                continue
            for full, allowed in variants(name, sides):
                t = trade(m, slug, rows, entry, exit_, allowed)
                if t:
                    added.append(dict(rule=full, **t))
        done.add(slug)

    exists = os.path.exists("paper_trades.csv")
    with open("paper_trades.csv", "a", newline="") as f:
        w = csv.DictWriter(f, FIELDS)
        if not exists:
            w.writeheader()
        w.writerows(added)
    with open("paper_trades.csv", newline="") as f:
        all_trades = [full_fee(dict(r, t=float(r["t"]), unit=float(r["unit"]), jump=float(r["jump"])))
                      for r in csv.DictReader(f)]
    table = []
    for name, (m, entry, exit_, sides) in {**RULES, **STOP_RULES}.items():
        for full, _ in variants(name, sides):
            trades = sorted((t for t in all_trades if t["rule"] == full), key=lambda t: t["t"])
            hard = [t["unit"] for t in all_trades if t["rule"] == full + REAL]
            row = [full, len(trades), sum(t["unit"] > 0 for t in trades), len(hard), sum(hard)]
            for kind in ("flat", "jump", "reset", "step"):
                if kind == "jump" and not name.startswith("JUMP"):
                    row.append(None)
                    continue
                row.append(sum(z * t["unit"] for z, t in zip(sizes(trades, kind), trades)))
            table.append(row)
    json.dump(sorted(done), open("done.json", "w"))
    money = lambda v: "" if v is None else f"{'+' if v >= 0 else '-'}${abs(v):.2f}"
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    with open("results.md", "w") as f:
        f.write(f"# Paper results\n\nUpdated {now}. {sum(':' not in d for d in done)} windows traded. No real money.\n"
                "Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.\n\n"
                "**Realistic** = 2s order delay, limit 1c above the price seen (else missed), and every column charges the full fee with no rebate. Its trade count can cover a few more windows than the first column.\n\n"
                "| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |\n"
                "|---|---|---|---|---|---|---|---|---|\n")
        for name, n, wins, hn, hard, *nets in table:
            f.write(f"| {name} | {n} | {wins} | {money(nets[0])} | {hn} | {money(hard)} | "
                    + " | ".join(money(v) for v in nets[1:]) + " |\n")
    with open("results.md", "a") as f:
        f.write("\n## Resting orders (we post a price and wait)\n\n"
                "A fill counts only if the market moved 1c past our price. Up and down are separate orders.\n\n"
                "| Rule | Fills | Wins | Flat $1 |\n|---|---|---|---|\n")
        for name in MAKERS:
            got = [t["unit"] for t in all_trades if t["rule"] == name]
            f.write(f"| {name} | {len(got)} | {sum(u > 0 for u in got)} | {money(sum(got))} |\n")
    with open("results.md", "a") as f:
        f.write(f"\n## Pair bot copies ({SHARES} shares a fill)\n\n"
                "Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.\n\n"
                "| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |\n|---|---|---|---|---|---|\n")
        for name in PAIR_BOTS:
            got = [t for t in all_trades if t["rule"] == name]
            by = {}
            for t in got:
                by.setdefault(t["slug"], {"Up": [], "Down": []})[t["side"]].append(float(t["cost"]))
            pairs = cost = 0
            for w in by.values():
                n = min(len(w["Up"]), len(w["Down"]))
                if n:
                    pairs += n
                    cost += n * (sum(w["Up"]) / len(w["Up"]) + sum(w["Down"]) / len(w["Down"]))
            f.write(f"| {name} | {len(got)} | ${SHARES * sum(float(t['cost']) for t in got):.2f} | "
                    f"{money(SHARES * sum(t['unit'] for t in got))} | {pairs * SHARES} | "
                    f"{f'{100 * cost / pairs:.0f}c' if pairs else '-'} |\n")
    with open("results.md", "a") as f:
        f.write(verdict_section(all_trades, money))
    with open("results.md", "a") as f:
        f.write(combo_section(all_trades, money))
    try:    # a problem here must never stop the main results being saved
        section = live_section(all_trades, limit_test(windows, latest), money)
        with open("results.md", "a") as f:
            f.write(section)
    except Exception as e:  # noqa
        print("live vs paper section skipped:", repr(e))
    json.dump(SETTLED, open("settled.json", "w"))
    json.dump(SIGMA, open("sigma.json", "w"))
    print(f"{len(new)} new windows, {len(RULES)} rules, {len(all_trades)} paper trades so far")


if __name__ == "__main__":
    main()
