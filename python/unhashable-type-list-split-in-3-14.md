# unhashable type: 'list' split into two messages in 3.14

Using a list as a dict key or putting one in a set used to give you one
message, whichever you did:

```
TypeError: unhashable type: 'list'
```

In 3.14 it tells you which mistake you made:

```
TypeError: cannot use 'list' as a dict key (unhashable type: 'list')
TypeError: cannot use 'list' as a set element (unhashable type: 'list')
```

Better error, annoying if you quote error text in documentation that people
read on more than one version. I run my examples on both 3.12 and 3.14, so I
can only quote the part they share, and the old wording is the shared part.

Other splits I have hit in the same family:

- `too many values to unpack` gains `, got 3` in 3.14
- `argument of type 'int' is not iterable` became `... is not a container or
  iterable`
- `cannot import name 'x' from 'math'` is followed by `(unknown location)` on
  3.12 and by the module's actual path on 3.14

The habit worth keeping: before quoting an error message anywhere permanent,
run it on both the oldest and newest version you care about.
