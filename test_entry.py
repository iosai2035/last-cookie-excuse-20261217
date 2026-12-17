#!/usr/bin/env python3
"""Checks: file written, 1-120 chars, one line, deterministic."""
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))


def run(path):
    subprocess.run([sys.executable, os.path.join(HERE, "main.py"), path],
                   check=True)
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def main():
    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, "nested", "entry.txt")
        first = run(out)
        assert os.path.isfile(out), "output file was not written"
        line = first.strip()
        assert 1 <= len(line) <= 120, f"line length {len(line)} out of range"
        assert len(first.strip().splitlines()) == 1, "output is not one line"
        assert "last Christmas cookie" in line, "excuse is not clear"
        for stock in ("Santa", "monster", "January", "diet"):
            assert stock.lower() not in line.lower(), f"stock gag: {stock}"
        second = run(out)
        assert first == second, "output is not deterministic"
    print(f"OK: {line!r} ({len(line)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
