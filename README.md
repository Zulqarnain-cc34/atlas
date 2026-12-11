# til

Things I learned and wanted to keep. One file each, short, written when I hit
them rather than tidied up later. Mostly Python, git, and whatever the
toolchain threw at me that day.

Nothing here is a tutorial. If something is wrong, it is wrong because I was
wrong at the time, and a pull request fixing it is welcome.

<!-- index starts -->

_10 entries and counting._

### git

- [Use rebase --onto after a squash merge](git/rebase-onto-after-a-squash-merge.md)
- [Use a worktree to run the tests on every commit](git/worktree-to-run-the-tests-on-every-commit.md)

### github-actions

- [A required check that never runs blocks the PR forever](github-actions/a-required-check-that-never-runs-blocks-the-pr-forever.md)

### mkdocs

- [mkdocs-redirects brings an advert with it](mkdocs/mkdocs-redirects-brings-an-advert-with-it.md)

### pyodide

- [No SharedArrayBuffer on GitHub Pages](pyodide/no-sharedarraybuffer-on-github-pages.md)

### python

- [Isolated mode drops the script's own directory](python/isolated-mode-drops-the-script-directory.md)
- [UnboundLocalError was reworded in 3.11](python/unboundlocalerror-was-reworded-in-3-11.md)
- [unhashable type: 'list' split into two messages in 3.14](python/unhashable-type-list-split-in-3-14.md)

### ruff

- [ruff formats Python inside Markdown](ruff/ruff-formats-python-inside-markdown.md)

### uv

- [Run another Python with uv, without the project](uv/run-another-python-without-a-project.md)

<!-- index ends -->

## Adding one

```
make new t=git n="rebase onto after a squash merge"
```

That creates `git/rebase-onto-after-a-squash-merge.md` from
`templates/til.md`, opens it in `$EDITOR`, and rewrites the index above when
you close it. `make recent` lists entries newest first, and `make check`
fails if the index has drifted from the files.
