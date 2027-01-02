import json, math, time
import numpy as np
import bot as b, futures as F, stream as s, timing as tm
import test_stream as T


def test_line_keeps_quiet_seconds_and_fixes_late_trades():
    x = F.Line(); x.trade(100, 5., 10., True); x.trade(103, 6., 4., False); x.trade(101, 5.5, 2., True)
    assert x.p == [5., 5.5, 5.5, 6.] and x.v == [10., 2., 0., 4.] and x.b == [10., 2., 0., 0.]
    L, v, n = x.last(104, 3); assert list(np.round(np.exp(L), 6)) == [5.5, 6., 6.] and list(v) == [0., 4., 0.] and list(n) == [0., -4., 0.]
    assert x.last(104, 9) is None and F.Line().last(5, 1) is None


def test_history_goes_before_live_and_never_over_it():
    x = F.Line(); x.trade(110, 9., 3., True); x.fill([[105, 7., 8., 6.], [107, 8., 2., None], [110, 1., 1., 1.]])
    assert x.t0 == 105 and x.p == [7., 7., 8., 8., 8., 9.] and x.v == [8., 0., 2., 0., 0., 3.] and x.b == [6., 0., 1., 0., 0., 3.]


def test_okx_message(tmp_path):
    x = F.Futures(str(tmp_path)); x.hear(json.dumps({"arg": {}, "data": [{"instId": "ETH-USDT-SWAP", "px": "50", "sz": "2", "side": "sell", "ts": "7000"}]}), now=7.2); x.hear(json.dumps({"event": "subscribe"}))
    assert x.fut["eth"].p == [50.] and x.fut["eth"].v == [100.] and x.fut["eth"].b == [0.] and x.late == [.2]


def test_futures_moving_first_raise_the_chance(tmp_path):
    x, now = F.Futures(str(tmp_path)), int(time.time()); r = np.random.default_rng(1); w = 100 * np.exp(np.cumsum(r.normal(0, 1e-5, 2000)))
    for c in F.COINS:
        x.spot[c].fill([[now - 1999 + i, p, 10., 5.] for i, p in enumerate(w)]); x.fut[c].fill([[now - 1999 + i, p, 10., 5.] for i, p in enumerate(w)])
    assert x.read("sol", now, 40) is None                      # nothing heard from the futures stream yet
    x.heard = time.time(); a = x.read("sol", now, 40)[0]; x.fut["sol"].p[-1] *= 1.0003; up = x.read("sol", now, 40)[0]; x.fut["sol"].p[-1] /= 1.0006; dn = x.read("sol", now, 40)[0]
    assert up > a + .2 and dn < a - .2


def ready(mp, tmp, moved=1.5, jumpy=.5):
    T.fresh(mp, tmp); mp.setattr(s.f, "DELAYS", (0,)); x = s.Stream(); x.end = int(time.time()) + 45; x.heard = time.time(); x.fx.read = lambda *a: (moved, jumpy); x.plain = lambda *a: (0., 1.)
    for c in ("btc", "eth"):
        x.of[c] = ("5m", c); x.strike[c] = 1.; x.feeds[c].chance = lambda *a: None
    return x
def put(x, c, bid, ask, q=50.): x.books[c] = dict(bids=[(bid, q)], offers=[(ask, q)], bid=bid, ask=ask, at=time.time())


def test_futures_rule_bets_once_per_end_on_the_first_coin(monkeypatch, tmp_path):
    x = ready(monkeypatch, tmp_path); put(x, "btc", .60, .62); put(x, "eth", .60, .62); x.judge("btc"); x.judge("eth"); [t.join() for t in x.tasks]
    o = [q for q in x.state["open"] if q["rule"] == "futures"]; assert len(o) == 1 and len(x.state["open"]) == 2 and o[0]["coin"] == "btc" and o[0]["side"] == "Up" and o[0]["edge"] >= .05 and o[0]["moved"] == 1.5 and o[0]["price_0"] == .62
    assert abs(o[0]["chance"] - .62 - b.fee(.62) - o[0]["edge"]) < 2e-4


def test_futures_rule_says_no(monkeypatch, tmp_path):
    x = ready(monkeypatch, tmp_path, jumpy=1.1); put(x, "btc", .60, .62); x.judge("btc"); assert not x.state["open"] and x.state["wild"] == 1       # wild market
    x = ready(monkeypatch, tmp_path); x.end = int(time.time()) + 25; put(x, "btc", .60, .62); x.judge("btc"); assert not x.state["open"]            # too late
    x = ready(monkeypatch, tmp_path, moved=.2); put(x, "btc", .60, .62); x.judge("btc"); assert not x.state["open"]                                 # edge too small
    x = ready(monkeypatch, tmp_path); put(x, "btc", .60, .62, q=.3); x.judge("btc"); assert not x.state["open"]                                     # not $1 on offer
    x = ready(monkeypatch, tmp_path); x.of["btc"] = ("1h", "btc"); put(x, "btc", .60, .62); x.judge("btc"); assert not x.state["open"]              # 1-hour markets aren't part of it


def test_plain_is_the_same_math_as_the_bot(monkeypatch, tmp_path):
    T.fresh(monkeypatch, tmp_path); x = s.Stream(); k = x.feeds["sol"]; r = np.random.default_rng(2); k.p = list(60 * np.exp(np.cumsum(r.normal(0, 3e-5, 2500)))); k.t0 = 1000; k.gap.extend([.01, .02, .03])
    for left in (57, 40, 31):
        end = 1000 + 2499 + 1 + left + b.LAG; z = x.plain("sol", end, k.p[-1]); assert abs(b.cdf(z[0]) - k.chance(end, k.p[-1])) < 1e-9 and 0 < z[1] <= 1


def test_no_orders_and_no_keys_here():
    src = open(F.__file__).read(); assert "os.environ" not in src and ".post(" not in src and "polymarket" not in src.lower() and "/orders" not in src


def test_timer_can_only_preview():
    src = open(tm.__file__).read(); assert tm.PATH == "/v1/order/preview" and "/v1/orders" not in src and src.count(".request(") == 1 and src.count("api.polymarket.us") == 1
    assert all("/v1/order" not in open(m.__file__).read() for m in (s, F, b))
    up, dn = tm.body("m", "Up", .62)["request"], tm.body("m", "Down", .62)["request"]; assert up["price"]["value"] == "0.62" and dn["price"]["value"] == "0.38" and dn["intent"].endswith("SHORT") and up["quantity"] == 1.61


def test_old_file_gets_the_new_columns(monkeypatch, tmp_path):
    T.fresh(monkeypatch, tmp_path); old = [c for c in s.COLS if c not in ("moved", "jumpy", "home", "answer_ms") and not c.endswith(("_real", "_held"))]; row = {c: "1" for c in old}; row.update(rule="all", kind="5m")
    open(tmp_path / "fast_bets.csv", "w").write(",".join(old) + "\n" + ",".join(row[c] for c in old) + "\n"); x = s.Stream(); x.upgrade(); x.save()
    j = json.load(open(tmp_path / "stream.json")); assert open(tmp_path / "fast_bets.csv").readline().strip().endswith("answer_ms") and j["signals"] == 1 and j["new5"]["signals"] == 0 and j["new15"]["signals"] == 0 and j["book5"]["signals"] == 0


def test_order_book_messages(tmp_path):
    x, got = F.Futures(str(tmp_path)), []; x.on_mid = got.append
    b = lambda p: json.dumps({"stream": "solusdt@bookTicker", "data": {"u": 1, "s": "SOLUSDT", "b": str(p), "B": "1", "a": str(p + .2), "A": "2"}})
    x.hear_book(b(10)); x.hear_book(b(10)); x.hear_book(b(10.2))
    x.hear_book(json.dumps({"arg": {"channel": "bbo-tbt", "instId": "ETH-USDT-SWAP"}, "data": [{"bids": [["50", "1", "0", "1"]], "asks": [["52", "1", "0", "1"]], "ts": "7"}]})); x.hear_book(json.dumps({"event": "subscribe", "arg": {}}))
    assert got == ["sol", "sol", "eth"] and abs(x.middle("spot", "sol") - 10.3) < 1e-9 and x.middle("fut", "eth") == 51 and x.middle("fut", "sol") is None
    x.mid[("spot", "sol")] = (10., time.time() - 9); assert x.middle("spot", "sol") is None                     # too old to trust


def test_books_version_reads_the_order_book_not_the_last_trade(tmp_path):
    x, now = F.Futures(str(tmp_path)), int(time.time()); w = 100 * np.exp(np.cumsum(np.random.default_rng(1).normal(0, 1e-5, 2000))); x.heard = time.time()
    for c in F.COINS:
        for q in (x.spot, x.fut): q[c].fill([[now - 1999 + i, p, 10., 5.] for i, p in enumerate(w)])
    assert x.read("sol", now, 40, True) is None                 # no order book yet
    for c in ("sol", "btc"): x.mid[("spot", c)] = x.mid[("fut", c)] = (w[-1], time.time())
    a = x.read("sol", now, 40, True); assert abs(a[0] - x.read("sol", now, 40)[0]) < 1e-9      # same prices, same answer
    x.mid[("fut", "sol")] = (w[-1] * 1.0004, time.time()); assert x.read("sol", now, 40, True)[0] > a[0] + .2 and abs(x.read("sol", now, 40)[0] - a[0]) < 1e-9


def test_books_version_bets_when_the_book_moves(monkeypatch, tmp_path):
    x = ready(monkeypatch, tmp_path); x.fx.middle = lambda *a: 1.; put(x, "btc", .60, .62); x.mid_moved("btc"); x.mid_moved("btc"); [t.join() for t in x.tasks]
    assert [o["rule"] for o in x.state["open"]] == ["books"] and x.state["open"][0]["home"] == ""
    x.judge("btc"); [t.join() for t in x.tasks]; assert sorted(o["rule"] for o in x.state["open"]) == ["agree", "books", "futures"]      # each version has its own count
    x = ready(monkeypatch, tmp_path); x.fx.middle = lambda *a: None; put(x, "btc", .60, .62); x.mid_moved("btc"); assert not x.state["open"]
    x = ready(monkeypatch, tmp_path); x.fx.middle = lambda *a: 1.; x.end = int(time.time()) + 90; put(x, "btc", .60, .62); x.mid_moved("btc"); assert not x.state["open"]    # not the last minute yet


def test_hype_is_skipped_by_the_new_versions_only(monkeypatch, tmp_path):
    x = ready(monkeypatch, tmp_path); x.fx.middle = lambda *a: 1.
    for c in ("hype", "sol"):
        x.of[c] = ("5m", c); x.strike[c] = 1.; x.feeds[c].chance = lambda *a: .9; put(x, c, .60, .62)
    x.judge("hype"); x.mid_moved("hype"); [t.join() for t in x.tasks]; assert {o["rule"] for o in x.state["open"]} == {"all"}        # the plain bot still bets it
    x.judge("sol"); [t.join() for t in x.tasks]; assert {(o["rule"], o["coin"]) for o in x.state["open"] if o["rule"] in ("futures", "books")} == {("futures", "sol"), ("books", "sol")}      # and it didn't use up the slot


def test_agree_version_wants_futures_on_our_side(monkeypatch, tmp_path):
    def go(moved, bid, ask, z=3.):
        x = ready(monkeypatch, tmp_path, moved=moved); x.plain = lambda *a: (z, 1.); put(x, "btc", bid, ask); x.judge("btc"); [t.join() for t in x.tasks]; return {o["rule"]: o["side"] for o in x.state["open"]}
    assert go(.5, .60, .62) == {"futures": "Up", "agree": "Up"} and go(-.5, .60, .62) == {"futures": "Up"}            # same way, other way
    assert go(-.1, .86, .88, 3.5) == {"futures": "Up", "agree": "Up"}                                                # heavy favorites are fine either way
    assert go(-.5, .38, .40, -3.) == {"futures": "Down", "agree": "Down"} and go(.5, .38, .40, -3.) == {"futures": "Down"}
    x = ready(monkeypatch, tmp_path, moved=-.5); x.plain = lambda *a: (3., 1.); put(x, "btc", .60, .62); x.judge("btc"); time.sleep(.06); x.fx.read = lambda *a: (.5, .5); x.judge("btc"); [t.join() for t in x.tasks]
    assert [o["rule"] for o in x.state["open"]] == ["futures", "agree"]                                              # a no now doesn't block a yes a moment later


def test_real_fill_uses_the_exchange_clock(monkeypatch, tmp_path):
    x = ready(monkeypatch, tmp_path); t0 = 1798914845.0; z = lambda d: f"2027-01-02T18:34:05.{int(d * 1000):03d}000000Z"; assert abs(s.when(z(.25)) - t0 - .25) < 1e-6 and s.when(None) is None and s.when("?") is None
    x.past["m"] = {z(0): ([(.58, 9.)], [(.60, 9.)]), z(.1): ([(.58, 9.)], [(.61, 9.)]), z(.2): ([(.66, 9.)], [(.70, 9.)]), None: ([], [])}
    def one(landed, side="Up", seen=.60):
        q = dict(market="m", side=side, seen=seen, landed=landed); x.real_fill(q, t0); assert "landed" not in q; return q.get("price_real", "?"), q.get("price_held", "?")
    assert one(t0 + .03) == (.60, .61) and one(t0 + .12) == (.61, None) and one(t0 + .25) == (None, None) and one(t0 - 5) == ("?", "?") and one(None) == ("?", "?")
    assert one(t0 + .03, "Down", .42) == (.42, .42) and one(t0 + .25, "Down", .42) == (.34, .34)


def test_preview_runs_beside_the_paper_bet(monkeypatch, tmp_path):
    x = ready(monkeypatch, tmp_path); asked = []
    class Fake:
        lock = type("L", (), {"locked": lambda self: False})()
        def preview(self, *a): asked.append(a); return .024, 200, {"order": {"createTime": s.datetime.fromtimestamp(time.time(), s.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")}}
    x.timers = [Fake()]; put(x, "btc", .60, .62); iso = s.datetime.fromtimestamp(time.time() - .5, s.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ"); x.past["btc"] = {iso: ([(.60, 50.)], [(.62, 50.)])}
    x.judge("btc"); [t.join() for t in x.tasks]; o = x.state["open"][0]; assert asked[0][0] == "btc" and abs(asked[0][2] - .63) < 1e-9 and o["answer_ms"] == 24 and o["price_real"] == .62 == o["price_held"] and "landed" not in o
    monkeypatch.setattr(s.b, "get", lambda *a, **k: None); monkeypatch.setattr(s.f, "get", lambda *a, **k: {"settlement": "1"}); o["end"] -= 100; [q.update(end=q["end"] - 100) for q in x.state["open"]]; x.settle(); x.save()
    j = json.load(open(tmp_path / "stream.json")); assert j["agree5"]["delays"]["real"]["bets"] == 1 == j["agree5"]["delays"]["real"]["tried"] and j["agree5"]["delays"]["real"]["profit"] > 0 and j["answer_ms"]["typical"] == 24


def test_price_from_the_book_moves_the_plain_math(monkeypatch, tmp_path):
    T.fresh(monkeypatch, tmp_path); x = s.Stream(); k = x.feeds["sol"]; k.p = list(60 * np.exp(np.cumsum(np.random.default_rng(2).normal(0, 3e-5, 2500)))); k.t0 = 1000; k.gap.extend([.01, .02, .03]); end = 1000 + 2500 + 40 + b.LAG
    a = x.plain("sol", end, k.p[-1]); assert x.plain("sol", end, k.p[-1], k.p[-1]) == a and x.plain("sol", end, k.p[-1], k.p[-1] * 1.0003)[0] > a[0] + .1


def test_closest_machine_goes_first(monkeypatch, tmp_path):
    import place as P; log = []
    monkeypatch.setattr(P.time, "sleep", log.append); out = tmp_path / "o"; out.write_text("")
    for k, v in dict(GITHUB_RUN_ID="5", GITHUB_REPOSITORY="a/b", GITHUB_SHA="s", GITHUB_OUTPUT=str(out)).items(): monkeypatch.setenv(k, v)
    calls = []; monkeypatch.setattr(P, "gh", lambda *a: calls.append(a) or type("R", (), dict(returncode=0, stdout="refs/tags/coin-shift-5-1\nrefs/tags/coin-shift-4-1\n"))())
    for ms in (2., 30., 60.): monkeypatch.setattr(P, "away", lambda ms=ms: ms); P.main()
    assert log == [0, 35, 60] and "go=1\nms=2.0" in out.read_text() and ("-X", "DELETE", "repos/a/b/git/refs/tags/coin-shift-4-1") in calls and not any("DELETE" in c and "shift-5-1" in c[-1] for c in calls)
    monkeypatch.setattr(P, "gh", lambda *a: type("R", (), dict(returncode=1, stdout=""))()); P.main(); assert out.read_text().endswith("go=0\nms=60.0\n")
