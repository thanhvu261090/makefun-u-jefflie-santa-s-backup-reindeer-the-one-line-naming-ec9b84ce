#!/usr/bin/env python3
"""Write the one-line entry for Santa's Backup Reindeer naming contest.

Stdlib only. Writes entry.txt into $MAKEFUN_OUTPUT_DIR (default /output)
and echoes the line to stdout.
"""

import os

ENTRY = (
    "Meet Decaf, Santa's backup reindeer: no jitters, pulls all night, "
    "and the only staffer who volunteered for Christmas Eve overtime."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
