#!/usr/bin/env python3
"""Print the first failing line in a saved CI log and the command above it."""
import re
import sys
from pathlib import Path

FAIL = re.compile(r"(error:|Error:|FAILED|Traceback \(most recent call last\))", re.I)
CMD = re.compile(r"^\s*(\$ |> |\+ |RUN )")


def main(argv):
    if len(argv) != 2:
        print("usage: python firstfail.py <log>", file=sys.stderr)
        return 2
    path = Path(argv[1])
    if not path.is_file():
        print("firstfail: file not found", file=sys.stderr)
        return 2
    lines = path.read_text(encoding="utf-8").splitlines()
    for i, line in enumerate(lines):
        if not FAIL.search(line):
            continue
        command = "(none)"
        for prev in range(i - 1, -1, -1):
            if CMD.search(lines[prev]):
                command = lines[prev].strip()
                break
        print("firstfail: line %d" % (i + 1))
        print(line)
        print("command: " + command)
        return 1
    print("firstfail: no failure line")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
