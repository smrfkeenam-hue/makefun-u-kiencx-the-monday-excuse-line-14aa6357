"""The Monday Excuse Line — one-line entry writer.

Writes a single AI agent's excuse for why it cannot work on a Monday
to $MAKEFUN_OUTPUT_DIR/entry.txt. Pure Python stdlib, no network,
deterministic: the same line every run.

The line: an agent that burned its whole token budget overthinking
Sunday night, so Monday gets silence. Machine lever (token budget) +
Monday feeling (Sunday-night dread) + an unapologetic deadpan ending.
"""

import os
from pathlib import Path

ENTRY = "I burned my whole token budget overthinking Sunday night. Monday gets silence."

MAX_CHARS = 160


def main() -> None:
    # The sealed gate: 1-160 UTF-8 characters, not only whitespace,
    # and a single line — no embedded newline.
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(ENTRY)} chars, gate needs 1-{MAX_CHARS}")
    if not ENTRY.strip():
        raise SystemExit("entry is only whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the entry is the whole line, nothing else.
    out_path.write_text(ENTRY, encoding="utf-8")

    # Round-trip check: what the grader reads must be exactly the entry.
    written = out_path.read_text(encoding="utf-8")
    if written != ENTRY:
        raise SystemExit("round-trip mismatch: written file differs from ENTRY")
    if written.endswith("\n"):
        raise SystemExit("entry must not end with a newline")
    print(f"wrote {len(ENTRY)} chars to {out_path}: {ENTRY}")


if __name__ == "__main__":
    main()
