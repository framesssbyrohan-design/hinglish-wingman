import os
import subprocess
import sys
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from tracker import Tracker, TrackerError  # noqa: E402

TODAY = date(2026, 1, 31)


def ago(days):
    return (TODAY - timedelta(days=days)).isoformat()


class TrackerCase(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name) / "data"
        self.t = Tracker(self.home, today=TODAY)

    def add(self, count, days, matched=0, prefix="p", **kw):
        for i in range(count):
            self.t.like(f"{prefix}{i}", sent=ago(days), **kw)
            if i < matched:
                self.t.mark(f"{prefix}{i}", "match")


class Rates(TrackerCase):
    def test_empty_log_has_no_rate(self):
        s = self.t.stats()["overall"]
        self.assertEqual((s["sent"], s["settled"], s["match_rate"]), (0, 0, None))

    def test_early_matches_do_not_raise_the_rate(self):
        self.add(40, 20, matched=4, prefix="old")
        self.add(5, 2, matched=5, prefix="new")
        s = self.t.stats()["overall"]
        self.assertEqual((s["sent"], s["settled"], s["waiting"], s["matches"]), (45, 40, 5, 9))
        self.assertEqual(s["match_rate"], 0.1)

    def test_like_settles_on_day_ten(self):
        self.t.like("nine", sent=ago(9))
        self.assertEqual(self.t.stats()["overall"]["settled"], 0)
        self.t.like("ten", sent=ago(10))
        self.assertEqual(self.t.stats()["overall"]["settled"], 1)

    def test_enough_data_starts_at_thirty_settled(self):
        self.add(29, 15)
        self.assertFalse(self.t.stats()["overall"]["enough"])
        self.t.like("one more", sent=ago(15))
        self.assertTrue(self.t.stats()["overall"]["enough"])

    def test_groups_split_by_style_and_author(self):
        self.t.like("a", style="tease", by="wingman", sent=ago(12))
        self.t.like("b", style="question", by="self", sent=ago(12))
        s = self.t.stats()
        self.assertEqual(s["by_style"]["tease"]["sent"], 1)
        self.assertEqual(s["by_author"]["self"]["sent"], 1)

    def test_later_outcome_implies_earlier_ones(self):
        self.t.like("a", sent=ago(12))
        self.t.mark("a", "date")
        s = self.t.stats()["overall"]
        self.assertEqual((s["matches"], s["replies"], s["dates"]), (1, 1, 1))


class Input(TrackerCase):
    def test_duplicate_nickname_is_refused(self):
        self.t.like("Riya")
        with self.assertRaisesRegex(TrackerError, "already"):
            self.t.like(" riya ")
        self.assertEqual(self.t.stats()["overall"]["sent"], 1)

    def test_unknown_name_is_refused(self):
        with self.assertRaisesRegex(TrackerError, "No like"):
            self.t.mark("Nobody", "match")

    def test_bad_dates_are_refused(self):
        for bad in ((TODAY + timedelta(days=1)).isoformat(), "31/01/2026"):
            with self.subTest(bad), self.assertRaises(TrackerError):
                self.t.like("a", sent=bad)

    def test_empty_name_is_refused(self):
        with self.assertRaises(TrackerError):
            self.t.like("   ")

    def test_forget_removes_the_person(self):
        self.t.like("Riya")
        self.t.forget("riya")
        self.assertNotIn("Riya", (self.home / "likes.json").read_text(encoding="utf-8"))

    def test_damaged_file_is_left_alone(self):
        self.home.mkdir(parents=True)
        for damaged in ("{not json", "[]", '{"likes": [{"name": "x"}]}'):
            with self.subTest(damaged):
                (self.home / "likes.json").write_text(damaged, encoding="utf-8")
                with self.assertRaisesRegex(TrackerError, "damaged"):
                    self.t.like("a")
                self.assertEqual((self.home / "likes.json").read_text(encoding="utf-8"), damaged)


class CommandLine(TrackerCase):
    def run_cli(self, *args):
        env = {**os.environ, "HINGLISH_WINGMAN_HOME": str(self.home), "PYTHONIOENCODING": "cp1252"}
        return subprocess.run([sys.executable, str(ROOT / "scripts" / "tracker.py"), *args],
                              capture_output=True, env=env)

    def test_hindi_name_and_stats(self):
        r = self.run_cli("like", "रिया", "--style", "tease")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("रिया", r.stdout.decode("utf-8"))
        r = self.run_cli("stats")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("too few to judge", r.stdout.decode("utf-8"))

    def test_error_is_one_clear_line(self):
        r = self.run_cli("match", "Nobody")
        self.assertEqual(r.returncode, 1)
        self.assertNotIn("Traceback", r.stderr.decode("utf-8"))

    def test_home_prints_the_data_folder(self):
        r = self.run_cli("home")
        self.assertEqual(Path(r.stdout.decode("utf-8").strip()), self.home)
        self.assertTrue(self.home.is_dir())


if __name__ == "__main__":
    unittest.main()
