# Sona Education

Accessible learning apps for **blind and sighted learners of all ages**, built with
Python and **GTK 3** and packaged for **NixOS**. Free software under the
**GNU GPL v3 or later**.

## Apps included

| App | What it offers | Quiz |
| --- | --- | --- |
| **Writing** | Writing studio with prompts, word count, read-back, save to Documents; writing tips | Grammar and punctuation quiz |
| **Math** | Unlimited practice in addition, subtraction, multiplication, division, or mixed | 10-question math quiz |
| **Reading** | Passages with comprehension questions, read aloud | Per-passage and mixed quizzes |
| **Spelling** | Hear a word, hear it in a sentence, type it, get letter-by-letter help | 10-word spelling test |
| **Typing** | Talking typing tutor: 16 guided lessons, every key spoken, mistakes rejected with the expected key announced, speed and accuracy report | Typing test and knowledge quiz |
| **Science** | Biology, Chemistry, Physics, Earth Science, Astronomy, Environmental Science, Human Body | Quiz per subject and a mixed quiz |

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
* Every control has an accessible name and description for screen readers such as **Orca**
  (via ATK / AT-SPI). Feedback labels use the ALERT role so changes are announced.
* Built-in speech (speech-dispatcher or espeak-ng) for sighted learners and for anyone
  without a screen reader. It is switched off automatically on first run if Orca is
  already running, and can be toggled in **Settings**.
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

## Publish to GitHub

```bash
gh auth login
bash scripts/push-to-github.sh rp/sona-education
```

## License

Copyright (C) 2026 Sona Education contributors. Licensed under the GNU General Public
License, version 3 or later. Run `bash scripts/fetch-license.sh` to place the full
license text in `LICENSE`.
