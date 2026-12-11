#!/usr/bin/env python3
"""Rewrite README.md's index from the files on disk.

The index deliberately carries no dates. It would be easy to read each
entry's date from `git log` and print it here, but then committing an entry
would change what the generator produces, so the index would be stale the
moment it was correct and `--check` would fail on every commit. Keeping the
index a pure function of the file tree is what makes the check meaningful.

Dates still exist, in git, which is the one place they cannot drift. Use
`--recent` (or `make recent`) when you want them.

Run with `--check` to compare instead of writing. That is what CI does.
"""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
START = "<!-- index starts -->"
END = "<!-- index ends -->"
NOT_TOPICS = {"scripts", "templates", "log", "courses"}
COURSES = ROOT / "courses"


def topics():
    for folder in sorted(p for p in ROOT.iterdir() if p.is_dir()):
        if folder.name.startswith(".") or folder.name in NOT_TOPICS:
            continue
        files = sorted(folder.glob("*.md"))
        if files:
            yield folder.name, files


def title_of(path):
    for line in path.read_text().splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    sys.exit(f"{path.relative_to(ROOT)} has no `# ` heading, so it has no title")


def courses():
    """Courses are listed on their own. One is a thing worked through, not a fact."""
    return sorted(COURSES.glob("*.md")) if COURSES.is_dir() else []


def build():
    lines = []
    if found := courses():
        lines += ["## Courses", ""]
        lines += [f"- [{title_of(p)}]({p.relative_to(ROOT)})" for p in found]
        lines.append("")

    count = 0
    by_topic = []
    for topic, files in topics():
        by_topic += [f"### {topic}", ""]
        for path in files:
            count += 1
            by_topic.append(f"- [{title_of(path)}]({path.relative_to(ROOT)})")
        by_topic.append("")

    plural = "entry" if count == 1 else "entries"
    lines += ["## Entries", "", f"_{count} {plural} and counting._", ""] + by_topic
    return "\n".join(lines).rstrip() + "\n"


def splice(body):
    text = README.read_text()
    if START not in text or END not in text:
        sys.exit(f"README.md needs both {START} and {END}")
    head, rest = text.split(START, 1)
    _, tail = rest.split(END, 1)
    return f"{head}{START}\n\n{body}\n{END}{tail}"


def add_dates():
    """Each entry's path mapped to the date it was added, in one pass of history."""
    log = subprocess.run(
        ["git", "log", "--diff-filter=A", "--name-only", "--format=%x00%ad", "--date=short"],
        cwd=ROOT,
        capture_output=True,
        text=True,
    ).stdout
    dates = {}
    date = None
    for line in log.splitlines():
        if line.startswith("\0"):
            date = line[1:]
        elif line.strip():
            dates.setdefault(line.strip(), date)
    return dates


def show_recent(limit=20):
    dates = add_dates()
    found = [
        (dates.get(str(p.relative_to(ROOT)), "uncommitted"), p)
        for _, files in topics()
        for p in files
    ]
    for date, path in sorted(found, reverse=True)[:limit]:
        print(f"{date}  {title_of(path)}  ({path.relative_to(ROOT)})")


def main(args):
    if "--recent" in args:
        show_recent()
        return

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
