"""Guards for the live poker room study pipeline (scripts/room_study.py).

Run: python3 -m unittest discover -s tests

These exist because the first edition (2026-12-17) could not be reproduced:
its analysis script read a snapshot that was never committed, and every number
in the write-up had been typed in by hand from the script's printed output.
"""
import copy
import json
import os
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import room_study as rs  # noqa: E402


class CommittedOutput(unittest.TestCase):
    def test_every_committed_page_table_and_figure_matches_the_script(self):
        self.assertEqual(rs.find_problems(), [])

    def test_each_edition_has_its_snapshot_and_the_latest_page_names_the_newest(self):
        editions = rs.load_editions()
        self.assertGreaterEqual(len(editions), 1)
        for meta in editions:
            snap = rs.load_snapshot(meta["edition"])
            self.assertEqual(snap["data_date"], meta["data_date"])
            self.assertGreaterEqual(len(rs.select_universe(snap["data"])), 50)
            self.assertTrue(os.path.exists(os.path.join(rs.GUIDES, *meta["page"].split("/"))))
        latest = open(os.path.join(rs.GUIDES, *rs.LATEST_REL.split("/")), encoding="utf-8").read()
        self.assertIn(f"is {editions[-1]['edition']}, with data as of", latest)
        for meta in editions:
            self.assertIn(meta["edition"], latest)

    def test_a_snapshot_keeps_no_contact_or_location_detail(self):
        for meta in rs.load_editions():
            for record in rs.load_snapshot(meta["edition"])["data"]:
                for field in ("address", "phone", "latitude", "longitude", "website", "social_links", "zip", "email"):
                    self.assertNotIn(field, record)

    def test_every_edition_page_has_the_sections_a_release_needs(self):
        for meta in rs.load_editions():
            text = open(os.path.join(rs.GUIDES, *meta["page"].split("/")), encoding="utf-8").read()
            for heading in ("## Key Findings", "## Method and Coverage", "## Limitations", "## How to Cite This Study"):
                self.assertIn(heading, text)
            self.assertIn(rs.long_date(meta["data_date"]), text)
            self.assertIn(f"Edition {meta['edition']}, data as of", text)


class NumbersComeFromTheData(unittest.TestCase):
    def setUp(self):
        self.meta = rs.load_editions()[-1]
        self.snapshot = rs.load_snapshot(self.meta["edition"])

    def test_a_changed_number_in_a_page_fails_the_check(self):
        path = os.path.join(rs.GUIDES, *self.meta["page"].split("/"))
        original = open(path, encoding="utf-8", newline="").read()
        universe = str(len(rs.select_universe(self.snapshot["data"])))
        self.assertIn(universe, original)
        try:
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(original.replace(universe, str(int(universe) + 1), 1))
            self.assertTrue(any(self.meta["page"] in p for p in rs.find_problems()))
        finally:
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(original)
        self.assertEqual(rs.find_problems(), [])

    def test_a_number_typed_into_the_template_is_reported(self):
        F, T = rs.analyze(self.snapshot)
        page = rs.render_edition(self.meta, F, T, rs.load_editions())
        self.assertEqual(rs.unsourced_numbers(page), [])
        page.add("About 8,675 rooms were open late.")
        self.assertEqual(rs.unsourced_numbers(page), ["8,675"])

    def test_changing_the_data_changes_the_page(self):
        smaller = copy.deepcopy(self.snapshot)
        dropped = next(r for r in smaller["data"] if r.get("country") == "US" and r.get("is_active") and r.get("is_suppressed") is False)
        smaller["data"].remove(dropped)
        before, _ = rs.analyze(self.snapshot)
        after, _ = rs.analyze(smaller)
        self.assertEqual(after["universe"], before["universe"] - 1)
        files, _built, problems = rs.expected_files([self.meta], {self.meta["edition"]: smaller})
        self.assertEqual(problems, [])
        self.assertIn(f"held {after['universe']:,} active", files[self.meta["page"]])


class ReleaseGuards(unittest.TestCase):
    def test_a_drop_of_more_than_ten_percent_is_refused(self):
        rs.check_row_count(524, 524)
        rs.check_row_count(524, 472)          # 9.9% fewer
        rs.check_row_count(0, 10)             # no earlier edition
        with self.assertRaises(rs.RowCountDrop) as caught:
            rs.check_row_count(524, 471)      # 10.1% fewer
        self.assertIn("524", str(caught.exception))
        self.assertIn("471", str(caught.exception))

    def test_an_unreachable_source_is_an_error_not_an_empty_edition(self):
        with self.assertRaises(rs.SourceUnreachable):
            rs.fetch_snapshot("http://127.0.0.1:9/venues", attempts=1, timeout=2, pause=0)

    def _serve(self, payload):
        class Reply:
            status = 200

            def read(self_inner):
                return json.dumps(payload).encode("utf-8")

            def __enter__(self_inner):
                return self_inner

            def __exit__(self_inner, *exc):
                return False
        return mock.patch.object(rs.urllib.request, "urlopen", return_value=Reply())

    def test_a_response_that_is_not_the_directory_is_refused(self):
        for payload in ({"data": []}, {"error": "down"}, [], {"data": [{"name": "x"}]}, {"data": [{"id": 1, "state": "NV", "venue_type": "casino"}], "has_more": True}):
            with self._serve(payload):
                with self.assertRaises(rs.SourceUnreachable):
                    rs.fetch_snapshot("https://example.invalid/venues", attempts=1, pause=0)
        with self._serve({"data": [{"id": 1, "state": "NV", "venue_type": "casino", "phone": "x"}]}):
            self.assertEqual(len(rs.fetch_snapshot("https://example.invalid/venues", attempts=1, pause=0)), 1)

    def test_trimming_drops_everything_the_study_does_not_read(self):
        kept = rs.trim({"id": 1, "name": "Room", "state": "NV", "phone": "555", "address": "1 Main", "latitude": 1.0,
                        "next_tournament_preview": {"buy_in": 50, "venue_phone": "555", "start_time": "6:00PM"},
                        "daily_tournaments": [{"buy_in": 40, "start_time": "7:00PM", "notes": "call the room"}]})
        self.assertEqual(set(kept), {"id", "name", "state", "next_tournament_preview", "daily_tournaments"})
        self.assertEqual(kept["next_tournament_preview"], {"buy_in": 50, "start_time": "6:00PM"})
        self.assertEqual(kept["daily_tournaments"], [{"buy_in": 40, "start_time": "7:00PM"}])

    def test_editions_are_named_for_the_quarter_of_the_data_and_are_permanent(self):
        self.assertEqual(rs.edition_for("2026-12-18"), "2026-Q4")
        self.assertEqual(rs.edition_for("2027-01-02"), "2027-Q1")
        self.assertEqual(rs.edition_for("2027-06-30"), "2027-Q2")
        self.assertEqual(rs.page_for("2027-Q1"), "research/live-poker-rooms/2027-q1.md")
        existing = rs.load_editions()[-1]
        args = mock.Mock(date=existing["data_date"], source=None, rehearsal=False, simulate_row_drop=False)
        with mock.patch.object(rs, "fetch_snapshot", side_effect=AssertionError("must not fetch for a published edition")):
            with mock.patch.dict(os.environ, {}, clear=False):
                os.environ.pop("GITHUB_OUTPUT", None)
                rs.cmd_new_edition(args)
        self.assertEqual(rs.find_problems(), [])


if __name__ == "__main__":
    unittest.main()
