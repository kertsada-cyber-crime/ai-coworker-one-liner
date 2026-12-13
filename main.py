#!/usr/bin/env python3
"""AI Coworker One-Liner Sprint (make.fun bounty).

Writes exactly one line — the funniest single line about working with
an AI coworker — to /output/entry.txt. Stdlib only, deterministic.
"""

import os

LINE = (
    "My AI coworker wrote the code, fixed the bug, and apologized "
    "— so now I just nod in standup like I helped."
)


def main() -> None:
    # Gate: bounty requires exactly one line of 1-120 characters.
    # The line is 106 characters: three quick actions, then the punch —
    # the human now just nods in standup as if they helped.
    assert 1 <= len(LINE) <= 120, f"line length {len(LINE)} out of range"
    assert "\n" not in LINE, "line must not contain a newline"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
