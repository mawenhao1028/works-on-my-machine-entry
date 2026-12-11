#!/usr/bin/env python3
"""Entry for make.fun bounty: 'It Works on My Machine: One Line Excuse'."""

import pathlib

LINE = (
    "It works on my machine — a Pi nested inside a Docker container "
    "on our production swarm."
)


def main() -> None:
    out_dir = pathlib.Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n")


if __name__ == "__main__":
    main()
