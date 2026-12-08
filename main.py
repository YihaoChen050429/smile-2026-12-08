#!/usr/bin/env python3
"""make.fun entry generator.

Writes the entry text to /output/entry.txt (make.fun sandbox path)
and to output/entry.txt next to this script, for local checking.
No network access, no private keys, no secrets.
"""
import os

ENTRY = "May your coffee be warm, your day be kind, and a stranger's smile remind you that you are not walking through this world alone."

def main():
    text = ENTRY.strip() + "\n"
    paths = ["/output/entry.txt",
             os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")]
    for path in paths:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            print(f"Wrote {len(text.strip())} chars to {path}")
        except OSError as e:
            print(f"Skipped {path}: {e}")

if __name__ == "__main__":
    main()
