"""Live poker rooms data study, December 2026.

Reads the 2026-12-17 snapshot of the Smarter.Poker public venue directory and
writes every figure used in the article to stdout and to one CSV per table.
Usage: python3 -I analyze.py [path-to-snapshot]
"""
import csv
import json
import os
import re
import statistics
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "venues-2026-12-17.json")
PREFIX = os.path.join(HERE, "live-poker-rooms-2026")

US_STATES = (
    "AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE "
    "NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY"
).split()


def pct(n, d):
    return round(100.0 * n / d, 1) if d else 0.0


def write_csv(name, header, rows):
    path = f"{PREFIX}-{name}.csv"
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    print(f"\n== {name} ({path}) ==")
    print(" | ".join(header))
    for r in rows:
        print(" | ".join(str(x) for x in r))


def present(v):
    return v not in (None, "", [], {})


# ---------------------------------------------------------------- load
raw = json.load(open(SRC))
records = raw["data"]
universe = [
    r for r in records
    if r.get("country") == "US" and r.get("is_active") is True and r.get("is_suppressed") is False
]
N = len(universe)
print(f"Records in snapshot: {len(records)}")
print(f"Excluded (no country/active/suppressed fields, social or home-game pages): {len(records) - N}")
print(f"Study universe (US, active, not suppressed): {N}")
assert len({r['id'] for r in universe}) == N, "duplicate ids"

# ---------------------------------------------------------------- coverage
cov_fields = [
    ("venue_type", "Venue type"), ("state", "State"), ("games_offered", "Games offered"),
    ("stakes_cash", "Cash stakes"), ("hours_weekday", "Weekday hours"),
    ("hours_weekend", "Weekend hours"), ("has_tournaments", "Tournament flag (true)"),
    ("next_tournament_preview", "Next tournament preview"),
    ("daily_tournaments", "Daily tournament listings"), ("poker_tables", "Table count"),
]
rows = []
for key, label in cov_fields:
    if key == "has_tournaments":
        n = sum(1 for r in universe if r.get(key) is True)
    else:
        n = sum(1 for r in universe if present(r.get(key)))
    rows.append([label, key, n, N, pct(n, N)])
write_csv("coverage", ["field", "source_key", "records_with_value", "universe", "pct"], rows)
conf = Counter(r.get("scrape_confidence") for r in universe)
verified = sum(1 for r in universe if r.get("last_verified_at"))
print(f"scrape_confidence: {dict(conf)}; last_verified_at present: {verified}")

# ---------------------------------------------------------------- venue types and states
types = Counter(r["venue_type"] for r in universe)
write_csv("venue-types", ["venue_type", "rooms", "pct_of_universe"],
          [[t, n, pct(n, N)] for t, n in types.most_common()])

by_state = defaultdict(Counter)
for r in universe:
    by_state[r["state"]][r["venue_type"]] += 1
state_rows = sorted(
    ([s, sum(c.values()), c["casino"], c["poker_club"], c["charity"], pct(sum(c.values()), N)]
     for s, c in by_state.items()), key=lambda x: (-x[1], x[0]))
write_csv("states", ["state", "rooms", "casino", "poker_club", "charity", "pct_of_universe"], state_rows)
top5 = sum(r[1] for r in state_rows[:5])
top10 = sum(r[1] for r in state_rows[:10])
print(f"States represented: {len(state_rows)}; top 5 states hold {top5} ({pct(top5, N)}%); "
      f"top 10 hold {top10} ({pct(top10, N)}%)")
single = [r[0] for r in state_rows if r[1] == 1]
print(f"States with exactly one record: {len(single)} {single}")
missing = [s for s in US_STATES if s not in by_state]
write_csv("states-absent", ["state_or_dc_absent_from_data"], [[s] for s in missing])
print(f"States/DC with zero records: {len(missing)}")

# ---------------------------------------------------------------- games offered
GAME_MAP = {"NLH": "NLH", "NLHE": "NLH", "PLO": "PLO", "Limit HE": "Limit Hold'em",
            "Limit Omaha": "Limit Omaha", "Mixed": "Mixed games", "Big O": "Big O",
            "7-Stud": "Seven Card Stud", "Limit": "Limit (game unstated)"}
games_rooms = [r for r in universe if r.get("games_offered")]
G = len(games_rooms)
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
print(f"\nRooms with games_offered: {G}; non-poker or non-game labels ignored: {dict(unmapped)}")
gc = Counter(g for s in room_games.values() for g in s)
write_csv("games", ["game", "rooms_offering", "rooms_with_games_field", "pct"],
          [[g, n, G, pct(n, G)] for g, n in gc.most_common()])
only_nlh = sum(1 for s in room_games.values() if s == {"NLH"})
multi = sum(1 for s in room_games.values() if len(s) >= 2)
print(f"Rooms listing NLH only: {only_nlh} ({pct(only_nlh, G)}%); two or more poker games: {multi} ({pct(multi, G)}%)")
plo_no_nlh = sum(1 for s in room_games.values() if "PLO" in s and "NLH" not in s)
print(f"Rooms listing PLO but not NLH: {plo_no_nlh}")
gtype = defaultdict(Counter)
gtype_n = Counter()
for r in games_rooms:
    gtype_n[r["venue_type"]] += 1
    for g in room_games[r["id"]]:
        gtype[r["venue_type"]][g] += 1
write_csv("games-by-venue-type", ["venue_type", "rooms_with_games_field", "pct_nlh", "pct_plo",
                                  "pct_limit_holdem", "pct_mixed"],
          [[t, gtype_n[t], pct(gtype[t]["NLH"], gtype_n[t]), pct(gtype[t]["PLO"], gtype_n[t]),
            pct(gtype[t]["Limit Hold'em"], gtype_n[t]), pct(gtype[t]["Mixed games"], gtype_n[t])]
           for t, _ in gtype_n.most_common()])
state_g = defaultdict(list)
for r in games_rooms:
    state_g[r["state"]].append(room_games[r["id"]])
srows = []
for s, lst in sorted(state_g.items(), key=lambda x: (-len(x[1]), x[0])):
    n = len(lst)
    if n < 20:
        continue
    c = Counter(g for x in lst for g in x)
    srows.append([s, n, pct(c["NLH"], n), pct(c["PLO"], n), pct(c["Limit Hold'em"], n),
                  pct(c["Mixed games"], n)])
write_csv("games-by-state", ["state", "rooms_with_games_field", "pct_nlh", "pct_plo",
                             "pct_limit_holdem", "pct_mixed"], srows)
dist = sorted(((len(s), r["name"], r["state"]) for r in games_rooms for s in [room_games[r["id"]]]),
              key=lambda x: (-x[0], x[1]))
maxg = dist[0][0]
top_rooms = [d for d in dist if d[0] >= maxg - 1]
write_csv("most-games", ["room", "state", "distinct_poker_game_categories"],
          [[n, s, k] for k, n, s in top_rooms])

# ---------------------------------------------------------------- cash stakes
STAKE_RE = re.compile(r"\$?(\d+)\s*/\s*\$?(\d+)(?:\s*/\s*\$?(\d+))?")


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
listings = 0
labeled_rooms = 0
level_rooms = Counter()           # NLH or unlabeled blind levels, counted once per room
rooms_12 = rooms_12_any = rooms_13 = rooms_25 = rooms_omaha_stake = rooms_limit_stake = 0
unparsed = []
max_bb = []
for r in stake_rooms:
    levels = set()
    any12 = False
    games_here = set()
    bbs = []
    for x in r["stakes_cash"]:
        listings += 1
        g = stake_game(x)
        games_here.add(g)
        m = STAKE_RE.search(x)
        if not m:
            unparsed.append(x)          # game is known, blind level is not
            continue
        a, b = int(m.group(1)), int(m.group(2))
        if a > b:
            unparsed.append(x)          # small blind above big blind: not a valid level
            continue
        lvl = f"{a}/{b}" + (f"/{m.group(3)}" if m.group(3) else "")
        if (a, b) == (1, 2):
            any12 = True
        if g in ("NLH", "Unlabeled"):
            levels.add(lvl)
            bbs.append(int(m.group(3) or b))
    if games_here - {"Unlabeled"}:
        labeled_rooms += 1
    level_rooms.update(levels)
    rooms_12 += "1/2" in levels
    rooms_12_any += any12
    rooms_13 += "1/3" in levels
    rooms_25 += "2/5" in levels
    rooms_omaha_stake += "Omaha" in games_here
    rooms_limit_stake += bool(games_here & {"Limit", "Stud", "Mixed"})
    if bbs:
        max_bb.append(max(bbs))
print(f"\nRooms with stakes_cash: {S}; stake listings: {listings}; unparsed: {unparsed}")
print(f"Rooms whose stake listings name the game: {labeled_rooms}; listings with no game label in the "
      f"remaining {S - labeled_rooms} rooms")
write_csv("stakes-levels", ["blind_level_nlh_or_unlabeled", "rooms_listing", "rooms_with_stakes_field", "pct"],
          [[l, n, S, pct(n, S)] for l, n in level_rooms.most_common(10)])
summary = [
    ["1/2 listed as NLH or unlabeled", rooms_12, S, pct(rooms_12, S)],
    ["1/2 listed in any game", rooms_12_any, S, pct(rooms_12_any, S)],
    ["1/3 listed as NLH or unlabeled", rooms_13, S, pct(rooms_13, S)],
    ["2/5 listed as NLH or unlabeled", rooms_25, S, pct(rooms_25, S)],
    ["At least one Omaha stake explicitly labeled", rooms_omaha_stake, S, pct(rooms_omaha_stake, S)],
    ["At least one limit, stud or mixed stake labeled", rooms_limit_stake, S, pct(rooms_limit_stake, S)],
    ["Omaha stake labeled (rooms whose listings name games)", rooms_omaha_stake, labeled_rooms,
     pct(rooms_omaha_stake, labeled_rooms)],
]
write_csv("stakes-summary", ["measure", "rooms", "denominator", "pct"], summary)
mb = Counter("2 or less" if b <= 2 else "3" if b == 3 else "4 to 5" if b <= 5 else
             "6 to 10" if b <= 10 else "over 10" for b in max_bb)
order = ["2 or less", "3", "4 to 5", "6 to 10", "over 10"]
write_csv("stakes-highest-nlh", ["highest_big_blind_listed_nlh_or_unlabeled", "rooms", "denominator", "pct"],
          [[k, mb[k], len(max_bb), pct(mb[k], len(max_bb))] for k in order if mb[k]])
plo_games = sum(1 for r in stake_rooms if "PLO" in room_games.get(r["id"], set()))
both = sum(1 for r in universe if r.get("stakes_cash") and r.get("games_offered"))
print(f"Rooms with both stakes and games fields: {both}; of stake rooms, games field lists PLO: {plo_games}")

# ---------------------------------------------------------------- hours
hrs = [r for r in universe if r.get("hours_weekday")]
H = len(hrs)


def is_247(h):
    h = (h or "").strip().lower()
    return h in ("24/7", "mo-su 00:00-24:00")


h247 = [r for r in hrs if is_247(r["hours_weekday"])]
templ = sum(1 for r in hrs if r["hours_weekday"] == "10:00am - 2:00am")
templ_we = sum(1 for r in hrs if r["hours_weekday"] == "10:00am - 2:00am"
               and r.get("hours_weekend") == "10:00am - 4:00am")
rows = []
for t in ["casino", "poker_club", "charity"]:
    sub = [r for r in hrs if r["venue_type"] == t]
    k = sum(1 for r in sub if is_247(r["hours_weekday"]))
    rows.append([t, len(sub), k, len(sub) - k, pct(k, len(sub))])
rows.append(["all", H, len(h247), H - len(h247), pct(len(h247), H)])
write_csv("hours", ["venue_type", "rooms_with_hours", "listed_24_7", "listed_other_hours", "pct_24_7"], rows)
print(f"Identical weekday hours '10:00am - 2:00am': {templ}; of those with weekend '10:00am - 4:00am': {templ_we}")
non_templ = H - templ
print(f"24/7 share excluding that repeated pattern: {len(h247)}/{non_templ} = {pct(len(h247), non_templ)}%")
st247 = Counter(r["state"] for r in h247)
print(f"24/7 rooms by state (top): {st247.most_common(6)}")

# ---------------------------------------------------------------- tournaments
flag = sum(1 for r in universe if r.get("has_tournaments") is True)
prev = [r["next_tournament_preview"] for r in universe if r.get("next_tournament_preview")]
P = len(prev)
print(f"\nhas_tournaments true: {flag}/{N} ({pct(flag, N)}%); next_tournament_preview: {P} "
      f"({pct(P, flag)}% of flagged rooms)")
buy = sorted(p["buy_in"] for p in prev if isinstance(p.get("buy_in"), (int, float)))
q1, med, q3 = statistics.quantiles(buy, n=4, method="inclusive")
gtd = [p for p in prev if p.get("guaranteed")]
gtd_vals = sorted(p["guaranteed"] for p in gtd)
rows = [["records with buy-in", len(buy)], ["minimum", min(buy)], ["lower quartile", q1],
        ["median", med], ["upper quartile", q3], ["maximum", max(buy)],
        ["mean", round(statistics.mean(buy), 1)],
        ["previews with a guarantee", len(gtd)], ["pct with guarantee", pct(len(gtd), P)],
        ["median guarantee", statistics.median(gtd_vals)]]
write_csv("tournament-buyins", ["measure", "value"], rows)
bands = [("under $50", 0, 49), ("$50 to $99", 50, 99), ("$100 to $199", 100, 199),
         ("$200 to $299", 200, 299), ("$300 or more", 300, 10 ** 9)]
write_csv("tournament-buyin-bands", ["band", "previews", "denominator", "pct"],
          [[b, sum(lo <= x <= hi for x in buy), len(buy), pct(sum(lo <= x <= hi for x in buy), len(buy))]
           for b, lo, hi in bands])
times = Counter(p["start_time"] for p in prev)
write_csv("tournament-start-times", ["start_time", "previews", "denominator", "pct"],
          [[t, n, P, pct(n, P)] for t, n in times.most_common(6)])


def hour_of(t):
    m = re.match(r"(\d+):(\d+)\s*([AP]M)", t.strip().upper())
    h = int(m.group(1)) % 12 + (12 if m.group(3) == "PM" else 0)
    return h


ev = sum(1 for p in prev if hour_of(p["start_time"]) >= 17)
day = sum(1 for p in prev if hour_of(p["start_time"]) < 17)
print(f"Preview start at or after 5 PM: {ev}/{P} ({pct(ev, P)}%); before 5 PM: {day}")
days = Counter(p["day"] for p in prev)
away = Counter(p["days_away"] for p in prev)
dorder = ["Friday", "Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday"]
write_csv("tournament-days", ["day_of_next_tournament", "days_after_snapshot", "previews", "denominator", "pct"],
          [[d, i + 1, days[d], P, pct(days[d], P)] for i, d in enumerate(dorder) if days[d]])
print(f"days_away distribution: {sorted(away.items())}")
print(f"Preview game types: {dict(Counter(p['game_type'] for p in prev))}")
print(f"Preview rooms by state: {Counter(r['state'] for r in universe if r.get('next_tournament_preview')).most_common(5)}")

daily = [x for r in universe for x in (r.get("daily_tournaments") or [])]
drooms = sum(1 for r in universe if r.get("daily_tournaments"))
overlap = sum(1 for r in universe if r.get("daily_tournaments") and r.get("next_tournament_preview"))
dbuy = sorted(x["buy_in"] for x in daily if isinstance(x.get("buy_in"), (int, float)))
dq1, dmed, dq3 = statistics.quantiles(dbuy, n=4, method="inclusive")
dg = sum(1 for x in daily if x.get("guaranteed"))
dtimes = Counter(x["start_time"] for x in daily)
dev = sum(1 for x in daily if hour_of(x["start_time"]) >= 17)
write_csv("tournament-daily-listings", ["measure", "value"], [
    ["rooms with daily listings", drooms], ["overlap with preview rooms", overlap],
    ["listings", len(daily)], ["lower quartile buy-in", dq1], ["median buy-in", dmed],
    ["upper quartile buy-in", dq3], ["listings with guarantee", dg], ["pct with guarantee", pct(dg, len(daily))],
    ["most common start", dtimes.most_common(1)[0][0]], ["most common start count", dtimes.most_common(1)[0][1]],
    ["second start", dtimes.most_common(2)[1][0]], ["second start count", dtimes.most_common(2)[1][1]],
    ["pct starting 5 PM or later", pct(dev, len(daily))]])
any_detail = sum(1 for r in universe if r.get("daily_tournaments") or r.get("next_tournament_preview"))
print(f"Rooms with any tournament detail (preview or daily list): {any_detail}/{flag} flagged")
low = mb["2 or less"] + mb["3"]
print(f"\nHighest NLH/unlabeled big blind $3 or less: {low}/{len(max_bb)} ({pct(low, len(max_bb))}%)")
bare = sum(1 for r in stake_rooms if all(not any(c.isalpha() for c in x) for x in r["stakes_cash"]))
print(f"Rooms whose stake listings are bare blind levels only: {bare}/{S}")
print(f"Unverified scrape confidence: {conf['unverified']}/{N} ({pct(conf['unverified'], N)}%)")
print(f"Rooms missing weekday hours: {N - H}")
