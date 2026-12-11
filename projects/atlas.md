# atlas

- **When:** 2026-12

This repo. A map of what I have built and worked through, one file per thing,
with a timeline generated into the README.

It took three attempts to work out what it was for. It started as a "today I
learned" repo with ten entries about things like ruff formatting Python
inside Markdown fences, and `python -I` dropping the script's own directory
from `sys.path`. Those got deleted: facts are not a journey, and they were
not mine. Then python-course was nearly filed as a project, which would have
been wrong too, because a course is something you go through rather than
something you produce; it went in as a course instead. What survived was the
milestone, a thing done with a date and a story attached.

The constraint that shaped everything else was wanting it to still work in
twenty years without maintenance. That ruled out a published site, hotlinked
images, badge services and CI. The GitHub Action that checked the timeline
was deleted on purpose: a required check rots as action versions deprecate
and runner images change, and every rotting is a maintenance task arriving
unbidden. A drifted timeline is survivable, because it is still readable
Markdown and `make index` fixes it in a second.

Each file carries its own date as a `**When:**` line rather than taking one
from `git log`. A date in the file is part of the file tree, so the index
stays a pure function of the tree and `make check` cannot fail on the commit
that made it correct. A date from git would do exactly that.

- Source: https://github.com/Zulqarnain-cc34/atlas
