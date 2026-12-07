# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026  Sona Education contributors
"""Typing lessons and typing knowledge questions."""

from .common import Question as Q

# (title, mode, text). mode "keys" spells the text key by key when read aloud;
# mode "words" reads whole words.
LESSONS = [
    ("Home row: F and J", "keys", "fff jjj fjf jfj ffj jjf fjfj jfjf"),
    ("Home row: D and K", "keys", "ddd kkk dkd kdk dfk jkd fdk kjd"),
    ("Home row: S and L", "keys", "sss lll sls lsl sdf lkj slk lsd"),
    ("Home row: A and semicolon", "keys", "aaa ;;; a;a ;a; asdf jkl; ad; sl;"),
    ("Home row: G and H", "keys", "ggg hhh ghg hgh gag hag gash hash"),
    ("Home row words", "words", "sad lad ask dad fall flask salad glass hall"),
    ("Top row: E and I", "keys", "eee iii eie iei die lie fed kid"),
    ("Top row: R and U", "keys", "rrr uuu rur uru rude sure lure fur"),
    ("Top row: T and Y", "keys", "ttt yyy tyt yty the they yet toy"),
    ("Top row: Q, W, O and P", "keys", "qqq www ooo ppp quip wow pop plow"),
    ("Bottom row: Z, X, C and V", "keys", "zzz xxx ccc vvv zinc cove vex fix"),
    ("Bottom row: B, N, M, comma and period", "keys",
     "bbb nnn mmm ,,, ... bin man mob ban."),
    ("Common words", "words",
     "the and you that was for are with his they have this from"),
    ("Numbers", "keys", "111 222 333 444 555 666 777 888 999 000 1234567890"),
    ("Capital letters", "words", "Sona Education helps me learn."),
    ("Short sentences", "words", "The quick brown fox jumps over the lazy dog."),
]

# Sentences used for the typing test, by level.
TEST_SENTENCES = [
    ["The cat sat on the mat.", "I like to read books.",
     "We play in the park."],
    ["Learning to type quickly takes practice every day.",
     "The library opens at nine in the morning.",
     "Please remember to save your work often."],
    ["Accurate typing is more valuable than speed, and speed will follow "
     "naturally with practice.",
     "Technology gives everyone new ways to learn, communicate, and share "
     "ideas."],
]

KEY_NAMES = {
    " ": "space", ";": "semicolon", ",": "comma", ".": "period",
    "'": "apostrophe", "-": "dash", "?": "question mark",
    "!": "exclamation mark", ":": "colon", "\"": "quote",
}

QUESTIONS = [
    Q("Which keys are the home row keys for your left hand?",
      ["A, S, D and F", "Q, W, E and R", "Z, X, C and V", "1, 2, 3 and 4"], 0,
      "Your left fingers rest on A, S, D and F."),
    Q("Which keys do your right fingers rest on?",
      ["J, K, L and semicolon", "U, I, O and P", "M, comma, period and slash",
       "7, 8, 9 and 0"], 0,
      "Your right fingers rest on J, K, L and semicolon."),
    Q("Which finger should press the space bar?",
      ["Either thumb", "The pinky", "The index finger",
       "The ring finger"], 0,
      "Use your thumb for the space bar."),
    Q("Which keys have small bumps to help you find the home row without "
      "looking?",
      ["F and J", "A and semicolon", "G and H", "Q and P"], 0,
      "F and J have bumps so you can feel where to place your fingers."),
    Q("Which finger types the letter D?",
      ["Left middle finger", "Left pinky", "Right index finger",
       "Left thumb"], 0,
      "D is typed with the left middle finger."),
    Q("What is the best way to get faster at typing?",
      ["Practice accurately every day", "Look at the keys",
       "Type as hard as you can", "Only type once a week"], 0,
      "Accuracy first, then speed will come."),
    Q("Which key do you hold to type a capital letter?",
      ["Shift", "Control", "Tab", "Escape"], 0,
      "Hold Shift with the opposite hand."),
    Q("What does WPM stand for?",
      ["Words per minute", "Wires per machine", "Write, print, mail",
       "Words per month"], 0,
      "WPM measures typing speed in words per minute."),
]
