# No SharedArrayBuffer on GitHub Pages

Pyodide can run in a web worker, which keeps a long-running script from
freezing the page and lets you interrupt it. That needs `SharedArrayBuffer`,
and `SharedArrayBuffer` needs two response headers:

```
Cross-Origin-Opener-Policy: same-origin
Cross-Origin-Embedder-Policy: require-corp
```

GitHub Pages does not let you set response headers. No headers, no
`SharedArrayBuffer`, no worker — so Pyodide runs on the page's main thread
and an infinite loop in user code hangs the tab with no way to stop it.

What I did instead was a wall-clock deadline inside Python itself, via
`sys.settrace`, which fires on every line and raises once the budget is
spent. It is slower than a real interrupt and it cannot break out of a tight
C loop, but it works with no headers at all.

If you need the worker, you need a host that lets you set headers. That is
the actual decision hiding behind the feature.
