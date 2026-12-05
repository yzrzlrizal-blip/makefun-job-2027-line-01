#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line — make.fun entry.

Writes one line about what AI does to a junior lawyer's job by 2027
to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt).

The gate wants UTF-8 text of 1 to 140 characters, not only whitespace,
a single line with no setup paragraph, no second sentence, no explainer.
"""

import hashlib
import os
import sys

LINE = (
    "By 2027, the junior lawyer's job is checking the AI's citations "
    "\u2014 and explaining to the judge why one of them doesn't exist."
)


def main() -> int:
    text = LINE.strip()
    if not text:
        print("error: line is empty", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if len(text) > 140:
        print(f"error: line is {len(text)} characters, over the 140 limit",
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)

    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    print(f"wrote {path} ({len(text)} chars, sha256 {digest[:16]}...)")

    # Read it back and confirm the file holds exactly the line, byte for
    # byte: a partial write must fail loudly instead of shipping a
    # truncated entry to the judge.
    with open(path, "rb") as handle:
        on_disk = handle.read()
    if on_disk != text.encode("utf-8"):
        print(f"error: {path} does not match the line on read-back",
              file=sys.stderr)
        return 1
    print("read-back verified: file matches the line exactly")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
