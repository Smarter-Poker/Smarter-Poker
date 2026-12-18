# Maintaining the Smarter.Poker guides

The guides in `guides/` are the source for smarter.poker/guides. World Hub copies them with `scripts/sync-guides-content.mjs` (see its `docs/changelog/2026-12-17-the-guides-live-on-smarter-poker.md`).

## Checks

| Check | When | What it stops |
|---|---|---|
| `scripts/check_guides.py` | Every pull request and push to main | Broken links or anchors, an article missing from its folder index or the A to Z letter pages, duplicate titles, articles under 120 words, em dashes and banned internal terms, a translation without an index entry or English original |
| `scripts/check_guides.py --external` | Weekly | A smarter.poker link that stopped resolving |
| `scripts/room_study.py check` and `python3 -m unittest discover -s tests` | Every pull request and push to main | A room study page, table or figure that differs from what the analysis script produces from the committed snapshot; a number in a study page that did not come from the data; a broken release guard |
| `scripts/check_freshness.py --issue` | Weekly | A guide whose World Hub or Poker Arena screen changed since the guide was checked; keeps one `guides-freshness` issue open while any may be stale |

After reviewing the guides a freshness issue lists, fix them if needed, run `python3 scripts/check_freshness.py --accept` and commit the baseline.

## Defects found on 2026-12-17 and their guards

| What broke | Why | Guard |
|---|---|---|
| A sync step in an earlier draft would have deleted unrelated files in the destination | The destination was chosen by name and cleared recursively | The World Hub sync refuses a destination holding files it does not own |
| The A to Z index was one 183 KB page, too heavy for the site | 1,390 entries in one file | One page per letter under `guides/topics/`; World Hub fails any guide page over 128 kB of data |
| The first freshness run failed | GitHub truncates the recursive tree of the Poker Arena repository, and a read error exited the job | Reads only the needed directories; a capped listing is an error; an unreadable repository is reported in the issue, never treated as fresh |
| 38 screens could not be described truthfully (closed, staff-only, paused or contradicting the prepaid-only rule) | Writing them would have documented features players cannot use | Left out of `features/`; the closed Diamond area's manual entries were removed; the credit screens were handed to the Club Arena lane (Smarter-Software-PIQ/Smarter-Poker-Club-Arena#13516) |

## The live poker room study

`guides/research/live-poker-rooms.md` is the stable "latest" page. Each edition has its own permanent page and its own folder under `guides/research/live-poker-rooms-data/<edition>/` holding the snapshot (`venues.json`), one CSV per table and `figures.json`. `editions.json` in that folder lists the editions in date order.

One command regenerates every table, figure file and page from the committed snapshots, with nothing but Python 3:

```
python3 scripts/room_study.py build
```

Never edit a study page, a CSV or `figures.json` by hand. Change `scripts/room_study.py` (or the snapshot's entry in `editions.json`), run `build`, and commit the result. `python3 scripts/room_study.py check` fails if anything committed differs from the script's output.

### Editions

- An edition is named for the quarter of its data date: `2026-Q4`, `2027-Q1`.
- The 2026-Q4 edition keeps the address it was first published at, `guides/research/live-poker-rooms-2026.md`. Later editions are `guides/research/live-poker-rooms/<edition>.md`, for example `2027-q1.md`.
- An edition is permanent. `new-edition` refuses to build an edition that already exists, so a published page's figures never change. A correction to a published edition is made in the script or as a `revision_note` in `editions.json`, and the page says so.
- Every edition page carries its data date, method, limitations and a "How to Cite" block. The latest page carries the newest edition's key findings, the list of all editions, the method, the limitations and how to cite.

### The scheduled release

`.github/workflows/room-study-edition.yml` runs at 15:23 UTC on the 15th of March, June, September and December, and can be started by hand from the Actions tab. It reads the public venue directory (`https://smarter.poker/api/poker/venues`, no secret needed), builds the quarter's edition, runs the same checks a pull request runs, and opens a pull request. It never merges. After a person merges it, sync the guides into World Hub as described there; the sitemap and the scheduled IndexNow run pick up the new page.

It stops and opens an issue labelled `room-study` when:

- the directory cannot be read, returns no rooms, or returns a paged or malformed response;
- the number of rooms in the study fell by more than 10% since the last edition;
- the data cannot support a table (for example fewer than eight tournament previews).

The hand-run inputs `rehearsal` and `simulate_failure` exercise the pull request path and both alarms without publishing anything. A rehearsal pull request is a draft titled "Rehearsal - do not merge".

GitHub does not start pull request checks for a pull request opened by a workflow, so the workflow runs them itself first. To run them on the pull request too, close and reopen it.

The repository setting "Allow GitHub Actions to create and approve pull requests" must stay on for the workflow to open its pull request.

### What was wrong with the first edition (2026-12-17) and what prevents it now

| What broke | Why | Guard |
|---|---|---|
| The study could not be reproduced from a checkout | `analyze.py` read `venues-2026-12-17.json`, which was never committed | Each edition's snapshot is committed beside its tables; `check` rebuilds every edition from it on every pull request |
| The tournament figures of the first publication cannot be recovered | The preview fields describe each room's next event relative to the snapshot day, and the snapshot was not kept. A snapshot taken the next day gave the same room, state, games, stakes and hours tables but different tournament figures | The 2026-Q4 edition was rebuilt from the committed 2026-12-18 snapshot and says so in a revision note; the page warns that preview figures of two editions are not a trend |
| Every number in the article was typed in from the script's printed output | The script wrote CSVs and printed figures; the prose was written separately | The pages are rendered by the script. `check` compares them byte for byte, and a number in a page that did not pass through the data is reported |
| The snapshot would have carried phone numbers, street addresses and coordinates into this repository | The API response holds them | `trim` keeps only the fields the analysis reads; `check` and a unit test fail if a snapshot holds anything else |
