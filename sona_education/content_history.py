# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026  Sona Education contributors
"""History content, read from the text files in the history folder.

Each line starts with a letter:
  #  Category | description
  L  lesson title | text
  D  date | event              (study guide timeline)
  P  person or people | who    (study guide)
  T  term | meaning            (study guide)
  Q  question | right answer | wrong | wrong | wrong | explanation
"""

import os
import random

from .model import Question

FIELDS = {"#": 2, "L": 2, "D": 2, "P": 2, "T": 2, "Q": 6}
FOLDER = os.path.join(os.path.dirname(__file__), "history")


class Category:
    def __init__(self, name, description):
        self.name = name
        self.description = description
        self.lessons = []
        self.dates = []
        self.people = []
        self.terms = []
        self.questions = []

    def guide(self):
        """The study guide as (title, text) pages."""
        return [
            ("Study guide: big ideas", "\n\n".join(
                "%s. %s" % (title, text.split(". ")[0].rstrip(".") + ".")
                for title, text in self.lessons)),
            ("Study guide: timeline", "\n\n".join(
                "%s: %s" % pair for pair in self.dates)),
            ("Study guide: people to know", "\n\n".join(
                "%s: %s" % pair for pair in self.people)),
            ("Study guide: words to know", "\n\n".join(
                "%s: %s" % pair for pair in self.terms)),
            ("Study guide: check yourself", "\n\n".join(
                "Question: %s\nAnswer: %s. %s" % (
                    q.text, q.choices[q.answer], q.explanation)
                for q in self.questions)),
        ]

    def guide_text(self):
        pages = ["%s\n\n%s" % page for page in self.lessons + self.guide()]
        return "%s\n%s\n\n%s\n" % (self.name, self.description,
                                   "\n\n\n".join(pages))

    def review_questions(self):
        """Extra questions made from the study guide."""
        made = []
        for pairs, ask in ((self.terms, "Which word or name means this? %s"),
                           (self.people, "Who is this? %s"),
                           (self.dates, "When did this happen? %s")):
            for key, meaning in pairs:
                wrong = list(dict.fromkeys(k for k, _ in pairs if k != key))
                wrong = random.sample(wrong, min(3, len(wrong)))
                made.append(Question(ask % meaning, [key] + wrong, 0,
                                     "%s: %s" % (key, meaning)))
        return made


def load(folder=FOLDER):
    categories = []
    for name in sorted(os.listdir(folder)):
        if not name.endswith(".txt"):
            continue
        with open(os.path.join(folder, name), encoding="utf-8") as fh:
            for number, line in enumerate(fh, 1):
                line = line.strip()
                if not line:
                    continue
                kind = line[0]
                parts = [p.strip() for p in line[1:].split("|")]
                if FIELDS.get(kind) != len(parts) or not all(parts):
                    raise ValueError("%s line %d: %s" % (name, number, line))
                if kind == "#":
                    categories.append(Category(*parts))
                    continue
                cat = categories[-1]
                if kind == "Q":
                    cat.questions.append(
                        Question(parts[0], parts[1:5], 0, parts[5]))
                else:
                    {"L": cat.lessons, "D": cat.dates, "P": cat.people,
                     "T": cat.terms}[kind].append(tuple(parts))
    return categories


HISTORY = load()
