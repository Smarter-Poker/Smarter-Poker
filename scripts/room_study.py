#!/usr/bin/env python3
"""Live poker rooms data study: one script from source data to the write-up.

Every table and every number in the study pages is produced here from a
committed snapshot of the public Smarter.Poker venue directory. Nothing in the
prose is typed in: the pages are rendered from the computed figures, and
`check` fails if a committed page, table or figure file differs from what this
script produces.

    python3 scripts/room_study.py build        regenerate every edition and the latest page
    python3 scripts/room_study.py check        fail if anything committed differs from the output
    python3 scripts/room_study.py new-edition  fetch the directory and add this quarter's edition

Standard library only. Editions are permanent: an edition that exists is
never rebuilt from new data.
"""
import argparse
import csv
import datetime
import io
import json
import os
import re
import statistics
import sys
import time
import urllib.error
import urllib.request
from collections import Counter, defaultdict

REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
GUIDES = os.path.join(REPO, "guides")
DATA_REL = "research/live-poker-rooms-data"
DATA = os.path.join(GUIDES, *DATA_REL.split("/"))
EDITIONS_FILE = os.path.join(DATA, "editions.json")
LATEST_REL = "research/live-poker-rooms.md"
SOURCE_URL = "https://smarter.poker/api/poker/venues"
SOURCE_LABEL = "smarter.poker/api/poker/venues"
SITE = "https://smarter.poker/guides"
DATA_TREE = "https://github.com/Smarter-Poker/Smarter-Poker/tree/main/guides/" + DATA_REL
SCRIPT_URL = "https://github.com/Smarter-Poker/Smarter-Poker/blob/main/scripts/room_study.py"
MAX_ROW_DROP = 0.10

# Only these fields of a directory record are kept in a committed snapshot.
# They are what the analysis reads. Street address, phone, coordinates, web
# and social links are not kept, and home game groups are not kept at all.
KEPT_FIELDS = (
    "id", "name", "state", "country", "venue_type", "is_active", "is_suppressed",
    "games_offered", "stakes_cash", "hours_weekday", "hours_weekend", "poker_tables",
    "has_tournaments", "next_tournament_preview", "daily_tournaments",
    "scrape_confidence", "last_verified_at",
)
PREVIEW_FIELDS = ("buy_in", "guaranteed", "start_time", "day", "days_away", "game_type")
DAILY_FIELDS = ("buy_in", "guaranteed", "start_time")

STATE_NAMES = {
    "AL": "Alabama", "AK": "Alaska", "AZ": "Arizona", "AR": "Arkansas", "CA": "California",
    "CO": "Colorado", "CT": "Connecticut", "DE": "Delaware", "DC": "the District of Columbia",
    "FL": "Florida", "GA": "Georgia", "HI": "Hawaii", "ID": "Idaho", "IL": "Illinois",
    "IN": "Indiana", "IA": "Iowa", "KS": "Kansas", "KY": "Kentucky", "LA": "Louisiana",
    "ME": "Maine", "MD": "Maryland", "MA": "Massachusetts", "MI": "Michigan", "MN": "Minnesota",
    "MS": "Mississippi", "MO": "Missouri", "MT": "Montana", "NE": "Nebraska", "NV": "Nevada",
    "NH": "New Hampshire", "NJ": "New Jersey", "NM": "New Mexico", "NY": "New York",
    "NC": "North Carolina", "ND": "North Dakota", "OH": "Ohio", "OK": "Oklahoma", "OR": "Oregon",
    "PA": "Pennsylvania", "RI": "Rhode Island", "SC": "South Carolina", "SD": "South Dakota",
    "TN": "Tennessee", "TX": "Texas", "UT": "Utah", "VT": "Vermont", "VA": "Virginia",
    "WA": "Washington", "WV": "West Virginia", "WI": "Wisconsin", "WY": "Wyoming",
}
TYPE_SINGULAR = {"casino": "Casino", "poker_club": "Poker club", "charity": "Charity"}
TYPE_PLURAL = {"casino": "casinos", "poker_club": "poker clubs", "charity": "charity rooms"}
GAME_MAP = {"NLH": "NLH", "NLHE": "NLH", "PLO": "PLO", "Limit HE": "Limit Hold'em",
            "Limit Omaha": "Limit Omaha", "Mixed": "Mixed games", "Big O": "Big O",
            "7-Stud": "Seven Card Stud", "Limit": "Limit (game unstated)"}
GAME_DISPLAY = {"NLH": "No Limit Hold'em", "PLO": "Pot Limit Omaha"}
COVERAGE_FIELDS = [
    ("venue_type", "Venue type"), ("state", "State"), ("games_offered", "Games offered"),
    ("stakes_cash", "Cash stakes"), ("hours_weekday", "Weekday hours"),
    ("hours_weekend", "Weekend hours"), ("has_tournaments", "Tournament flag set to true"),
    ("next_tournament_preview", "Next tournament preview"),
    ("daily_tournaments", "Daily tournament listings"), ("poker_tables", "Table count"),
]
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August",
          "September", "October", "November", "December"]
WEEKDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
NUMBER_WORDS = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"]


class StudyError(Exception):
    """A problem that must stop a release and be reported."""


class SourceUnreachable(StudyError):
    pass


class RowCountDrop(StudyError):
    pass


# ---------------------------------------------------------------- helpers
def pct(n, d):
    return round(100.0 * n / d, 1) if d else 0.0


def present(v):
    return v not in (None, "", [], {})


def long_date(iso):
    d = datetime.date.fromisoformat(iso)
    return f"{MONTHS[d.month - 1]} {d.day}, {d.year}"


def edition_for(iso):
    d = datetime.date.fromisoformat(iso)
    return f"{d.year}-Q{(d.month - 1) // 3 + 1}"


def page_for(edition):
    return f"research/live-poker-rooms/{edition.lower()}.md"


def title_for(data_date):
    d = datetime.date.fromisoformat(data_date)
    return f"Live Poker Rooms in the United States: {MONTHS[d.month - 1]} {d.year} Data Study"


def route_for(page):
    return f"{SITE}/{page[:-3]}"


def join_names(names):
    names = list(names)
    if len(names) <= 1:
        return "".join(names)
    return ", ".join(names[:-1]) + " and " + names[-1]


def state_name(code):
    return STATE_NAMES.get(code, code)


def money(x):
    x = float(x)
    return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"


def clock(t):
    """'6:00PM' -> '6:00 PM'."""
    m = re.match(r"\s*(\d+:\d+)\s*([AaPp][Mm])\s*$", str(t))
    return f"{m.group(1)} {m.group(2).upper()}" if m else str(t)


def hour_of(t):
    m = re.match(r"(\d+):(\d+)\s*([AP]M)", str(t).strip().upper())
    if not m:
        raise StudyError(f"start time not understood: {t!r}")
    return int(m.group(1)) % 12 + (12 if m.group(3) == "PM" else 0)


def count_word(n):
    return NUMBER_WORDS[n].capitalize() if 0 <= n < len(NUMBER_WORDS) else str(n)


def csv_text(header, rows):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(header)
    w.writerows(rows)
    return buf.getvalue()


def need(condition, what):
    if not condition:
        raise StudyError(f"the snapshot cannot support the study: {what}")


# ---------------------------------------------------------------- source
def trim(record):
    out = {k: record.get(k) for k in KEPT_FIELDS if k in record}
    prev = out.get("next_tournament_preview")
    if isinstance(prev, dict):
        out["next_tournament_preview"] = {k: prev.get(k) for k in PREVIEW_FIELDS if k in prev}
    daily = out.get("daily_tournaments")
    if isinstance(daily, list):
        out["daily_tournaments"] = [{k: x.get(k) for k in DAILY_FIELDS if k in x} for x in daily if isinstance(x, dict)]
    return out


def fetch_snapshot(url=SOURCE_URL, attempts=3, timeout=60, pause=5):
    """Read the public directory. Raises SourceUnreachable with the reason."""
    last = None
    for attempt in range(1, attempts + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "smarter-poker-guides-room-study", "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=timeout) as res:
                if res.status != 200:
                    raise SourceUnreachable(f"HTTP {res.status}")
                payload = json.loads(res.read().decode("utf-8"))
            records = payload.get("data") if isinstance(payload, dict) else None
            if not isinstance(records, list) or not records:
                raise SourceUnreachable("the response has no list of rooms under 'data'")
            if payload.get("has_more"):
                raise SourceUnreachable("the response is paged (has_more is true); the study needs every room")
            missing = [k for k in ("id", "state", "venue_type") if k not in records[0]]
            if missing:
                raise SourceUnreachable(f"records are missing the fields {missing}")
            return records
        except SourceUnreachable as err:
            last = str(err)
        except (urllib.error.URLError, OSError, ValueError) as err:
            last = f"{type(err).__name__}: {err}"
        if attempt < attempts:
            time.sleep(pause)
    raise SourceUnreachable(f"could not read {url} after {attempts} attempts ({last})")


def make_snapshot(records, data_date, fetched_at):
    rows = sorted((trim(r) for r in records), key=lambda r: str(r.get("id")))
    return {"source": SOURCE_URL, "data_date": data_date, "fetched_at": fetched_at,
            "records_in_response": len(records), "fields_kept": list(KEPT_FIELDS), "data": rows}


def snapshot_text(snapshot):
    head = {k: v for k, v in snapshot.items() if k != "data"}
    lines = [json.dumps(r, sort_keys=True, ensure_ascii=False) for r in snapshot["data"]]
    return json.dumps(head, indent=1)[:-2] + ',\n "data": [\n' + ",\n".join(lines) + "\n ]\n}\n"


def select_universe(records):
    return [r for r in records
            if r.get("country") == "US" and r.get("is_active") is True and r.get("is_suppressed") is False]


def check_row_count(previous, current, limit=MAX_ROW_DROP):
    """Refuse a release whose room count fell by more than `limit` since the last edition."""
    if previous and current < previous * (1 - limit):
        drop = 100.0 * (previous - current) / previous
        raise RowCountDrop(
            f"the study universe fell from {previous} rooms in the last edition to {current} "
            f"({drop:.1f}% fewer; the limit is {limit * 100:.0f}%)")


# ---------------------------------------------------------------- analysis
def analyze(snapshot):
    """Compute every table and figure. Returns (figures, tables)."""
    records = snapshot["data"]
    universe = select_universe(records)
    N = len(universe)
    need(N >= 50, f"only {N} US, active, non-suppressed rooms")
    need(len({r["id"] for r in universe}) == N, "room ids repeat")
    F = {"records": len(records), "universe": N, "excluded": len(records) - N}
    T = {}

    # coverage
    cov = []
    for key, label in COVERAGE_FIELDS:
        n = sum(1 for r in universe if (r.get(key) is True if key == "has_tournaments" else present(r.get(key))))
        cov.append([label, key, n, N, pct(n, N)])
    T["coverage"] = (["field", "source_key", "records_with_value", "universe", "pct"], cov)
    F["coverage"] = {row[1]: row[2] for row in cov}
    conf = Counter(r.get("scrape_confidence") for r in universe)
    F["confidence"] = {k: conf.get(k, 0) for k in ("high", "medium", "unverified")}
    F["confidence_other"] = N - sum(F["confidence"].values())
    F["verified_dates"] = sum(1 for r in universe if r.get("last_verified_at"))

    # venue types and states
    types = Counter(r["venue_type"] for r in universe)
    T["venue-types"] = (["venue_type", "rooms", "pct_of_universe"], [[t, n, pct(n, N)] for t, n in types.most_common()])
    by_state = defaultdict(Counter)
    for r in universe:
        by_state[r["state"]][r["venue_type"]] += 1
    state_rows = sorted(([s, sum(c.values()), c["casino"], c["poker_club"], c["charity"], pct(sum(c.values()), N)]
                         for s, c in by_state.items()), key=lambda x: (-x[1], x[0]))
    T["states"] = (["state", "rooms", "casino", "poker_club", "charity", "pct_of_universe"], state_rows)
    need(len(state_rows) >= 10, "fewer than ten states")
    F["states"] = len(state_rows)
    F["top5"] = sum(r[1] for r in state_rows[:5])
    F["top10"] = sum(r[1] for r in state_rows[:10])
    F["single_states"] = [r[0] for r in state_rows if r[1] == 1]
    absent = [s for s in STATE_NAMES if s not in by_state]
    T["states-absent"] = (["state_or_dc_absent_from_data"], [[s] for s in absent])
    F["absent_states"] = absent

    # games offered
    games_rooms = [r for r in universe if r.get("games_offered")]
    G = len(games_rooms)
    need(G >= 20, "fewer than 20 rooms list games")
    room_games = {}
    unmapped = Counter()
    for r in games_rooms:
        s = set()
        for g in r["games_offered"]:
            if g in GAME_MAP:
                s.add(GAME_MAP[g])
            else:
                unmapped[g] += 1
        room_games[r["id"]] = s
    F["games_rooms"] = G
    F["games_unmapped"] = dict(sorted(unmapped.items()))
    gc = Counter(g for s in room_games.values() for g in s)
    game_rows = sorted(gc.items(), key=lambda x: (-x[1], x[0]))
    T["games"] = (["game", "rooms_offering", "rooms_with_games_field", "pct"], [[g, n, G, pct(n, G)] for g, n in game_rows])
    F["only_nlh"] = sum(1 for s in room_games.values() if s == {"NLH"})
    F["multi_game"] = sum(1 for s in room_games.values() if len(s) >= 2)
    F["plo_no_nlh"] = sum(1 for s in room_games.values() if "PLO" in s and "NLH" not in s)
    gtype, gtype_n = defaultdict(Counter), Counter()
    for r in games_rooms:
        gtype_n[r["venue_type"]] += 1
        for g in room_games[r["id"]]:
            gtype[r["venue_type"]][g] += 1
    T["games-by-venue-type"] = (
        ["venue_type", "rooms_with_games_field", "pct_nlh", "pct_plo", "pct_limit_holdem", "pct_mixed"],
        [[t, gtype_n[t], pct(gtype[t]["NLH"], gtype_n[t]), pct(gtype[t]["PLO"], gtype_n[t]),
          pct(gtype[t]["Limit Hold'em"], gtype_n[t]), pct(gtype[t]["Mixed games"], gtype_n[t])]
         for t, _ in sorted(gtype_n.items(), key=lambda x: (-x[1], x[0]))])
    state_g = defaultdict(list)
    for r in games_rooms:
        state_g[r["state"]].append(room_games[r["id"]])
    srows = []
    for s, lst in sorted(state_g.items(), key=lambda x: (-len(x[1]), x[0])):
        n = len(lst)
        if n < 20:
            continue
        c = Counter(g for x in lst for g in x)
        srows.append([s, n, pct(c["NLH"], n), pct(c["PLO"], n), pct(c["Limit Hold'em"], n), pct(c["Mixed games"], n)])
    T["games-by-state"] = (["state", "rooms_with_games_field", "pct_nlh", "pct_plo", "pct_limit_holdem", "pct_mixed"], srows)
    dist = sorted(((len(room_games[r["id"]]), r["name"], r["state"]) for r in games_rooms), key=lambda x: (-x[0], x[1]))
    maxg = dist[0][0]
    T["most-games"] = (["room", "state", "distinct_poker_game_categories"], [[n, s, k] for k, n, s in dist if k >= maxg - 1])
    F["most_games"] = maxg

    # cash stakes
    stake_re = re.compile(r"\$?(\d+)\s*/\s*\$?(\d+)(?:\s*/\s*\$?(\d+))?")

    def stake_game(text):
        t = text.lower()
        if "omaha8/stud8" in t or "mixed" in t:
            return "Mixed"
        if "omaha" in t or "plo" in t or "big o" in t:
            return "Omaha"
        if "stud" in t:
            return "Stud"
        if "no limit" in t or "nlh" in t:
            return "NLH"
        if "limit" in t:
            return "Limit"
        return "Unlabeled"

    stake_rooms = [r for r in universe if r.get("stakes_cash")]
    S = len(stake_rooms)
    need(S >= 20, "fewer than 20 rooms list stakes")
    labeled_rooms = unread = inverted = 0
    level_rooms = Counter()
    rooms_any = Counter()
    rooms_omaha = rooms_limit = 0
    max_bb = []
    for r in stake_rooms:
        levels, any_levels, games_here, bbs = set(), set(), set(), []
        for x in r["stakes_cash"]:
            g = stake_game(x)
            games_here.add(g)
            m = stake_re.search(x)
            if not m:
                unread += 1
                continue
            a, b = int(m.group(1)), int(m.group(2))
            if a > b:
                unread += 1
                inverted += 1
                continue
            lvl = f"{a}/{b}" + (f"/{m.group(3)}" if m.group(3) else "")
            any_levels.add(f"{a}/{b}")
            if g in ("NLH", "Unlabeled"):
                levels.add(lvl)
                bbs.append(int(m.group(3) or b))
        labeled_rooms += bool(games_here - {"Unlabeled"})
        level_rooms.update(levels)
        rooms_any.update(any_levels)
        rooms_omaha += "Omaha" in games_here
        rooms_limit += bool(games_here & {"Limit", "Stud", "Mixed"})
        if bbs:
            max_bb.append(max(bbs))
    need(level_rooms and max_bb, "no readable No Limit or unlabeled stake levels")
    level_rows = sorted(level_rooms.items(), key=lambda x: (-x[1], x[0]))[:10]
    T["stakes-levels"] = (["blind_level_nlh_or_unlabeled", "rooms_listing", "rooms_with_stakes_field", "pct"],
                          [[l, n, S, pct(n, S)] for l, n in level_rows])
    top_level = level_rows[0][0]
    F.update({"stakes_rooms": S, "stakes_labeled_rooms": labeled_rooms, "stakes_unread": unread,
              "stakes_inverted": inverted, "stakes_omaha_rooms": rooms_omaha, "top_level": top_level,
              "top_level_rooms": level_rows[0][1], "top_level_any_game": rooms_any[top_level],
              "stakes_bare_rooms": sum(1 for r in stake_rooms
                                       if all(not any(c.isalpha() for c in x) for x in r["stakes_cash"])),
              "stakes_plo_in_games_field": sum(1 for r in stake_rooms if "PLO" in room_games.get(r["id"], set()))})
    T["stakes-summary"] = (["measure", "rooms", "denominator", "pct"], [
        [f"{top_level} listed as NLH or unlabeled", level_rows[0][1], S, pct(level_rows[0][1], S)],
        [f"{top_level} listed in any game", rooms_any[top_level], S, pct(rooms_any[top_level], S)],
        ["At least one Omaha stake explicitly labeled", rooms_omaha, S, pct(rooms_omaha, S)],
        ["At least one limit, stud or mixed stake labeled", rooms_limit, S, pct(rooms_limit, S)],
        ["Omaha stake labeled (rooms whose listings name games)", rooms_omaha, labeled_rooms, pct(rooms_omaha, labeled_rooms)],
    ])
    mb = Counter("2 or less" if b <= 2 else "3" if b == 3 else "4 to 5" if b <= 5 else
                 "6 to 10" if b <= 10 else "over 10" for b in max_bb)
    order = ["2 or less", "3", "4 to 5", "6 to 10", "over 10"]
    T["stakes-highest-nlh"] = (["highest_big_blind_listed_nlh_or_unlabeled", "rooms", "denominator", "pct"],
                               [[k, mb[k], len(max_bb), pct(mb[k], len(max_bb))] for k in order])
    F["max_bb_rooms"] = len(max_bb)
    F["max_bb_three_or_less"] = mb["2 or less"] + mb["3"]

    # hours
    hrs = [r for r in universe if r.get("hours_weekday")]
    H = len(hrs)
    need(H >= 20, "fewer than 20 rooms list weekday hours")

    def is_247(h):
        return (h or "").strip().lower() in ("24/7", "mo-su 00:00-24:00")

    h247 = [r for r in hrs if is_247(r["hours_weekday"])]
    hour_rows = []
    for t in sorted({r["venue_type"] for r in hrs}, key=lambda t: (-sum(1 for r in hrs if r["venue_type"] == t), t)):
        sub = [r for r in hrs if r["venue_type"] == t]
        k = sum(1 for r in sub if is_247(r["hours_weekday"]))
        hour_rows.append([t, len(sub), k, len(sub) - k, pct(k, len(sub))])
    hour_rows.append(["all", H, len(h247), H - len(h247), pct(len(h247), H)])
    T["hours"] = (["venue_type", "rooms_with_hours", "listed_24_7", "listed_other_hours", "pct_24_7"], hour_rows)
    other = Counter(r["hours_weekday"] for r in hrs if not is_247(r["hours_weekday"]))
    repeated, repeated_n = (sorted(other.items(), key=lambda x: (-x[1], x[0]))[0] if other else ("", 0))
    weekend = Counter(r.get("hours_weekend") for r in hrs if r["hours_weekday"] == repeated and r.get("hours_weekend"))
    weekend_top, weekend_n = (sorted(weekend.items(), key=lambda x: (-x[1], x[0]))[0] if weekend else ("", 0))
    F.update({"hours_rooms": H, "hours_247": len(h247), "hours_missing": N - H,
              "hours_repeated": repeated, "hours_repeated_rooms": repeated_n,
              "hours_repeated_weekend": weekend_top, "hours_repeated_weekend_rooms": weekend_n,
              "hours_247_by_state": sorted(Counter(r["state"] for r in h247).items(), key=lambda x: (-x[1], x[0]))[:4]})

    # tournaments
    flag = sum(1 for r in universe if r.get("has_tournaments") is True)
    prev = [r["next_tournament_preview"] for r in universe if r.get("next_tournament_preview")]
    P = len(prev)
    need(P >= 8, f"only {P} rooms carry a next tournament preview")
    buy = sorted(p["buy_in"] for p in prev if isinstance(p.get("buy_in"), (int, float)))
    need(len(buy) >= 8, "fewer than eight previews carry a buy-in")
    q1, med, q3 = statistics.quantiles(buy, n=4, method="inclusive")
    gtd_vals = sorted(p["guaranteed"] for p in prev if p.get("guaranteed"))
    T["tournament-buyins"] = (["measure", "value"], [
        ["records with buy-in", len(buy)], ["minimum", min(buy)], ["lower quartile", q1], ["median", med],
        ["upper quartile", q3], ["maximum", max(buy)], ["mean", round(statistics.mean(buy), 1)],
        ["previews with a guarantee", len(gtd_vals)], ["pct with guarantee", pct(len(gtd_vals), P)],
        ["median guarantee", statistics.median(gtd_vals) if gtd_vals else ""]])
    bands = [("Under $50", 0, 49), ("$50 to $99", 50, 99), ("$100 to $199", 100, 199),
             ("$200 to $299", 200, 299), ("$300 or more", 300, 10 ** 9)]
    T["tournament-buyin-bands"] = (["band", "previews", "denominator", "pct"],
                                   [[b, sum(lo <= x <= hi for x in buy), len(buy), pct(sum(lo <= x <= hi for x in buy), len(buy))]
                                    for b, lo, hi in bands])
    times = sorted(Counter(p["start_time"] for p in prev).items(), key=lambda x: (-x[1], hour_of(x[0]), x[0]))
    T["tournament-start-times"] = (["start_time", "previews", "denominator", "pct"], [[t, n, P, pct(n, P)] for t, n in times[:6]])
    evening = sum(1 for p in prev if hour_of(p["start_time"]) >= 17)
    days = Counter((p.get("days_away"), p.get("day")) for p in prev)
    day_rows = [[d, a, n, P, pct(n, P)] for (a, d), n in sorted(days.items(), key=lambda x: (x[0][0] is None, x[0][0] or 0))]
    T["tournament-days"] = (["day_of_next_tournament", "days_after_snapshot", "previews", "denominator", "pct"], day_rows)
    game_types = sorted(Counter(p.get("game_type") for p in prev).items(), key=lambda x: (-x[1], str(x[0])))
    daily = [x for r in universe for x in (r.get("daily_tournaments") or [])]
    drooms = sum(1 for r in universe if r.get("daily_tournaments"))
    dbuy = sorted(x["buy_in"] for x in daily if isinstance(x.get("buy_in"), (int, float)))
    need(len(dbuy) >= 8, "fewer than eight daily listings carry a buy-in")
    dq1, dmed, dq3 = statistics.quantiles(dbuy, n=4, method="inclusive")
    dg = sum(1 for x in daily if x.get("guaranteed"))
    dtimes = sorted(Counter(x["start_time"] for x in daily).items(), key=lambda x: (-x[1], hour_of(x[0]), x[0]))
    need(len(dtimes) >= 2, "daily listings share a single start time")
    dev = sum(1 for x in daily if hour_of(x["start_time"]) >= 17)
    overlap = sum(1 for r in universe if r.get("daily_tournaments") and r.get("next_tournament_preview"))
    T["tournament-daily-listings"] = (["measure", "value"], [
        ["rooms with daily listings", drooms], ["overlap with preview rooms", overlap], ["listings", len(daily)],
        ["lower quartile buy-in", dq1], ["median buy-in", dmed], ["upper quartile buy-in", dq3],
        ["listings with guarantee", dg], ["pct with guarantee", pct(dg, len(daily))],
        ["most common start", dtimes[0][0]], ["most common start count", dtimes[0][1]],
        ["second start", dtimes[1][0]], ["second start count", dtimes[1][1]],
        ["pct starting 5 PM or later", pct(dev, len(daily))]])
    F.update({
        "tournament_flag": flag, "previews": P, "preview_buyins": len(buy),
        "preview_min": min(buy), "preview_q1": q1, "preview_median": med, "preview_q3": q3, "preview_max": max(buy),
        "preview_mean": round(statistics.mean(buy), 2), "preview_guaranteed": len(gtd_vals),
        "preview_median_guarantee": statistics.median(gtd_vals) if gtd_vals else None,
        "preview_evening": evening, "preview_daytime": P - evening,
        "preview_top_game": game_types[0][0], "preview_top_game_events": game_types[0][1],
        "daily_rooms": drooms, "daily_listings": len(daily), "daily_overlap": overlap,
        "daily_q1": dq1, "daily_median": dmed, "daily_q3": dq3, "daily_guaranteed_pct": pct(dg, len(daily)),
        "tournament_detail_rooms": sum(1 for r in universe if r.get("has_tournaments") is True
                                       and (r.get("daily_tournaments") or r.get("next_tournament_preview"))),
    })
    return F, T


# ---------------------------------------------------------------- rendering
class Page:
    """Collects Markdown and remembers every value that came from the data."""

    def __init__(self):
        self.lines = []
        self.data_text = []

    def v(self, value):
        """A value computed from the snapshot, as text."""
        text = str(value)
        self.data_text.append(text)
        return text

    def n(self, value):
        return self.v(f"{value:,}" if isinstance(value, int) else value)

    def p(self, n, d):
        return self.v(f"{pct(n, d):.1f}%")

    def pc(self, share):
        return self.v(f"{share:.1f}%")

    def add(self, text=""):
        self.lines.append(text)

    def table(self, head, rows):
        self.add("| " + " | ".join(head) + " |")
        self.add("|" + "---|" * len(head))
        for row in rows:
            self.add("| " + " | ".join(str(c) for c in row) + " |")
        self.add()

    def text(self):
        return "\n".join(self.lines).rstrip("\n") + "\n"


def key_findings(pg, meta, F, T):
    N = F["universe"]
    types = T["venue-types"][1]
    states = T["states"][1]
    top = states[0]
    top_types = {"casino": top[2], "poker_club": top[3], "charity": top[4]}
    lead_type = max(top_types, key=lambda t: top_types[t])
    games = {row[0]: row for row in T["games"][1]}
    hours = {row[0]: row for row in T["hours"][1]}
    start = T["tournament-start-times"][1][0]
    type_parts = [f"{TYPE_PLURAL.get(t, t)} for {pg.n(n)} ({pg.pc(share)})" for t, n, share in types]
    type_parts[0] = type_parts[0][0].upper() + type_parts[0][1:].replace(" for ", " account for ", 1)
    type_text = join_names(type_parts)
    out = [
        f"The Smarter.Poker venue directory held {pg.n(N)} active, non-suppressed US poker room records on "
        f"{pg.v(long_date(meta['data_date']))}, spread across {pg.n(F['states'])} states. {type_text}.",
        f"{pg.v(state_name(top[0]))} has the most records at {pg.n(top[1])} ({pg.pc(top[5])} of the total), and "
        f"{pg.n(top_types[lead_type])} of those are {TYPE_PLURAL.get(lead_type, lead_type)}. The five largest states "
        f"({pg.v(join_names(state_name(r[0]) for r in states[:5]))}) hold {pg.n(F['top5'])} records, or {pg.p(F['top5'], N)}.",
    ]
    if "NLH" in games and "PLO" in games:
        out.append(
            f"No Limit Hold'em is listed by {pg.n(games['NLH'][1])} of the {pg.n(F['games_rooms'])} rooms with a games field "
            f"({pg.pc(games['NLH'][3])}). Pot Limit Omaha is listed by {pg.n(games['PLO'][1])} ({pg.pc(games['PLO'][3])}), and "
            f"{pg.n(F['only_nlh'])} rooms ({pg.p(F['only_nlh'], F['games_rooms'])}) list No Limit Hold'em and nothing else.")
    out.append(
        f"{pg.v('$' + F['top_level'].replace('/', '/$'))} is the most common cash stake: {pg.n(F['top_level_rooms'])} of "
        f"{pg.n(F['stakes_rooms'])} rooms with stakes data ({pg.p(F['top_level_rooms'], F['stakes_rooms'])}) list it for No Limit Hold'em "
        f"or without a game label. In {pg.n(F['max_bb_three_or_less'])} of {pg.n(F['max_bb_rooms'])} rooms "
        f"({pg.p(F['max_bb_three_or_less'], F['max_bb_rooms'])}), the highest No Limit or unlabeled big blind listed is $3 or less.")
    by_type = [f"{pg.n(hours[t][2])} of {pg.n(hours[t][1])} {TYPE_PLURAL[t]} ({pg.pc(hours[t][4])})"
               for t in ("casino", "poker_club") if t in hours]
    out.append(
        f"Of {pg.n(F['hours_rooms'])} rooms with weekday hours, {pg.n(F['hours_247'])} ({pg.p(F['hours_247'], F['hours_rooms'])}) list 24/7 play. "
        f"By venue type, that is {join_names(by_type)}.")
    out.append(
        f"{pg.n(F['tournament_flag'])} rooms ({pg.p(F['tournament_flag'], N)}) are flagged as running tournaments, and {pg.n(F['previews'])} "
        f"carry a next tournament preview. Across those {pg.n(F['previews'])} events the median buy-in is {pg.v(money(F['preview_median']))} "
        f"(quartiles {pg.v(money(F['preview_q1']))} and {pg.v(money(F['preview_q3']))}), {pg.n(F['preview_guaranteed'])} "
        f"({pg.p(F['preview_guaranteed'], F['previews'])}) carry a guarantee, and {pg.v(clock(start[0]))} is the most common start time "
        f"({pg.n(start[1])} events, {pg.pc(start[3])}).")
    return out


def render_edition(meta, F, T, editions):
    pg = Page()
    N = F["universe"]
    title = title_for(meta["data_date"])
    date_text = pg.v(long_date(meta["data_date"]))
    weekday = pg.v(WEEKDAYS[datetime.date.fromisoformat(meta["data_date"]).weekday()])
    data_url = f"{DATA_TREE}/{meta['edition']}"
    depth = meta["page"].count("/")
    up = "../" * depth
    latest_link = os.path.relpath(LATEST_REL, os.path.dirname(meta["page"])).replace(os.sep, "/")

    pg.add(f"# {title}")
    pg.add()
    pg.add(f"[Research]({up}research.md) · [All guides]({up}README.md) · [A–Z feature index]({up}topics.md)")
    pg.add()
    pg.add(f"This is the {pg.v(meta['edition'])} edition of the Smarter.Poker live poker room study, built from a directory snapshot taken on "
           f"{date_text}. This page is permanent and its figures do not change; the [latest edition]({latest_link}) page always "
           f"points to the newest one.")
    pg.add()
    if meta.get("revision_note"):
        pg.add(f"Revision note: {pg.v(meta['revision_note'])}")
        pg.add()
    pg.add("## Key Findings")
    pg.add()
    for item in key_findings(pg, meta, F, T):
        pg.add(f"- {item}")
    pg.add()

    # ---- method
    pg.add("## Method and Coverage")
    pg.add()
    pg.add(f"The source is a snapshot of the public venue directory API at {SOURCE_LABEL}, taken on {date_text}. The snapshot contains "
           f"{pg.n(F['records'])} records. {pg.v(count_word(F['excluded']))} were excluded because they are not marked US, active and not suppressed; "
           f"records without those fields are home game or social pages. The remaining {pg.n(N)} records are the study universe. "
           f"No record IDs repeat.")
    pg.add()
    pg.add("Every figure below states its denominator, which is the number of records with a value in the field used. Field coverage varies widely:")
    pg.add()
    pg.table(["Field", "Records with a value", f"Share of {pg.n(N)}"],
             [[label, pg.n(n), pg.pc(share)] for label, _key, n, _u, share in sorted(T["coverage"][1], key=lambda r: -r[2])])
    conf = F["confidence"]
    pg.add(f"Weekend hours ({pg.n(F['coverage']['hours_weekend'])} records) and table counts ({pg.n(F['coverage']['poker_tables'])} records) "
           f"are not analyzed. The directory marks {pg.n(conf['high'])} records as high scrape confidence, {pg.n(conf['medium'])} as medium and "
           f"{pg.n(conf['unverified'])} as unverified; {pg.n(F['verified_dates'])} records carry a verification date.")
    pg.add()
    pg.add(f"Every table and every number on this page is produced by one [analysis script]({SCRIPT_URL}) from the "
           f"[snapshot and CSV tables]({data_url}) published with this edition. To reproduce it, clone the repository and run "
           f"`python3 scripts/room_study.py build`. The committed snapshot keeps only the fields the analysis reads: no street address, "
           f"phone number, coordinates or web links.")
    pg.add()

    # ---- states
    states = T["states"][1]
    pg.add("## Rooms by Type and State")
    pg.add()
    pg.table(["State", "Rooms", "Casino", "Poker club", "Charity"],
             [[pg.v(r[0]), pg.n(r[1]), pg.n(r[2]), pg.n(r[3]), pg.n(r[4])] for r in states[:10]])
    club_led = [state_name(r[0]) for r in states[:10] if r[3] * 2 > r[1]]
    casino_led = [state_name(r[0]) for r in states[:10] if r[2] * 2 > r[1]]
    casino_only = [f"{state_name(r[0])} ({pg.n(r[1])})" for r in states if r[1] >= 5 and r[2] == r[1]][:6]
    sentence = f"The top ten states hold {pg.n(F['top10'])} records ({pg.p(F['top10'], N)})."
    if club_led:
        sentence += f" Among them, poker clubs make up more than half the records in {pg.v(join_names(club_led))}"
        sentence += f", and casinos more than half in {pg.v(join_names(casino_led))}." if casino_led else "."
    if casino_only:
        sentence += f" States with at least five records that are all casinos: {pg.v(join_names(casino_only))}."
    pg.add(sentence)
    pg.add()
    gaps = []
    if F["absent_states"]:
        gaps.append(f"{pg.v(join_names(state_name(s) for s in F['absent_states']))} have no records in the data.")
    if F["single_states"]:
        gaps.append(f"{pg.v(count_word(len(F['single_states'])))} states "
                    f"({pg.v(join_names(sorted(state_name(s) for s in F['single_states'])))}) have exactly one.")
    pg.add(" ".join(gaps + ["These figures describe the directory only; a missing or thin state is not evidence about how many rooms operate there."]))
    pg.add()

    # ---- games
    G = F["games_rooms"]
    pg.add("## Games Offered")
    pg.add()
    pg.table(["Game", "Rooms", f"Share of {pg.n(G)}"],
             [[GAME_DISPLAY.get(g, g), pg.n(n), pg.pc(share)] for g, n, _d, share in T["games"][1]])
    line = (f"A total of {pg.n(F['multi_game'])} rooms ({pg.p(F['multi_game'], G)}) list two or more poker games. "
            f"{pg.n(F['plo_no_nlh'])} rooms list Pot Limit Omaha without No Limit Hold'em.")
    by_type = {row[0]: row for row in T["games-by-venue-type"][1]}
    if "casino" in by_type and "poker_club" in by_type:
        c, k = by_type["casino"], by_type["poker_club"]
        line += (f" Limit Hold'em is listed by {pg.pc(c[4])} of {pg.n(c[1])} casinos and {pg.pc(k[4])} of {pg.n(k[1])} poker clubs; "
                 f"Pot Limit Omaha by {pg.pc(c[3])} and {pg.pc(k[3])}.")
    pg.add(line)
    pg.add()
    srows = T["games-by-state"][1]
    if len(srows) >= 2:
        pg.add(f"For the {pg.v(count_word(len(srows)).lower())} states with at least 20 rooms carrying a games field:")
        pg.add()
        pg.table(["State", "Rooms", "NLH", "PLO", "Limit Hold'em", "Mixed"],
                 [[pg.v(r[0]), pg.n(r[1])] + [pg.pc(x) for x in r[2:]] for r in srows])
        hi = max(srows, key=lambda r: (r[3], r[0]))
        lo = min(srows, key=lambda r: (r[3], r[0]))
        pg.add(f"{pg.v(state_name(hi[0]))} has the highest PLO share in this group ({pg.pc(hi[3])}) and {pg.v(state_name(lo[0]))} the lowest "
               f"({pg.pc(lo[3])}). With {pg.n(min(r[1] for r in srows))} to {pg.n(max(r[1] for r in srows))} rooms per state, "
               f"a difference of a few rooms moves these shares by several points.")
        pg.add()
    most = [r for r in T["most-games"][1] if r[2] == F["most_games"]]
    pg.add(f"{pg.v(count_word(len(most)))} {'room lists' if len(most) == 1 else 'rooms list'} {pg.n(F['most_games'])} distinct poker game categories, "
           f"the most in the data: {pg.v(join_names(f'{r[0]} ({r[1]})' for r in most[:8]))}.")
    pg.add()

    # ---- stakes
    S = F["stakes_rooms"]
    dollars = lambda lvl: "$" + lvl.replace("/", "/$")
    pg.add("## Cash Stakes")
    pg.add()
    pg.table(["Blind level (NLH or no game label)", "Rooms", f"Share of {pg.n(S)}"],
             [[pg.v(dollars(l)), pg.n(n), pg.pc(share)] for l, n, _d, share in T["stakes-levels"][1][:5]])
    pg.add(f"The stakes field comes in two formats. In {pg.n(F['stakes_bare_rooms'])} of {pg.n(S)} rooms, listings are bare blind levels such as "
           f"\"{pg.v(dollars(F['top_level']))}\" with no game named. In {pg.n(F['stakes_labeled_rooms'])} rooms, at least one listing names the game. "
           f"Bare levels are counted together with explicitly labeled No Limit Hold'em above, so some of them may belong to other games. "
           f"Counting {pg.v(dollars(F['top_level']))} in any game gives {pg.n(F['top_level_any_game'])} rooms ({pg.p(F['top_level_any_game'], S)}).")
    pg.add()
    labels = {"2 or less": "$2 or less", "3": "$3", "4 to 5": "$4 to $5", "6 to 10": "$6 to $10", "over 10": "above $10"}
    parts = [f"{labels[k]} in {pg.n(n)} ({pg.pc(share)})" for k, n, _d, share in T["stakes-highest-nlh"][1]]
    pg.add(f"Across the {pg.n(F['max_bb_rooms'])} rooms with a readable level, the highest No Limit or unlabeled big blind listed is {join_names(parts)}.")
    pg.add()
    pg.add(f"Because most rooms do not label stakes by game, PLO stakes are hard to measure. {pg.n(F['stakes_omaha_rooms'])} rooms list at least one "
           f"explicitly labeled Omaha stake, which is {pg.p(F['stakes_omaha_rooms'], S)} of all {pg.n(S)} rooms with stakes but "
           f"{pg.p(F['stakes_omaha_rooms'], F['stakes_labeled_rooms'])} of the {pg.n(F['stakes_labeled_rooms'])} rooms whose listings name games. "
           f"The games field is a better indicator: {pg.n(F['stakes_plo_in_games_field'])} of the rooms with stakes data list PLO there. "
           f"{pg.v(count_word(F['stakes_unread']))} {'listing' if F['stakes_unread'] == 1 else 'listings'} could not be read as a blind level "
           f"({pg.n(F['stakes_inverted'])} with a small blind above the big blind) and were excluded from the stake counts.")
    pg.add()

    # ---- hours
    H = F["hours_rooms"]
    pg.add("## Hours: 24/7 Rooms")
    pg.add()
    pg.table(["Venue type", "Rooms with hours", "Listed 24/7", "Share"],
             [[TYPE_SINGULAR.get(t, "All" if t == "all" else t), pg.n(n), pg.n(k), pg.pc(share)] for t, n, k, _o, share in T["hours"][1]])
    line = f"{pg.v(join_names(f'{state_name(s)} ({n})' for s, n in F['hours_247_by_state']))} have the most rooms listed as 24/7."
    rep = F["hours_repeated_rooms"]
    if rep * 10 >= H:
        line += (f" One pattern needs care: {pg.n(rep)} records share the identical weekday hours `{pg.v(F['hours_repeated'])}`")
        if F["hours_repeated_weekend_rooms"]:
            line += f", and {pg.n(F['hours_repeated_weekend_rooms'])} of those share the identical weekend hours `{pg.v(F['hours_repeated_weekend'])}`"
        line += (f". Such uniformity suggests a shared default value rather than independently collected hours. Excluding that group, "
                 f"{pg.n(F['hours_247'])} of {pg.n(H - rep)} rooms ({pg.p(F['hours_247'], H - rep)}) list 24/7 play. "
                 f"The true share likely sits between the two figures, and the data cannot say where.")
    pg.add(line)
    pg.add()

    # ---- tournaments
    P = F["previews"]
    pg.add("## Tournaments")
    pg.add()
    pg.add(f"Of {pg.n(N)} rooms, {pg.n(F['tournament_flag'])} ({pg.p(F['tournament_flag'], N)}) are flagged as running tournaments. "
           f"{pg.n(P)} rooms carry a next tournament preview and {pg.n(F['daily_rooms'])} carry daily tournament listings; "
           f"{pg.v('none' if F['daily_overlap'] == 0 else F['daily_overlap'])} have both, and {pg.n(F['tournament_detail_rooms'])} flagged rooms have some tournament detail. "
           f"The preview figures below describe {pg.n(P)} rooms and should not be read as representative of all tournament rooms.")
    pg.add()
    pg.table(["Buy-in band", "Events", f"Share of {pg.n(F['preview_buyins'])}"],
             [[b, pg.n(n), pg.pc(share)] for b, n, _d, share in T["tournament-buyin-bands"][1]])
    line = (f"Preview buy-ins range from {pg.v(money(F['preview_min']))} to {pg.v(money(F['preview_max']))}, with a median of "
            f"{pg.v(money(F['preview_median']))}, a lower quartile of {pg.v(money(F['preview_q1']))}, an upper quartile of "
            f"{pg.v(money(F['preview_q3']))} and a mean of {pg.v(money(F['preview_mean']))}. {pg.n(F['preview_guaranteed'])} events "
            f"({pg.p(F['preview_guaranteed'], P)}) carry a guarantee")
    if F["preview_median_guarantee"] is not None:
        line += f", with a median guarantee of {pg.v(money(F['preview_median_guarantee']))}"
    top_game = pg.v(GAME_DISPLAY.get(GAME_MAP.get(F['preview_top_game'], F['preview_top_game']), F['preview_top_game']))
    if F['preview_top_game_events'] == P:
        line += f". All {pg.n(P)} events are listed as {top_game}."
    else:
        line += f". {pg.n(F['preview_top_game_events'])} of the {pg.n(P)} events are listed as {top_game}."
    pg.add(line)
    pg.add()
    pg.table(["Start time", "Events", f"Share of {pg.n(P)}"],
             [[pg.v(clock(t)), pg.n(n), pg.pc(share)] for t, n, _d, share in T["tournament-start-times"][1][:5]])
    pg.add(f"{pg.n(F['preview_evening'])} events ({pg.p(F['preview_evening'], P)}) begin at 5:00 PM or later and {pg.n(F['preview_daytime'])} before.")
    pg.add()
    day_text = ", ".join(f"{pg.v(d)} {pg.n(n)}" for d, _a, n, _d2, _s in T["tournament-days"][1])
    pg.add(f"The day of week field is not a measure of which days rooms schedule tournaments. The snapshot was taken on a {weekday}, and each "
           f"preview shows the next upcoming event, so the distribution follows distance from the snapshot: {day_text}. "
           f"For the same reason, the preview figures of two editions describe different days and are not a trend.")
    pg.add()
    daily = {row[0]: row[1] for row in T["tournament-daily-listings"][1]}
    pg.add(f"The {pg.n(F['daily_rooms'])} rooms with daily listings carry {pg.n(F['daily_listings'])} events: a median buy-in of "
           f"{pg.v(money(F['daily_median']))} (quartiles {pg.v(money(F['daily_q1']))} and {pg.v(money(F['daily_q3']))}), "
           f"{pg.pc(F['daily_guaranteed_pct'])} with a guarantee, and {pg.v(clock(daily['most common start']))} "
           f"({pg.n(daily['most common start count'])} events) and {pg.v(clock(daily['second start']))} ({pg.n(daily['second start count'])}) "
           f"as the most common starts. These listings do not state a day.")
    pg.add()

    # ---- limitations
    pg.add("## Limitations")
    pg.add()
    pg.add("- The data is one directory snapshot on one date. It covers rooms listed by Smarter.Poker, not every poker room in the country, "
           "and it contains no information on legality, revenue, traffic or player counts.")
    pg.add(f"- {pg.n(conf['unverified'])} of {pg.n(N)} records ({pg.p(conf['unverified'], N)}) are marked unverified by the directory's own scrape confidence field.")
    pg.add("- Games and stakes are listed offerings, not games running on a given day. Most stake listings carry no game label.")
    hours_line = f"- Hours are missing for {pg.n(F['hours_missing'])} rooms"
    if rep * 10 >= H:
        hours_line += f", and {pg.n(rep)} hours records share an identical pattern that may be a default value"
    pg.add(hours_line + ".")
    pg.add(f"- Tournament detail covers {pg.n(F['tournament_detail_rooms'])} of {pg.n(F['tournament_flag'])} flagged rooms, split between two fields "
           f"that describe different things; the preview covers {pg.n(P)} rooms, and its day of week reflects the snapshot date.")
    pg.add(f"- Table counts ({pg.n(F['coverage']['poker_tables'])} records) and weekend hours ({pg.n(F['coverage']['hours_weekend'])} records) were too sparse to analyze.")
    pg.add("- Editions are separate snapshots of a directory that also changes as records are added, merged and corrected. A difference between "
           "two editions is not, by itself, evidence that rooms opened or closed.")
    pg.add()

    # ---- editions and citation
    pg.add("## Editions")
    pg.add()
    pg.add(f"The study is repeated each quarter. Each edition keeps its own page, snapshot and tables. See the [latest edition]({latest_link}) "
           f"for the full list.")
    pg.add()
    pg.add("## How to Cite This Study")
    pg.add()
    year = pg.v(meta["data_date"][:4])
    pg.add(f"Smarter.Poker ({year}). {title}. Edition {pg.v(meta['edition'])}, data as of {date_text}. {pg.v(route_for(meta['page']))}")
    pg.add()
    pg.add("Cite this page when you quote a figure, because it does not change. Use the latest edition page only to point readers to the newest release.")
    return pg


def render_latest(editions, built):
    """The stable page: newest edition's headline figures and the list of editions."""
    latest = editions[-1]
    F, T = built[latest["edition"]]
    pg = Page()
    link = lambda e: os.path.relpath(e["page"], os.path.dirname(LATEST_REL)).replace(os.sep, "/")
    pg.add("# Live Poker Rooms in the United States: Latest Data Study")
    pg.add()
    pg.add("[Research](../research.md) · [All guides](../README.md) · [A–Z feature index](../topics.md)")
    pg.add()
    pg.add(f"The newest edition of the Smarter.Poker live poker room study is {pg.v(latest['edition'])}, with data as of "
           f"{pg.v(long_date(latest['data_date']))}: [{pg.v(title_for(latest['data_date']))}]({pg.v(link(latest))}). "
           f"This page always shows the newest edition's headline figures; each edition keeps its own permanent page.")
    pg.add()
    pg.add(f"## Key Findings, {pg.v(latest['edition'])}")
    pg.add()
    for item in key_findings(pg, latest, F, T):
        pg.add(f"- {item}")
    pg.add()
    pg.add("## All Editions")
    pg.add()
    pg.table(["Edition", "Data date", "Rooms", "States", "Study"],
             [[pg.v(e["edition"]), pg.v(long_date(e["data_date"])), pg.n(built[e["edition"]][0]["universe"]),
               pg.n(built[e["edition"]][0]["states"]), f"[{pg.v(title_for(e['data_date']))}]({pg.v(link(e))})"]
              for e in reversed(editions)])
    pg.add("## Methodology")
    pg.add()
    pg.add(f"Each edition is one snapshot of the public venue directory API at {SOURCE_LABEL}. Records marked US, active and not suppressed "
           f"form the study universe. Every figure states its denominator, which is the number of records with a value in the field used. "
           f"One [analysis script]({SCRIPT_URL}) produces every table and every number on the study pages from the "
           f"[committed snapshots and CSV tables]({DATA_TREE}); nothing is typed in by hand, and a check fails if a page differs from the "
           f"script's output. A new edition is prepared each quarter and reviewed before it is published.")
    pg.add()
    pg.add("## Limitations")
    pg.add()
    pg.add("- The directory covers rooms listed by Smarter.Poker, not every poker room in the country, and many records are marked unverified.")
    pg.add("- Games, stakes and hours are listed offerings, not what ran on a given day.")
    pg.add("- Tournament previews show each room's next event, so they depend on the day of the snapshot.")
    pg.add("- A difference between two editions can come from directory maintenance and is not, by itself, evidence that rooms opened or closed.")
    pg.add()
    pg.add("## How to Cite")
    pg.add()
    pg.add(f"To quote a figure, cite the dated edition, which never changes: Smarter.Poker ({pg.v(latest['data_date'][:4])}). "
           f"{pg.v(title_for(latest['data_date']))}. Edition {pg.v(latest['edition'])}, data as of {pg.v(long_date(latest['data_date']))}. "
           f"{pg.v(route_for(latest['page']))}")
    pg.add()
    pg.add(f"To point readers to the newest release, link this page: {SITE}/{LATEST_REL[:-3]}")
    return pg


# Numbers that are part of the method or the wording, not results. Anything
# else on a page must have come from the snapshot through Page.v().
STATIC_NUMBERS = {
    "24", "7",          # "24/7"
    "20",               # states need at least 20 rooms with a games field
    "2", "3", "4", "5", "6", "10",   # highest big blind bands
    "50", "99", "100", "199", "200", "299", "300",   # buy-in bands
    "00",               # "5:00 PM"
}


def unsourced_numbers(pg):
    """Numbers in the rendered page that did not come from the data or the method."""
    text = pg.text()
    known = set(STATIC_NUMBERS)
    for piece in pg.data_text:
        known.update(re.findall(r"\d+(?:\.\d+)?", piece.replace(",", "")))
    body = re.sub(r"\]\([^)]*\)", "]", text)          # link targets are addresses, not figures
    found = re.findall(r"\d[\d,]*(?:\.\d+)?", body)
    return sorted({n for n in found if n.replace(",", "").rstrip(".") not in known and n.rstrip(",.").replace(",", "") not in known})


# ---------------------------------------------------------------- build / check
def load_editions():
    with open(EDITIONS_FILE, encoding="utf-8") as f:
        return json.load(f)["editions"]


def load_snapshot(edition):
    with open(os.path.join(DATA, edition, "venues.json"), encoding="utf-8") as f:
        return json.load(f)


def expected_files(editions=None, snapshots=None):
    """Every generated file as {path relative to guides/: text}."""
    editions = editions if editions is not None else load_editions()
    out, built, problems = {}, {}, []
    for meta in editions:
        snap = (snapshots or {}).get(meta["edition"]) or load_snapshot(meta["edition"])
        if snap.get("data_date") != meta["data_date"]:
            raise StudyError(f"{meta['edition']}: editions.json says {meta['data_date']} but the snapshot says {snap.get('data_date')}")
        F, T = analyze(snap)
        built[meta["edition"]] = (F, T)
        base = f"{DATA_REL}/{meta['edition']}"
        for name, (header, rows) in T.items():
            out[f"{base}/{name}.csv"] = csv_text(header, rows)
        out[f"{base}/figures.json"] = json.dumps(F, indent=1, sort_keys=True) + "\n"
        page = render_edition(meta, F, T, editions)
        out[meta["page"]] = page.text()
        problems += [f"{meta['page']}: number {n} is not computed from the snapshot" for n in unsourced_numbers(page)]
    latest = render_latest(editions, built)
    out[LATEST_REL] = latest.text()
    problems += [f"{LATEST_REL}: number {n} is not computed from the snapshot" for n in unsourced_numbers(latest)]
    return out, built, problems


def cmd_build(_args):
    files, _built, problems = expected_files()
    if problems:
        raise StudyError("\n".join(problems))
    for rel, text in files.items():
        path = os.path.join(GUIDES, *rel.split("/"))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(text)
    print(f"wrote {len(files)} files for {len(load_editions())} edition(s)")


def find_problems():
    files, _built, problems = expected_files()
    for rel, text in sorted(files.items()):
        path = os.path.join(GUIDES, *rel.split("/"))
        if not os.path.exists(path):
            problems.append(f"{rel}: missing; run python3 scripts/room_study.py build")
            continue
        with open(path, encoding="utf-8", newline="") as f:
            if f.read() != text:
                problems.append(f"{rel}: differs from the script's output; run python3 scripts/room_study.py build")
    editions = load_editions()
    ids = [e["edition"] for e in editions]
    if len(set(ids)) != len(ids) or len({e["page"] for e in editions}) != len(ids):
        problems.append("editions.json: an edition id or page repeats")
    if [e["data_date"] for e in editions] != sorted(e["data_date"] for e in editions):
        problems.append("editions.json: editions are not in date order")
    # Nothing generated may be left behind in an edition folder.
    for meta in editions:
        folder = os.path.join(DATA, meta["edition"])
        for name in sorted(os.listdir(folder)):
            rel = f"{DATA_REL}/{meta['edition']}/{name}"
            if name != "venues.json" and rel not in files:
                problems.append(f"{rel}: not produced by the script")
        for record in load_snapshot(meta["edition"])["data"]:
            extra = set(record) - set(KEPT_FIELDS)
            if extra:
                problems.append(f"{meta['edition']}/venues.json: holds fields the study does not keep: {sorted(extra)}")
                break
    return problems


def cmd_check(_args):
    problems = find_problems()
    if problems:
        print("\n".join(problems))
        sys.exit(1)
    print(f"room study ok: {len(load_editions())} edition(s) match the script's output")


def write_output(pairs):
    path = os.environ.get("GITHUB_OUTPUT")
    if path:
        with open(path, "a", encoding="utf-8") as f:
            for k, v in pairs.items():
                f.write(f"{k}={v}\n")
    for k, v in pairs.items():
        print(f"{k}={v}")


def cmd_new_edition(args):
    """Fetch the directory, apply the release guards and add this quarter's edition."""
    today = args.date or datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    edition = edition_for(today) + ("-rehearsal" if args.rehearsal else "")
    editions = load_editions()
    if any(e["edition"] == edition for e in editions):
        write_output({"created": "false", "edition": edition,
                      "reason": f"edition {edition} is already published and editions are permanent"})
        return
    records = fetch_snapshot(args.source or os.environ.get("ROOM_STUDY_SOURCE_URL") or SOURCE_URL)
    if args.simulate_row_drop:
        keep = int(len(records) * 0.8)
        print(f"SIMULATION: keeping {keep} of {len(records)} records to rehearse the row-count guard")
        records = records[:keep]
    snapshot = make_snapshot(records, today, datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
    universe = len(select_universe(snapshot["data"]))
    previous = [e for e in editions if not e["edition"].endswith("-rehearsal")]
    last = previous[-1] if previous else None
    if last:
        check_row_count(len(select_universe(load_snapshot(last["edition"])["data"])), universe)
    meta = {"edition": edition, "data_date": today, "page": page_for(edition)}
    files, _built, problems = expected_files(editions + [meta], {edition: snapshot})
    if problems:
        raise StudyError("\n".join(problems))
    folder = os.path.join(DATA, edition)
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "venues.json"), "w", encoding="utf-8", newline="") as f:
        f.write(snapshot_text(snapshot))
    with open(EDITIONS_FILE, encoding="utf-8") as f:
        doc = json.load(f)
    doc["editions"].append(meta)
    with open(EDITIONS_FILE, "w", encoding="utf-8", newline="") as f:
        f.write(json.dumps(doc, indent=1) + "\n")
    cmd_build(args)
    write_output({"created": "true", "edition": edition, "page": meta["page"], "rooms": universe,
                  "previous_rooms": len(select_universe(load_snapshot(last["edition"])["data"])) if last else 0,
                  "data_date": today})


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("build", help="regenerate every table, figure file and page from the committed snapshots").set_defaults(run=cmd_build)
    sub.add_parser("check", help="fail if a committed file differs from the script's output").set_defaults(run=cmd_check)
    new = sub.add_parser("new-edition", help="fetch the public directory and add this quarter's edition")
    new.add_argument("--date", help="data date as YYYY-MM-DD (default: today, UTC)")
    new.add_argument("--source", help="directory URL (default: the public venue API)")
    new.add_argument("--rehearsal", action="store_true", help="name the edition <quarter>-rehearsal; never merge the result")
    new.add_argument("--simulate-row-drop", action="store_true", help="drop a fifth of the rows to rehearse the guard")
    new.set_defaults(run=cmd_new_edition)
    args = parser.parse_args(argv)
    try:
        args.run(args)
    except StudyError as err:
        print(f"{type(err).__name__}: {err}", file=sys.stderr)
        path = os.environ.get("GITHUB_OUTPUT")
        if path:
            with open(path, "a", encoding="utf-8") as f:
                f.write(f"failure_kind={type(err).__name__}\n")
                f.write("failure_reason<<ROOM_STUDY_EOF\n" + str(err) + "\nROOM_STUDY_EOF\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
