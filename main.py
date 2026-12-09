#!/usr/bin/env python3
"""The One-Sentence Debugging Rule — make.fun entry.

Writes one debugging rule (a single sentence, 136 characters) to
the entry file. The rule names one concrete trap and hands over one
concrete move: before debugging logic, print the config the program
actually loaded and compare it with the one you meant.
"""

import os

RULE = "Before debugging logic, print the resolved config path, working directory, and environment name, then compare them to the one you meant."


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(RULE)


if __name__ == "__main__":
    main()

