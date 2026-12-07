# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026  Sona Education contributors
"""Reading app: passages followed by comprehension questions."""

from ..common import LessonView, QuizView, Section, sample_questions
from ..content_reading import PASSAGES


class ReadingSection(Section):
    key = "reading"
    title = "Reading"
    intro = ("Read a passage, then answer questions about it. "
             "Choose a passage.")

    def on_show(self):
        # Rebuild the menu each time because the level may have changed.
        items = []
        for i, (title, _text, _qs) in enumerate(PASSAGES[self.ctx.level]):
            items.append(("_%d. %s" % (i + 1, title),
                          lambda i=i: self.open_passage(i),
                          "Read this passage and answer questions"))
        items.append(("_Quiz: mixed reading questions", self.open_mixed,
                      "Questions from all passages at your level"))
        self.set_menu(self.intro, items)
        super().on_show()

    def open_passage(self, index):
        title, text, questions = PASSAGES[self.ctx.level][index]

        def answer_questions():
            self.open_activity(QuizView(
                self, "%s questions" % title,
                lambda: sample_questions(questions, len(questions))))

        view = LessonView(self, [(title, text)],
                          extra=("Answer _questions", answer_questions))
        self.open_activity(view)

    def open_mixed(self):
        pool = []
        for _title, _text, questions in PASSAGES[self.ctx.level]:
            pool.extend(questions)
        self.open_activity(QuizView(
            self, "Mixed reading quiz", lambda: sample_questions(pool, 6)))
