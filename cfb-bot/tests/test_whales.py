import unittest
from datetime import datetime, timedelta, timezone
from urllib.error import HTTPError

from cfbbot import whales as w
from cfbbot.state import State

w.POLY_MIN, w.KALSHI_MIN = 50_000, 25_000     # so the numbers below don't depend on the settings
NOW = datetime(2026, 12, 27, 20, 0, tzinfo=timezone.utc)
TS = int(NOW.timestamp())
START = "2026-12-27T21:25:00Z"


def fill(size, price=0.5, side="BUY", outcome="Chiefs", who="0xabc", slug="nfl-sf-kc-2026-12-27", title="49ers vs. Chiefs", at=0, n=[0]):
    n[0] += 1
    return {"transaction_hash": f"0x{n[0]}", "token_id": "1234567890", "side": side, "size": size, "price": price, "proxy_wallet": who,
            "timestamp": TS + at, "title": title, "slug": slug, "outcome": outcome, "name": "juice-fruit"}


def order(count, price, side="yes", ticker="KXNFLGAME-26DEC28NYGDET-NYG", at="2026-12-27T19:59:50.100000Z"):
    return {"ticker": ticker, "count_fp": str(count), "yes_price_dollars": str(price), "no_price_dollars": str(round(1 - price, 4)),
            "taker_outcome_side": side, "created_time": at}


def web(polymarket=(), kalshi=(), start=START, broken=()):
    def get(url, **_):
        if any(b in url for b in broken):
            raise OSError("down")
        if url.startswith(w.POLY):
            return {"data": sorted(polymarket, key=lambda t: -t["timestamp"]), "pagination": {}}, None
        if "gamma" in url:
            return [{"title": "49ers vs. Chiefs", "markets": [{"gameStartTime": start.replace("T", " ").replace("Z", "+00")}]}], None
        if "/markets/trades" in url:
            return {"trades": list(kalshi), "cursor": ""}, None
        if "/events/" in url:
            return {"event": {"title": "New York G at Detroit"}}, None
        return {"market": {"event_ticker": "E", "yes_sub_title": "New York G", "occurrence_datetime": "2026-12-29T04:15:00Z"}}, None
    return get


def scan(state=None, now=NOW, **kw):
    get = web(**kw)
    return w.scan(state or State(), now, w.Games(get), get)


class Polymarket(unittest.TestCase):
    def test_adds_up_one_accounts_buys(self):
        found = scan(polymarket=[fill(60000), fill(50000, at=30), fill(90000, who="0xother", price=0.1)])
        self.assertEqual([(x["bet"], x["amount"], x["pieces"], x["live"]) for x in found], [("Chiefs to win", 55000, 2, False)])

    def test_the_same_fill_seen_twice_counts_once_and_alerts_once(self):
        state, fills = State(), [fill(110000)]
        self.assertEqual(len(scan(state, polymarket=fills)), 1)
        self.assertEqual(scan(state, NOW + timedelta(minutes=1), polymarket=fills), [])

    def test_speaks_up_again_only_when_it_gets_a_lot_bigger(self):
        state, fills = State(), [fill(110000)]
        scan(state, polymarket=fills)
        self.assertEqual(scan(state, NOW + timedelta(minutes=1), polymarket=fills + [fill(110000, at=50)]), [])
        found = scan(state, NOW + timedelta(minutes=2), polymarket=fills + [fill(330000, at=100)])
        self.assertEqual(found[0]["before"], 55000)

    def test_betting_both_sides_or_selling_is_not_a_whale(self):
        self.assertEqual(scan(polymarket=[fill(110000, outcome="49ers"), fill(110000)][::-1]), [])
        self.assertEqual(scan(polymarket=[fill(150000), fill(150000, side="SELL", at=1), fill(4000, at=2)]), [])

    def test_a_live_game_needs_more_and_a_finished_one_is_skipped(self):
        started = "2026-12-27T19:00:00Z"
        self.assertEqual(scan(polymarket=[fill(110000)], start=started), [])
        self.assertTrue(scan(polymarket=[fill(210000)], start=started)[0]["live"])
        self.assertEqual(scan(polymarket=[fill(210000)], start="2026-12-27T14:00:00Z"), [])

    def test_ignores_decided_games_props_and_other_markets(self):
        self.assertEqual(scan(polymarket=[fill(200000, price=0.97), fill(200000, slug="nfl-sf-kc-2026-12-27-first-td"),
                                          fill(200000, slug="btc-updown-15m")]), [])

    def test_names_the_side(self):
        self.assertEqual(w.poly_bet("Spread: Vikings (-7.5)", "Commanders"), "Commanders +7.5")
        self.assertEqual(w.poly_bet("Spread: Vikings (-7.5)", "Vikings"), "Vikings -7.5")
        self.assertEqual(w.poly_bet("Iowa vs. Tennessee: O/U 38.5", "Over"), "Over 38.5")


class Kalshi(unittest.TestCase):
    def test_adds_up_the_pieces_of_one_order(self):
        rows = [order(60000, 0.26), order(50000, 0.27, at="2026-12-27T19:59:50.900000Z"), order(60000, 0.26, at="2026-12-27T19:59:58Z")]
        found = scan(kalshi=rows)
        self.assertEqual([(x["bet"], round(x["amount"]), x["game"]) for x in found], [("New York G to win", 29100, "New York G at Detroit")])

    def test_the_no_side_is_the_other_team(self):
        self.assertEqual(scan(kalshi=[order(50000, 0.26, "no")])[0]["bet"], "Detroit to win")
        spread = {"yes_sub_title": "Detroit wins by over 6.5 points"}
        self.assertEqual(w.kalshi_bet("SPREAD", spread, "New York G at Detroit", "no"), "New York G +6.5")
        self.assertEqual(w.kalshi_bet("SPREAD", spread, "New York G at Detroit", "yes"), "Detroit -6.5")
        self.assertEqual(w.kalshi_bet("TOTAL", {"yes_sub_title": "Over 50.5 points"}, "", "no"), "Under 50.5")


class Running(unittest.TestCase):
    def test_one_site_down_does_not_stop_the_other_and_nothing_is_lost(self):
        state = State()
        self.assertEqual(len(scan(state, kalshi=[order(110000, 0.26)], broken=("polymarket",))), 1)
        self.assertEqual(list(state.data["whales"]["down"]), ["polymarket"])
        self.assertEqual(len(scan(state, NOW + timedelta(minutes=5), polymarket=[fill(110000)])), 1)
        self.assertEqual(state.data["whales"]["down"], {})

    def test_waits_when_told_to_slow_down(self):
        answers = [HTTPError("u", 429, "slow down", None, None), ({"ok": 1}, None)]

        def get(url):
            a = answers.pop(0)
            if isinstance(a, Exception):
                raise a
            return a
        self.assertEqual(w.read("u", get, waits=(0,)), ({"ok": 1}, None))

    def test_the_message(self):
        x, = scan(polymarket=[fill(2000000, 0.42), fill(1000000, 0.42, at=60)])
        text = w.message(x, NOW)
        self.assertIn("🐋 <b>$1.26M on Chiefs to win</b>\n49ers at Chiefs · NFL · starts 1:25 PM PT\nPolymarket at +138, by juice-fruit\n2 buys since 12:00 PM PT", text)

    def test_an_account_with_no_name_is_shortened(self):
        self.assertEqual(w.account("0x492442EaB586F242B53bDa933fD5dE859c8A3782-1766317541188"), "account 0x4924")
        self.assertEqual(w.account("juice-fruit"), "juice-fruit")

    def test_quiet_at_night(self):
        self.assertTrue(w.is_open(NOW))
        self.assertFalse(w.is_open(datetime(2026, 12, 28, 9, tzinfo=timezone.utc)))


if __name__ == "__main__":
    unittest.main()
