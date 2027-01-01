"""Records everything that is live on Polymarket US, so a new idea can be tested on days that already happened. RECORD ONLY: no bets, no
order code. The account's key is used for one thing, opening the price stream (see sign_in in tennis_stream/tstream.py).

What goes into each half-hour file (times are unix seconds, when we received it):
  quotes.csv   best buy and sell price and how many orders wait there, each time it changes (games: up to 2 a second, coins: every
               change in the last 90 seconds and otherwise every 2 seconds)
  trades.csv   every trade: price, shares, whether the buyer or the seller was in a hurry
  scores.csv   Polymarket US's own score, clock, spread and total line of each live game
  feed.csv     the fast score feed, every sport, with points and server in tennis
  info.csv     one row per market: names, start, league, tournament, and the price to beat for coins
  results.csv  how each market settled
  news.csv     injury status changes in NBA, NHL, NFL, college football and WNBA, with the time we first saw them (ESPN's public list,
               status only). first=1 rows are what was already known when the recorder started
Games are followed from 3 hours before the start (at most one price every 3 seconds until they begin).
Files go to this repo's Releases page (tape-YYYY-wNN), not into the code, so the other bots stay quick to start."""
import csv, io, json, os, signal, subprocess, sys, threading, time, zipfile
from datetime import datetime, timezone
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, f"{HERE}/../tennis_stream")
import tstream as T
from tstream import get, js, log, val

COLS = dict(quotes="ts slug bid ask bid_orders ask_orders last".split(), trades="ts slug price shares taker traded_at".split(), scores="ts event score period clock spread total".split(),
            feed="ts league game slug home away score period clock live ended extra".split(), info="ts slug event league type long short start tournament game target".split(), results="ts slug settlement".split(), news="ts first league team player status reported".split())
COINS, KINDS, HOURLY = "btc eth sol xrp doge bnb zec hype".split(), {"5m": 300, "15m": 900, "1h": 3600, "1d": 86400}, ("btc", "eth", "sol", "xrp")
SAVE_EVERY, CHUNK, AHEAD = 1800, 90, 3 * 3600
NEWS = {"nba": "basketball/nba", "nhl": "hockey/nhl", "nfl": "football/nfl", "cfb": "football/college-football", "wnba": "basketball/wnba"}


def coin_markets(now):
    """{market: (coin, kind, end)} open right now. Daily ones run from 22:00 to 22:00 UTC."""
    out = {}
    for k, w in KINDS.items():
        off = 79200 if k == "1d" else 0
        start = (int(now) - off) // w * w + off
        for c in COINS:
            if k in ("1h", "1d") and c not in HOURLY:
                continue
            pre = "cpc-btc" if c == "btc" else f"cpc{c}-{c}"
            out[f"{pre}-updown-{k}-{datetime.fromtimestamp(start, timezone.utc):%Y-%m-%d-%H%Mz}"] = (c, k, start + w)
    return out


class Tape:
    def __init__(self):
        self.lock, self.quit, self.rows = threading.RLock(), False, {k: [] for k in COLS}
        self.soon, self.hurt = {}, None
        self.want, self.coins, self.last, self.held, self.score, self.feed, self.known, self.ended, self.settled = {}, {}, {}, {}, {}, {}, set(), {}, set()
        self.count, self.errors, self.scores_at, self.conns = {k: 0 for k in COLS}, {}, 0, {}

    def add(self, kind, *v):
        self.rows[kind].append(v)
        self.count[kind] += 1

    def trouble(self, e, where):
        k = f"{where} {type(e).__name__}"
        self.errors[k] = self.errors.get(k, 0) + 1

    # ---- what is live
    def events(self):
        now, live = time.time(), {}
        for off in range(0, 1000, 100):
            d = get(T.US + "/events", closed="false", active="true", live="true", limit=100, offset=off, _=time.time_ns())
            if d is None:
                return                                                      # a failed look must not read as "everything ended"
            e = d.get("events") or []
            for v in e:
                s = v.get("eventState") or {}
                if not s.get("live") or s.get("ended"):
                    continue
                ms = [m for m in v.get("markets") or [] if m.get("sportsMarketType") and m["sportsMarketType"] != "futures" and not m.get("closed")]
                if not ms:
                    continue
                k = (s.get("score"), s.get("period"), s.get("mainSpreadLine"), s.get("mainTotalLine"))
                with self.lock:
                    if self.score.get(v["slug"]) != k:
                        self.score[v["slug"]] = k
                        self.add("scores", round(now, 1), v["slug"], k[0], k[1], s.get("elapsed"), k[2], k[3])
                    for m in ms:
                        live[m["slug"]] = 1
                        self.meet(v, m, now)
            if len(e) < 100:
                break
        with self.lock:
            for s in set(self.want) - set(live):
                self.ended[s] = now
            self.want = live
            for s in live:
                self.soon.pop(s, None)

    def meet(self, v, m, now):
        """First time we see a market: save who plays, when, and where."""
        if m["slug"] in self.known:
            return
        self.known.add(m["slug"])
        s, sd = v.get("eventState") or {}, m.get("marketSides") or []
        a = next((x for x in sd if x.get("long")), sd[0] if sd else {})
        b = next((x for x in sd if x is not a), {})
        self.add("info", round(now, 1), m["slug"], v["slug"], v["slug"].split("-")[0], m["sportsMarketType"], a.get("description"), b.get("description"), v.get("startTime"),
                 (s.get("tennisState") or {}).get("tournamentName") or "", s.get("gameId") or "", "")

    def upcoming(self):
        now, iso, out = time.time(), lambda t: datetime.fromtimestamp(t, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), {}
        for off in range(0, 1000, 100):
            d = get(T.US + "/events", closed="false", active="true", limit=100, offset=off, startTimeMin=iso(now - 1800), startTimeMax=iso(now + AHEAD), _=time.time_ns())
            if d is None:
                return
            e = d.get("events") or []
            for v in e:
                for m in v.get("markets") or []:
                    if "winner" in str(m.get("sportsMarketType")) and not m.get("closed"):
                        out[m["slug"]] = 1
                        with self.lock:
                            self.meet(v, m, now)
            if len(e) < 100:
                break
        with self.lock:
            self.soon = {s: 1 for s in out if s not in self.want}

    def injuries(self):
        new = {}
        for lg, path in NEWS.items():
            d = get(f"https://site.api.espn.com/apis/site/v2/sports/{path}/injuries", tries=2)
            if d is None:
                return                                                      # all lists or none, so a miss never looks like a recovery
            for t in d.get("injuries") or []:
                for p in t.get("injuries") or []:
                    new[(lg, t.get("displayName") or "", (p.get("athlete") or {}).get("displayName") or "")] = (p.get("status") or "", p.get("date") or "")
        now = round(time.time(), 1)
        with self.lock:
            old = self.hurt or {}
            for k, v in new.items():
                if old.get(k) != v:
                    self.add("news", now, int(self.hurt is None), *k, *v)
            for k in set(old) - set(new):
                self.add("news", now, 0, *k, "off the list", "")
            self.hurt = new

    def coin_round(self):
        now, c = time.time(), coin_markets(time.time())
        with self.lock:
            for s in set(self.coins) - set(c):
                self.ended[s] = now
            self.coins = c
            new = [s for s in c if s not in self.known]
            self.known.update(new)
        for s in new:
            m = (get(f"{T.US}/market/slug/{s}", _=time.time_ns()) or {}).get("market") or {}
            p = (m.get("assetPriceTerms") or {}).get("priceToBeat")
            with self.lock:
                self.add("info", round(now, 1), s, s, c[s][0], "coin " + c[s][1], "Up", "Down", c[s][2] - KINDS[c[s][1]], "", "", val(p) if p else "")
            time.sleep(.15)

    def settle(self):
        """Results of what ended a while ago, a few at a time."""
        with self.lock:
            todo = [s for s, t in self.ended.items() if time.time() - t > 90][:40]
        for s in todo:
            r = (get(f"{T.US}/markets/{s}/settlement", tries=1, _=time.time_ns()) or {}).get("settlement")
            with self.lock:
                if r is not None:
                    self.add("results", round(time.time(), 1), s, val(r))
                    self.ended.pop(s, None)
                elif time.time() - self.ended.get(s, 0) > 6 * 3600:
                    self.ended.pop(s, None)
                elif s in self.ended:
                    self.ended[s] = self.ended.pop(s)                      # to the back of the line
            time.sleep(.2)

    # ---- prices and trades
    def message(self, text, now=None):
        d, now = json.loads(text), now or time.time()
        if "trade" in d:
            t = d["trade"]
            with self.lock:
                self.add("trades", round(now, 3), t["marketSlug"], val(t["price"]), val(t["quantity"]), "buy" if "BUY" in str((t.get("taker") or {}).get("side")) else "sell", t.get("tradeTime", "")[11:23])
        elif "marketDataLite" in d:
            q = d["marketDataLite"]
            s, p = q["marketSlug"], lambda k: val(q[k]) if q.get(k) else ""
            v = (p("bestBid"), p("bestAsk"), q.get("bidDepth"), q.get("askDepth"), p("lastTradePx"))
            if q.get("state") not in (None, "MARKET_STATE_OPEN"):
                v = ("", "", 0, 0, v[4])
            with self.lock:
                self.quote(s, v, now)

    def quote(self, s, v, now):
        """Saved when the best prices change, not more often than the market's own rhythm; what is held back is saved a moment later."""
        t, old = self.last.get(s, (0, None))
        if old == v[:2]:
            self.held.pop(s, None)
            return
        c = self.coins.get(s)
        gap = (0 if c[2] - now < 90 else 2) if c else 3 if s in self.soon else .5
        if now - t < gap:
            self.held[s] = (v, t + gap)
            return
        self.held.pop(s, None)
        self.last[s] = (now, v[:2])
        self.add("quotes", round(now, 3), s, *v)

    def release(self):
        now = time.time()
        with self.lock:
            for s, (v, t) in list(self.held.items()):
                if now >= t:
                    self.quote(s, v, now)

    def prices(self, n):
        """One connection for games (n=0) and one for coins (n=1), so a busy one can't slow the other."""
        import websocket
        from websocket import ABNF
        while not self.quit:
            w, have, born, ping, alive = None, set(), time.time(), 0, time.time()
            try:
                w = websocket.create_connection(T.WS_HOST + T.WS_PATH, timeout=1, header=T.sign_in(), **T.proxy())
                self.conns[n] = self.conns.get(n, 0) + 1
                while not self.quit and time.time() - born < 3600:
                    now = time.time()
                    with self.lock:
                        new = [s for s in (self.coins if n else {**self.want, **self.soon}) if s not in have]
                    for i in range(0, len(new), CHUNK):
                        for k in ("MARKET_DATA_LITE", "TRADE"):
                            w.send(json.dumps({"subscribe": {"requestId": f"{k[:1]}{time.time_ns()}", "subscriptionType": "SUBSCRIPTION_TYPE_" + k, "marketSlugs": new[i:i + CHUNK]}}))
                    have.update(new)
                    if now - ping > 15:
                        ping = now
                        w.ping()
                    if now - alive > 45:
                        raise TimeoutError
                    try:
                        op, data = w.recv_data(control_frame=True)
                    except websocket.WebSocketTimeoutException:
                        continue
                    alive = time.time()
                    if op == ABNF.OPCODE_CLOSE:
                        raise ConnectionError
                    if op == ABNF.OPCODE_TEXT and data:
                        self.message(data.decode())
            except Exception as e:                                          # never print the request: it holds the key id
                self.trouble(e, "prices")
                time.sleep(3)
            finally:
                if w:
                    w.close()

    # ---- fast scores
    def on_feed(self, g, now):
        if not isinstance(g, dict):
            return
        k = str(g.get("gameId") or g.get("slug") or "")
        x = (g.get("liveState") or {})
        x = x.get(x.get("sport")) if isinstance(x.get(x.get("sport")), dict) else x
        v = (g.get("score"), g.get("period"), g.get("live"), g.get("ended"), json.dumps(x, separators=(",", ":"), sort_keys=True) if x else "")
        with self.lock:
            if k and self.feed.get(k) != v:
                self.feed[k] = v
                self.add("feed", round(now, 2), g.get("leagueAbbreviation"), k, g.get("slug") or "", g.get("homeTeam") or "", g.get("awayTeam") or "", v[0], v[1], g.get("elapsed") or "", int(bool(v[2])), int(bool(v[3])), v[4])

    def listen(self):
        import websocket
        while not self.quit:
            w = None
            try:
                w = websocket.create_connection(T.SCORES, timeout=10, **T.proxy())
                self.scores_at = time.time()
                while not self.quit:
                    try:
                        t = w.recv()
                    except websocket.WebSocketTimeoutException:
                        if time.time() - self.scores_at > 90:
                            raise
                        continue
                    self.scores_at = time.time()
                    if t == "ping":
                        w.send("pong")
                        continue
                    d = json.loads(t) if t else []
                    for g in d if isinstance(d, list) else [d]:
                        self.on_feed(g, time.time())
            except Exception as e:
                self.trouble(e, "scores")
                time.sleep(3)
            finally:
                if w:
                    w.close()

    # ---- saving
    def pack(self):
        with self.lock:
            rows, self.rows = self.rows, {k: [] for k in COLS}
        if not any(rows.values()):
            return None, rows
        b = io.BytesIO()
        with zipfile.ZipFile(b, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
            for k, r in rows.items():
                s = io.StringIO()
                w = csv.writer(s)
                w.writerow(COLS[k])
                w.writerows(r)
                z.writestr(k + ".csv", s.getvalue())
        return b.getvalue(), rows

    def save(self):
        data, rows = self.pack()
        if data is None:
            return
        now = datetime.now(timezone.utc)
        y, wk, _ = now.isocalendar()
        tag, name = f"tape-{y}-w{wk:02d}", f"tape_{now:%Y-%m-%d_%H%M%S}.zip"
        path = f"/tmp/{name}"
        with open(path, "wb") as f:
            f.write(data)
        run = lambda *a: subprocess.run(["gh", *a], capture_output=True, text=True, timeout=180, cwd=HERE)
        for i in range(4):
            r = run("release", "upload", tag, path, "--clobber")
            if r.returncode == 0:
                log("saved", name, f"{len(data) / 1e6:.2f} MB", {k: len(v) for k, v in rows.items()}, "errors", self.errors)
                os.remove(path)
                return
            if "not found" in (r.stderr or "").lower():
                run("release", "create", tag, "--title", f"Recorded prices, trades and scores, {y} week {wk}", "--notes", "Half-hour files from tape/tape.py. Record only.", "--latest=false")
            time.sleep(2 + 3 * i)
        log("could not save, keeping it for the next try:", (r.stderr or "")[:200])
        with self.lock:
            for k, v in rows.items():
                self.rows[k] = v + self.rows[k]

    def every(self, seconds, job, name):
        def loop():
            while not self.quit:
                try:
                    job()
                except Exception as e:
                    self.trouble(e, name)
                t = time.time() + seconds
                while time.time() < t and not self.quit:
                    time.sleep(min(.5, seconds))
        threading.Thread(target=loop, daemon=True).start()

    def run(self, seconds):
        stop, save_at = time.time() + seconds, time.time() + 420                 # the first file soon, to see that it works
        self.every(20, self.events, "events")
        self.every(3, self.coin_round, "coins")
        self.every(180, self.upcoming, "upcoming")
        self.every(240, self.injuries, "news")
        self.every(30, self.settle, "results")
        self.every(.25, self.release, "release")
        for f, a in ((self.listen, ()), (self.prices, (0,)), (self.prices, (1,))):
            threading.Thread(target=f, args=a, daemon=True).start()
        log("recording, no orders possible")
        while time.time() < stop and not self.quit:
            if time.time() > save_at:
                save_at = time.time() + SAVE_EVERY
                self.save()
            time.sleep(.5)
        self.quit = True
        self.save()


if __name__ == "__main__":
    x = Tape()
    for g in (signal.SIGTERM, signal.SIGINT):
        signal.signal(g, lambda *_: setattr(x, "quit", True))
    x.run(float(os.environ.get("RUN_SECONDS") or 340 * 60))
