"""Run with python -B scripts/test_pipeline.py."""
import datetime
import tempfile
import unittest
from pathlib import Path

from pipeline import plan, select, write


class Picks(unittest.TestCase):
    def setUp(self):
        self.today = datetime.date(2026, 1, 15)
        url = "https://example.org/item"
        self.data = dict(start="2026-01-08", end="2026-01-14",
                         previous_start="2026-01-01", previous_end="2026-01-07",
                         count=2, market="US", metric="new_ads", items=[
                             dict(product=k, store=k, use=k, action="unfold",
                                  now=n, before=0, source=url, sku=url, demo=url,
                                  verified=True) for k, n in [("a", 1), ("A", 7), ("b", 3)]])

    def test_order(self):
        lock = select(self.data, self.today)
        self.assertEqual([p["product"] for p in lock["picks"]], ["A", "b"])
        rhythm = dict(reference="sample", hook=5.7, beats=[6.2, 6.1], tail=0)
        self.assertEqual(plan(lock, rhythm)["duration_ms"], 18000)
        with self.assertRaises(ValueError):
            plan(lock, dict(rhythm, beats=[1]))

    def test_reject(self):
        for changes in [dict(count=3), dict(previous_start="2026-01-02")]:
            with self.assertRaises(ValueError):
                select(dict(self.data, **changes), self.today)
        for day in (14, 22):
            with self.assertRaises(ValueError):
                select(self.data, self.today.replace(day=day))
        for change in [dict(verified=False), dict(before=4), dict(store="a"), dict(demo="")]:
            with self.assertRaises(ValueError):
                select(dict(self.data, items=self.data["items"][:2]+[
                    dict(self.data["items"][2], **change)]), self.today)

    def test_protect_lock(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "lock.json"
            write(path, 1)
            with self.assertRaises(FileExistsError):
                write(path, 2)
            self.assertEqual(path.read_text(), "1")


if __name__ == "__main__":
    unittest.main()
