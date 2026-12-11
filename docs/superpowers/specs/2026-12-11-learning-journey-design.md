# A learning journey that still works in 2046

Design, 2026-12-11. Repo: `Zulqarnain-cc34/atlas`, renamed from `til`.

**Approved decisions are recorded here. Four came from the owner on
2026-12-11 and are marked OWNER; the rest are the author's calls, marked
CALL. A reviewer that could not reach the owner twice proposed deleting the
timeline and once fabricated the owner's answers; both were discarded. The
timeline stays.**

## Intent

One place that centralizes what I have built and timelines what I have
learned, personal and detailed, so that **I** can rediscover my own path
years from now. In the owner's words: "a journey for myself to rediscover."

The reader is the owner, later. Not a recruiter, not a stranger. The shop
window already exists and is the profile README at
`Zulqarnain-cc34/Zulqarnain-cc34`, whose featured projects were refreshed on
2026-12-11.

## Why now, and why this shape

Two earlier attempts in this repo failed, and both failures are informative:

- **Ten "today I learned" entries** were written and then deleted. They
  recorded facts (ruff formats Markdown, `python -I` drops the script
  directory). Facts are not a journey, and they were not the owner's own
  notes.
- **A project page for python-course** was rejected with "no, it's a course I
  learned." The course is a thing *gone through*, not a thing *produced*.

So the unit here is a **milestone**: something worked through, with a date and
a story. Not a fact, and not a portfolio tile.

## The name

**OWNER:** rename away from `til`. The repo centralizes repos, projects,
learning and courses, and `til` names a convention this design lists as a
non-goal.

**CALL: `atlas`.** A map of the owner's own territory. Short, ages well, and
claims neither "fact log" nor "portfolio". Costs: the GitHub rename (which
leaves a redirect), the one line merged into the profile README on
2026-12-11, the local clone path, the repo description, and the two records
named under "Elsewhere" below.

## Goals

1. **Centralize.** One entry point to everything built and studied.
2. **Timeline.** Chronological, so the path itself is visible.
3. **Self-sufficient entries.** Every file still means something with every
   link in it dead.
4. **Zero-maintenance durability.** Readable and correct in 10 to 20 years
   with nobody touching it.
5. **Personal and detailed.** Written for the owner, in their voice, at
   whatever length the thing deserves.

## What is in scope

**OWNER:** the 2020 clone era is out. Those are tutorial follow-alongs
(youtube, WhatsApp, facebook, Spotify, amazon, Discord, tiktok,
Covid-Tracker), mostly without descriptions, and there is nothing to
rediscover in them.

In scope, two eras:

- **2026:** python-course, this repo, NoterPiper, reflex-rockets, Mazes,
  chess, Quadtree, Smart_Rockets.
- **2022 to 2025:** the ML and RAG work (MoleVision, StyleGenius,
  Neural-Network-From-Scratch, Wolframalpha_Langchain, rag, Rag_Project,
  Registration_Number_fraud, LetsChat) and the p5.js set (SkySwarm,
  Flocking, julia).

Excluded beyond the 2020 era: forks (github-stats, chatgpt-server,
STAIR-actions), `fonts`, and `dotfiles`, which is off limits by standing
instruction.

**Depth, per the owner's "it's just a record or marker":** everything in
scope gets a line on the timeline. Only the things there is something to say
about get a file with real prose. A one-line entry on the timeline with no
file behind it is a legitimate end state, not a gap to fill later.

## Non-goals

- A portfolio or shop window. That is the profile README. **OWNER:** the
  files here are the record; the profile stays the showcase. Neither
  generates the other, and overlap between them is fine.
- A "today I learned" fact log. Tried and deleted.
- A published website. No MkDocs, no GitHub Pages, not now. Revisit if the
  repo ever has enough in it to be worth reading as a site.
- An archive of the things themselves. Considered as Option 2 and rejected.
- Anything about dotfiles. That repo is off limits by standing instruction.

## Anti-goals

Things that would make this a failure even if it technically worked:

- **It becomes a chore.** If adding a milestone takes real effort, it stops
  happening, and a journey with a two-year gap in it is not a journey.
- **It depends on something a third party can switch off.** No hotlinked
  images, no badge services, no CDN, no analytics.
- **An entry that is a title and a link.** In 2046 that is a dead link and a
  title, which tells the owner nothing.
- **python-course's discipline gets applied here.** That repo enforces every
  claim with a test because a wrong claim there misleads a stranger. A wrong
  claim here misleads the owner, who can fix the file. Enforcement would raise
  the cost per entry, which is the one thing that must stay near zero.

## Constraints

- **Markdown in git, readable with no tooling.** `git clone` is a complete,
  working copy. No build step is required to read anything.
- **No GitHub Action.** Removed deliberately; see the approaches below.
- **The generator is standard-library Python only**, no dependencies, no
  network. It is a convenience; the content never depends on it running.
- **Committed images only.** Never an `<img src="http...">`.
- **The owner's git workflow applies:** branch, PR, squash-merge, Conventional
  Commits, no AI attribution.
- **OWNER: the required `index` status check comes off branch protection.**
  It must happen in the same sitting the workflow is deleted, because in the
  gap nothing can merge. Everything else stays: PR required, 0 approvals, no
  force-push, no deletion, admin enforcement on.

## Approaches considered

**Option 1 — Text that stands alone.** *(chosen)*
Plain Markdown, one file per milestone, generated timeline in the README.
Each entry written to survive its own dead links. Keep the stdlib index
generator, delete the GitHub Action.
Trade-off: nothing mechanically enforces that the committed index matches the
files, so it can drift.

**Option 2 — Option 1 plus frozen copies.** Commit a snapshot of each thing
into this repo: the course's built HTML, a PDF, screenshots.
Trade-off: highest durability, but tens of megabytes, a manual export per
milestone forever, and the course's Run buttons still would not work without
vendoring Pyodide, which belongs in the course repo. Rejected because its cost
lands on every future entry, while Option 1's cost is paid in writing, which
is the part the owner wants to do anyway.

**Option 3 — Keep this thin, harden each project repo separately.** Journey
repo is a timeline plus a paragraph each.
Rejected: spreads the work across many repos and leaves this one useless if a
project repo is ever deleted.

### Why the GitHub Action goes

The Action is the part that rots. `actions/checkout@v5` becomes v6, runner
images change, the pinned Python goes end-of-life, and each of those is a
maintenance task arriving unbidden. That is precisely the hassle the owner
ruled out.

What it was protecting against was a drifted index. That is survivable: a
drifted index is still readable Markdown, and `make index` fixes it in a
second. A rotted workflow is not survivable, because it fails loudly and
forever on a repo nobody is tending. `make check` stays as a local command.

Accepted consequence: the index can be stale. Judged clearly the lesser evil.

## The design

### Layout

One file per thing, in a folder named for its kind. The timeline is a
generated view over all of them, so nothing is duplicated.

```
README.md          intro, then the generated timeline
courses/           one file per course worked through
projects/          one file per thing built
notes/             longer write-ups that are neither
images/            committed screenshots, referenced by relative path
scripts/index.py   stdlib only, rewrites the README timeline
templates/         milestone.md
Makefile           make new, make index, make check
CLAUDE.md          the rules
```

`courses/python-course.md` already exists and keeps its place.

### Dates, and why they live in the prose

A milestone's date is when the thing happened, which is not when the file was
written, so git's add-date is wrong for this. Each file therefore carries an
explicit line:

```markdown
- **When:** 2026-12
```

Readable as prose, and parseable by the generator. If the generator is ever
lost or broken, the date is still sitting there in plain sight, which is the
durability property we want. `YYYY-MM` or bare `YYYY` both allowed.

This does **not** break the property `scripts/index.py`'s docstring argues
for. That docstring rejects dates read from **git**, because committing a
file would then change the generator's output and `make check` would fail on
the very commit that made the index correct. A date read from the file's own
text is part of the file tree, so the index stays a pure function of it and
`--check` keeps working. A reviewer twice proposed deleting the timeline over
this; the reasoning was wrong.

The generator fails loudly if a file has no `# ` heading or no `**When:**`
line, in the same way it already fails on a missing heading.

### The generated timeline

Grouped by year, newest first, each line linking to the file and naming its
kind:

```markdown
## 2026

- [Python from Beginner to Advanced](courses/python-course.md) — course
- [This journey repo](projects/til.md) — project
```

The previous `## Courses` / `## Entries` split is replaced by this. Time is
the primary axis, because the timeline is the thing the owner asked for;
kind is a label on the line rather than a section.

### What an entry owes the reader

The self-sufficiency rule, which is the whole point. Each file should answer,
in prose and at whatever length it deserves:

- **What it was**, described well enough that a dead link costs nothing.
- **When**, as the `**When:**` line.
- **Why I did it** — the part that is impossible to reconstruct later and the
  main reason this repo exists.
- **What I actually learned**, including what was harder than expected.
- **Where it stands** now.
- **The parts worth keeping**: the key code, output, or decision, quoted
  inline rather than linked.
- **Links last**, and treated as a bonus that may not resolve.

No required headings and no enforced section list. The list above is guidance
in `CLAUDE.md`, not a template to fill in, because a form to complete is the
chore this is trying to avoid.

## Separate, and not part of this work

Two concrete rot risks were found while scoping this. Both are their own small
jobs, deliberately out of scope here:

- The **profile README** hotlinks 28 images from three free hobby services:
  21 shields.io badges, 6 `github-readme-stats.vercel.app` pins, and a
  `komarev.com` view counter. When those stop, the profile is a wall of
  broken images.
- The **course runner** pins Pyodide `314.0.8` on jsdelivr and Prism `1.30.0`
  on cdnjs. If either drops that version, every Run button in the course
  stops working.

## Left to the builder

- The exact prose of the README intro.
- Whether `make new` takes a kind (`make new k=course n="..."`) or the author
  just creates the file; pick whichever is fewer keystrokes in practice.
- The contents of `templates/milestone.md`, kept to roughly the minimum that
  still prompts the right things.
- Whether `notes/` is created now or left until something needs it.
- Migrating `courses/python-course.md` to the `**When:**` line and reviewing
  its text against the self-sufficiency rule above.
