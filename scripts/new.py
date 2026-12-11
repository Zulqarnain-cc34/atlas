#!/usr/bin/env python3
"""Create an entry from the template and print its path.

Called by `make new`, which opens the path this prints. Keep it boring: the
whole point is that adding an entry costs one command and no decisions.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def main(args):
    if len(args) < 2:
        sys.exit('usage: new.py <topic> <title...>   e.g. new.py git "rebase onto"')

    topic = slug(args[0])
    title = " ".join(args[1:]).strip()
    name = slug(title)
    if not topic or not name:
        sys.exit("topic and title both need at least one letter or digit")

    path = ROOT / topic / f"{name}.md"
    if path.exists():
        sys.exit(f"{path.relative_to(ROOT)} already exists")

    path.parent.mkdir(exist_ok=True)
    template = (ROOT / "templates" / "til.md").read_text()
    path.write_text(template.replace("TITLE", title))
    print(path)


if __name__ == "__main__":
    main(sys.argv[1:])
