# Isolated mode drops the script's own directory

`python -I` is the flag I reach for when running untrusted or
test-harness code: it ignores environment variables and skips the user site
directory. What I had not registered is that it also removes the script's own
directory from `sys.path`.

So given two files side by side:

```python
# party.py
import greetings

print(greetings.hello("Sam"))
```

this works:

```
python party.py
```

and this does not:

```
python -I party.py
ModuleNotFoundError: No module named 'greetings'
```

`-I` is roughly `-E -s -P` together, and it is the `-P` part that does it.
When I want the isolation but still need sibling imports, `-E -s` gets me
most of the way without breaking the import.

I found this the slow way, by writing a test that ran a two-file example and
watching it fail on the import rather than on anything I had written.
