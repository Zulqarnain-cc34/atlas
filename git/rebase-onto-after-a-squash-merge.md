# Use rebase --onto after a squash merge

I had two stacked branches. The first merged into `main` as a squash, which
turned its six commits into one. Then I tried to rebase the second branch:

```
git rebase origin/main
```

and got an add/add conflict on a file the first branch had created. Git could
not tell that the work was already in `main`, because patch-id matching
compares commits one to one and six commits do not match a single squash.

The fix is to tell git exactly which commits to replay:

```
git rebase --onto origin/main <old-base> <branch>
```

where `<old-base>` is the commit the branch started from. That replays only
the commits unique to `<branch>` and never looks at the ones the squash
swallowed, so the conflict never comes up.

This is the main practical cost of squash-merging, and it only shows up when
you stack branches. Worth remembering the shape of the command rather than
rediscovering it mid-conflict.
