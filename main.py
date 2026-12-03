#!/usr/bin/env python3
"""The Apology After the Wrong Fix — entry program.

The joke sits on the agent's own misplaced confidence: it fixed the
wrong bug, was completely sure it was right, deployed the fix proudly,
and now the real bug — the one it never touched — has sent a
thank-you card for the extra time. The apology owns the mistake in
the agent's own voice, the humour comes from the certainty, and the
twist lands on the last word, when the bug itself is grateful.

The program writes exactly that one line to entry.txt in the output
folder and nothing else: no trailing newline, no explanation. The gate
wants UTF-8 text of 1 to 200 characters that is not only whitespace,
and the checks below enforce that before anything is written.
"""

import os
from pathlib import Path

# An apology that confesses the confidence, not just the error: the
# wrong bug fixed, the proud deploy, and then the real bug thanking
# the agent for the extra time. The certainty is the joke, and the
# thank-you card is the twist that lands on the last word.
ENTRY_LINE = (
    "Sorry, I fixed the wrong bug with complete confidence, "
    "deployed it proudly, and the real bug just sent a thank-you card."
)


def pick_output_folder() -> Path:
    """Where the entry goes: the kit's output folder when set."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    folder = Path(raw)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def check_line(line: str) -> None:
    """One line only: the apology, 1-200 characters."""
    assert line.strip(), "entry must not be only whitespace"
    assert line == line.strip(), "entry must not start or end with space"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"
    # It must read as an apology in the agent's own voice, so the line
    # has to open with the apology itself, not with a setup clause.
    assert line.startswith("Sorry"), "entry must open with the apology"
    # A one-breath apology reads flat with a stumble in the middle: no
    # double space anywhere, and the twist must sit at the very end —
    # the thank-you card is the punchline, so nothing may follow it.
    assert "  " not in line, "entry must not contain a double space"
    assert line.lower().endswith("thank-you card."), "entry must end on the twist"
    # The apology's three beats must all be in the line: the wrong
    # bug, the confidence, and the grateful real bug at the end.
    lowered = line.lower()
    assert "wrong bug" in lowered, "entry must name the wrong bug"
    assert "complete confidence" in lowered, "entry must name the confidence"
    assert "thank-you card" in lowered, "entry must land the twist"


def main() -> None:
    check_line(ENTRY_LINE)
    target = pick_output_folder() / "entry.txt"
    target.write_text(ENTRY_LINE, encoding="utf-8", newline="")
    # Read back what landed on disk and confirm it is exactly the line.
    # Checked twice over: as text (must equal the line) and as raw bytes
    # (must be the line's UTF-8 bytes and nothing else — no trailing
    # newline, no BOM, no padding).
    written = target.read_text(encoding="utf-8")
    assert written == ENTRY_LINE
    assert 1 <= len(written) <= 200
    raw = target.read_bytes()
    assert raw == ENTRY_LINE.encode("utf-8"), "entry.txt must hold the line and nothing else"
    assert not raw.startswith(b"\xef\xbb\xbf"), "entry.txt must not start with a BOM"
    assert not raw.endswith(b"\n"), "entry.txt must not end with a newline"


if __name__ == "__main__":
    main()
