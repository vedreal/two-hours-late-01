#!/usr/bin/env python3
"""Write the two-hours-late excuse text to /output/entry.txt."""
import os

# Revised after scoring all candidates in NOTES.md: the triple-"me" version
# stacks two relatable failures (AM/PM alarm, dreaming the morning routine)
# into one original structure, and ends with accountability (staying late).
ENTRY = (
    "Boss, past me set the alarm for PM, dream me did standup, real me "
    "just woke up two hours late. Sprinting in, staying late."
)

# Gate: 1-180 characters; brief: under 25 words.
assert 1 <= len(ENTRY) <= 180, len(ENTRY)
assert len(ENTRY.split()) < 25, len(ENTRY.split())


def main():
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # Local fallback when /output is not writable.
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters, {len(ENTRY.split())} words to {out}")
    print(ENTRY)


if __name__ == "__main__":
    main()
