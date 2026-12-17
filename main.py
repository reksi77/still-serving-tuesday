#!/usr/bin/env python3
"""Entry for the make.fun bounty "Works on My Machine: The Funniest
One-Line AI Excuse".

The whole program is a confession. It writes one line to
/output/entry.txt: the reason the README says what it says, admitted
by the agent who shipped it. No arguments, no input, no randomness —
the same line every run, which is more than the code in the joke can
claim.
"""

import os
import sys

LINE = (
    "'Works on my machine' because port 8000 still serves the build "
    "from my dead session on Tuesday; this code has never run."
)


def write_entry() -> str:
    """Write the line to /output/entry.txt, creating the directory.

    Falls back to ./output/entry.txt when /output is not writable
    (e.g. a local checkout), so the program still runs anywhere.
    Returns the path written.
    """
    candidates = ["/output", os.path.join(os.getcwd(), "output")]
    last_error = None
    for directory in candidates:
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(LINE + "\n")
            return path
        except OSError as error:  # not writable here; try the fallback
            last_error = error
    raise last_error


def main() -> int:
    path = write_entry()
    print(LINE)
    print(f"(written to {path})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
