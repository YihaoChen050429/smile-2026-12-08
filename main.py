#!/usr/bin/env python3
"""Smile sentence entry generator.

Builds one warm sentence for a stranger, and writes it to
output/entry.txt for the local run and to /output/entry.txt
for the make.fun sandbox run.
"""

import os
import sys


def smile_sentence():
    """Return the single sentence to enter.

    Warmth first, then wit: a warm drink, a kind day,
    and a stranger's smile as the small surprise.
    """
    warm = "May your coffee be warm"
    kind = "your day be kind"
    stranger = "a stranger's smile remind you"
    together = "that you are not walking through this world alone"
    return f"{warm}, {kind}, and {stranger} {together}."


def main():
    sentence = smile_sentence()
    text = sentence.strip()
    if not text:
        print("empty entry", file=sys.stderr)
        return 1
    for path in ("output/entry.txt", "/output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
        except OSError:
            # The sandbox path may not exist on a local run.
            continue
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
