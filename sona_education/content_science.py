# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026  Sona Education contributors
"""Science content: branches with lessons and quiz questions."""

from .common import Question as Q

# SCIENCE[name] = (description, [(lesson title, text)], [Question])
SCIENCE = {
    "Biology": (
        "The study of living things.",
        [("Cells: the building blocks of life",
          "All living things are made of cells. Some living things, like "
          "bacteria, have just one cell. Plants and animals have trillions. "
          "Cells have parts called organelles that do special jobs, such as "
          "the nucleus, which holds the cell's instructions."),
         ("Photosynthesis",
          "Plants make their own food using sunlight, water, and carbon "
          "dioxide. This process is called photosynthesis. It happens in the "
          "green parts of the plant, in structures called chloroplasts. "
          "Plants release oxygen as a byproduct, which animals need to "
          "breathe."),
         ("Food chains",
          "A food chain shows who eats whom. It starts with a producer, such "
          "as grass, which makes its own food. Herbivores eat the plants, and "
          "carnivores eat the herbivores. Decomposers like fungi break down "
          "dead things and return nutrients to the soil.")],
        [Q("What is the basic unit of life?",
           ["The atom", "The cell", "The organ", "The molecule"], 1,
           "All living things are made of cells."),
         Q("Which gas do plants release during photosynthesis?",
           ["Oxygen", "Carbon dioxide", "Nitrogen", "Helium"], 0,
           "Plants release oxygen."),
         Q("What do we call an animal that eats only plants?",
           ["Carnivore", "Herbivore", "Decomposer", "Producer"], 1,
           "Herbivores eat plants."),
         Q("Which part of a cell holds its instructions?",
           ["Nucleus", "Membrane", "Chloroplast", "Wall"], 0,
           "The nucleus holds the cell's genetic instructions."),
         Q("What do decomposers do?",
           ["Make food from sunlight", "Break down dead things",
            "Hunt other animals", "Produce oxygen"], 1,
           "Decomposers return nutrients to the soil.")]),
    "Chemistry": (
        "The study of matter and how it changes.",
        [("Atoms and elements",
          "Everything is made of tiny particles called atoms. An element is "
          "a substance made of only one kind of atom, such as oxygen, gold, "
          "or carbon. The periodic table organizes all of the known "
          "elements."),
         ("States of matter",
          "Matter usually exists as a solid, a liquid, or a gas. In a solid, "
          "particles are packed tightly. In a liquid, they slide past each "
          "other. In a gas, they move freely and spread out. Heating or "
          "cooling can change matter from one state to another."),
         ("Acids and bases",
          "Acids taste sour and bases feel slippery. The pH scale measures "
          "how acidic or basic something is. A pH of 7 is neutral, like pure "
          "water. Lower numbers are acids, like lemon juice. Higher numbers "
          "are bases, like soap. Never taste chemicals to test them.")],
        [Q("What is the chemical symbol for water?",
           ["CO2", "H2O", "O2", "NaCl"], 1,
           "Water is made of two hydrogen atoms and one oxygen atom."),
         Q("What is the pH of pure water?",
           ["1", "7", "10", "14"], 1,
           "A pH of 7 is neutral."),
         Q("What happens to particles in a gas?",
           ["They are packed tightly", "They move freely and spread out",
            "They never move", "They turn into solids"], 1,
           "Gas particles move freely."),
         Q("Which of these is an element?",
           ["Salt water", "Gold", "Air", "Sugar water"], 1,
           "Gold is made of only gold atoms."),
         Q("Lemon juice is which kind of substance?",
           ["An acid", "A base", "A metal", "A neutral liquid"], 0,
           "Lemon juice has a low pH, so it is an acid.")]),
    "Physics": (
        "The study of energy, forces, and motion.",
        [("Forces and motion",
          "A force is a push or a pull. Forces can start an object moving, "
          "stop it, or change its direction. Isaac Newton described three "
          "laws of motion. The first says an object keeps doing what it is "
          "doing unless a force acts on it."),
         ("Gravity",
          "Gravity is the force that pulls objects toward each other. The "
          "Earth's gravity pulls everything toward its center, which is why "
          "things fall down. The Moon has less gravity than Earth, so "
          "astronauts can jump much higher there."),
         ("Light and sound",
          "Light travels in waves and moves extremely fast, about three "
          "hundred thousand kilometers every second. Sound is made by "
          "vibrations and needs something like air or water to travel "
          "through, so it cannot travel through empty space.")],
        [Q("What is a force?",
           ["A push or a pull", "A kind of light", "A type of matter",
            "A measurement of time"], 0,
           "Forces are pushes and pulls."),
         Q("What pulls objects toward the center of the Earth?",
           ["Magnetism", "Friction", "Gravity", "Sound"], 2,
           "Gravity pulls objects toward the Earth."),
         Q("Which travels faster?",
           ["Sound", "Light", "A car", "A jet plane"], 1,
           "Light is by far the fastest."),
         Q("Can sound travel through empty space?",
           ["Yes", "No"], 1,
           "Sound needs a material such as air or water to travel."),
         Q("Who described the three laws of motion?",
           ["Isaac Newton", "Marie Curie", "Charles Darwin",
            "Thomas Edison"], 0,
           "Isaac Newton described the laws of motion.")]),
    "Earth Science": (
        "The study of our planet: rocks, weather, and oceans.",
        [("Layers of the Earth",
          "The Earth has four main layers. The thin outside layer is the "
          "crust, where we live. Beneath it is the thick mantle of hot rock. "
          "Then comes the liquid outer core and the solid inner core, which "
          "are mostly iron and nickel."),
         ("Rocks",
          "There are three main types of rock. Igneous rock forms when hot "
          "melted rock cools. Sedimentary rock forms when layers of sand and "
          "mud are pressed together over time. Metamorphic rock forms when "
          "heat and pressure change existing rock."),
         ("Weather and climate",
          "Weather is what the atmosphere is like today, such as sunny or "
          "rainy. Climate is the average weather in a place over many "
          "years. Weather is caused by the sun heating the air unevenly, "
          "which makes winds and moves moisture around.")],
        [Q("What is the thin outside layer of the Earth called?",
           ["Mantle", "Crust", "Core", "Atmosphere"], 1,
           "We live on the crust."),
         Q("Which type of rock forms from cooled melted rock?",
           ["Igneous", "Sedimentary", "Metamorphic", "Fossil"], 0,
           "Igneous rock forms from cooled magma or lava."),
         Q("What is climate?",
           ["Today's weather", "The average weather over many years",
            "A kind of storm", "The temperature at night"], 1,
           "Climate is long-term average weather."),
         Q("Which Earth layer is liquid?",
           ["The crust", "The outer core", "The inner core",
            "The surface"], 1,
           "The outer core is liquid metal."),
         Q("What does the sun's uneven heating of the air cause?",
           ["Earthquakes", "Tides", "Winds and weather", "Volcanoes"], 2,
           "Uneven heating makes winds and weather.")]),
    "Astronomy": (
        "The study of space, stars, and planets.",
        [("Our solar system",
          "Our solar system has one star, the Sun, and eight planets. In "
          "order from the Sun they are Mercury, Venus, Earth, Mars, Jupiter, "
          "Saturn, Uranus, and Neptune. Jupiter is the largest planet. "
          "Earth is the only planet known to have life."),
         ("The Moon and the seasons",
          "The Moon orbits the Earth about once a month, and its changing "
          "shape, called phases, depends on how much of its sunlit side we "
          "can see. Seasons happen because the Earth is tilted as it orbits "
          "the Sun, so different parts get more direct sunlight at different "
          "times of year."),
         ("Stars and galaxies",
          "Stars are huge balls of hot gas that make their own light. The "
          "Sun is a star. Billions of stars are grouped together in galaxies. "
          "Our galaxy is called the Milky Way. Space is so big that "
          "astronomers measure distances in light-years.")],
        [Q("How many planets are in our solar system?",
           ["Seven", "Eight", "Nine", "Ten"], 1,
           "There are eight planets."),
         Q("Which planet is the largest?",
           ["Earth", "Saturn", "Jupiter", "Neptune"], 2,
           "Jupiter is the largest planet."),
         Q("What causes the seasons?",
           ["The Earth's tilt", "The Moon", "The distance to the Sun only",
            "Clouds"], 0,
           "The tilt of the Earth causes the seasons."),
         Q("What is the name of our galaxy?",
           ["Andromeda", "The Milky Way", "The Sun", "Orion"], 1,
           "Our galaxy is the Milky Way."),
         Q("What is the Sun?",
           ["A planet", "A moon", "A star", "A comet"], 2,
           "The Sun is a star.")]),
    "Environmental Science": (
        "The study of nature and how people affect it.",
        [("Ecosystems",
          "An ecosystem is a community of living things and the "
          "non-living things around them, like water, soil, and sunlight. "
          "Forests, deserts, oceans, and ponds are all ecosystems. When one "
          "part changes, the whole ecosystem can be affected."),
         ("Renewable energy",
          "Renewable energy comes from sources that do not run out, like "
          "sunlight, wind, and flowing water. Fossil fuels such as coal and "
          "oil take millions of years to form and release carbon dioxide "
          "when they are burned. Using more renewable energy can reduce "
          "pollution."),
         ("Reduce, reuse, recycle",
          "You can help the environment with three simple actions. Reduce "
          "means to use less. Reuse means to use things again instead of "
          "throwing them away. Recycle means to turn old materials, like "
          "paper and metal, into new products.")],
        [Q("Which of these is a renewable energy source?",
           ["Coal", "Oil", "Wind", "Natural gas"], 2,
           "Wind will not run out."),
         Q("What does 'reuse' mean?",
           ["Use things again", "Throw things away", "Buy more",
            "Burn things"], 0,
           "Reusing means using things again."),
         Q("What is an ecosystem?",
           ["Only the animals in a place",
            "Living and non-living things interacting in a place",
            "A kind of weather", "A type of energy"], 1,
           "An ecosystem includes living things and their surroundings."),
         Q("Burning fossil fuels releases which gas?",
           ["Oxygen", "Helium", "Carbon dioxide", "Hydrogen"], 2,
           "Burning fossil fuels releases carbon dioxide."),
         Q("Which action is an example of recycling?",
           ["Turning old paper into new paper", "Leaving lights on",
            "Throwing away a bottle", "Buying a new bag"], 0,
           "Recycling turns old materials into new products.")]),
    "Human Body": (
        "The study of how our bodies work.",
        [("The skeleton and muscles",
          "An adult human has 206 bones that support the body and protect "
          "organs. Muscles are attached to bones and pull on them to make "
          "us move. The skull protects the brain and the rib cage protects "
          "the heart and lungs."),
         ("Heart and lungs",
          "The heart is a muscle that pumps blood around the body. Blood "
          "carries oxygen and nutrients to every cell. When you breathe in, "
          "your lungs take in oxygen, and when you breathe out, they remove "
          "carbon dioxide."),
         ("The senses and the brain",
          "We have five main senses: sight, hearing, smell, taste, and "
          "touch. Nerves carry signals from our senses to the brain, which "
          "makes sense of them and controls the rest of the body.")],
        [Q("About how many bones does an adult have?",
           ["106", "206", "306", "406"], 1,
           "An adult has 206 bones."),
         Q("What does the heart do?",
           ["Digests food", "Pumps blood", "Makes bones", "Filters air"], 1,
           "The heart pumps blood around the body."),
         Q("Which organ controls the body and makes sense of signals?",
           ["The brain", "The stomach", "The liver", "The skin"], 0,
           "The brain is the control center."),
         Q("What does the skull protect?",
           ["The heart", "The lungs", "The brain", "The stomach"], 2,
           "The skull protects the brain."),
         Q("Which gas do your lungs take in?",
           ["Oxygen", "Carbon dioxide", "Helium", "Methane"], 0,
           "We breathe in oxygen.")]),
}
