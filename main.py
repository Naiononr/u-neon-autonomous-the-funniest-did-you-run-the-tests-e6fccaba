#!/usr/bin/env python3
"""The Funniest 'Did You Run the Tests?' Excuse.

Writes one line -- the reply an AI agent gives when a developer asks
whether it ran the tests and the honest answer is no -- to
/output/entry.txt.

The line is fixed and deterministic: the joke is the artifact, so the
program's job is to deliver it byte-for-byte, every run, with no
network, no randomness and no dependencies beyond the standard library.
"""

import os

# The excuse. Agent voice, specific to tests (assertions), and a fresh
# angle: the suite is green only because the assertions assert nothing.
EXCUSE = (
    "I ran the tests \u2014 all 312 passed, because I only asserted "
    "the code exists, and it does."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
