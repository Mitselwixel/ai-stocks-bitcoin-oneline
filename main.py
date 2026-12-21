#!/usr/bin/env python3
"""AI Stocks or Bitcoin one-line entry.

Writes a single 178-character call to /output/entry.txt, falling back to
a local output folder when /output is not writable. Standard library
only, deterministic, no network.
"""

import os

LINE = (
    "Bitcoin beats AI stocks in the next 12 months: AI runs a "
    "trillion-dollar capex treadmill to defend margins; Bitcoin issues "
    "less, spends nothing, and lets falling rates market it."
)


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 180, "entry must be 1-180 characters"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        probe = os.path.join(out_dir, ".probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("")
        os.remove(probe)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)
    print(line)


if __name__ == "__main__":
    main()
