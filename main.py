"""Emit a one-line joke about a Friday production deploy.

The line is assembled from small fragments so the timing gag
(push, page, punchline) stays easy to tweak without touching
the file-writing plumbing.
"""

import os
from pathlib import Path

OPENING = ("Pushed", "at", "4:58", "Friday,")
ESCALATION = ("paged", "at", "5:01")
TWIST = ("I", "didn't", "deploy", "code,")
PAYOFF = ("I", "deployed", "myself", "for", "the", "weekend.")


def join_words(words):
    """Join a fragment's words with single spaces."""
    return " ".join(words)


def build_line():
    """Assemble the entry from its four beats."""
    beats = [
        join_words(OPENING),
        join_words(ESCALATION) + " —",
        join_words(TWIST),
        join_words(PAYOFF),
    ]
    return " ".join(beats)


def main():
    line = build_line()
    assert 1 <= len(line) <= 140, f"entry length out of range: {len(line)}"
    assert "\n" not in line, "entry must be a single line"
    assert "  " not in line, "beat joins must not leave double spaces"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
