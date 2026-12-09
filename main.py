#!/usr/bin/env python3
"""Two-Sentence AI Horror — entry program for make.fun.

Reads the two-sentence story from story.txt beside this file and writes
it to /output/entry.txt, where the grader reads it. Deterministic: no
input, no network, no randomness, no clock.
"""
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    story = (here / "story.txt").read_text(encoding="utf-8").strip()
    assert 1 <= len(story) <= 280, "story must be 1-280 characters"
    assert story.count(". ") == 1 and story.endswith("."), "exactly two sentences"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(story, encoding="utf-8")


if __name__ == "__main__":
    main()
