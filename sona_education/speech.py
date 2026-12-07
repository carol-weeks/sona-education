# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026  Sona Education contributors
"""Built-in speech output using speech-dispatcher (spd-say) or espeak-ng."""

import shutil
import subprocess


class Speaker:
    """Speaks text aloud. Falls back silently when no speech engine exists."""

    def __init__(self):
        self.enabled = True
        self.rate = 0  # -100 (slow) .. 100 (fast)
        if shutil.which("spd-say"):
            self._engine = "spd"
        elif shutil.which("espeak-ng"):
            self._engine = "espeak"
        else:
            self._engine = None
        self._proc = None

    @property
    def available(self):
        return self._engine is not None

    def say(self, text, interrupt=True, force=False):
        """Speak text. `force` speaks even if spoken feedback is switched off
        (used when the learner explicitly presses a "Read aloud" button)."""
        if not text or not self._engine or not (self.enabled or force):
            return
        if interrupt:
            self.stop()
        try:
            if self._engine == "spd":
                subprocess.Popen(
                    ["spd-say", "-r", str(int(self.rate)), "--", text],
                    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            else:
                self._proc = subprocess.Popen(
                    ["espeak-ng", "-s", str(175 + int(self.rate)), "--", text],
                    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except OSError:
            pass

    def say_char(self, name, char_mode=True):
        """Speak a single keystroke (letter echo for the typing tutor)."""
        if not self._engine or not self.enabled:
            return
        self.stop()
        try:
            if self._engine == "spd" and char_mode and len(name) == 1:
                subprocess.Popen(
                    ["spd-say", "-r", str(int(self.rate)), "-c", "--", name],
                    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            else:
                self.say(name, interrupt=False)
        except OSError:
            pass

    def stop(self):
        if not self._engine:
            return
        try:
            if self._engine == "spd":
                subprocess.run(["spd-say", "-C"], timeout=2,
                               stdout=subprocess.DEVNULL,
                               stderr=subprocess.DEVNULL)
            elif self._proc and self._proc.poll() is None:
                self._proc.terminate()
        except (OSError, subprocess.SubprocessError):
            pass
