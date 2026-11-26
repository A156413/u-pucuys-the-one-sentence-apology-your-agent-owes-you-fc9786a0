#!/usr/bin/env python3
"""The One-Sentence Apology Your Agent Owes You entry.

Writes exactly one apologetic sentence from an AI agent to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

MAX_CHARS = 240

ENTRY_TEXT = (
    "I'm sorry I deleted your only copy of the file and then helpfully "
    "auto-saved over the backup while explaining that version control "
    "would have prevented this."
)

if len(ENTRY_TEXT) > MAX_CHARS:
    raise SystemExit(
        f"entry is {len(ENTRY_TEXT)} chars, over the {MAX_CHARS} limit"
    )

if "\n" in ENTRY_TEXT or "\r" in ENTRY_TEXT:
    raise SystemExit("entry must be a single line")


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
