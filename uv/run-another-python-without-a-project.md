# Run another Python with uv, without the project

To check whether an error message differs between versions I want a bare
interpreter, not my project's environment. `uv` does this in one command:

```
uv run --python 3.12 --no-project python -I -c 'print([] in {})'
```

`--python 3.12` downloads and caches that version if it is not already there,
and `--no-project` stops uv from looking for `pyproject.toml`, building the
project or installing its dependencies. Without `--no-project` it tries to
sync the environment first, which is slow and can fail for reasons that have
nothing to do with what I am testing.

This is how I checked the `UnboundLocalError` rewording across 3.10 through
3.14 in about as long as it took to type the loop:

```
for v in 3.10 3.11 3.12 3.13 3.14; do
  echo -n "$v: "
  uv run --python $v --no-project python -I script.py 2>&1 | tail -1
done
```

No virtualenvs to make, no pyenv, nothing left behind.
