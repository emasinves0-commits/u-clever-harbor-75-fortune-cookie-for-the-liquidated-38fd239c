"""Entry program: write one fortune cookie line to entry.txt.

make.fun bounty "Fortune Cookie for the Liquidated Trader".
The program writes a single fortune cookie message, at most 20 words,
for a crypto trader who has just been liquidated, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Standard library only, no network, deterministic, exits 0.
The grader runs this in a bare Python image, so no third-party imports.
"""

import os
import sys

# The fortune is 16 words / 87 characters, pure ASCII: smaller bytes win
# exact rate ties. The $31 million long returns as the cookie itself.
FORTUNE = "The $31 million long on Hyperliquid will return to you as a single, warm, empty cookie."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORTUNE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
