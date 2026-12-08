#!/usr/bin/env python3
"""Write one sentence that fixes coding agents to /output/entry.txt.

The sentence targets the silent-regression failure mode: an agent that
declares a task done without running the tests covering its changes.
It names the exact behaviour (run the covering tests, report pass/fail
counts) and closes the loop (state it plainly when the tests were not run).
"""

import os

SENTENCE = (
    "Before declaring a task done, run the tests covering every file you "
    "changed and state the pass/fail counts; if you did not run them, say so."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents of the output dir, never the dir itself.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    entry_path = os.path.join(out_dir, "entry.txt")
    # Gate: the entry must be 1-200 characters of non-whitespace text.
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 200, "entry length outside 1-200 characters"
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
