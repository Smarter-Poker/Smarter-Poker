# Live Poker Rooms in the United States: December 2026 Data Study

[Research](../research.md) · [All guides](../README.md) · [A–Z feature index](../topics.md)

## Key Findings

- The Smarter.Poker venue directory held 524 active, non-suppressed US poker room records on December 17, 2026, spread across 42 states. Casinos account for 263 (50.2%), poker clubs for 238 (45.4%) and charity rooms for 23 (4.4%).
- Texas has the most records at 92 (17.6% of the total), and 88 of those are poker clubs. The five largest states (Texas, California, Washington, Nevada and Florida) hold 264 records, or 50.4%.
- No Limit Hold'em is listed by 420 of the 494 rooms with a games field (85.0%). Pot Limit Omaha is listed by 175 (35.4%), and 266 rooms (53.8%) list No Limit Hold'em and nothing else.
- $1/$2 is the most common cash stake: 407 of 475 rooms with stakes data (85.7%) list it for No Limit Hold'em or without a game label. In 312 of 458 rooms (68.1%), the highest No Limit or unlabeled big blind listed is $3 or less.
- Of 353 rooms with weekday hours, 181 (51.3%) list 24/7 play. The split by venue type is wide: 151 of 170 casinos (88.8%) against 30 of 181 poker clubs (16.6%).
- 389 rooms (74.2%) are flagged as running tournaments, but only 99 carry a next tournament preview. Across those 99 events the median buy-in is $75 (quartiles $40 and $125), 11 (11.1%) carry a guarantee, and 6:00 PM is the most common start time (20 events, 20.2%).

## Method and Coverage

The source is a snapshot of the public venue directory API at smarter.poker/api/poker/venues, taken on December 17, 2026. The snapshot contains 529 records. Five were excluded because they are home game or social pages without the country, active and suppression fields. The remaining 524 records are all marked US, active and not suppressed; this is the study universe. No record IDs repeat.

Every figure below states its denominator, which is the number of records with a value in the field used. Field coverage varies widely:

| Field | Records with a value | Share of 524 |
|---|---|---|
| Venue type, state | 524 | 100.0% |
| Games offered | 494 | 94.3% |
| Cash stakes | 475 | 90.6% |
| Weekday hours | 353 | 67.4% |
| Tournament flag set to true | 389 | 74.2% |
| Daily tournament listings | 200 | 38.2% |
| Weekend hours | 122 | 23.3% |
| Table count | 109 | 20.8% |
| Next tournament preview | 99 | 18.9% |

Weekend hours and table counts have low coverage and are not analyzed. The directory marks 169 records as high scrape confidence, 10 as medium and 345 as unverified; 149 records carry a verification date. All counts come from the [analysis script and CSV tables](https://github.com/Smarter-Poker/Smarter-Poker/tree/main/guides/research/live-poker-rooms-2026-data) published with this study.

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

The top ten states hold 366 records (69.8%). The mix differs sharply by state. Texas, Montana and Oregon are dominated by poker club records, while Nevada and California records are mostly casinos, and Pennsylvania (11), Oklahoma (10) and Mississippi (8) contain casinos only.

Notable gaps: Alabama, Alaska, the District of Columbia, Hawaii, Idaho, South Carolina, Tennessee, Utah and Vermont have no records in the data. Six states (Arkansas, Georgia, Maine, Nebraska, Rhode Island and Wyoming) have exactly one. These figures describe the directory only; a missing or thin state is not evidence about how many rooms operate there.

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

A total of 161 rooms (32.6%) list two or more poker games. 57 rooms list Pot Limit Omaha without No Limit Hold'em. Casinos list Limit Hold'em more often than poker clubs (21.4% of 248 against 10.3% of 223), while PLO shares are similar (34.3% and 37.2%).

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

Florida has the highest PLO share in this group; Washington and Montana the lowest. Montana and Nevada stand out for Limit Hold'em. With 20 to 87 rooms per state, a difference of a few rooms moves these shares by several points.

Two rooms list six distinct poker game categories, the most in the data: Hollywood Park Casino (CA) and The Venetian Resort (NV).

## Cash Stakes

| Blind level (NLH or no game label) | Rooms | Share of 475 |
|---|---|---|
| $1/$2 | 407 | 85.7% |
| $1/$3 | 208 | 43.8% |
| $2/$5 | 133 | 28.0% |
| $5/$10 | 46 | 9.7% |
| $2/$3 | 10 | 2.1% |

The stakes field comes in two formats. In 371 of 475 rooms, listings are bare blind levels such as "$1/$2" with no game named. In the other 104, listings name the game. Bare levels are counted together with explicitly labeled No Limit Hold'em above, so some of them may belong to other games. Counting $1/$2 in any game raises the figure to 419 rooms (88.2%).

The highest No Limit or unlabeled big blind listed is $2 or less in 151 of 458 rooms (33.0%), $3 in 161 (35.2%), $4 to $5 in 94 (20.5%), $6 to $10 in 42 (9.2%) and above $10 in 10 (2.2%).

Because most rooms do not label stakes by game, PLO stakes are hard to measure. 60 rooms list at least one explicitly labeled Omaha stake, which is 12.6% of all 475 rooms with stakes but 57.7% of the 104 rooms whose listings name games. The games field is a better indicator: 162 of the rooms with stakes data list PLO there. Four listings could not be read as a blind level, including one with a small blind above the big blind; they were excluded from the stake counts.

## Hours: 24/7 Rooms

| Venue type | Rooms with hours | Listed 24/7 | Share |
|---|---|---|---|
| Casino | 170 | 151 | 88.8% |
| Poker club | 181 | 30 | 16.6% |
| Charity | 2 | 0 | 0.0% |
| All | 353 | 181 | 51.3% |

California (38), Texas (20), Washington (16) and Nevada (16) have the most rooms listed as 24/7. One pattern needs care: 122 records share identical weekday hours of 10:00 AM to 2:00 AM, and 119 of those share identical weekend hours of 10:00 AM to 4:00 AM. Such uniformity suggests a shared default value rather than independently collected hours. Excluding that group, 181 of 231 rooms (78.4%) list 24/7 play. The true share likely sits between the two figures, and the data cannot say where.

## Tournaments

Of 524 rooms, 389 (74.2%) are flagged as running tournaments. Only 99 of those carry a next tournament preview, and 200 others carry daily tournament listings; no room has both, so 299 flagged rooms have some tournament detail. The preview figures below describe 99 rooms and should not be read as representative of all tournament rooms.

| Buy-in band | Events | Share of 99 |
|---|---|---|
| Under $50 | 29 | 29.3% |
| $50 to $99 | 30 | 30.3% |
| $100 to $199 | 28 | 28.3% |
| $200 to $299 | 7 | 7.1% |
| $300 or more | 5 | 5.1% |

Preview buy-ins range from $5 to $600, with a median of $75, a lower quartile of $40, an upper quartile of $125 and a mean of $98.70. Eleven events (11.1%) carry a guarantee, with a median guarantee of $3,000. 95 of the 99 events are No Limit Hold'em.

| Start time | Events | Share of 99 |
|---|---|---|
| 6:00 PM | 20 | 20.2% |
| 7:00 PM | 14 | 14.1% |
| 12:00 PM | 11 | 11.1% |
| 1:00 PM | 6 | 6.1% |
| 6:30 PM | 6 | 6.1% |

Starts are split almost evenly between evening and daytime: 50 events (50.5%) begin at 5:00 PM or later.

The day of week field is not a measure of which days rooms schedule tournaments. The snapshot was taken on a Thursday, and each preview shows the next upcoming event, so the distribution follows distance from the snapshot: Friday 40, Saturday 23, Sunday 21, Monday 9, Tuesday 3, Wednesday 3, and no Thursday events.

The 200 rooms with daily listings carry 317 events. These point the same way: a median buy-in of $89 (quartiles $50 and $150), 10.4% with a guarantee, and 6:00 PM (53 events) and 7:00 PM (45) as the most common starts. These listings do not state a day.

## Limitations

- The data is one directory snapshot on one date. It covers rooms listed by Smarter.Poker, not every poker room in the country, and it contains no information on legality, revenue, traffic or player counts.
- 345 of 524 records (65.8%) are marked unverified by the directory's own scrape confidence field.
- Games and stakes are listed offerings, not games running on a given day. Most stake listings carry no game label.
- Hours are missing for 171 rooms, and 122 hours records share an identical pattern that may be a default value.
- Tournament detail covers 299 of 389 flagged rooms, split between two fields that describe different things; the preview covers 99 rooms, and its day of week reflects the snapshot date.
- Table counts (109 records) and weekend hours (122 records) were too sparse to analyze.

## How to Cite This Study

Smarter.Poker (2026). Live Poker Rooms in the United States: December 2026 Data Study. https://smarter.poker/guides/research/live-poker-rooms-2026
