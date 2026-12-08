#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

Writes exactly one vivid sentence to entry.txt in the output directory
chosen by MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR, then the temp directory,
then the current directory. Fully deterministic: no network, no clock,
no randomness.
"""

import os
import tempfile

SENTENCE = (
    "Bloom the soup base in a spoonful of sizzling sesame oil until the "
    "kitchen smells like a ramen shop, then pour in the broth and let the "
    "noodles drink the gloss."
)


MAX_CHARS = 180


def main():
    # The gate only accepts 1-180 characters of non-whitespace text, so
    # refuse to write an entry that would be invalid instead of shipping it.
    if not SENTENCE.strip() or len(SENTENCE) > MAX_CHARS:
        raise SystemExit("entry sentence must be 1-180 characters")
    if "\n" in SENTENCE:
        raise SystemExit("entry sentence must be a single line")
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or tempfile.gettempdir()
        or "."
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
