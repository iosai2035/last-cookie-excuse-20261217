#!/usr/bin/env python3
"""Write one funny excuse for eating the last Christmas cookie.

A small curated bank of original one-liners is scored on excuse clarity,
brevity, turn strength, and punch-last timing; the best line wins every run.
Stdlib only, no network.
"""
import os
import sys

# (line, mechanism, turn_strength 0-10)
CANDIDATES = [
    ("I ate the last Christmas cookie to reunite it with the eleven I ate earlier.", "reversal", 10),
    ("I ate the last Christmas cookie as a mercy: it had seen what happened to the others.", "understatement", 9),
    ("I ate the last Christmas cookie before it could tell anyone what I did to the others.", "misdirection", 9),
    ("I ate the last Christmas cookie to protect the family from having to share it fairly.", "reversal", 8),
    ("I ate the last Christmas cookie because leaving one felt like an unfinished sentence.", "misdirection", 7),
    ("I ate the last Christmas cookie during quality control; the first eleven passed suspiciously.", "exaggeration", 8),
    ("I ate the last Christmas cookie so the plate could finally get some rest.", "understatement", 6),
    ("I ate the last Christmas cookie to end its long, lonely watch over an empty plate.", "misdirection", 7),
    ("I ate the last Christmas cookie because it kept looking at me like a witness.", "misdirection", 8),
    ("I ate the last Christmas cookie to spare everyone the annual argument about splitting it.", "reversal", 7),
    ("I ate the last Christmas cookie; it was either that or let it achieve stale enlightenment.", "exaggeration", 7),
    ("I ate the last Christmas cookie to prove the first eleven were not a fluke.", "reversal", 8),
    ("I ate the last Christmas cookie because nobody should spend Christmas as a leftover.", "understatement", 7),
    ("I ate the last Christmas cookie in self-defense; it was crumbling under questioning.", "misdirection", 6),
    ("I ate the last Christmas cookie so it would not have to hear the carolers alone.", "misdirection", 6),
    ("I ate the last Christmas cookie to keep the plate from looking smug about it.", "understatement", 6),
    ("I ate the last Christmas cookie because the recipe clearly intended a baker's dozen.", "reversal", 7),
    ("I ate the last Christmas cookie; leaving it would have started a custody hearing.", "exaggeration", 8),
    ("I ate the last Christmas cookie so the crumbs would not grow up fatherless.", "exaggeration", 6),
    ("I ate the last Christmas cookie because it had survived too much to be ordinary.", "misdirection", 6),
    ("I ate the last Christmas cookie for the team, which had mysteriously stopped helping.", "reversal", 7),
    ("I ate the last Christmas cookie so tomorrow-me would have one less thing to resist.", "reversal", 7),
    ("I ate the last Christmas cookie; the empty plate is my confession and my alibi.", "misdirection", 7),
    ("I ate the last Christmas cookie to stop it from becoming a family heirloom.", "exaggeration", 8),
]

PUNCH_WORDS = {"earlier.", "others.", "fairly.", "suspiciously.", "witness.", "heirloom.", "hearing.", "fluke."}


def score(line, turn):
    words = line.split()
    clarity = 10 if line.startswith("I ate the last Christmas cookie") else 0
    brevity = max(0, 10 - max(0, len(words) - 12))
    punch_last = 3 if words[-1] in PUNCH_WORDS else 0
    length_ok = 5 if 1 <= len(line) <= 120 else -100
    return clarity * 2 + turn * 3 + brevity + punch_last + length_ok


def best_line():
    return max(CANDIDATES, key=lambda c: score(c[0], c[2]))[0]


def main(argv):
    path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(best_line() + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
