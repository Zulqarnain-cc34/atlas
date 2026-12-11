# til

Things I learned and wanted to keep. One file each, short, written when I hit
them rather than tidied up later. Mostly Python, git, and whatever the
toolchain threw at me that day.

Nothing here is a tutorial. If something is wrong, it is wrong because I was
wrong at the time, and a pull request fixing it is welcome.

<!-- index starts -->

## Courses

- [Python from Beginner to Advanced](courses/python-course.md)

## Entries

_0 entries and counting._

<!-- index ends -->

## Adding one

```
make new t=git n="rebase onto after a squash merge"
```

That creates `git/rebase-onto-after-a-squash-merge.md` from
`templates/til.md`, opens it in `$EDITOR`, and rewrites the index above when
you close it. `make recent` lists entries newest first, and `make check`
fails if the index has drifted from the files.
