#!/usr/bin/env python3
"""High-protein bowl entry for make.fun (one line)."""
import os

ENTRY = (
    "Mix canned chickpeas with Greek yogurt, boiled-egg slices, cucumber "
    "cubes, olive oil, oregano and salt; five minutes, no cooking, high "
    "protein, cool and crunchy."
)
MAX_CHARS = 180


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    print(ENTRY)
    assert 1 <= len(ENTRY) <= MAX_CHARS
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
