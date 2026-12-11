# Use a worktree to run the tests on every commit

CI tells me the tip of a branch is green. It says nothing about the commits
underneath, which matters if I claim each commit leaves the repo working, or
if I ever want to bisect.

`git worktree` makes checking cheap, because it gives each commit its own
directory without touching the one I am working in:

```
for sha in $(git rev-list main..HEAD); do
  git worktree add -q /tmp/check "$sha"
  (cd /tmp/check && uv run pytest -q) || echo "FAILED at $sha"
  git worktree remove --force /tmp/check
done
```

No stashing, no detaching HEAD, and my editor keeps pointing at the real
checkout the whole time.

I ran this over a four-commit branch and got 888, 958, 971 and 971 tests
passing, which is the thing I actually wanted to know: the count only ever
went up, so no commit was green by having fewer tests.
