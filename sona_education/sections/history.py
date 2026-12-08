# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026  Sona Education contributors
"""History app: lessons, a study guide and quizzes for every kind of history."""

import os
import re

from gi.repository import GLib

from ..common import LessonView, QuizView, Section, sample_questions
from ..content_history import HISTORY


class HistorySection(Section):
    key = "history"
    title = "History"
    intro = ("Choose a kind of history. Each one has lessons, a study guide, "
             "and quizzes.")

    def __init__(self, ctx):
        super().__init__(ctx)
        self.category = None
        self.show_categories()

    def show_categories(self, focus=None):
        items = [(c.name, lambda c=c: self.open_category(c), c.description)
                 for c in HISTORY]
        items.append(("_Quiz: all kinds of history", self.open_mixed,
                      "Ten questions from every kind of history"))
        self.set_menu(self.intro, items)
        self.category = None
        if focus in HISTORY:  # come back to where the learner was
            self._first = self.menu_box.get_children()[
                1 + HISTORY.index(focus)]

    def on_show(self):
        self.show_categories()
        super().on_show()

    def open_category(self, c):
        self.category = c
        self.set_menu("%s. %s" % (c.name, c.description), [
            ("_Lessons: %s" % c.name, self.open_lessons,
             "%d short lessons to read or hear" % len(c.lessons)),
            ("Study _guide", self.open_guide,
             "Big ideas, timeline, people and words to know, and answers"),
            ("_Quiz: %s" % c.name, self.open_quiz,
             "%d questions about this history" % len(c.questions)),
            ("Study guide _practice quiz", self.open_review,
             "Ten questions on the dates, people and words in the guide"),
            ("_Save the study guide", self.save_guide,
             "Save it as a text file in your Documents, to print or read "
             "in braille"),
            ("_All kinds of history", self.show_and_focus,
             "Go back to the list"),
        ])
        self.show_menu()

    def show_and_focus(self):
        self.show_categories(focus=self.category)
        self.show_menu()

    def open_lessons(self):
        self.open_activity(LessonView(
            self, self.category.lessons,
            extra=("Take the _quiz", self.open_quiz)))

    def open_guide(self):
        self.open_activity(LessonView(
            self, self.category.guide(),
            extra=("Take the _quiz", self.open_quiz)))

    def open_quiz(self):
        c = self.category
        self.open_activity(QuizView(
            self, "%s quiz" % c.name,
            lambda: sample_questions(c.questions, len(c.questions))))

    def open_review(self):
        c = self.category
        self.open_activity(QuizView(
            self, "%s study guide quiz" % c.name,
            lambda: sample_questions(c.review_questions(), 10)))

    def open_mixed(self):
        pool = [q for c in HISTORY for q in c.questions]
        self.open_activity(QuizView(
            self, "Mixed history quiz", lambda: sample_questions(pool, 10)))

    def save_guide(self):
        c = self.category
        docs = (GLib.get_user_special_dir(
            GLib.UserDirectory.DIRECTORY_DOCUMENTS) or os.path.expanduser("~"))
        name = re.sub(r"[^A-Za-z0-9]+", "-", c.name).strip("-")
        path = os.path.join(docs, "Sona Education",
                            "Study-guide-%s.txt" % name)
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(c.guide_text())
        except OSError as err:
            self.ctx.tell("Sorry, saving failed. %s" % err.strerror)
            return
        self.ctx.tell("Saved to %s" % path)

    def back(self):
        if self.stack.get_visible_child_name() == "menu" and self.category:
            self.show_and_focus()
        else:
            super().back()
