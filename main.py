#!/usr/bin/env python3
"""Entry for make.fun bounty: Restart Required to Update: The Honest One-Line Popup.

Writes one brutally honest restart-required popup line to entry.txt in
$MAKEFUN_OUTPUT_DIR when that environment variable is set, otherwise to
/output/entry.txt. Python 3 standard library only, deterministic, no network.
"""

import os
import sys
from pathlib import Path

# Chosen line, revised after the self-critique in CANDIDATES.md: the first
# draft ended on a vague "moves the weather widget"; the final gives the
# trivial update a precise measurement ("2 pixels") so the punchline lands
# harder, and keeps the resignation-email/boss screen-share scene that no
# stock entry will have. 195 characters, within the 199-character gate.
ENTRY_LINE = (
    "Restart required to install updates. We watched you open 40 tabs, "
    "half-type a resignation email, and join your boss's screen-share "
    "— then picked this second. It moves the weather widget 2 pixels."
)

MAX_CHARS = 199


def check_gate(line: str) -> None:
    """Local mirror of the sealed gate: 1-199 chars, one line, not blank."""
    if not line.strip():
        sys.exit("gate check failed: entry line is empty or only whitespace")
    if "\n" in line or "\r" in line:
        sys.exit("gate check failed: entry must be a single line")
    if len(line) > MAX_CHARS:
        sys.exit(
            f"gate check failed: entry is {len(line)} characters, "
            f"over the {MAX_CHARS}-character limit"
        )


def main() -> None:
    check_gate(ENTRY_LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
