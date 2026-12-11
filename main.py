#!/usr/bin/env python3
"""Write the dying laptop's last line to /output/entry.txt (stdlib only)."""
import os
import shutil
import sys

LINE = "At 1% and flickering, I die as I lived: overheating, underpaid, holding 47 tabs you'd 'read later'."
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text):
    # The line is 99 chars: inside the 120 cap with margin, and every
    # clause earns its place (1% + flicker, escalation, final punchline).
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must be non-blank text")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 120:
        raise ValueError("entry must be 1-120 characters")
    # Gate counts characters, not bytes; encode to prove UTF-8 validity.
    text.encode("utf-8")
    return len(text)


def main():
    validate(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Clean only the CONTENTS of the output dir, never the dir itself.
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    validate(written)
    if written != LINE:
        raise ValueError("written entry does not match intended line")
    return 0


if __name__ == "__main__":
    sys.exit(main())
