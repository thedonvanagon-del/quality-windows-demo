"""Whale alerts: big bets on NFL, NBA, college football, college basketball and
MLB games, sent to Telegram a minute or two after they happen.

    python -m cfbbot.whales --loop        watch until the window closes (how GitHub runs it)
    python -m cfbbot.whales --replay 24   print what the last 24 hours would have sent, send nothing

Sportsbooks don't publish single bets. These two exchanges do, no key needed:

  Polymarket  every trade with the account's public name, so buys by one account on one
              side of a game are added up. Sells and bets on the other side come off.
  Kalshi      every trade, no account. One order that fills in pieces lands within a
              second, so those pieces are added up. Split orders can't be seen as one.

A big bet is not a smart bet. This reports, it doesn't pick.
"""

import argparse
import html
import os
import re
import sys
import time
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from urllib.error import HTTPError
from urllib.parse import quote
from zoneinfo import ZoneInfo

from . import telegram
from .http import get_json
from .state import State

POLY = "https://data-api.polymarket.com/v2/trades"
GAMMA = "https://gamma-api.polymarket.com/events?slug={slug}"
KALSHI = "https://api.elections.kalshi.com/trade-api/v2"
PT = ZoneInfo("America/Los_Angeles")

SPORTS = {"nfl": "NFL", "nba": "NBA", "cfb": "College football", "cbb": "College basketball", "mlb": "MLB"}
POLY_SLUG = re.compile(r"^(?P<game>(?P<sport>nfl|nba|cfb|cbb|mlb)-[a-z0-9]+-[a-z0-9]+-\d{4}-\d\d-\d\d)"
                       r"(?:-(?:spread-(?:home|away)|total)-\d+(?:pt5)?)?$")
KALSHI_TICKER = re.compile(r"^KX(?P<sport>NFL|NBA|NCAAF|NCAAMB|MLB)(?P<market>GAME|SPREAD|TOTAL)-")
KALSHI_SPORT = {"NFL": "nfl", "NBA": "nba", "NCAAF": "cfb", "NCAAMB": "cbb", "MLB": "mlb"}


def money_setting(name, default):
    return float(os.environ.get(name) or default)


POLY_MIN = money_setting("WHALE_POLYMARKET", 100_000)      # before the game
KALSHI_MIN = money_setting("WHALE_KALSHI", 100_000)
LIVE_TIMES = 2          # once a game is on it takes this many times more: a lot of that money is traders
AGAIN_TIMES = 3         # the same account on the same side is news again at this many times the last alert
FILL_MIN = 1_000        # smallest single Polymarket fill worth reading
PRICES = (0.08, 0.92)   # outside this the game is all but decided
OVER_AFTER = timedelta(hours=5)

OPEN, CLOSE = (7, 0), (22, 45)      # Pacific. Overnight bets go out in the first morning scan.
EVERY = 60
BUDGET = 5 * 3600 + 15 * 60         # GitHub kills a job at 6 hours
FIRST_LOOK = 10 * 60                # with nothing saved, don't dig up old bets
LONGEST_LOOK = 10 * 3600


# ---- reading ------------------------------------------------------------------------

def read(url, get=get_json, waits=(1, 3, 6, 10)):
    """GET, and wait when a site says to slow down."""
    for wait in (*waits, None):
        try:
            return get(url)
        except HTTPError as err:
            if err.code != 429 or wait is None:
                raise
            time.sleep(wait)


def poly_trades(since, get=read, pages=40):
    """Fills of FILL_MIN or more since a time, newest first on the wire, oldest first here."""
    out, url = [], f"{POLY}?limit=1000&filter_type=CASH&filter_amount={FILL_MIN}"
    cursor = ""
    for _ in range(pages):
        body, _headers = get(url + (f"&cursor={quote(cursor)}" if cursor else ""))
        rows = body.get("data") or []
        out += [r for r in rows if r["timestamp"] >= since]
        cursor = (body.get("pagination") or {}).get("next_cursor")
        if not cursor or not rows or rows[-1]["timestamp"] < since:
            break
    return sorted(out, key=lambda r: r["timestamp"])


def kalshi_trades(since, until, get=read, pages=60):
    out, cursor = [], ""
    for _ in range(pages):
        body, _headers = get(f"{KALSHI}/markets/trades?limit=1000&min_ts={int(since)}&max_ts={int(until)}&cursor={quote(cursor)}")
        out += [t for t in body.get("trades") or [] if KALSHI_TICKER.match(t["ticker"])]
        cursor = body.get("cursor") or ""
        if not cursor:
            break
    return out


def parse(iso):
    try:
        return datetime.fromisoformat(str(iso).replace("Z", "+00:00").replace(" ", "T")).astimezone(timezone.utc)
    except ValueError:
        return None


class Games:
    """Game names and start times, looked up once per game."""

    def __init__(self, get=read):
        self.get, self.known = get, {}

    def poly(self, game):
        if game not in self.known:
            name, start = " at ".join(x.upper() for x in game.split("-")[1:3]), None
            try:
                event = (self.get(GAMMA.format(slug=game))[0] or [{}])[0]
                name = (event.get("title") or name).replace(" vs. ", " at ")
                times = [m.get("gameStartTime") for m in event.get("markets") or []] + [event.get("startTime")]
                start = next((t for t in map(parse, filter(None, times)) if t), None)
            except Exception as err:  # a missing name shouldn't cost him the alert
                print(f"no details for {game}: {err}")
            self.known[game] = (name, start)
        return self.known[game]

    def kalshi(self, ticker):
        if ticker not in self.known:
            market = self.get(f"{KALSHI}/markets/{ticker}")[0]["market"]
            event = self.get(f"{KALSHI}/events/{market['event_ticker']}")[0]["event"]
            end = parse(market.get("occurrence_datetime") or "")      # Kalshi's guess at the finish, 3 hours in
            self.known[ticker] = (market, event, end - timedelta(hours=3) if end else None)
        return self.known[ticker]


# ---- finding whales -----------------------------------------------------------------

def add_poly(book, trades):
    """Add new fills to what each account has on each side of each market. Returns the keys that grew."""
    grew = []
    for t in trades:
        m = POLY_SLUG.match(t.get("slug") or "")
        if not m:
            continue
        fill = f"{t['transaction_hash']}:{t['token_id'][-8:]}:{t['side']}:{t['size']}"
        seen = book["fills"]
        if fill in seen:
            continue
        seen[fill] = t["timestamp"]
        key = f"{t['proxy_wallet']}|{t['slug']}"
        p = book["positions"].setdefault(key, {"sides": {}, "title": t["title"], "sent": {}})
        p["name"], p["last"] = t.get("name") or t.get("pseudonym") or "", t["timestamp"]
        side = p["sides"].setdefault(t["outcome"], {"cost": 0.0, "shares": 0.0, "buys": 0, "first": t["timestamp"], "price": t["price"]})
        cost = t["size"] * t["price"]
        if t["side"] == "BUY":
            side["cost"] += cost
            side["shares"] += t["size"]
            side["buys"] += 1
            side["price"] = t["price"]
            if (key, t["outcome"]) not in grew:
                grew.append((key, t["outcome"]))
        else:       # selling takes out what those shares cost, not what they sold for
            share = min(1.0, t["size"] / side["shares"]) if side["shares"] else 1.0
            side["cost"] *= 1 - share
            side["shares"] *= 1 - share
    return grew


def in_range(price):
    return PRICES[0] <= price <= PRICES[1]


def enough(amount, floor, start, now):
    """None if the game is over or the bet is too small, else whether the game is on."""
    if start and now > start + OVER_AFTER:
        return None
    live = bool(start and now >= start)
    return live if amount >= floor * (LIVE_TIMES if live else 1) else None


def poly_whales(book, grew, games, now):
    out = []
    for key, outcome in grew:
        p = book["positions"][key]
        side = p["sides"][outcome]
        amount = side["cost"] - sum(s["cost"] for o, s in p["sides"].items() if o != outcome)
        if amount < max(POLY_MIN, AGAIN_TIMES * p["sent"].get(outcome, 0)) or not in_range(side["price"]):
            continue
        slug = key.split("|", 1)[1]
        m = POLY_SLUG.match(slug)
        name, start = games.poly(m["game"])
        live = enough(amount, POLY_MIN, start, now)
        if live is None:
            continue
        average = side["cost"] / side["shares"] if side["shares"] else side["price"]
        before = p["sent"].get(outcome)
        p["sent"][outcome] = round(amount)
        out.append({"site": "Polymarket", "sport": m["sport"], "game": name, "start": start, "live": live, "amount": amount,
                    "bet": poly_bet(p["title"], outcome), "price": average, "who": p["name"], "pieces": side["buys"],
                    "first": side["first"], "before": before, "time": p["last"]})
    return out


def poly_bet(title, outcome):
    spread = re.match(r"^Spread: (.+) \(([+-]\d+(?:\.\d+)?)\)$", title)
    if spread:
        line = float(spread[2]) if outcome == spread[1] else -float(spread[2])
        return f"{outcome} {line:+g}"
    total = re.search(r"O/U (\d+(?:\.\d+)?)$", title)
    return f"{outcome} {total[1]}" if total else f"{outcome} to win"


def kalshi_orders(trades):
    """Pieces of one order: same market, same side, no more than a second apart."""
    groups = defaultdict(list)
    for t in trades:
        groups[t["ticker"], t.get("taker_outcome_side") or t.get("taker_side")].append(t)
    orders = []
    for (ticker, side), rows in groups.items():
        rows.sort(key=lambda t: t["created_time"])
        order = None
        for t in rows:
            at, count = parse(t["created_time"]), float(t["count_fp"])
            cost = count * float(t["yes_price_dollars"] if side == "yes" else t["no_price_dollars"])
            if order is None or at - order["last"] > timedelta(seconds=1):
                order = {"ticker": ticker, "side": side, "cost": 0.0, "count": 0.0, "pieces": 0, "first": at}
                orders.append(order)
            order.update(cost=order["cost"] + cost, count=order["count"] + count, pieces=order["pieces"] + 1, last=at)
    return orders


def kalshi_whales(orders, games, now):
    out = []
    for o in sorted(orders, key=lambda o: o["first"]):
        price = o["cost"] / o["count"] if o["count"] else 0
        if o["cost"] < KALSHI_MIN or not in_range(price):
            continue
        market, event, start = games.kalshi(o["ticker"])
        live = enough(o["cost"], KALSHI_MIN, start, now)
        if live is None:
            continue
        m = KALSHI_TICKER.match(o["ticker"])
        name = re.sub(r"\s*[:(].*$", "", event.get("title") or "")
        out.append({"site": "Kalshi", "sport": KALSHI_SPORT[m["sport"]], "game": name.replace(" vs ", " at "), "start": start,
                    "live": live, "amount": o["cost"], "bet": kalshi_bet(m["market"], market, name, o["side"]), "price": price,
                    "who": "", "pieces": o["pieces"], "first": o["first"].timestamp(), "before": None, "time": o["last"].timestamp()})
    return out


def kalshi_bet(kind, market, game, side):
    """'New York G' yes to win. The no side of a team is the other team."""
    label = market.get("yes_sub_title") or market.get("title") or ""
    teams = [x.strip() for x in re.split(r" at | vs\.? ", game)]

    def other(team):
        rest = [t for t in teams if t != team]
        return rest[0] if len(teams) == 2 and len(rest) == 1 else None

    if kind == "TOTAL":
        n = re.search(r"\d+(?:\.\d+)?", label)
        return f"{'Over' if side == 'yes' else 'Under'} {n[0]}" if n else f"{label}: {side}"
    if kind == "SPREAD":
        m = re.match(r"^(.+?) wins by over (\d+(?:\.\d+)?)", label)
        if m and side == "yes":
            return f"{m[1]} -{m[2]}"
        if m and other(m[1]):
            return f"{other(m[1])} +{m[2]}"
        return f"{label}: {side}"
    if side == "yes":
        return f"{label} to win"
    return f"{other(label)} to win" if other(label) else f"{label} to lose"


# ---- telling him --------------------------------------------------------------------

def dollars(x):
    return f"${x / 1e6:.2f}M" if x >= 999_500 else f"${x / 1000:.0f}K"


def american(p):
    return f"-{100 * p / (1 - p):.0f}" if p >= 0.5 else f"+{100 * (1 - p) / p:.0f}"


def account(name):
    """Accounts that never picked a name show a 40 character address. The start is enough to tell them apart."""
    return f"account {name[:6].lower()}" if re.match(r"^0x[0-9a-f]{40}", name, re.I) else name


def clock(t, now):
    t = t.astimezone(PT)
    day = "" if t.date() == now.astimezone(PT).date() else t.strftime("%a %b ") + f"{t.day}, "
    return day + t.strftime("%I:%M %p").lstrip("0") + " PT"


def message(w, now):
    e = lambda s: html.escape(str(s))
    when = "game is on" if w["live"] else f"starts {clock(w['start'], now)}" if w["start"] else "start time unknown"
    first = datetime.fromtimestamp(w["first"], timezone.utc)
    lines = [f"🐋 <b>{dollars(w['amount'])} on {e(w['bet'])}</b>",
             f"{e(w['game'])} · {SPORTS[w['sport']]} · {when}",
             f"{w['site']} at {american(w['price'])}" + (f", by {e(account(w['who']))}" if w["who"] else "")]
    if w["site"] == "Polymarket" and w["pieces"] > 1:
        lines.append(f"{w['pieces']} buys since {clock(first, now)}" + (f", was {dollars(w['before'])} at the last alert" if w["before"] else ""))
    else:
        lines.append(f"One order at {clock(first, now)}")
    return "\n".join(lines)


# ---- running ------------------------------------------------------------------------

def scan(state, now, games, get=read):
    """Everything new since the last scan. Each site fails on its own, and picks up where it left off."""
    book = state.data.setdefault("whales", {})
    for k in ("fills", "positions", "since", "down"):
        book.setdefault(k, {})
    t, found = int(now.timestamp()), []

    def site(name, longest, look):
        since = max(book["since"].get(name, t - FIRST_LOOK), t - longest)
        try:
            found.extend(look(since))
            book["since"][name] = t
            book["down"].pop(name, None)
        except Exception as err:  # one site's trouble shouldn't stop the other
            book["down"].setdefault(name, t)
            print(f"{name} failed: {err}")

    # Ten minutes of overlap for fills that show up late. Fills already counted are skipped.
    site("polymarket", LONGEST_LOOK, lambda since: poly_whales(book, add_poly(book, poly_trades(since - 600, get)), games, now))
    # Kalshi has thousands of trades a minute and no way to ask for only the big ones, so it can't look back all night.
    site("kalshi", 20 * 60, lambda since: kalshi_whales(kalshi_orders(kalshi_trades(since, t, get)), games, now))
    book["fills"] = {k: v for k, v in book["fills"].items() if v > t - LONGEST_LOOK - 3600}
    book["positions"] = {k: v for k, v in book["positions"].items() if v["last"] > t - 8 * 86400}
    return sorted(found, key=lambda w: -w["amount"])


def is_open(now):
    t = now.astimezone(PT)
    return OPEN <= (t.hour, t.minute) < CLOSE


def loop(token, chat, path, budget=BUDGET):
    if not is_open(datetime.now(timezone.utc)):
        print("closed for the night")
        return False
    state, games, began, trouble, scans = State.load(path), Games(), time.monotonic(), 0, 0
    bot, where = telegram.whoami(token, chat)
    print(f"sending as {bot} to {where}")

    def say(text):
        telegram.send(token, chat, text)
        print("\n" + text, flush=True)

    if not state.data.get("whales"):
        say(f"🐋 Whale alerts are on. You'll hear about {dollars(POLY_MIN)}+ on Polymarket and {dollars(KALSHI_MIN)}+ on Kalshi "
            f"on NFL, NBA and college games. Once a game starts it takes {LIVE_TIMES}x that. A big bet isn't always a smart one.")
    while True:
        now = datetime.now(timezone.utc)
        if not is_open(now):
            print("closed for the night")
            return False
        whales = scan(state, now, games)
        try:
            if whales:
                say("\n\n".join(message(w, now) for w in whales))
            told = state.data["whales"].setdefault("told", {})
            for name, since in state.data["whales"]["down"].items():
                if now.timestamp() - since > 20 * 60 and told.get(name) != since:
                    say(f"⚠️ I can't read {name.title()} right now, so whale alerts from there are paused. I'll keep trying.")
                    told[name] = since
            state.save()
            trouble = 0
        except (OSError, telegram.TelegramError) as err:
            # Not saved, so the next scan finds the same bets and tries again.
            trouble += 1
            print(f"could not send: {err}", flush=True)
            if trouble == 15:
                raise
            state = State.load(path)
        scans += 1
        if scans % 30 == 1:
            print(f"{clock(now, now)}: scan {scans}, {len(state.data.get('whales', {}).get('positions', {}))} accounts tracked", flush=True)
        if time.monotonic() - began > budget:
            return True
        time.sleep(EVERY)


def replay(hours):
    """What the last few hours would have sent, using each bet's own time. Prints only."""
    now, games, book = datetime.now(timezone.utc), Games(), {"fills": {}, "positions": {}}
    sent = []
    for t in poly_trades(now.timestamp() - hours * 3600):
        sent += poly_whales(book, add_poly(book, [t]), games, datetime.fromtimestamp(t["timestamp"], timezone.utc))
    end = now.timestamp()
    orders = kalshi_orders(kalshi_trades(end - min(hours * 3600, 1200), end))
    sent += kalshi_whales(orders, games, now)
    for w in sent:
        print("\n" + re.sub(r"</?b>", "", html.unescape(message(w, datetime.fromtimestamp(w["time"], timezone.utc)))))
    print(f"\n{len(sent)} alerts in {hours} hours, {sum(w['live'] for w in sent)} during games (Kalshi: last 20 minutes only)")


def main(argv=None):
    p = argparse.ArgumentParser(prog="cfbbot.whales")
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument("--loop", action="store_true")
    mode.add_argument("--replay", type=float, metavar="HOURS")
    p.add_argument("--minutes", type=float, help="with --loop: stop after this long and don't start another run")
    args = p.parse_args(argv)
    if args.replay:
        replay(args.replay)
        return 0
    token, chat = (os.environ.get(k, "").strip() for k in ("TELEGRAM_BOT_TOKEN", "TELEGRAM_CHAT_ID"))
    if not (token and chat):
        print("TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID have to be set.", file=sys.stderr)
        return 2
    again = loop(token, chat, "state/whales.json", args.minutes * 60 if args.minutes else BUDGET) and not args.minutes
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a") as f:
            f.write(f"again={'true' if again else 'false'}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
