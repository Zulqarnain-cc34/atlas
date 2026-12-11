# mkdocs-redirects brings an advert with it

Every `mkdocs build` had started printing a line suggesting I switch to
ProperDocs. I had not installed anything called ProperDocs and could not find
it in `pyproject.toml`.

It was a transitive dependency. `mkdocs-redirects` depends on `properdocs`,
and `properdocs` prints that message from a build hook. So a plugin I added
to keep three old URLs alive was advertising a different product on every
build, to me and to CI.

Removing `mkdocs-redirects` took `properdocs` with it — `uv lock` dropped 38
lines — and the build went quiet.

Two things I took from it. A plugin's dependencies run code during your
build, so they can print whatever they like. And when a tool starts saying
something you did not ask it to say, check the lockfile before you check your
own config.
