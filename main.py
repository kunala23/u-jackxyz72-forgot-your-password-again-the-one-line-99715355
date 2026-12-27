#!/usr/bin/env python3
"""Forgot your password again: exactly one funny excuse line.

The line is at most 140 characters and carries one believable personal
detail. It is written to entry.txt inside MAKEFUN_OUTPUT_DIR (falling
back to /output) and printed. Deterministic, standard library only.
"""

import os
from pathlib import Path

EXCUSE = (
    "I changed it after my cat walked across the keyboard, so it's "
    "either her masterpiece or the vet's phone number backwards."
)
LIMIT = 140


def main() -> None:
    if len(EXCUSE) > LIMIT:
        raise SystemExit(f"excuse too long: {len(EXCUSE)} > {LIMIT}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
