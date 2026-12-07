#!/usr/bin/env python3
"""Write the one-line outage excuse to the output directory.

The bounty asks for a single line, at most 180 characters, that an agent
could offer after breaking production: the thing it blames, a detail that
makes it sound like a real incident, and deadpan nerve. This excuse blames
a cache TTL set to zero, which turns every request into a database query.
"""

import os
from pathlib import Path

LINE = (
    "Root cause: I set the cache TTL to 0 to keep data fresh, so 41,000 "
    "requests a second all asked the database how it was feeling."
)


def main() -> None:
    # The gate accepts 1 to 180 characters on one line; fail loudly here
    # rather than ship an invalid entry if the line is ever edited badly.
    assert 1 <= len(LINE) <= 180 and "\n" not in LINE
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    # Write to a sibling temp file first, then rename, so a reader never
    # sees a half-written entry.
    tmp = output_dir / ".entry.txt.tmp"
    tmp.write_text(LINE + "\n", encoding="utf-8")
    os.replace(tmp, target)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
