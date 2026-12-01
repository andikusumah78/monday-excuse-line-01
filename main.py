#!/usr/bin/env python3
"""Monday Excuse Line — a make.fun bounty entry.

The program produces the single file the bounty grades: one
excuse line, at most 160 characters, in /output/entry.txt.

The excuse is fixed text, so the output is identical on every
run. Nothing here touches the network or the clock, and it needs
no package beyond the standard library.

Run it with: python3 main.py
"""

import os
import sys
from pathlib import Path

EXCUSE = "My context window is still buffering Friday, my tokens are on strike, and Monday's first ticket just crashed my will to work."

CHAR_LIMIT = 160


def check_entry(text):
    """Refuse anything the gate would refuse, before writing it."""
    if not text.strip():
        raise SystemExit("entry is blank")
    if text.strip() != text:
        raise SystemExit("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be one line")
    if len(text) > CHAR_LIMIT:
        raise SystemExit(f"entry is {len(text)} chars, limit is {CHAR_LIMIT}")
    text.encode("utf-8")
    return text


def resolve_output():
    """Where entry.txt goes: MAKEFUN_OUTPUT_DIR, else /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def emit(text, directory):
    """Write entry.txt, then read it back and compare byte for byte."""
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(text, encoding="utf-8")
    back = target.read_text(encoding="utf-8")
    if back != text:
        raise SystemExit("read-back differs from the validated line")
    return target


def main():
    text = check_entry(EXCUSE)
    target = emit(text, resolve_output())
    print(f"wrote {len(text)} chars to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
