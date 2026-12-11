#!/usr/bin/env python3
"""Create a milestone from the template and print its path.

Called by `make new`, which opens what this prints. Keep it boring: adding
one must stay cheap, and anything that makes this script ask a question or
demand a decision is working against the repo.
"""

import datetime
import re
import sys
from pathlib import Path

from index import KINDS

ROOT = Path(__file__).resolve().parent.parent
FOLDERS = {label: folder for folder, label in KINDS.items()}


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def folder_for(kind):
    """Accept either the label (project) or the folder (projects)."""
    if kind in FOLDERS:
        return FOLDERS[kind]
    if kind in KINDS:
        return kind
    sys.exit(f"unknown kind {kind!r}. One of: {', '.join(sorted(FOLDERS))}")


def main(args):
    if len(args) < 2:
        sys.exit('usage: new.py <kind> <title...>   e.g. new.py project "Atlas"')

    folder = folder_for(args[0])
    title = " ".join(args[1:]).strip()
    name = slug(title)
    if not name:
        sys.exit("the title needs at least one letter or digit in it")

    path = ROOT / folder / f"{name}.md"
    if path.exists():
        sys.exit(f"{path.relative_to(ROOT)} already exists")

    template = (ROOT / "templates" / "milestone.md").read_text()
    this_month = datetime.date.today().strftime("%Y-%m")
    path.parent.mkdir(exist_ok=True)
    path.write_text(template.replace("TITLE", title).replace("WHEN", this_month))
    print(path)


if __name__ == "__main__":
    main(sys.argv[1:])
