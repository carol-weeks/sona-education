# SPDX-License-Identifier: GPL-3.0-or-later
"""Sanity checks for the learning content (run inside `nix-shell`)."""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from sona_education.content_history import HISTORY  # noqa: E402
from sona_education.content_reading import PASSAGES  # noqa: E402
from sona_education.content_science import SCIENCE  # noqa: E402
from sona_education.content_spelling import WORDS  # noqa: E402
from sona_education.content_typing import QUESTIONS  # noqa: E402
from sona_education.content_writing import GRAMMAR_QUESTIONS  # noqa: E402
from sona_education.sections.math_app import make_problem, make_question  # noqa: E402


def check(testcase, question):
    testcase.assertTrue(0 <= question.answer < len(question.choices))
    testcase.assertEqual(len(set(question.choices)), len(question.choices),
                         question.text)


class ContentTests(unittest.TestCase):
    def test_questions_are_valid(self):
        for _lvl, q in GRAMMAR_QUESTIONS:
            check(self, q)
        for q in QUESTIONS:
            check(self, q)
        for _d, _l, qs in SCIENCE.values():
            for q in qs:
                check(self, q)
        for level in PASSAGES:
            for _t, _text, qs in level:
                for q in qs:
                    check(self, q)

    def test_history(self):
        self.assertGreaterEqual(len(HISTORY), 20)
        for c in HISTORY:
            self.assertGreaterEqual(len(c.lessons), 3, c.name)
            self.assertGreaterEqual(len(c.questions), 7, c.name)
            for q in c.questions + c.review_questions():
                check(self, q)
                self.assertEqual(len(q.choices), 4, q.text)
            for title, text in c.guide():
                self.assertTrue(text, (c.name, title))

    def test_levels_complete(self):
        self.assertEqual(len(PASSAGES), 3)
        self.assertEqual(len(WORDS), 3)

    def test_math(self):
        for level in range(3):
            for op in ("add", "sub", "mul", "div", "mixed"):
                for _ in range(200):
                    display, spoken, answer = make_problem(op, level)
                    self.assertGreaterEqual(answer, 0)
            for _ in range(200):
                check(self, make_question(level))


if __name__ == "__main__":
    unittest.main()
