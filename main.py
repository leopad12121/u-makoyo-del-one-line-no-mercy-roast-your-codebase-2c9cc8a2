#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes a single-sentence roast of a messy codebase to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Stdlib only, deterministic, no network. The gate requires UTF-8 text of
1 to 180 characters, not only white space.
"""

import os

ENTRY = (
    "The TODOs from 2019 outnumber the tests 47 to 3, "
    "and the only passing one is named test_works_on_my_machine."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
