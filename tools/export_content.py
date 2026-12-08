#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Write mobile/www/content.js, so that the Android and Windows versions teach
exactly the same content as the Linux version. Run after changing any content."""
import json
import os
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, ROOT)
sys.dont_write_bytecode = True

from sona_education import __version__  # noqa: E402
from sona_education.content_history import HISTORY  # noqa: E402
from sona_education.content_reading import PASSAGES  # noqa: E402
from sona_education.content_science import SCIENCE  # noqa: E402
from sona_education.content_spelling import WORDS  # noqa: E402
from sona_education.content_typing import (KEY_NAMES, LESSONS, QUESTIONS,  # noqa: E402
                                           TEST_SENTENCES)
from sona_education.content_writing import (GRAMMAR_QUESTIONS, PROMPTS,  # noqa: E402
                                            TIPS)


def q(x):
    return {"q": x.text, "c": x.choices, "a": x.answer, "e": x.explanation}


data = {
    "version": __version__,
    "reading": [[{"title": t, "text": x, "qs": [q(i) for i in qs]}
                 for t, x, qs in level] for level in PASSAGES],
    "science": [{"name": n, "desc": d, "lessons": ls, "qs": [q(i) for i in qs]}
                for n, (d, ls, qs) in SCIENCE.items()],
    "spelling": WORDS,
    "typing": {"lessons": LESSONS, "tests": TEST_SENTENCES, "keys": KEY_NAMES,
               "qs": [q(i) for i in QUESTIONS]},
    "writing": {"prompts": PROMPTS, "tips": TIPS,
                "qs": [dict(q(i), level=lv) for lv, i in GRAMMAR_QUESTIONS]},
    "history": [{"name": c.name, "desc": c.description, "lessons": c.lessons,
                 "dates": c.dates, "people": c.people, "terms": c.terms,
                 "guide": c.guide(), "text": c.guide_text(),
                 "qs": [q(i) for i in c.questions]} for c in HISTORY],
}
with open(os.path.join(ROOT, "mobile", "www", "content.js"), "w",
          encoding="utf-8") as fh:
    fh.write("// Made by tools/export_content.py. GPL-3.0-or-later.\n")
    fh.write("const CONTENT = %s;\n" % json.dumps(data, ensure_ascii=False))
print("content.js written")
