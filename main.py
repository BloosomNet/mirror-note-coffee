#!/usr/bin/env python3
"""Writes one warm, funny bathroom-mirror note to /output/entry.txt."""
import os

NOTE = "Reminder: you're loved, you're late, and there's coffee. In that order of importance."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(NOTE + "\n")
    print(NOTE)


if __name__ == "__main__":
    main()
