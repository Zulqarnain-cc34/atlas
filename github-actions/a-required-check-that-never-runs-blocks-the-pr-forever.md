# A required check that never runs blocks the PR forever

I have a browser-test workflow with path filters, so it only triggers when
the JavaScript, the styles or the config change:

```yaml
on:
  pull_request:
    paths:
      - 'docs/javascripts/**'
      - 'docs/stylesheets/**'
      - 'mkdocs.yml'
```

That is the right thing for cost: it is a slow job and most PRs do not need
it.

What I nearly did was add it to the branch protection rules as a required
check. On a PR that touches none of those paths, GitHub never queues the job,
so the check never reports, so it stays pending — and a required check that
is pending blocks the merge permanently. There is nothing to re-run and no
failure to fix.

It is worse with auto-merge armed, because the PR just sits there looking
like it is waiting for CI.

So: a path-filtered workflow and a required status check do not go together.
Pick one. I left the browser job unrequired and run it locally before pushing
anything under those paths.
