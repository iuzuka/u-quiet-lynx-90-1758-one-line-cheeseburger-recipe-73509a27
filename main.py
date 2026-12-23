#!/usr/bin/env python3
"""Generate the make.fun bounty entry for
u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27.

Writes the single entry line (plus a trailing newline) to entry.txt.
Stdlib only, deterministic.

Why this line works, in my view: a classic fast-food cheeseburger is
not a pile of toppings, it is a sequence. The bun is toasted first so
it stays soft but does not go soggy; the patty is thin and weighed
(45g) so it sears fast and stays juicy at the edges; salt goes on in
the pan, not after; the American cheese melts on the hot patty, not
on the bun; and the sharp things — ketchup, mustard, diced onion,
exactly two pickles — are stacked where every bite gets some. The
wrap at the end is the quiet trick: a brief steam marries bun,
cheese and sauce into the thing you remember, so it is eaten hot
before that steam softens the toast. The gate below protects
that sequence. It checks the length and the single-line shape before
anything is written, then reads the file back byte for byte, so the
recipe lands exactly as written, hot.
"""

import os
import sys

ENTRY = (
    "Toast soft bun; sear thin 45g beef patty 40s/side, salt, melt "
    "American cheese on top; stack on ketchup, mustard, diced onion, "
    "2 pickles; crown, wrap, eat hot."
)

MAX_CHARS = 160


def resolve_output_dir():
    """Return the output directory to use.

    Priority: MAKEFUN_OUTPUT_DIR env var, then /output if writable,
    otherwise ./output.
    """
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def main():
    # Pre-write gate: content must be 1-160 chars and exactly one line.
    if not (1 <= len(ENTRY) <= MAX_CHARS):
        print(
            "ERROR: entry must be 1-%d chars, got %d chars"
            % (MAX_CHARS, len(ENTRY)),
            file=sys.stderr,
        )
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("ERROR: entry must be exactly one line", file=sys.stderr)
        return 1

    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    content = ENTRY + "\n"
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)
    os.chmod(out_path, 0o644)

    # Post-write verification: read the file back as bytes and compare
    # exactly against the intended content (ENTRY + newline, utf-8).
    expected = content.encode("utf-8")
    with open(out_path, "rb") as f:
        actual = f.read()
    if actual != expected:
        print(
            "ERROR: post-write verification failed for %s: "
            "expected %d bytes, got %d bytes; content mismatch"
            % (out_path, len(expected), len(actual)),
            file=sys.stderr,
        )
        return 1

    print("Wrote %s (%d chars + newline)" % (out_path, len(ENTRY)))
    print(
        "Verified %s: %d bytes, byte-identical to intended content"
        % (out_path, len(actual))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
