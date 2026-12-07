# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026  Sona Education contributors
"""Reading passages with comprehension questions."""

from .common import Question as Q

# PASSAGES[level] = list of (title, text, [Question, ...])
PASSAGES = [
    [
        ("The Little Seed",
         "Mia planted a tiny seed in a pot. She gave it water every day and "
         "put it near a sunny window. After one week, a small green sprout "
         "popped out of the soil. After a month, the sprout had grown into a "
         "tall plant with a yellow flower. Mia was very proud of her plant.",
         [Q("What did Mia plant?",
            ["A tiny seed", "A small tree", "A bean bag", "A rock"], 0,
            "The story says Mia planted a tiny seed."),
          Q("Where did Mia put the pot?",
            ["In the closet", "Near a sunny window", "Under her bed",
             "Outside in the rain"], 1,
            "The pot was near a sunny window so it got light."),
          Q("What color was the flower?",
            ["Red", "Blue", "Yellow", "White"], 2,
            "The plant grew a yellow flower.")]),
        ("Max the Dog",
         "Max is a brown dog who loves to play fetch. Every afternoon, he "
         "runs to the park with his family. He chases the red ball and brings "
         "it back. When he is tired, he drinks water and takes a nap under a "
         "big tree.",
         [Q("What game does Max love?",
            ["Hide and seek", "Fetch", "Tag", "Swimming"], 1,
            "Max loves to play fetch."),
          Q("What color is the ball?",
            ["Red", "Green", "Blue", "Orange"], 0,
            "Max chases the red ball."),
          Q("Where does Max take a nap?",
            ["On the couch", "In the car", "Under a big tree",
             "In his bed"], 2,
            "When he is tired he naps under a big tree.")]),
    ],
    [
        ("The Water Cycle",
         "Water on Earth is always moving in a cycle. The heat of the sun "
         "makes water in oceans, lakes, and rivers evaporate, which means it "
         "turns into an invisible gas called water vapor. As the vapor rises "
         "high into the sky, it cools down and condenses into tiny droplets "
         "that form clouds. When the droplets become heavy, they fall back to "
         "the ground as precipitation, such as rain, snow, or hail. The water "
         "then flows into rivers and oceans, and the cycle begins again.",
         [Q("What makes water evaporate?",
            ["The wind", "The heat of the sun", "The moon", "Cold air"], 1,
            "The heat of the sun makes water turn into vapor."),
          Q("What happens when water vapor cools in the sky?",
            ["It condenses into tiny droplets", "It disappears forever",
             "It turns into sand", "It falls as dust"], 0,
            "Cooling vapor condenses and forms clouds."),
          Q("Which of these is an example of precipitation?",
            ["Fog on the ground", "Snow", "A puddle", "Steam from a pot"], 1,
            "Rain, snow, and hail are all precipitation.")]),
        ("Honeybees",
         "Honeybees live in large groups called colonies. A single colony can "
         "have between twenty thousand and sixty thousand bees. Each colony "
         "has one queen who lays eggs, many female worker bees who collect "
         "food and care for the young, and a smaller number of male drones. "
         "When a worker finds a good patch of flowers, she returns to the hive "
         "and performs a waggle dance. The direction and length of the dance "
         "tell the other bees where the flowers are.",
         [Q("What is a group of honeybees called?",
            ["A herd", "A colony", "A flock", "A pack"], 1,
            "Honeybees live in colonies."),
          Q("What is the job of the queen bee?",
            ["Collecting nectar", "Guarding the hive", "Laying eggs",
             "Doing the waggle dance"], 2,
            "The queen lays the eggs for the colony."),
          Q("What does the waggle dance communicate?",
            ["That danger is near", "Where flowers can be found",
             "That the queen is gone", "That winter is coming"], 1,
            "The dance tells other bees the direction and distance of "
            "flowers.")]),
    ],
    [
        ("The Printing Press",
         "Around 1440, a German goldsmith named Johannes Gutenberg developed "
         "a printing press in Europe that used movable metal type. Before this "
         "invention, books were copied by hand by scribes, a slow process that "
         "made books rare and expensive. With the press, a printer could "
         "arrange individual letters into a page, print hundreds of copies, "
         "and reuse the letters again. Books became cheaper, literacy rose, "
         "and new ideas spread across Europe far more quickly than ever "
         "before, helping to fuel the Renaissance and the Reformation.",
         [Q("Who developed the movable type printing press in Europe?",
            ["Leonardo da Vinci", "Johannes Gutenberg", "Isaac Newton",
             "Galileo Galilei"], 1,
            "Johannes Gutenberg developed it around 1440."),
          Q("How were books made before the printing press?",
            ["By machines", "Copied by hand by scribes",
             "Printed on plastic", "Written by authors only once"], 1,
            "Scribes copied books by hand, which was slow."),
          Q("According to the passage, what was one result of the printing "
            "press?",
            ["Books became more expensive", "Fewer people learned to read",
             "Ideas spread more quickly", "Scribes became more important"], 2,
            "Cheaper books helped ideas spread faster.")]),
        ("Coral Reefs",
         "Coral reefs cover less than one percent of the ocean floor, yet "
         "they support roughly a quarter of all marine species. Corals are "
         "tiny animals that build hard limestone skeletons, and they depend on "
         "microscopic algae living inside their tissues for food and color. "
         "When the ocean becomes too warm, corals expel their algae, turn "
         "white, and may die. This process is called bleaching. Scientists "
         "warn that rising sea temperatures and pollution are putting many "
         "reefs at risk, which would endanger the fish and the coastal "
         "communities that depend on them.",
         [Q("What are corals?",
            ["Plants", "Rocks", "Tiny animals", "Types of algae"], 2,
            "The passage says corals are tiny animals."),
          Q("What causes coral bleaching?",
            ["Water that is too warm", "Too many fish",
             "Water that is too salty", "Heavy rainfall"], 0,
            "Warm water makes corals expel their algae, so they turn white."),
          Q("Why are coral reefs important?",
            ["They cover most of the ocean floor",
             "They support about a quarter of marine species",
             "They make the ocean warmer",
             "They produce limestone for building"], 1,
            "Reefs support roughly a quarter of all marine species.")]),
    ],
]
