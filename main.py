#!/usr/bin/env python3
"""One Word for Your Wi-Fi — make.fun entry program.

Writes a single word describing the entrant's Wi-Fi to
<MAKEFUN_OUTPUT_DIR>/entry.txt (the grader mounts that directory
at /output and sets MAKEFUN_OUTPUT_DIR=/output; outside the
grader it falls back to /output).

The code directory is mounted read-only in the grader, so this
program writes nowhere except the output directory, and every
write is guarded so a read-only filesystem can never crash it.

The word: "Catfish".
  Home Wi-Fi shows full bars and loads nothing: it promised a
  connection and delivered a stranger. One common word, funny at
  once, true to how Wi-Fi actually behaves, a fresh angle on a
  familiar annoyance — and a network name people would laugh at
  in the Wi-Fi list.
"""

import os
import sys

WORD = "Catfish"

# The gate allows 1-20 UTF-8 characters, not only whitespace.
MAX_CHARS = 20


def output_dir():
    """Output directory: the grader's mount, else the /output default."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(path):
    """Write the word with no trailing newline (7 bytes, minimal),
    then read it back and confirm it is byte-identical."""
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != WORD:
            raise OSError("entry.txt read-back mismatch")


def main():
    word = WORD.strip()
    if not word or len(word) > MAX_CHARS:
        print("entry word fails the gate", file=sys.stderr)
        return 1

    out_dir = output_dir()
    path = os.path.join(out_dir, "entry.txt")
    try:
        os.makedirs(out_dir, exist_ok=True)
        write_entry(path)
    except OSError:
        # The output directory given is not writable (for example a
        # read-only mount): fall back to the grader's literal /output.
        try:
            path = os.path.join("/output", "entry.txt")
            os.makedirs("/output", exist_ok=True)
            write_entry(path)
        except OSError as exc:
            print("cannot write entry.txt: %s" % exc, file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
