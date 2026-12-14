import csv
import json
import unittest
from datetime import date, timedelta

from scripts.plan import ROOT, anniversary_fields, calendar_rows, milestone, sample_ids


class DesignTests(unittest.TestCase):
    def test_calendar(self):
        rows = list(calendar_rows())
        self.assertEqual(len(rows), 30)
        self.assertEqual(sum(r["phase"] == "holdout" for r in rows), 27)
        self.assertEqual(rows[0]["publish_from"], "2025-08-25")
        self.assertEqual(rows[-1]["publish_to"], "2025-10-07")
        self.assertEqual(rows[0]["index_from"], "2025-08-16")
        self.assertEqual(rows[-1]["index_to"], "2025-10-16")
        with (ROOT / "research/calendar_plan.csv").open() as stream:
            self.assertEqual(list(csv.DictReader(stream)), rows)

    def test_date_rules(self):
        day = date(2025, 9, 1)
        self.assertEqual(anniversary_fields(day, date(1925, 9, 1), date(2024, 9, 2), "birth"), (100, 0))
        self.assertEqual(anniversary_fields(day, date(1925, 9, 1), date(2015, 9, 1), "death"), (10, 10))
        for death in (day, day + timedelta(days=1), date(2000, 9, 2)):
            with self.assertRaises(ValueError):
                anniversary_fields(day, date(1925, 9, 1), death, "death")

    def test_milestone(self):
        self.assertEqual([milestone(x) for x in [1, 5, 20, 50, 100, 200]],
                         ["other", "5", "10", "50", "100", "100"])
        with self.assertRaises(ValueError):
            milestone(0)

    def test_sampling(self):
        self.assertEqual(sample_ids(["B", "A", "A"], "test", 1), sample_ids(["A", "B"], "test", 1))

    def test_frozen_probes(self):
        rows = json.loads((ROOT / "research/archive_probe_2026-12-14.json").read_text())
        self.assertEqual([r["status"] for r in rows], [200] * 7)
        self.assertEqual(rows[-1]["unique"], 556)
        self.assertEqual(len(rows[-1]["file_dates"]), 30)

    def test_templates_empty(self):
        tables = list((ROOT / "data/templates").glob("*.csv"))
        self.assertTrue(tables)
        for path in tables:
            with path.open() as stream:
                rows = list(csv.reader(stream))
            self.assertEqual(len(rows), 1, path)
            self.assertEqual(len(set(rows[0])), len(rows[0]))
