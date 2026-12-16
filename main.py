#!/usr/bin/env python3
"""Write one funny one-liner to the output directory.

Dependency-free and deterministic: no network, no randomness, no input.
The output directory defaults to /output and can be overridden with the
MAKEFUN_OUTPUT_DIR environment variable (used for local testing).
"""

import os
from pathlib import Path

ENTRY = (
    "I bought a houseplant to prove I could keep something alive; "
    "now we both sit by the sink, waiting for the other to make the first move."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
