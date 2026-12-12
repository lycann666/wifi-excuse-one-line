#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write one funny line: the Wi-Fi router's excuse for dropping the connection.

The line was chosen by a 20-candidate pairwise gate (see BUILD-BRIEF.md):
the router as a wronged worker — 214 days without a reboot, blinking through
every one — reframing the drop as its union break. It avoids the stock
premises the brief itself names (neighbour's microwave, weak signal, too many
devices) and the crowded neglected-firmware joke, which is where originality
is won in a large pairwise field.

Output contract (RULES.txt): one English line, 1-200 UTF-8 characters, not
only whitespace, written to /output/entry.txt.
"""

import os
import sys
from pathlib import Path

LINE = (
    "I've worked 214 days without a reboot, blinking through every one "
    "— that drop wasn't a fault, it was my union break."
)

MAX_CHARS = 200


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("line is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters, over the {MAX_CHARS} limit")
    line.encode("utf-8")  # must be valid UTF-8 text


def main() -> int:
    try:
        validate(LINE)
        out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE + "\n", encoding="utf-8")
        # Round-trip verify: what the judge reads is exactly the gated line.
        written = out.read_text(encoding="utf-8").rstrip("\n")
        validate(written)
        if written != LINE:
            raise ValueError("round-trip mismatch: file content differs from LINE")
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
