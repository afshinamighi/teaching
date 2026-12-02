"""Print a simple call graph of a Python file: which function calls what.

Usage (from the course folder):
    python lesson02-under-the-hood/code/show_calls.py corpus/snippets/S24.py
"""
import argparse

from astkit import call_graph, format_call_graph, parse_file


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("file")
    args = p.parse_args()
    print(format_call_graph(call_graph(parse_file(args.file))))


if __name__ == "__main__":
    main()
