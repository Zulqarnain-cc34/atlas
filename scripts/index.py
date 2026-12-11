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

Every way this can fail says which file is wrong and why, rather than raising
a traceback, because the person reading it in ten years will not want to read
this source to understand the message.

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
WHEN_VALUE = re.compile(r"^\d{4}(-(0[1-9]|1[0-2]))?$")

# Every read and write names its encoding. Without it Python uses the locale's,
# and these files contain an em dash, so the script would die on a raw
# UnicodeDecodeError under a genuinely ASCII locale instead of saying anything
# useful.
ENCODING = "utf-8"


def shown(path):
    """A path as it appears in a link: relative, and always forward slashes."""
    return path.relative_to(ROOT).as_posix()


def title_of(path):
    for line in path.read_text(encoding=ENCODING).splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    sys.exit(f"{shown(path)} has no `# ` heading, so it has no title")


def when_of(path):
    found = WHEN_LINE.search(path.read_text(encoding=ENCODING))
    if not found:
        sys.exit(
            f"{shown(path)} has no `**When:**` line, so it has no place on the timeline"
        )
    value = found.group("value")
    if not WHEN_VALUE.match(value):
        sys.exit(
            f"{shown(path)} has `**When:** {value}`, which is not YYYY or YYYY-MM "
            "with a real month"
        )
    return value


def entries():
    """Only the three kind folders are content. Everything else at the root is not."""
    for folder, label in KINDS.items():
        directory = ROOT / folder
        if not directory.is_dir():
            continue
        for nested in sorted(
            p for p in directory.rglob("*.md") if p.parent != directory
        ):
            sys.exit(
                f"{shown(nested)} is nested inside {folder}/. Put one file per thing "
                f"directly in {folder}/, because the timeline would otherwise skip it "
                "without a word."
            )
        for path in sorted(directory.glob("*.md")):
            yield when_of(path), title_of(path), path, label


def build():
    found = sorted(entries(), key=lambda e: e[1].lower())
    found.sort(key=lambda e: e[0], reverse=True)

    lines = []
    year = None
    for when, title, path, label in found:
        if when[:4] != year:
            if year is not None:
                lines.append("")
            year = when[:4]
            lines += [f"## {year}", ""]
        lines.append(f"- [{title}]({shown(path)}) — {label}")
    return "\n".join(lines).rstrip() + "\n"


def readme_text():
    if not README.is_file():
        sys.exit(
            f"{shown(README) if README.exists() else 'README.md'} is missing, "
            "so there is nowhere to put the timeline"
        )
    return README.read_text(encoding=ENCODING)


def splice(body):
    text = readme_text()
    if START not in text or END not in text:
        sys.exit(f"README.md needs both {START} and {END}")
    if text.index(START) > text.index(END):
        sys.exit(
            f"README.md has {END} before {START}, so the markers are in the wrong "
            "order and there is no region between them"
        )
    head, rest = text.split(START, 1)
    _, tail = rest.split(END, 1)
    return f"{head}{START}\n\n{body}\n{END}{tail}"


def main(args):
    wanted = splice(build())
    if readme_text() == wanted:
        print("index is current")
        return
    if "--check" in args:
        sys.exit("README.md index is stale. Run `make index` and commit the result.")
    README.write_text(wanted, encoding=ENCODING)
    print("index rewritten")


if __name__ == "__main__":
    main(sys.argv[1:])
