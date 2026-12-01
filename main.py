"""The Useless Invention Pitch Tank — a make.fun entry.

The joke is the sales logic itself: a sock drawer that eats one sock
from every pair, then resells the survivors as limited-edition
singles. It names the useless object, states the everyday job it
fails to improve, and closes on its strongest beat — scarcity
marketing applied to your own laundry — in the confident, slightly
desperate voice of a founder asking an investor for money. This
program writes that single line to entry.txt using the standard
library only, so the sealed gate can read it back byte for byte.
"""

import os
import sys

PITCH = (
    "I'm seeking $50,000 for 10% of SockDrawer 2.0: it eats one sock "
    "from every pair, then sells the survivors back to you as "
    "limited-edition singles."
)

MAX_CHARS = 200


def acceptable(text):
    if not text or text != text.strip():
        return False
    if len(text) > MAX_CHARS:
        return False
    # One sentence: it must close with a single terminal period and
    # carry no other sentence-ender, so the pitch reads as one line
    # spoken to the investor rather than two thoughts stapled together.
    if text[-1] != "." or "!" in text or "?" in text:
        return False
    return all(c.isprintable() for c in text)


def main():
    if not acceptable(PITCH):
        sys.exit("pitch fails the gate: not 1-200 printable chars")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(PITCH)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != PITCH or not acceptable(written):
        sys.exit("read-back mismatch: entry.txt is not the pitch")
    print("wrote %d chars to %s (gate: 1-%d printable chars)" % (len(PITCH), path, MAX_CHARS))


if __name__ == "__main__":
    main()
