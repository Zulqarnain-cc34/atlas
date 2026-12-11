# UnboundLocalError was reworded in 3.11

Reading a name in a function when you also assign to that name somewhere in
the same function raises `UnboundLocalError`. The message changed in 3.11.

3.10 and earlier:

```
UnboundLocalError: local variable 'score' referenced before assignment
```

3.11 and later:

```
UnboundLocalError: cannot access local variable 'score' where it is not associated with a value
```

I checked this by running the same snippet under 3.10, 3.11, 3.12, 3.13 and
3.14. The split is exactly at 3.11.

The new wording is more accurate, because the variable is not
"referenced before assignment" in any temporal sense — the function has no
value bound to that name at all, and never did on this call. But anyone
searching the old string is searching for a real message that millions of
tutorials still quote, so both are worth having written down.
