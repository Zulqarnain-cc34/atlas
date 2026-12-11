# ruff formats Python inside Markdown

`ruff format` does not only touch `.py` files. It reaches into fenced
` ```python ` blocks in tracked Markdown and formats the code there too.

This bit me on a lesson page about operator precedence. I had written:

```python
one = (5)
```

to show that parentheses on their own do not make a tuple. ruff rewrote it to
`one = 5` and deleted the entire point of the example.

The fix is to fence it as ` ```{.python} ` instead. PyMdown Superfences still
highlights it, my test harness still collects and runs it, and ruff leaves it
alone because the info string is no longer the bare word `python`.

Worth knowing before you write a doc that deliberately shows ugly code.
