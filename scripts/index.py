#!/usr/bin/env python3
"""Rewrite README.md's timeline from the files on disk.

Each thing's date is read from a `**When:**` line in the file's own prose.
That is not the same as reading dates from git, and the difference matters: a
date in the file is part of the file tree, so the index stays a pure function
of the tree and `--check` keeps working. A date from `git log` would change
this script's output on the very commit that added the file, so the index
would be stale the moment it became correct.

Dates live in the prose for a second reason. If this script is ever lost or
broken, the date is still sitting there in plain sight, in a file anyone can
read without tooling. That is the whole point of the repo.

Run with `--check` to compare instead of writing.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
START = "<!-- index starts -->"
END = "<!-- index ends -->"

KINDS = {"projects": "project", "courses": "course", "notes": "note"}

WHEN_LINE = re.compile(r"^\s*-?\s*\*\*When:\*\*\s*(?P<value>.+?)\s*$", re.M)
WHEN_VALUE = re.compile(r"^\d{4}(-\d{2})?$")


def title_of(path):
    for line in path.read_text().splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    sys.exit(f"{path.relative_to(ROOT)} has no `# ` heading, so it has no title")


def when_of(path):
    found = WHEN_LINE.search(path.read_text())
    if not found:
        sys.exit(
            f"{path.relative_to(ROOT)} has no `**When:**` line, "
            "so it has no place on the timeline"
        )
    value = found.group("value")
    if not WHEN_VALUE.match(value):
        sys.exit(
            f"{path.relative_to(ROOT)} has `**When:** {value}`, "
            "which is not YYYY or YYYY-MM"
        )
    return value


def entries():
    """Only the three kind folders are content. Everything else at the root is not."""
    for folder, label in KINDS.items():
        directory = ROOT / folder
        if not directory.is_dir():
            continue
        for path in sorted(directory.glob("*.md")):
            yield when_of(path), title_of(path), path, label


def build():
    found = sorted(entries(), key=lambda e: e[1])
    found.sort(key=lambda e: e[0], reverse=True)

    lines = []
    year = None
    for when, title, path, label in found:
        if when[:4] != year:
            if year is not None:
                lines.append("")
            year = when[:4]
            lines += [f"## {year}", ""]
        lines.append(f"- [{title}]({path.relative_to(ROOT)}) — {label}")
    return "\n".join(lines).rstrip() + "\n"


def splice(body):
    text = README.read_text()
    if START not in text or END not in text:
        sys.exit(f"README.md needs both {START} and {END}")
    head, rest = text.split(START, 1)
    _, tail = rest.split(END, 1)
    return f"{head}{START}\n\n{body}\n{END}{tail}"


def main(args):
    wanted = splice(build())
    if README.read_text() == wanted:
        print("index is current")
        return
    if "--check" in args:
        sys.exit("README.md index is stale. Run `make index` and commit the result.")
    README.write_text(wanted)
    print("index rewritten")


if __name__ == "__main__":
    main(sys.argv[1:])
