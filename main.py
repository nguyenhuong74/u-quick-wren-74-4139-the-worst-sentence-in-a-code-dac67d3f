"""The Worst Sentence in a Code Review.

Writes the single most painful sentence you could hear in a code
review to /output/entry.txt. Standard library only, deterministic.
"""

import os

LINE = (
    "Your PR is titled 'small fix' and the diff touches the auth module, "
    "the billing module, and my will to live."
)


def validate(line):
    """Check the entry line against the gate: 1-280 chars, one line."""
    if not line or not line.strip():
        raise SystemExit("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(line) <= 280:
        raise SystemExit("entry must be 1-280 characters")
    # Must be valid UTF-8 text.
    line.encode("utf-8")
    return line


OUTPUT_PATH = "/output/entry.txt"


def main():
    line = validate(LINE.strip())
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
