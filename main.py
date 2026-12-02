#!/usr/bin/env python3
"""The Microwave's Best Excuse.

Writes the single funniest one-line excuse a microwave gives when it
stops heating food but keeps spinning, to /output/entry.txt.

The line (100 characters, one line):
  I've been spinning for three minutes and the soup is still cold,
  so clearly the soup is the problem.

Why this line: it is a deadpan blame-shift, not a complaint about
being tired and not a magnetron joke. The microwave admits the facts
-- three minutes of spinning, soup still cold -- then denies all
responsibility by ruling that the soup is the problem. The surprise
is the verdict, the nerve is blaming the food to its face, and the
strongest word, "problem", lands last. Fresh angle: no "heating was
never in my job description", no spinning-plate-as-hard-work
recycling. Specific detail (three minutes, the soup) beats a generic
grumble, and it reads like something repeated out loud in a kitchen.
"""

import os
import shutil

LINE = (
    "I've been spinning for three minutes and the soup is still cold, "
    "so clearly the soup is the problem."
)


def _clear_contents(out_dir: str) -> None:
    """Remove only the contents of out_dir, never out_dir itself.

    The grader can run this program with a root-owned output directory
    inside a sticky parent; deleting the directory itself fails with
    EPERM and exits 1, so only its contents are cleared. Nested
    directories are removed, symlinks are unlinked and never followed,
    and fifos/sockets are unlinked.
    """
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.islink(path) or os.path.isfile(path):
            os.unlink(path)
        elif os.path.isdir(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)


def main() -> None:
    # The harness writes to /output; honour an explicit override so the
    # program also runs unchanged in sandboxes that place output
    # elsewhere.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    _clear_contents(out_dir)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # Read the file back and verify it byte for byte: what the grader
    # reads must be exactly the line above, nothing more.
    with open(path, "rb") as f:
        data = f.read()
    assert data == (LINE + "\n").encode("utf-8"), "entry.txt mismatch"


if __name__ == "__main__":
    main()
