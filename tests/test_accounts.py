# SPDX-License-Identifier: GPL-3.0-or-later
"""Tests for profiles, settings and progress persistence."""
import os
import sys
import tempfile
import unittest

# Must be set before GLib first reads the data directory.
TMP = tempfile.mkdtemp(prefix="sona-test-")
os.environ["XDG_DATA_HOME"] = TMP
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from sona_education.accounts import UserStore  # noqa: E402
from sona_education.common import Progress, Settings  # noqa: E402


class AccountTests(unittest.TestCase):
    def test_profiles_pin_and_persistence(self):
        store = UserStore()
        self.assertIsNone(store.validate_new("Ana", "1234", "1234"))
        self.assertIn("match", store.validate_new("Ana", "1234", "9999"))
        self.assertIn("at least", store.validate_new("Ana", "12", "12"))
        self.assertIn("name", store.validate_new("  ", "", ""))

        folder = store.create("Ana", "1234")
        self.assertTrue(store.has_pin("ana"))
        self.assertTrue(store.verify("Ana", "1234"))
        self.assertFalse(store.verify("Ana", "0000"))
        self.assertIn("already exists", store.validate_new("ANA", "", ""))

        store.create("Bo")  # no PIN
        self.assertTrue(store.verify("Bo", ""))

        # Everything survives a restart.
        again = UserStore()
        self.assertEqual([u["name"] for u in again.users], ["Ana", "Bo"])
        self.assertEqual(again.last_user, "Bo")
        self.assertTrue(again.verify("Ana", "1234"))

        settings = Settings(folder)
        settings.set("level", 2)
        settings.set("theme", "dark")
        progress = Progress(folder)
        progress.record("Math: Math quiz", 7, 10)
        progress.record("Math: Math quiz", 5, 10)  # worse: keeps the best
        progress.add_practice("Math practice: Addition", 1)
        progress.add_practice("Math practice: Addition", 0)
        progress.complete_lesson("Lesson 1", 95)

        settings2, progress2 = Settings(folder), Progress(folder)
        self.assertEqual(settings2.get("level"), 2)
        self.assertEqual(settings2.get("theme"), "dark")
        self.assertEqual(progress2.quizzes["Math: Math quiz"]["score"], 7)
        self.assertEqual(progress2.practice["Math practice: Addition"],
                         {"correct": 1, "total": 2})
        self.assertEqual(progress2.lessons["Lesson 1"], 95)

    def test_guest_saves_nothing(self):
        progress = Progress(None)
        progress.record("x", 1, 1)  # must not raise or write
        self.assertFalse(progress.is_empty())


if __name__ == "__main__":
    unittest.main()
