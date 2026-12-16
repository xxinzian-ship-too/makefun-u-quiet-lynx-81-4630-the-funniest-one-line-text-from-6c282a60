#!/usr/bin/env python3
"""The Funniest One-Line Text From Your Cat at 3 A.M. - make.fun entry."""
import os
import sys
from pathlib import Path

TEXT = "3:04 a.m. The bowl is empty in the middle. This is a famine. Also, I have brought you a sock."


def check(text):
    if not text.strip() or "\n" in text:
        return "cat text must be one non-empty line"
    if len(text) > 1000:  # generous one-line cap
        return "cat text is over the limit"
    return None


def main():
    problem = check(TEXT)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_bytes((TEXT + "\n").encode("utf-8"))
    target.chmod(0o644)
    print(f"wrote {target} ({len(TEXT)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
