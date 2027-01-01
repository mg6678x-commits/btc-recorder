"""New tennis model on Polymarket US's live price stream, PAPER ONLY. There is no code here that can place an order.

The stream needs the account's API key even just to watch prices. The key is used for one thing: signing the request that opens
the market-data stream (see sign_in). Same model and same betting rule as the locked version (market-recorder repo, form/), but:
  - scores and prices are pushed to us the moment they change, instead of one look a minute
  - the prices are Polymarket US's own book, the one a real bet would go to
  - each bet is pretended to reach the book after 0.2, 1, 5 and 60 seconds, so we see how many get away and what speed is worth
Five rules side by side, one $1 bet a match each:
  any    the first time a side priced 50-95c has a 5%+ edge after the fee, whenever that happens
  fresh  the same, but only at the moment a game has just ended. The model doesn't know the points inside a game and the
         market does, so some "edges" in the middle of a game are really just the market knowing more.
  own    like "any", with the model taught only on matches our own bot recorded (own.json, from market-recorder form/own.py)
  points like "any" from Jan 1, 6 PM ET, but the chance also counts the points in the current game and who is serving (see with_points)
  calm   like "any" from Jan 1, 6:15 PM ET, but only after the edge has been there for 20 seconds with no new game and no drop in
         price. Our recorder showed prices move 5-10 seconds before the score reaches us, so a sudden "edge" is often an old score
The fast score feed has no points for ATP and WTA matches, so those come from Polymarket US's own match page, asked every 4 seconds."""
import base64, csv, json, os, random, re, signal, statistics, subprocess, threading, time, unicodedata
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import requests
import numpy as np
from model import G, Model

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = f"{HERE}/data"
WS_HOST, WS_PATH = "wss://api.polymarket.us", "/v1/ws/markets"
SCORES = "wss://sports-api.polymarket.com/ws"
GAMMA, HISTORY, US = "https://gamma-api.polymarket.com", "https://data-api.polymarket.com/v2/prices-history", "https://gateway.polymarket.us/v1"
EDGE, LOW, HIGH, SLIP, SPREAD = .05, .5, .95, .0101, .12           # same as the locked version
DELAYS, RULES, SAVE_EVERY = (.2, 1, 5, 60), ("any", "fresh", "own", "points", "calm"), 600
CALM = 20
MODELS = {"men": Model(.62, .055), "women": Model(.56, .055)}
OWN = {g: Model(v["base"], v["spread"]) for g, v in json.load(open(f"{HERE}/own.json"))["groups"].items()}
COLS = ["rule", "time_utc", "slug", "us_slug", "match", "pick", "side", "level", "tour", "group", "score", "points", "serving", "score_age", "prior", "seen", "ordinary", "chance", "edge",
        "payout"] + [f"{k}_{d}" for d in DELAYS for k in ("price", "profit")]
fee = lambda p: .0695 * p * (1 - p)
val = lambda x: float(x["value"] if isinstance(x, dict) else x)
utc = lambda t: datetime.fromtimestamp(t, timezone.utc).isoformat(timespec="seconds")
words = lambda s: set(re.sub(r"[^a-z ]", " ", unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().lower()).split())
js = lambda v: json.loads(v) if isinstance(v, str) else v
http = requests.Session()
http.mount("https://", requests.adapters.HTTPAdapter(pool_maxsize=16))


def log(*a):
    print(datetime.now(timezone.utc).strftime("%H:%M:%S"), *a, flush=True)


def get(url, tries=3, **q):
    for i in range(tries):
        try:
            r = http.get(url, params=q, timeout=12)
            if r.status_code == 200:
                return r.json()
            if r.status_code == 404:
                return None
        except (requests.RequestException, ValueError):
            pass
        time.sleep(1 + 2 * i)
    return None


def sign_in():
    """Headers that open the market-data stream, and nothing else."""
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
    ts = str(int(time.time() * 1000))
    key = Ed25519PrivateKey.from_private_bytes(base64.b64decode(os.environ["PM_US_SECRET"])[:32])
    return {"X-PM-Access-Key": os.environ["PM_US_KEY_ID"], "X-PM-Timestamp": ts, "X-PM-Signature": base64.b64encode(key.sign(f"{ts}GET{WS_PATH}".encode())).decode()}


def proxy():
    from urllib.parse import urlparse
    u = urlparse(os.environ.get("HTTPS_PROXY", ""))
    o = dict(http_proxy_host=u.hostname, http_proxy_port=u.port, proxy_type="http") if u.hostname else {}
    if u.hostname and os.environ.get("SSL_CERT_FILE"):
        o["sslopt"] = {"ca_certs": os.environ["SSL_CERT_FILE"]}
    return o


def over(a, b):
    return max(a, b) >= 6 and abs(a - b) >= 2 or sorted((a, b)) == [6, 7]


def parse(score):
    """[(home games, away games), ...] or None. Same reading as the tennis bot: nothing before 3 games in a first set."""
    z = [(int(a), int(b)) for a, b in re.findall(r"(\d{1,2})\s*-\s*(\d{1,2})", re.sub(r"\([^)]*\)", "", score or ""))]
    if not z or len(z) > 3 or any(max(s) > 7 for s in z) or len(z) == 1 and max(z[0]) <= 2:
        return None
    return z


def chance(tour, prior, z, own=None, memo={}):
    """Home's chance, or None if the score can't be used. own = group of the model taught on our own matches."""
    k = (tour, round(prior, 3), tuple(z), own)
    if k not in memo:
        done = [s for s in z if over(*s)]
        cur = z[-1] if len(z) > len(done) else (0, 0)
        ok = tour in MODELS and max(cur) <= 6 and len(done) < 3 and len(z) - len(done) <= 1
        memo[k] = (OWN[own] if own else MODELS[tour]).chance(min(max(prior, .03), .97), done, cur) if ok else None
    return memo[k]


def game_from(a, b, p):
    """Server's chance to win the game from a-b points (0-4, 4 = advantage) when each point is won with chance p (numpy array)."""
    if a >= 3 and b >= 3:
        d = p * p / (p * p + (1 - p) ** 2)                          # from deuce
        return d if a == b else p + (1 - p) * d if a > b else p * d
    if a >= 4:
        return np.ones_like(p)
    if b >= 4:
        return np.zeros_like(p)
    return p * game_from(a + 1, b, p) + (1 - p) * game_from(a, b + 1, p)


POINTS = {"0": 0, "15": 1, "30": 2, "40": 3, "A": 4, "AD": 4, "ADV": 4}


def with_points(tour, prior, z, pts, srv, memo={}):
    """Home's chance when the points and the server are known, else None. Same model: what each player's level today might be is
    learned from the score, then the current game is played out from the points it is at. No tiebreaks, no games just over."""
    h, _, a = (pts or "").upper().partition("-")
    done = [s for s in z if over(*s)]
    cur = z[-1] if len(z) > len(done) else (0, 0)
    if tour not in MODELS or h not in POINTS or a not in POINTS or srv not in ("home", "away") or cur == (6, 6) or max(cur) > 6 or len(done) > 2 or len(z) - len(done) > 1:
        return None
    k = (tour, round(prior, 3), tuple(z), h, a, srv)
    if k not in memo:
        m, home = MODELS[tour], srv == "home"
        w = m.post(min(max(prior, .03), .97), done, cur)
        p = np.clip(m.base + (G if home else -G) / 2, .02, .98)     # chance the server wins a point, for each possible level
        mine, other = (POINTS[h], POINTS[a]) if home else (POINTS[a], POINTS[h])
        w = w * p ** min(mine, 3) * (1 - p) ** min(other, 3)        # points already played also say who is stronger today
        w /= w.sum()
        g = game_from(mine, other, p)
        g = g if home else 1 - g                                    # chance home wins this game
        first = int(not home) if sum(cur) % 2 == 0 else int(home)   # who served first in this set: 0 = home
        v = g * m.V[first][cur[0] + 1, cur[1]] + (1 - g) * m.V[first][cur[0], cur[1] + 1]
        sa = sum(x > y for x, y in done)
        sb = len(done) - sa
        memo[k] = float((w * (v * m.M[sa + 1, sb] + (1 - v) * m.M[sa, sb + 1])).sum())
    return memo[k]


def same_match(sides, home, away):
    """True if home is the first side, False if the second, None if it's another match or unclear."""
    hit = lambda a, b: len(words(a) & words(b))
    score = lambda a, b: a + b if a and b else 0                  # both players must match; more shared names wins (two Annas)
    straight, crossed = score(hit(sides[0], home), hit(sides[1], away)), score(hit(sides[1], home), hit(sides[0], away))
    return None if straight == crossed else straight > crossed


def level_of(slug, *texts):
    if slug.startswith("utr"):
        return "UTR"
    m = re.search(r"\b([MW]\d{2,3})\b", " ".join(t or "" for t in texts))
    return m[1] if m else slug.split("-")[0].upper()


def tour_of(slug, *texts):
    t = (slug + " " + " ".join(x or "" for x in texts)).lower()
    return "women" if "wta" in t or "itfwo" in t or "women" in t or re.search(r"\bw\d{2,3}\b", t) else "men"


def cost(levels, limit, money=1.0):
    """Average price of spending $1 at or under the limit, or None if there isn't enough on offer."""
    left, shares = money, 0
    for p, q in sorted(levels):
        if p > limit or p <= 0:
            break
        use = min(left, p * q)
        shares, left = shares + use / p, left - use
        if left <= 1e-9:
            return money / shares
    return None


def lessons(r):
    return r["level"] not in ("W15", "W35") and len(re.findall(r"\d+-\d+", r["score"])) < 3


def spread(rows):
    g = {}
    for day, x in rows:
        g.setdefault(day, []).append(x)
    if len(g) < 5:
        return "too few days yet"
    g, rnd, z = list(g.values()), random.Random(1), []
    for _ in range(1000):
        s = [x for _ in g for x in rnd.choice(g)]
        z.append(100 * sum(s) / len(s))
    z.sort()
    return f"{z[50]:+.0f}% to {z[950]:+.0f}%"


class Bot:
    def __init__(self, out=OUT):
        self.out, self.lock, self.quit = out, threading.RLock(), False
        os.makedirs(out, exist_ok=True)
        try:
            self.state = json.load(open(f"{out}/state.json"))
        except (OSError, ValueError):
            self.state = {"since": utc(time.time()), "open": [], "done": {}, "msgs": 0, "lag": [], "matches": 0, "errors": {}}
        self.M, self.by_us, self.books, self.tried, self.ids, self.ids_at, self.us, self.us_at = {}, {}, {}, {}, {}, 0, [], 0
        self.alive, self.scores_at, self.busy, self.pool, self.save_at, self.closing = 0, 0, 0, ThreadPoolExecutor(8), time.time() + SAVE_EVERY, False
        self.extra = []

    def trouble(self, what):
        self.state["errors"][what] = self.state["errors"].get(what, 0) + 1
        log("problem:", what)

    # ---- which match is this, on both sites
    def refresh_ids(self):
        if time.time() - self.ids_at < 120:
            return
        self.ids_at = time.time()
        for s in ("atp", "wta", "utr-games"):
            for off in range(0, 1000, 100):
                e = get(GAMMA + "/events", series_slug=s, closed="false", limit=100, offset=off) or []
                self.ids.update({str(v["gameId"]): v["slug"] for v in e if v.get("gameId") and v.get("slug")})
                if len(e) < 100:
                    break

    def refresh_us(self):
        if time.time() - self.us_at < 90:
            return
        self.us_at, out = time.time(), []
        for off in range(0, 2000, 100):
            e = (get(US + "/events", closed="false", active="true", limit=100, offset=off, tagSlug="tennis", _=time.time_ns()) or {}).get("events") or []
            for v in e:
                for m in v.get("markets") or []:
                    sd = m.get("marketSides") or []
                    if str(m.get("slug", "")).startswith("aec-") and len(sd) == 2 and not m.get("closed") and not any("/" in s.get("description", "") for s in sd):
                        long = next((s for s in sd if s.get("long")), sd[0])
                        short = next(s for s in sd if s is not long)
                        out.append(dict(slug=m["slug"], long=long["description"], short=short["description"], start=v.get("startTime") or "", event=((v.get("eventState") or {}).get("tennisState") or {}).get("tournamentName") or ""))
            if len(e) < 100:
                break
        if out:
            self.us = out

    def find_us(self, home, away):
        now, hits = time.time(), []
        for u in self.us:
            s = same_match((u["long"], u["short"]), home, away)
            if s is not None:
                try:
                    gap = abs(datetime.fromisoformat(u["start"].replace("Z", "+00:00")).timestamp() - now)
                except ValueError:
                    gap = 9e9
                hits.append((-len(words(u["long"] + " " + u["short"]) & words(home + " " + away)), gap, u["slug"], u, s))
        return min(hits)[3:] if hits else None

    def prior(self, tokens, start, z):
        """Home's pre-match chance: the market 5 minutes before the start, like the tennis bot."""
        px = []
        for tk in tokens:
            end, got = int(start.timestamp()) - 300, None
            for extra in ({"bucket_seconds": 60}, {}):
                d = get(HISTORY, token_id=tk, start=end - 86400, end=end, **extra) or {}
                pts = [p for p in d.get("data") or [] if p.get("resolution_seconds")]
                if pts:
                    got = float(pts[-1]["price"])
                    break
            px.append(got)
        return px[0] / sum(px) if all(px) and .9 < sum(px) < 1.15 else None

    def setup(self, slug, g):
        try:
            ev = (get(GAMMA + "/events", slug=slug) or [None])[0]
            if not ev:
                return
            m = next((m for m in ev.get("markets", []) if (m.get("sportsMarketType") or "").lower() in ("moneyline", "") and len(js(m.get("outcomes")) or []) == 2 and not re.search(r"set |o/u|handicap|total|spread", (m.get("question") or "").lower())), None)
            team = {t.get("ordering"): t.get("name") for t in ev.get("teams") or []}
            home, away = g.get("homeTeam") or team.get("home"), g.get("awayTeam") or team.get("away")
            if not (m and home and away) or "/" in home:
                return
            outs, tok = js(m["outcomes"]), js(m["clobTokenIds"])
            first = same_match(outs, home, away)
            self.refresh_us()
            u = self.find_us(home, away)
            if first is None or not u:
                return
            start = next((datetime.fromisoformat(x.replace("Z", "+00:00").replace(" ", "T").replace("+00", "+00:00") if x.endswith("+00") else x.replace("Z", "+00:00")) for x in (m.get("gameStartTime"), ev.get("startTime")) if x), None)
            p = self.prior(tok if first else tok[::-1], start, parse(g.get("score"))) if start else None
            if p is None:
                return
            desc = (ev.get("description") or m.get("description") or "").split("\n")[0]
            with self.lock:
                self.M[slug] = dict(slug=slug, home=home, away=away, us=u[0], long=u[1], prior=p, tour=tour_of(slug, ev.get("title"), desc, u[0]["event"]), level=level_of(slug, ev.get("title"), u[0]["event"]), z=None, at=0, pts="", srv="", over=False)
                self.by_us[u[0]["slug"]] = slug
                self.state["matches"] += 1
            log("watching", slug, "=", u[0]["slug"], f"pre-match {p:.2f}", self.M[slug]["level"], self.M[slug]["tour"])
        except Exception as e:
            self.trouble("setup " + type(e).__name__)
        finally:
            self.tried[slug] = time.time()

    # ---- scores
    def on_score(self, g, now=None):
        now = now or time.time()
        lg, slug = str(g.get("leagueAbbreviation", "")).lower(), g.get("slug") or self.ids.get(str(g.get("gameId")))
        if not any(w in lg or str(slug or "").startswith(w) for w in ("atp", "wta", "itf", "utr", "tennis", "challenger")) or re.search(r"next ?gen|fast ?4", str(slug)):
            return
        if not slug:
            self.pool.submit(self.refresh_ids)
            return
        with self.lock:
            m = self.M.get(slug)
            if m is None:
                if g.get("live") and not g.get("ended") and now - self.tried.get(slug, 0) > 180:
                    self.tried[slug] = now
                    self.pool.submit(self.setup, slug, g)
                return
            if g.get("ended") or not g.get("live"):
                m["over"] = m["over"] or bool(g.get("ended"))
                return
            z, t = parse(g.get("score")), (g.get("liveState") or {}).get("tennis") or {}
            old, m["srv"], m["blank"] = (m["pts"], m["srv"]), t.get("serving") or "", t.get("homePoints") is None
            if not m["blank"]:
                m["pts"] = f"{t.get('homePoints', '')}-{t.get('awayPoints', '')}"
            if z != m["z"]:
                fresh, m["z"], m["at"] = m["z"] is not None, z, now
                if m["blank"]:
                    m["pts"] = "0-0" if fresh else ""
                self.judge(m, now, fresh)
            elif z and (m["pts"], m["srv"]) != old:
                self.judge(m, now, False)

    def listen(self):
        import websocket
        while not self.quit:
            w = None
            try:
                w = websocket.create_connection(SCORES, timeout=10, **proxy())
                while not self.quit:
                    try:
                        t = w.recv()
                    except websocket.WebSocketTimeoutException:
                        if time.time() - self.scores_at > 45:
                            raise
                        continue
                    self.scores_at = time.time()
                    if t == "ping":
                        w.send("pong")
                        continue
                    d = json.loads(t) if t else []
                    for g in d if isinstance(d, list) else [d]:
                        self.on_score(g)
            except Exception as e:
                self.trouble("scores " + type(e).__name__)
                time.sleep(3)
            finally:
                if w:
                    w.close()

    # ---- prices
    def on_book(self, text, now=None):
        d = (json.loads(text) or {}).get("marketData") or {}
        us, now = d.get("marketSlug"), now or time.time()
        if not us:
            return
        lv = lambda k: [(val(x["px"]), float(x["qty"])) for x in d.get(k) or [] if float(x["qty"]) > 0]
        with self.lock:
            self.state["msgs"] += 1
            self.books[us] = dict(bids=lv("bids"), offers=lv("offers"), open=d.get("state") in (None, "MARKET_STATE_OPEN"), at=now)
            try:
                self.state["lag"] = (self.state["lag"] + [round(now - datetime.fromisoformat(d["transactTime"].split(".")[0].rstrip("Z") + "+00:00").timestamp() - float("0." + (d["transactTime"].rstrip("Z").split(".") + ["0"])[1][:6]), 3)])[-400:]
            except (KeyError, ValueError, AttributeError):
                pass
            m = self.M.get(self.by_us.get(us))
            if m and m["z"] and not m["over"]:
                self.judge(m, now, False)

    def watch(self):
        """One connection for every live match; new matches are added to it as they start."""
        import websocket
        from websocket import ABNF
        while not self.quit:
            w, have, born, ping = None, {}, time.time(), 0
            try:
                if not self.wanted():
                    time.sleep(2)
                    continue
                w = websocket.create_connection(WS_HOST + WS_PATH, timeout=2, header=sign_in(), **proxy())
                self.alive = time.time()
                while not self.quit and time.time() - born < 3600:
                    now, new = time.time(), [s for s in self.wanted() if s not in have]
                    if new:
                        w.send(json.dumps({"subscribe": {"requestId": f"t{int(now * 1000)}", "subscriptionType": "SUBSCRIPTION_TYPE_MARKET_DATA", "marketSlugs": new}}))
                        have.update({s: now for s in new})
                    if now - ping > 15:
                        ping = now
                        w.ping()
                    if now - self.alive > 45:
                        raise TimeoutError
                    if any(now - t > 40 and (self.books.get(s) or {}).get("at", 0) < born for s, t in have.items()) and now - born > 300:
                        log("a match sent no prices, reconnecting")
                        break
                    try:
                        op, data = w.recv_data(control_frame=True)
                    except websocket.WebSocketTimeoutException:
                        continue
                    self.alive = time.time()
                    if op == ABNF.OPCODE_CLOSE:
                        raise ConnectionError
                    if op == ABNF.OPCODE_TEXT and data:
                        t = data.decode()
                        if '"marketData"' not in t and "error" in t.lower():
                            self.trouble("stream said: " + t[:160])
                        self.on_book(t)
            except Exception as e:                               # never print the request: it holds the key id
                self.trouble(f"stream {type(e).__name__} {getattr(e, 'status_code', '')}".strip())
                time.sleep(3)
            finally:
                self.alive = 0
                if w:
                    w.close()

    def wanted(self):
        with self.lock:
            return [m["us"]["slug"] for m in self.M.values() if not m["over"]] + self.extra

    def side(self, m, home):
        """(bid, ask, price levels) for buying this player on Polymarket US."""
        k = self.books.get(m["us"]["slug"])
        if not k or not k["open"]:
            return None, None, []
        up, dn = k["offers"], [(round(1 - p, 4), q) for p, q in k["bids"]]
        mine, other = (up, dn) if home == m["long"] else (dn, up)
        return (round(1 - min(p for p, _ in other), 4) if other else None), (min(p for p, _ in mine) if mine else None), mine

    # ---- the rule
    def judge(self, m, now, fresh):
        """Called on every new price and every finished game; the lock is already held."""
        if self.closing or not m["z"] or now - self.alive > 45 or now - self.scores_at > 60:
            return
        rules = [r for r in RULES if f"{r}|{m['slug']}" not in self.state["done"] and (r != "fresh" or fresh) and r != "calm"]
        if f"calm|{m['slug']}" not in self.state["done"]:
            self.wait_calm(m, now)
        plain = [r for r in rules if r in ("any", "fresh")]
        for group, some in ((None, plain), (f"{m['tour']} {'utr' if m['slug'].startswith('utr') else 'other'}", ["own"] if "own" in rules else [])):
            f = chance(m["tour"], m["prior"], m["z"], group) if some else None
            if f is not None:
                self.look(m, now, f, some)
        if "points" in rules:
            f = with_points(m["tour"], m["prior"], m["z"], m["pts"], m["srv"])
            if f is not None:
                self.look(m, now, f, ["points"])

    def wait_calm(self, m, now):
        f, best = chance(m["tour"], m["prior"], m["z"]), None
        for home, c in ((True, f), (False, 1 - f)) if f is not None else ():
            b, a, _ = self.side(m, home)
            if a is not None and b is not None and LOW <= a <= HIGH and b >= .01 and 0 <= a - b <= SPREAD and c - a - fee(a) > EDGE:
                best = (home, a)
        w = m.get("calm")
        if best is None:
            m["calm"] = None
        elif w is None or w[0] != best[0] or w[2] != m["z"] or best[1] < w[1] - .0101:      # new edge, new game, or the price fell: start over
            m["calm"] = (best[0], best[1], m["z"], now)
        elif now - w[3] >= CALM:
            self.look(m, now, f, ["calm"])

    def pages(self):
        """Points and server of matches whose points the fast feed leaves out. Only used for points: games still come from the fast feed."""
        while not self.quit:
            time.sleep(4)
            try:
                with self.lock:
                    need = {m["us"]["slug"]: k for k, m in self.M.items() if not m["over"] and m.get("blank")}
                if not need:
                    continue
                d = get(US + "/events", tries=1, closed="false", active="true", live="true", tagSlug="tennis", limit=100, _=time.time_ns()) or {}
                for v in d.get("events") or []:
                    for x in v.get("markets") or []:
                        if x.get("slug") in need:
                            self.on_page(need[x["slug"]], (v.get("eventState") or {}).get("score"), (v.get("eventState") or {}))
            except Exception as e:
                self.trouble("pages " + type(e).__name__)

    def on_page(self, slug, score, st, now=None):
        """'6-3, 2-1:40-15' with the first-named (long) player first."""
        g, _, p = str(score or "").partition(":")
        q = re.match(r"\s*(\w+)\s*-\s*(\w+)\s*$", p)
        with self.lock:
            m = self.M.get(slug)
            if not (m and q and m["z"]):
                return
            z = parse(g)
            if z is not None and not m["long"]:
                z = [(b, a) for a, b in z]
            if z != m["z"]:                                       # the page and the feed are not at the same game yet
                m["pts"] = ""
                return
            a, b = (q[1], q[2]) if m["long"] else (q[2], q[1])
            if m["pts"] != f"{a}-{b}":
                m["pts"] = f"{a}-{b}"
                self.judge(m, now or time.time(), False)

    def tick(self):
        """Edges that are only waiting for their 20 seconds need a look even when nothing changes."""
        now = time.time()
        with self.lock:
            for m in self.M.values():
                if m.get("calm") and not m["over"] and m["z"] and f"calm|{m['slug']}" not in self.state["done"]:
                    self.judge(m, now, False)

    def look(self, m, now, f, rules):
        for home, c in ((True, f), (False, 1 - f)):
            b, a, _ = self.side(m, home)
            if a is None or b is None or not (LOW <= a <= HIGH and b >= .01 and 0 <= a - b <= SPREAD and c - a - fee(a) > EDGE):
                continue
            p = m["prior"] if home else 1 - m["prior"]
            for r in rules:
                self.state["done"][f"{r}|{m['slug']}"] = int(now)
                s = dict(rule=r, time_utc=utc(now), slug=m["slug"], us_slug=m["us"]["slug"], match=f"{m['home']} vs {m['away']}", pick=m["home"] if home else m["away"], side="long" if home == m["long"] else "short",
                         level=m["level"], tour=m["tour"], group="underdog ahead" if p < .45 else "favorite" if p > .55 else "even match", score=" ".join(f"{x}-{y}" for x, y in m["z"]), points=m["pts"], serving=m["srv"],
                         score_age=round(now - m["at"], 1), prior=round(p, 3), seen=a, chance=round(c, 4), edge=round(c - a - fee(a), 4))
                log("signal", r, s["pick"], s["score"], s["points"], "price", a, "chance", s["chance"])
                self.busy += 1
                threading.Thread(target=self.follow, args=(s, m, home, now), daemon=True).start()
            return

    def follow(self, s, m, home, t):
        """What would the order have cost when it arrived? Blank = the price had moved by more than 1c."""
        try:
            self.pool.submit(self.ordinary, s)
            for d in DELAYS:
                while time.time() < t + d and not self.quit:
                    time.sleep(min(.25, max(.002, t + d - time.time())))
                if self.quit:
                    s[f"price_{d}"] = "cut"
                    continue
                with self.lock:
                    ok = time.time() - self.alive < 45
                    px = cost(self.side(m, home)[2], s["seen"] + SLIP) if ok else "cut"
                s[f"price_{d}"] = round(px, 4) if isinstance(px, float) else px
            with self.lock:
                self.state["open"].append(s)
        finally:
            self.busy -= 1

    def ordinary(self, s):
        """The same price from the ordinary public page, to check the stream against."""
        d = (get(f"{US}/markets/{s['us_slug']}/book", tries=1, _=time.time_ns()) or {}).get("marketData") or {}
        z = [val(x["px"]) for x in d.get("offers" if s["side"] == "long" else "bids") or [] if float(x["qty"]) > 0]
        s["ordinary"] = None if not z else min(z) if s["side"] == "long" else round(1 - max(z), 4)

    # ---- results
    def settle(self):
        with self.lock:
            todo = [s for s in self.state["open"] if time.time() - datetime.fromisoformat(s["time_utc"]).timestamp() > 600]
        rows, res = [], {}
        for s in todo:
            u = s["us_slug"]
            if u not in res:
                res[u] = (get(f"{US}/markets/{u}/settlement", tries=1, _=time.time_ns()) or {}).get("settlement")
            if res[u] is None:
                continue
            pay = float(res[u]) if s["side"] == "long" else 1 - float(res[u])
            s["payout"] = round(pay, 4)
            for d in DELAYS:
                p = s.get(f"price_{d}")
                s[f"profit_{d}"] = round((pay - p - fee(p)) / p, 4) if isinstance(p, (int, float)) else None
            rows.append(s)
        if rows:
            path = f"{self.out}/bets.csv"
            new = not os.path.exists(path)
            with open(path, "a", newline="") as h:
                w = csv.DictWriter(h, COLS, extrasaction="ignore")
                if new:
                    w.writeheader()
                w.writerows(rows)
            with self.lock:
                self.state["open"] = [s for s in self.state["open"] if s not in rows]

    def report(self):
        rows = []
        if os.path.exists(f"{self.out}/bets.csv"):
            with open(f"{self.out}/bets.csv", newline="") as h:
                rows = list(csv.DictReader(h))
        s, live = self.state, self.state["open"]
        out = ["# New tennis model on the live price stream (paper, no orders)", "", f"Since {s['since']}. $1 a bet, full fee, Polymarket US prices. Same model and rule as the locked version."]
        data = dict(updated=int(time.time()), since=s["since"], open=len(live))
        names = (("any", "Any time", lambda r: r["rule"] == "any"), ("fresh", "Only when a game just ended", lambda r: r["rule"] == "fresh"), ("lessons", "Any time, without W15, W35 and set 3", lambda r: r["rule"] == "any" and lessons(r)), ("own", "Taught on our own data", lambda r: r["rule"] == "own"), ("calm", "Edge still there after 20 quiet seconds", lambda r: r["rule"] == "calm"), ("calm_lessons", "After 20 quiet seconds, without W15, W35 and set 3", lambda r: r["rule"] == "calm" and lessons(r)), ("points", "With the points and the server", lambda r: r["rule"] == "points"), ("points_lessons", "With points and server, without W15, W35 and set 3", lambda r: r["rule"] == "points" and lessons(r)), ("own_lessons", "Our own data, without W15, W35 and set 3", lambda r: r["rule"] == "own" and lessons(r)))
        for key, name, keep in names:
            R, L = [r for r in rows if keep(r)], [r for r in live if keep(r)]
            out += ["", f"## {name}", "", f"{len(R) + len(L)} signals: {len(R)} finished, {len(L)} still playing.", "", "| Bet arrives after | Bought | Got away | Won | Avg price | Profit | Return | Range |", "|---|---|---|---|---|---|---|---|"]
            k = data.setdefault(key, dict(signals=len(R) + len(L), delays={}))
            for d in DELAYS:
                every = [r.get(f"price_{d}") for r in R + L]
                away = sum(p in ("", None) for p in every)
                g = [r for r in R if r[f"profit_{d}"] not in ("", None)]
                n, pl = len(g), sum(float(r[f"profit_{d}"]) for r in g)
                size = [min(3, max(.25, (float(r["chance"]) - p - fee(p)) / (1 - p) / .25)) for r in g for p in [float(r[f"price_{d}"])]]      # same sizing as form/paper.py
                k["delays"][str(d)] = dict(bets=n, away=away, won=sum(float(r["payout"]) for r in g), profit=round(pl, 2),
                                           conf=round(sum(x * float(r[f"profit_{d}"]) for x, r in zip(size, g)), 2), conf_staked=round(sum(size), 2))
                out.append(f"| {d} s | {sum(p not in ('', None, 'cut') for p in every)} | {away} | " + (f"{100 * k['delays'][str(d)]['won'] / n:.0f}% of {n} | {sum(float(r[f'price_{d}']) for r in g) / n:.2f} | {pl:+.2f} | {100 * pl / n:+.1f}% | {spread([(r['time_utc'][:10], float(r[f'profit_{d}'])) for r in g])} |" if n else "- | - | - | - | - |"))
        both = [(float(r["seen"]), float(r["ordinary"])) for r in rows + live if r.get("ordinary") not in ("", None)]
        out += ["", f"Matches watched: {s['matches']}. {s['msgs']} price updates" + (f", typically {1000 * statistics.median(s['lag']):.0f} ms after the exchange's own time stamp." if s["lag"] else ".")]
        if both:
            out.append(f"Price check against the ordinary page at each signal: within 1c on {sum(abs(a - b) < .0101 for a, b in both)} of {len(both)}.")
        if s["errors"]:
            out.append("Problems: " + "; ".join(f"{k} x{v}" for k, v in s["errors"].items()))
        return "\n".join(out) + "\n", data

    def save(self):
        with self.lock:
            old = time.time() - 4 * 86400
            self.state["done"] = {k: t for k, t in self.state["done"].items() if t > old}
            with open(f"{self.out}/state.json", "w") as h:
                json.dump({**self.state, "updated": int(time.time())}, h)
            text, data = self.report()
        with open(f"{self.out}/TENNIS_STREAM.md", "w") as h:
            h.write(text)
        with open(f"{self.out}/stream.json", "w") as h:
            json.dump(data, h)
        self.save_at = time.time() + SAVE_EVERY
        if not os.environ.get("GIT_SYNC"):
            return
        git = lambda *a: subprocess.run(["git", *a], cwd=self.out, capture_output=True, text=True, timeout=120)
        try:
            git("add", ".")
            git("commit", "-qm", "tennis stream (paper): save")
            for _ in range(8):
                if git("push", "-q").returncode == 0:
                    return
                git("pull", "-q", "--rebase")
                time.sleep(random.uniform(1, 5))
        except subprocess.TimeoutExpired:
            pass
        log("could not save to GitHub, will try again")

    def run(self, seconds):
        stop, settled = time.time() + seconds, 0
        self.refresh_ids()
        self.refresh_us()
        log("started, no orders possible;", len(self.us), "matches listed")
        for f in (self.listen, self.watch, self.pages):
            threading.Thread(target=f, daemon=True).start()
        while time.time() < stop and not self.quit:
            self.closing = time.time() > stop - 65                # let the last bets finish their 60 seconds
            try:
                if time.time() > settled + 120:
                    settled = time.time()
                    self.settle()
                    with self.lock:                               # forget matches that ended
                        for k in [k for k, m in self.M.items() if m["over"] and not self.busy]:
                            self.books.pop(self.M[k]["us"]["slug"], None)
                            del self.M[k]
                            self.tried[k] = time.time() + 86400
                if time.time() > self.save_at:
                    self.save()
            except Exception as e:
                self.trouble("main " + type(e).__name__)
            self.tick()
            time.sleep(1)
        self.quit = True
        t = time.time()
        while self.busy and time.time() < t + 4:
            time.sleep(.1)
        self.save()


def probe(x):
    """Test of the stream on matches that haven't started: 10 books, 10 more added on the same connection, then a price check."""
    x.refresh_us()
    near = [u["slug"] for u in sorted(x.us, key=lambda u: u["start"]) if u["start"] > utc(time.time())[:19]][:20]
    x.extra = near[:10]
    threading.Thread(target=x.watch, daemon=True).start()
    time.sleep(20)
    log("first 10:", len(x.books), "books")
    x.extra = near
    time.sleep(20)
    same = []
    for s in near:
        d = (get(f"{US}/markets/{s}/book", _=time.time_ns()) or {}).get("marketData") or {}
        k, lv = x.books.get(s), lambda n: sorted((val(p["px"]), float(p["qty"])) for p in d.get(n) or [] if float(p["qty"]) > 0)
        same.append(None if not k else sorted(k["bids"]) == lv("bids") and sorted(k["offers"]) == lv("offers"))
    log("after adding 10:", len(x.books), "books; same whole book as the ordinary page:", same.count(True), "different:", same.count(False), "missing:", same.count(None))
    log("price updates", x.state["msgs"], "delay", statistics.median(x.state["lag"] or [0]), "problems", x.state["errors"])
    x.quit = True
    time.sleep(3)


if __name__ == "__main__":
    x = Bot()
    if os.environ.get("PROBE") == "yes":
        probe(x)
        raise SystemExit
    for g in (signal.SIGTERM, signal.SIGINT):
        signal.signal(g, lambda *_: setattr(x, "quit", True))
    x.run(float(os.environ.get("RUN_SECONDS") or 340 * 60))
