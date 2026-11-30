#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh (make.fun).

Writes one line, 115 characters, to /output/entry.txt: a dog's complaint
about the cone of shame. Pure stdlib, deterministic, no network, no input
files.
"""
import os
from pathlib import Path

LINE = "You put a satellite dish on my head and called it medicine \u2014 I can't drink water without an engineering degree now."

# The sealed gate accepts 1 to 140 characters; fail loudly here instead of
# writing a file the judge would list as invalid.
assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, gate is 1-140"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out = Path(out_dir) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts the file's characters (1-140).
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
