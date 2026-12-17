# Maintaining the Smarter.Poker guides

The guides in `guides/` are the source for smarter.poker/guides. World Hub copies them with `scripts/sync-guides-content.mjs` (see its `docs/changelog/2026-12-17-the-guides-live-on-smarter-poker.md`).

## Checks

| Check | When | What it stops |
|---|---|---|
| `scripts/check_guides.py` | Every pull request and push to main | Broken links or anchors, an article missing from its folder index or the A to Z letter pages, duplicate titles, articles under 120 words, em dashes and banned internal terms, a translation without an index entry or English original |
| `scripts/check_guides.py --external` | Weekly | A smarter.poker link that stopped resolving |
| `scripts/check_freshness.py --issue` | Weekly | A guide whose World Hub or Poker Arena screen changed since the guide was checked; keeps one `guides-freshness` issue open while any may be stale |

After reviewing the guides a freshness issue lists, fix them if needed, run `python3 scripts/check_freshness.py --accept` and commit the baseline.

## Defects found on 2026-12-17 and their guards

| What broke | Why | Guard |
|---|---|---|
| A sync step in an earlier draft would have deleted unrelated files in the destination | The destination was chosen by name and cleared recursively | The World Hub sync refuses a destination holding files it does not own |
| The A to Z index was one 183 KB page, too heavy for the site | 1,390 entries in one file | One page per letter under `guides/topics/`; World Hub fails any guide page over 128 kB of data |
| The first freshness run failed | GitHub truncates the recursive tree of the Poker Arena repository, and a read error exited the job | Reads only the needed directories; a capped listing is an error; an unreadable repository is reported in the issue, never treated as fresh |
| 38 screens could not be described truthfully (closed, staff-only, paused or contradicting the prepaid-only rule) | Writing them would have documented features players cannot use | Left out of `features/`; the closed Diamond area's manual entries were removed; the credit screens were handed to the Club Arena lane (Smarter-Software-PIQ/Smarter-Poker-Club-Arena#13516) |
