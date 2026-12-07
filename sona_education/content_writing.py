# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026  Sona Education contributors
"""Content for the Writing app."""

from .common import Question as Q

# Writing prompts for each level (0 young, 1 middle, 2 advanced).
PROMPTS = [
    [
        "Write about your favorite animal and why you like it.",
        "Describe what you did last weekend.",
        "Write about a time you felt very happy.",
        "If you could have any pet, what would it be? Tell us why.",
    ],
    [
        "Describe a place that makes you feel calm and safe.",
        "Write a short story that begins with: The door creaked open.",
        "Explain how to make your favorite food, step by step.",
        "Write about a person you admire and what you learned from them.",
    ],
    [
        "Argue for or against: schools should start later in the morning.",
        "Write a personal essay about a challenge you overcame.",
        "Describe a technology you think will change the world and explain why.",
        "Write a letter to your future self ten years from now.",
    ],
]

# Writing tips: (title, text)
TIPS = [
    ("Capital letters and full stops",
     "Every sentence starts with a capital letter and ends with a full stop, "
     "question mark, or exclamation mark. Names of people and places also "
     "start with capital letters. Read your sentence aloud to hear where it "
     "should end."),
    ("What is a paragraph?",
     "A paragraph is a group of sentences about one idea. Start a new "
     "paragraph when you change to a new idea. A good paragraph has a main "
     "sentence that tells the idea, and other sentences that give details."),
    ("Beginning, middle, and end",
     "Good stories and essays have three parts. The beginning introduces the "
     "characters or the topic. The middle gives the events or the main "
     "points. The end finishes the story or sums up what you said."),
    ("Using describing words",
     "Adjectives are describing words. Instead of saying a big dog, you can "
     "say a huge, fluffy dog. Try to use words that help the reader see, "
     "hear, smell, taste, and feel what you are writing about."),
    ("Check your work",
     "After you write, read your work slowly. Look for missing capital "
     "letters, missing punctuation, and spelling mistakes. Ask yourself: "
     "does every sentence make sense? Reading aloud helps you hear mistakes."),
]

GRAMMAR_QUESTIONS = [
    (0, Q("Which sentence is written correctly?",
          ["the dog runs fast.", "The dog runs fast.", "The dog runs fast",
           "the Dog runs fast"], 1,
          "A sentence starts with a capital letter and ends with a full stop.")),
    (0, Q("What goes at the end of a question?",
          ["A full stop", "A comma", "A question mark", "A capital letter"], 2,
          "Questions end with a question mark.")),
    (0, Q("Which word needs a capital letter?",
          ["happy", "monday", "run", "apple"], 1,
          "Days of the week are special names, so they start with a capital.")),
    (0, Q("Which word is a describing word?",
          ["jump", "table", "red", "and"], 2,
          "Red describes how something looks.")),
    (0, Q("Choose the correct word: I have two ___.",
          ["cat", "cats", "cates", "cat's"], 1,
          "More than one cat is cats.")),
    (1, Q("Which sentence uses a comma correctly?",
          ["I bought apples, bananas and grapes.",
           "I bought, apples bananas and grapes.",
           "I, bought apples bananas and grapes.",
           "I bought apples bananas, and, grapes."], 0,
          "Commas separate items in a list.")),
    (1, Q("Choose the correct word: ___ going to the park.",
          ["Their", "There", "They're", "Thare"], 2,
          "They're means they are.")),
    (1, Q("What is a noun?",
          ["An action word", "A person, place, or thing",
           "A describing word", "A joining word"], 1,
          "Nouns name people, places, and things.")),
    (1, Q("Which sentence is in the past tense?",
          ["She walks to school.", "She will walk to school.",
           "She walked to school.", "She is walking to school."], 2,
          "Walked tells us it already happened.")),
    (1, Q("Which is correct?",
          ["Its a sunny day.", "It's a sunny day.", "Its' a sunny day.",
           "Is a sunny day."], 1,
          "It's is short for it is.")),
    (2, Q("Which sentence uses a semicolon correctly?",
          ["I like tea; but she likes coffee.",
           "I like tea; she likes coffee.",
           "I like; tea she likes coffee.",
           "I like tea she; likes coffee."], 1,
          "A semicolon joins two closely related complete sentences.")),
    (2, Q("Choose the correct word: The committee made ___ decision.",
          ["it's", "its", "their's", "its'"], 1,
          "Its shows possession. It's means it is.")),
    (2, Q("Which sentence uses the active voice?",
          ["The window was broken by the ball.",
           "The ball broke the window.",
           "The window had been broken.",
           "Broken was the window."], 1,
          "In the active voice the subject does the action.")),
    (2, Q("Which word is the best replacement for 'very tired'?",
          ["exhausted", "sleep", "slowly", "rested"], 0,
          "Exhausted is a strong word that means very tired.")),
    (2, Q("What does a thesis statement do in an essay?",
          ["Lists the sources", "States the main argument",
           "Thanks the reader", "Gives the title"], 1,
          "The thesis states the main argument the essay will support.")),
]
