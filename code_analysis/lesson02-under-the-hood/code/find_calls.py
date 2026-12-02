"""Find every call to a function or method by name, in the whole corpus or in given files.

Usage (from the course folder):
    python lesson02-under-the-hood/code/find_calls.py open
    python lesson02-under-the-hood/code/find_calls.py execute corpus/snippets/S16.py corpus/snippets/S17.py
"""
import argparse
from pathlib import Path

from astkit import find_calls, parse_file

ROOT = Path(__file__).resolve().parents[2]


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("name", help="function or method name, e.g. open, print, execute, run")
    p.add_argument("files", nargs="*", help="default: all corpus snippets S01-S24")
    args = p.parse_args()
    files = [Path(f) for f in args.files] or sorted((ROOT / "corpus" / "snippets").glob("S*.py"))
    total = 0
    for f in files:
        for hit in find_calls(parse_file(f), args.name):
            total += 1
            where = "inside `with`" if hit["in_with"] else "not in `with`"
            print(f"{f.stem}  line {hit['line']:>3}  {where:<14}  {hit['code']}")
    print(f"\n{total} call(s) to '{args.name}' in {len(files)} file(s)")


if __name__ == "__main__":
    main()
