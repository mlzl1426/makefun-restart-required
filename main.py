"""Write the one-line honest restart popup to entry.txt.

Deterministic: the same bytes on every run, no clock, no randomness.
Local runs can redirect output with MAKEFUN_OUTPUT_DIR; the grader
runs with no override and reads /output/entry.txt.
"""

import os
from pathlib import Path

# The entry: a fake restore promise, counted out tab by tab, plus a
# snooze button that admits how the reminders actually behave.
LINE = (
    "Restart required: we'll 'restore everything' — 39 of your 40 tabs, "
    "a blank Untitled (47) due in an hour, and six fresh logins. "
    "[Restart now] [Remind me in 10 rude minutes]"
)


def output_dir() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(override) if override else Path("/output")


def main() -> None:
    if not 1 <= len(LINE) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(LINE)}")
    if not LINE.strip():
        raise ValueError("entry must not be only white space")
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
