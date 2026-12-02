"""Print the abstract syntax tree (AST) of a Python file.

Usage (from the course folder):
    python lesson02-under-the-hood/code/show_ast.py corpus/examples/S00.py
    python lesson02-under-the-hood/code/show_ast.py corpus/snippets/S04.py --function average_rating
    python lesson02-under-the-hood/code/show_ast.py corpus/snippets/S04.py --depth 3
"""
import argparse
import sys

from astkit import find_function, parse_file, tree_lines


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("file")
    p.add_argument("--function", help="show only this function or method")
    p.add_argument("--depth", type=int, help="stop after this many levels")
    args = p.parse_args()
    tree = parse_file(args.file)
    node = tree
    if args.function:
        node = find_function(tree, args.function)
        if node is None:
            sys.exit(f"No function called {args.function!r} in {args.file}")
    print("\n".join(tree_lines(node, args.depth)))


if __name__ == "__main__":
    main()
