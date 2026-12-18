# Live Poker Rooms in the United States: December 2026 Data Study

[Research](../research.md) · [All guides](../README.md) · [A–Z feature index](../topics.md)

This is the 2026-Q4 edition of the Smarter.Poker live poker room study, built from a directory snapshot taken on December 18, 2026. This page is permanent and its figures do not change; the [latest edition](live-poker-rooms.md) page always points to the newest one.

Revision note: First published December 17, 2026 from a snapshot taken that day, which was not archived. On December 18, 2026 the study was rebuilt from a snapshot that is now published with it, so every figure can be reproduced. The room, state, games, stakes and hours figures did not change. The tournament preview and daily listing figures did, because those fields describe each room's next events relative to the day of the snapshot.

## Key Findings

- The Smarter.Poker venue directory held 524 active, non-suppressed US poker room records on December 18, 2026, spread across 42 states. Casinos account for 263 (50.2%), poker clubs for 238 (45.4%) and charity rooms for 23 (4.4%).
- Texas has the most records at 92 (17.6% of the total), and 88 of those are poker clubs. The five largest states (Texas, California, Washington, Nevada and Florida) hold 264 records, or 50.4%.
- No Limit Hold'em is listed by 420 of the 494 rooms with a games field (85.0%). Pot Limit Omaha is listed by 175 (35.4%), and 266 rooms (53.8%) list No Limit Hold'em and nothing else.
- $1/$2 is the most common cash stake: 407 of 475 rooms with stakes data (85.7%) list it for No Limit Hold'em or without a game label. In 312 of 458 rooms (68.1%), the highest No Limit or unlabeled big blind listed is $3 or less.
- Of 353 rooms with weekday hours, 181 (51.3%) list 24/7 play. By venue type, that is 151 of 170 casinos (88.8%) and 30 of 181 poker clubs (16.6%).
- 389 rooms (74.2%) are flagged as running tournaments, and 93 carry a next tournament preview. Across those 93 events the median buy-in is $80 (quartiles $40 and $130), 7 (7.5%) carry a guarantee, and 7:00 PM is the most common start time (14 events, 15.1%).

## Method and Coverage

The source is a snapshot of the public venue directory API at smarter.poker/api/poker/venues, taken on December 18, 2026. The snapshot contains 529 records. Five were excluded because they are not marked US, active and not suppressed; records without those fields are home game or social pages. The remaining 524 records are the study universe. No record IDs repeat.

Every figure below states its denominator, which is the number of records with a value in the field used. Field coverage varies widely:

| Field | Records with a value | Share of 524 |
|---|---|---|
| Venue type | 524 | 100.0% |
| State | 524 | 100.0% |
| Games offered | 494 | 94.3% |
| Cash stakes | 475 | 90.6% |
| Tournament flag set to true | 389 | 74.2% |
| Weekday hours | 353 | 67.4% |
| Daily tournament listings | 204 | 38.9% |
| Weekend hours | 122 | 23.3% |
| Table count | 109 | 20.8% |
| Next tournament preview | 93 | 17.7% |

Weekend hours (122 records) and table counts (109 records) are not analyzed. The directory marks 169 records as high scrape confidence, 10 as medium and 345 as unverified; 149 records carry a verification date.

Every table and every number on this page is produced by one [analysis script](https://github.com/Smarter-Poker/Smarter-Poker/blob/main/scripts/room_study.py) from the [snapshot and CSV tables](https://github.com/Smarter-Poker/Smarter-Poker/tree/main/guides/research/live-poker-rooms-data/2026-Q4) published with this edition. To reproduce it, clone the repository and run `python3 scripts/room_study.py build`. The committed snapshot keeps only the fields the analysis reads: no street address, phone number, coordinates or web links.

## Rooms by Type and State

| State | Rooms | Casino | Poker club | Charity |
|---|---|---|---|---|
| TX | 92 | 4 | 88 | 0 |
| CA | 66 | 46 | 20 | 0 |
| WA | 39 | 18 | 21 | 0 |
| NV | 36 | 28 | 8 | 0 |
| FL | 31 | 13 | 17 | 1 |
| MI | 27 | 18 | 6 | 3 |
| MT | 26 | 3 | 23 | 0 |
| OR | 22 | 7 | 15 | 0 |
| OH | 15 | 5 | 6 | 4 |
| IL | 12 | 5 | 3 | 4 |

The top ten states hold 366 records (69.8%). Among them, poker clubs make up more than half the records in Texas, Washington, Florida, Montana and Oregon, and casinos more than half in California, Nevada and Michigan. States with at least five records that are all casinos: Pennsylvania (11), Oklahoma (10), Mississippi (8), New York (6), Iowa (5) and Wisconsin (5).

Alabama, Alaska, the District of Columbia, Hawaii, Idaho, South Carolina, Tennessee, Utah and Vermont have no records in the data. Six states (Arkansas, Georgia, Maine, Nebraska, Rhode Island and Wyoming) have exactly one. These figures describe the directory only; a missing or thin state is not evidence about how many rooms operate there.

## Games Offered

| Game | Rooms | Share of 494 |
|---|---|---|
| No Limit Hold'em | 420 | 85.0% |
| Pot Limit Omaha | 175 | 35.4% |
| Limit Hold'em | 76 | 15.4% |
| Limit Omaha | 39 | 7.9% |
| Mixed games | 38 | 7.7% |
| Big O | 9 | 1.8% |
| Seven Card Stud | 6 | 1.2% |
| Limit (game unstated) | 1 | 0.2% |

A total of 161 rooms (32.6%) list two or more poker games. 57 rooms list Pot Limit Omaha without No Limit Hold'em. Limit Hold'em is listed by 21.4% of 248 casinos and 10.3% of 223 poker clubs; Pot Limit Omaha by 34.3% and 37.2%.

For the eight states with at least 20 rooms carrying a games field:

| State | Rooms | NLH | PLO | Limit Hold'em | Mixed |
|---|---|---|---|---|---|
| TX | 87 | 89.7% | 40.2% | 1.1% | 8.0% |
| CA | 64 | 76.6% | 39.1% | 14.1% | 4.7% |
| WA | 35 | 94.3% | 5.7% | 2.9% | 0.0% |
| NV | 31 | 100.0% | 19.4% | 32.3% | 9.7% |
| FL | 29 | 75.9% | 51.7% | 10.3% | 10.3% |
| MI | 27 | 66.7% | 44.4% | 11.1% | 7.4% |
| MT | 24 | 66.7% | 8.3% | 41.7% | 8.3% |
| OR | 20 | 70.0% | 30.0% | 5.0% | 0.0% |

Florida has the highest PLO share in this group (51.7%) and Washington the lowest (5.7%). With 20 to 87 rooms per state, a difference of a few rooms moves these shares by several points.

Two rooms list 6 distinct poker game categories, the most in the data: Hollywood Park Casino (CA) and The Venetian Resort (NV).

## Cash Stakes

| Blind level (NLH or no game label) | Rooms | Share of 475 |
|---|---|---|
| $1/$2 | 407 | 85.7% |
| $1/$3 | 208 | 43.8% |
| $2/$5 | 133 | 28.0% |
| $5/$10 | 46 | 9.7% |
| $2/$3 | 10 | 2.1% |

The stakes field comes in two formats. In 371 of 475 rooms, listings are bare blind levels such as "$1/$2" with no game named. In 104 rooms, at least one listing names the game. Bare levels are counted together with explicitly labeled No Limit Hold'em above, so some of them may belong to other games. Counting $1/$2 in any game gives 419 rooms (88.2%).

Across the 458 rooms with a readable level, the highest No Limit or unlabeled big blind listed is $2 or less in 151 (33.0%), $3 in 161 (35.2%), $4 to $5 in 94 (20.5%), $6 to $10 in 42 (9.2%) and above $10 in 10 (2.2%).

Because most rooms do not label stakes by game, PLO stakes are hard to measure. 60 rooms list at least one explicitly labeled Omaha stake, which is 12.6% of all 475 rooms with stakes but 57.7% of the 104 rooms whose listings name games. The games field is a better indicator: 162 of the rooms with stakes data list PLO there. Four listings could not be read as a blind level (1 with a small blind above the big blind) and were excluded from the stake counts.

## Hours: 24/7 Rooms

| Venue type | Rooms with hours | Listed 24/7 | Share |
|---|---|---|---|
| Poker club | 181 | 30 | 16.6% |
| Casino | 170 | 151 | 88.8% |
| Charity | 2 | 0 | 0.0% |
| All | 353 | 181 | 51.3% |

California (38), Texas (20), Nevada (16) and Washington (16) have the most rooms listed as 24/7. One pattern needs care: 122 records share the identical weekday hours `10:00am - 2:00am`, and 119 of those share the identical weekend hours `10:00am - 4:00am`. Such uniformity suggests a shared default value rather than independently collected hours. Excluding that group, 181 of 231 rooms (78.4%) list 24/7 play. The true share likely sits between the two figures, and the data cannot say where.

## Tournaments

Of 524 rooms, 389 (74.2%) are flagged as running tournaments. 93 rooms carry a next tournament preview and 204 carry daily tournament listings; none have both, and 297 flagged rooms have some tournament detail. The preview figures below describe 93 rooms and should not be read as representative of all tournament rooms.

| Buy-in band | Events | Share of 93 |
|---|---|---|
| Under $50 | 26 | 28.0% |
| $50 to $99 | 23 | 24.7% |
| $100 to $199 | 31 | 33.3% |
| $200 to $299 | 9 | 9.7% |
| $300 or more | 4 | 4.3% |

Preview buy-ins range from $5 to $400, with a median of $80, a lower quartile of $40, an upper quartile of $130 and a mean of $101.76. 7 events (7.5%) carry a guarantee, with a median guarantee of $3,000. All 93 events are listed as No Limit Hold'em.

| Start time | Events | Share of 93 |
|---|---|---|
| 7:00 PM | 14 | 15.1% |
| 6:00 PM | 11 | 11.8% |
| 12:00 PM | 10 | 10.8% |
| 1:00 PM | 7 | 7.5% |
| 3:00 PM | 7 | 7.5% |

39 events (41.9%) begin at 5:00 PM or later and 54 before.

The day of week field is not a measure of which days rooms schedule tournaments. The snapshot was taken on a Friday, and each preview shows the next upcoming event, so the distribution follows distance from the snapshot: Saturday 31, Sunday 37, Monday 13, Tuesday 5, Wednesday 5, Thursday 2. For the same reason, the preview figures of two editions describe different days and are not a trend.

The 204 rooms with daily listings carry 320 events: a median buy-in of $100 (quartiles $60 and $160), 13.4% with a guarantee, and 6:00 PM (46 events) and 7:00 PM (39) as the most common starts. These listings do not state a day.

## Limitations

- The data is one directory snapshot on one date. It covers rooms listed by Smarter.Poker, not every poker room in the country, and it contains no information on legality, revenue, traffic or player counts.
- 345 of 524 records (65.8%) are marked unverified by the directory's own scrape confidence field.
- Games and stakes are listed offerings, not games running on a given day. Most stake listings carry no game label.
- Hours are missing for 171 rooms, and 122 hours records share an identical pattern that may be a default value.
- Tournament detail covers 297 of 389 flagged rooms, split between two fields that describe different things; the preview covers 93 rooms, and its day of week reflects the snapshot date.
- Table counts (109 records) and weekend hours (122 records) were too sparse to analyze.
- Editions are separate snapshots of a directory that also changes as records are added, merged and corrected. A difference between two editions is not, by itself, evidence that rooms opened or closed.

## Editions

The study is repeated each quarter. Each edition keeps its own page, snapshot and tables. See the [latest edition](live-poker-rooms.md) for the full list.

## How to Cite This Study

Smarter.Poker (2026). Live Poker Rooms in the United States: December 2026 Data Study. Edition 2026-Q4, data as of December 18, 2026. https://smarter.poker/guides/research/live-poker-rooms-2026

Cite this page when you quote a figure, because it does not change. Use the latest edition page only to point readers to the newest release.
