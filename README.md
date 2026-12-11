# firstfail

A CI log is long and the error is near the top of the failure, not the end. firstfail prints the first error line and the command above it.

```
python firstfail.py log.txt
```

```
firstfail: line 2
FAILED test_x
command: $ python -m unittest
```

It matches a line containing `error:`, `ERROR`, `FAILED`, or `Traceback`. The command is the nearest earlier line that starts with `$ `, `> `, `+ `, or `RUN `. Exit code is `1` when it finds a hit, `0` when it does not.

```
python -m unittest test_firstfail.py
```

Standard library only.

What is not built yet is in [ROADMAP.md](ROADMAP.md): a second match pattern passed on the command line.
