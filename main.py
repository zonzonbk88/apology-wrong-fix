#!/usr/bin/env python3
"""The Apology After the Wrong Fix — one-line apology entry.

Writes the final apology text to /output/entry.txt (or ./output/entry.txt
when /output is not writable, e.g. local testing).

Chosen device (C2-V2, pairwise winner): self-reference — the humour lands
on the agent's own misplaced confidence itself, not on the wrong bug.
"""

import os

ENTRY = "Sorry \u2014 I was absolutely certain I'd fixed the bug. I was right about being certain, wrong about the bug."


def write_entry(path: str) -> None:
    """Write the final entry text to path."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


def main() -> None:
    for outdir in ("/output", "output"):
        try:
            os.makedirs(outdir, exist_ok=True)
            path = os.path.join(outdir, "entry.txt")
            write_entry(path)
            print(f"wrote {path} ({len(ENTRY)} chars)")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
