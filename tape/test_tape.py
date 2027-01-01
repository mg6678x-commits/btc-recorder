import csv, io, json, os, sys, time, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tape as P
lite = lambda s, b, a, state="MARKET_STATE_OPEN": json.dumps({"marketDataLite": {"marketSlug": s, "bestBid": {"value": str(b)}, "bestAsk": {"value": str(a)} if a else None, "bidDepth": 3, "askDepth": 4, "lastTradePx": {"value": ".5"}, "state": state}})


def test_quotes_are_thinned_but_the_last_one_is_never_lost():
    x = P.Tape()
    x.message(lite("g", .50, .52), 100); x.message(lite("g", .50, .52), 101); x.message(lite("g", .51, .53), 102); x.message(lite("g", .55, .57), 102.1)
    assert [r[2] for r in x.rows["quotes"]] == [.5, .51] and "g" in x.held
    x.release(); assert [r[2] for r in x.rows["quotes"]] == [.5, .51, .55] and not x.held
    x.message(lite("g", .6, None, "MARKET_STATE_SUSPENDED"), time.time() + 5); assert x.rows["quotes"][-1][2:4] == ("", "")


def test_every_change_in_a_coins_last_90_seconds():
    x = P.Tape(); x.coins = {"c": ("btc", "5m", 1000)}
    for i in range(5):
        x.message(lite("c", .5 + i / 100, .6), 950 + i / 100)
    assert len(x.rows["quotes"]) == 5


def test_trades_and_file():
    x = P.Tape()
    x.message(json.dumps({"trade": {"marketSlug": "g", "price": {"value": "0.97"}, "quantity": {"value": "6.82"}, "tradeTime": "2027-01-01T22:28:47.758352657Z", "taker": {"side": "ORDER_SIDE_SELL"}}}), 5)
    x.on_feed(dict(gameId=7, leagueAbbreviation="utr", score="6-4, 5-5", period="S2", live=True, liveState=dict(sport="tennis", tennis=dict(homePoints="30", serving="away"))), 6)
    x.on_feed(dict(gameId=7, leagueAbbreviation="utr", score="6-4, 5-5", period="S2", live=True, liveState=dict(sport="tennis", tennis=dict(homePoints="30", serving="away"))), 7)
    data, _ = x.pack(); z = zipfile.ZipFile(io.BytesIO(data)); rd = lambda k: list(csv.DictReader(io.StringIO(z.read(k + ".csv").decode())))
    assert rd("trades")[0] == dict(ts="5", slug="g", price="0.97", shares="6.82", taker="sell", traded_at="22:28:47.758") and len(rd("feed")) == 1 and json.loads(rd("feed")[0]["extra"])["serving"] == "away"


def test_coin_markets():
    m = P.coin_markets(1798842700); assert len(m) == 24 and m["cpc-btc-updown-15m-2027-01-01-2230z"][2] == 1798843500 and m["cpcxrp-xrp-updown-1d-2027-01-01-2200z"][2] == 1798840800 + 86400


def test_no_order_code():
    src = open(P.__file__).read(); assert "/order" not in src and "requests.post" not in src


def test_injury_changes_only(monkeypatch):
    x, lists = P.Tape(), [{"A": "Out", "B": "Day-To-Day"}, {"A": "Out", "B": "Out"}, {"A": "Out"}]
    now = {}
    monkeypatch.setattr(P, "get", lambda u, **k: None if now.get("down") else {"injuries": [{"displayName": "T", "injuries": [{"athlete": {"displayName": n}, "status": s, "date": "d"} for n, s in now["l"].items()]}]} if "/nba/" in u else {"injuries": []})
    for l in lists:
        now.update(l=l, down=True); x.injuries(); now["down"] = False; x.injuries()
    assert [(r[1], r[4], r[5]) for r in x.rows["news"]] == [(1, "A", "Out"), (1, "B", "Day-To-Day"), (0, "B", "Out"), (0, "B", "off the list")]


def test_games_before_the_start(monkeypatch):
    ev = {"events": [{"slug": "nba-x", "startTime": "s", "markets": [{"slug": "m1", "sportsMarketType": "basketball_team_full_game_winner", "marketSides": [{"description": "A", "long": True}, {"description": "B"}]}, {"slug": "m2", "sportsMarketType": "basketball_total"}]}]}
    monkeypatch.setattr(P, "get", lambda *a, **k: ev); x = P.Tape(); x.upcoming()
    assert list(x.soon) == ["m1"] and x.rows["info"][0][5:7] == ("A", "B")
    x.message(lite("m1", .5, .52), 100); x.message(lite("m1", .51, .52), 102); assert len(x.rows["quotes"]) == 1 and "m1" in x.held
