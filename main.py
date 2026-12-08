#!/usr/bin/env python3
"""Write one system-prompt sentence that fixes a coding-agent failure mode.

Failure mode targeted: the agent edits code before reproducing the bug,
then declares the bug fixed without ever running a test that proves it.

The sentence is written verbatim to /output/entry.txt (no trailing newline),
so two runs produce byte-identical output.
"""

import os

PROMPT = (
    "Reproduce the failure with a failing test before editing any code, "
    "and only call it fixed when that same test passes."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(PROMPT)


if __name__ == "__main__":
    main()
