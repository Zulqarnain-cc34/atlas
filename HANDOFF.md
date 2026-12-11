# Handoff

Read this first; rewrite it at the end of a session.

Last updated: 2026-12-11

## Goal right now

Nothing is pending. `atlas` is finished and the work from here is adding
entries as the owner actually does things. Keep it small: `CLAUDE.md` is the
authority and it auto-loads, so read it before changing anything.

The two constraints that matter most, because both have already been broken
once: **adding an entry must stay cheap** (no CI, no tests, no dependencies,
no new rule, check, file or folder), and **never write the owner's "why" for
them**, or leave a placeholder asking for it.

## Where things stand

- Branch `main` at `ef5a221`, synced with `origin/main`, tree clean, no open
  PRs. `main` requires a PR and allows no force-push; there are no required
  status checks, on purpose.
- 19 entries across 2022 to 2026 in `projects/` and `courses/`, with the
  timeline generated into `README.md`. Seven files besides the entries.
- The repo was `til` until 2026-12-11. It was a fact log with ten
  Claude-written entries; those were deleted, and `projects/atlas.md` tells
  that story.
- Last checks: `make check` → `index is current`. The generator's behaviour
  was covered by three throwaway scripts in a session scratchpad, which are
  gone by design, since the repo takes no test suite. Re-verify by hand.

## Next steps

1. Nothing is open. When the owner has something to add:
   `make new k=project n="Its name"` (kinds: `project`, `course`, `note`),
   write the entry, then `make index`.
2. Entries carry no motivation on purpose. If the owner ever dictates why
   they built something, add it to that entry in their words.
3. The owner may want to fill in the `**When:**` of older entries more
   precisely, or add `images/` screenshots. Neither is started.

## Open questions

None. Everything decided on 2026-12-11 is already in the repo.

## Gotchas

- **Quote the arguments in `Makefile`'s `new` target.** Unquoted, a title
  containing `*`, `&`, `?` or `;` was globbed or split by the shell and a
  wrong-titled file was written and indexed with no error.
- **The em dash in the generated index line is deliberate**, even though
  `CLAUDE.md` bans em dashes in prose. The rule governs prose, not generated
  output.
- `scripts/new.py` adds its own directory to `sys.path` on purpose: `-I` and
  `PYTHONSAFEPATH=1` remove it, and the import breaks without that line.
- The generator refuses rather than skipping: a missing or malformed
  `**When:**`, or a file nested inside a kind folder, exits naming the file.
  A nested file used to vanish from the timeline silently.
- Titles sort case-insensitively within a year. Years descend.
- A change touching `scripts/`, the `Makefile` or the rules **waits for the
  owner's go-ahead**. A PR that only adds entries may arm `--auto`.
- The design doc and plan that built this were deleted as scaffolding. They
  are at `git show 41a7361:docs/superpowers/specs/2026-12-11-learning-journey-design.md`
  if the reasoning behind a rejected option is ever needed.
- The profile README `Zulqarnain-cc34/Zulqarnain-cc34` links here. It is a
  live public page; changes to it need the owner's go-ahead.
- The owner's other repo is `python-course`, worked on in its own session.
  Don't change it from here.
