# Sona Education

Accessible learning apps for **blind and sighted learners of all ages**, built with
Python and **GTK 3** and packaged for **NixOS**. Free software under the
**GNU GPL v3 or later**.

## Apps included

* **History**: 21 kinds of history, each with lessons, a study guide and two quizzes.
  Native American, American, African American, immigrant, women's, blind and disability
  history, presidents, ancient civilizations, Greece and Rome, Europe, Asia, Africa, Latin
  America, the Middle East, the world wars, science, religions, the arts, Canada and the
  Pacific, medicine and daily life, and how to study history. Study guides can be saved
  as plain text to print or read in braille.
* **Writing**: writing studio with prompts, word count and read-back; tips; grammar quiz.
* **Math**: unlimited practice and a 10-question quiz.
* **Reading**: passages with comprehension questions, read aloud.
* **Spelling**: hear a word, type it, get letter-by-letter help; 10-word test.
* **Typing**: talking typing tutor with 16 lessons, a typing test and a quiz.
* **Science**: seven subjects with lessons and quizzes.

## Download for Android and Windows

Get these from the Releases page on GitHub:

* **Android**: `SonaEducation.apk`, made for TalkBack. It needs no internet and asks for no permissions.
* **Windows 10 and 11**: `SonaEducation-Setup.exe`, made for NVDA, JAWS and Narrator. It is
  not signed, so Windows may warn you: choose More info, then Run anyway.
  `SonaEducation-Windows.zip` needs no installing: unpack it and start `SonaEducation.exe`.

GTK 3 gives Windows screen readers nothing to read, so the Android and Windows versions
share an accessible page in `mobile/www` with the same lessons. Profiles there have no PIN.

Three levels (young 5-8, middle 9-13, advanced 14+) change the math problems, reading
passages, spelling words, writing prompts and typing tests.

## Profiles: sign in and keep your progress

On start-up learners **sign in**: pick a profile, create a new one, or continue as a guest
(nothing saved). A profile may have an optional PIN for shared computers. Each profile keeps
its own settings, best quiz scores, practice totals and finished typing lessons in
`~/.local/share/sona-education/users/<name>/`. Data is written after every change and again
when you quit, sign out or close the window, so nothing is lost. The PIN is stored only as a
salted hash and is a convenience lock, not strong security. Nothing leaves the computer.

## Settings

Grouped into **Learner level**, **Sound and speech** (spoken feedback, voice speed with a test
button, typing key echo, page announcements), **Text size and colors** (three sizes; standard,
white on black, black on white, yellow on black) and **Account and help** (keyboard help, reset,
sign out). Every control is labelled for screen readers, every change is spoken and applied
immediately.

## Accessibility

* Fully keyboard operable: **Tab / Shift+Tab**, **Enter**, mnemonics (**Alt+letter**),
  **Escape** to go back, **Ctrl+Q** to quit.
* Every control has an accessible name and description for screen readers such as **Linda** and **Orca**.
  Results are announced to the screen reader as they happen.
* In a quiz, press **1 to 4** or **A to D** to choose and **Enter** to submit. **F1** is help,
  **F5** repeats the last message, **Ctrl+Home** goes to the main menu, and **Ctrl+plus** and
  **Ctrl+minus** change the text size.
* Built-in speech (speech-dispatcher or espeak-ng) for sighted learners and for anyone
  without a screen reader. It is switched off automatically on first run if a screen
  reader is already running, and can be toggled in **Settings**.
* Large visible focus outline; text size up to 30 px; a high-contrast theme.

## Run / install on NixOS

```bash
# try it without installing (flakes)
nix run .

# or, without flakes
nix-build && ./result/bin/sona-education

# install into your user profile
bash scripts/install.sh
```

For built-in speech on NixOS add this to `configuration.nix` and rebuild:

```nix
services.speechd.enable = true;
```

Development shell: `nix develop` (or `nix-shell`), then `python -m sona_education`.
Content tests: `python tests/test_content.py`.

## Building the other versions

```bash
cd mobile/android && nix-shell sdk.nix --run ./build.sh
nix-shell -p curl unzip zip nsis librsvg imagemagick python3 --run windows/build.sh
```

## License

Copyright (C) 2026 Sona Education contributors. Licensed under the GNU General Public
License, version 3 or later. The full text is in `LICENSE`.
