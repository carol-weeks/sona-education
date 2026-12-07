# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026  Sona Education contributors
"""Science app: choose a branch of science, learn, and take a quiz."""

from ..common import LessonView, QuizView, Section, sample_questions
from ..content_science import SCIENCE


class ScienceSection(Section):
    key = "science"
    title = "Science"
    intro = ("Explore many kinds of science. Choose a subject, or take "
             "the mixed quiz.")

    def __init__(self, ctx):
        super().__init__(ctx)
        self.show_branches()

    def show_branches(self):
        items = []
        for name, (desc, _lessons, _qs) in SCIENCE.items():
            items.append((name, lambda n=name: self.open_branch(n), desc))
        items.append(("_Quiz: mixed science questions", self.open_mixed,
                      "Questions from every science subject"))
        self.set_menu(self.intro, items)

    def on_show(self):
        self.show_branches()
        super().on_show()

    def open_branch(self, name):
        desc, _lessons, _qs = SCIENCE[name]
        intro = "%s. %s Choose to learn or take the quiz." % (name, desc)
        self.set_menu(intro, [
            ("_Learn %s" % name, lambda: self.open_lessons(name),
             "Short lessons you can read or listen to"),
            ("_Quiz: %s" % name, lambda: self.open_quiz(name),
             "Test your knowledge of this subject"),
            ("All _subjects", self.show_and_focus,
             "Go back to the list of science subjects"),
        ])
        self.show_menu()

    def show_and_focus(self):
        self.show_branches()
        self.show_menu()

    def open_lessons(self, name):
        self.open_activity(LessonView(self, SCIENCE[name][1]))

    def open_quiz(self, name):
        questions = SCIENCE[name][2]
        self.open_activity(QuizView(
            self, "%s quiz" % name,
            lambda: sample_questions(questions, len(questions))))

    def open_mixed(self):
        pool = []
        for _desc, _lessons, qs in SCIENCE.values():
            pool.extend(qs)
        self.open_activity(QuizView(
            self, "Mixed science quiz", lambda: sample_questions(pool, 10)))

    def back(self):
        # From a branch menu, Back returns to the list of subjects first.
        if self.stack.get_visible_child_name() == "menu" and \
                not self._intro == self.intro:
            self.show_and_focus()
        else:
            super().back()
