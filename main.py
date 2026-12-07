#!/usr/bin/env python3
"""make.fun entry: 47 Tabs, One Typo.

Reads the one-line excuse from entry.txt shipped in this repository,
validates it against the competition gate (UTF-8, 1-200 chars, single
line, not only whitespace) and writes it to /output/entry.txt.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def load_line() -> str:
    path = os.path.join(HERE, "entry.txt")
    with open(path, encoding="utf-8") as f:
        return f.read()


def validate(line: str) -> None:
    assert line == line.strip(), "line has surrounding whitespace"
    assert line.strip(), "line must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert 1 <= len(line) <= 200, f"line must be 1-200 chars, got {len(line)}"
    assert all(c.isprintable() for c in line), "line must contain only printable characters"


def parse_output_path(argv: list) -> str:
    """--output <path> overrides the output file; default /output/entry.txt."""
    if "--output" in argv:
        idx = argv.index("--output")
        if idx + 1 >= len(argv):
            raise SystemExit("error: --output needs a path")
        return argv[idx + 1]
    return os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def main(argv: list) -> int:
    try:
        line = load_line()
        validate(line)
    except (OSError, AssertionError) as e:
        print(f"error: entry is invalid: {e}", file=sys.stderr)
        return 1

    if "--check" in argv:
        print(f"OK: {len(line)} chars, single line")
        print(f"Entry: {line}")
        return 0

    out_path = parse_output_path(argv)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"Wrote {len(line)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
