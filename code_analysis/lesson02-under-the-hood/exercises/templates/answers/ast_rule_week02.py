"""E2.3 — My first analysis rule.

Goal: find every `except` block that does nothing but `pass`
(the error is caught and then silently ignored).

Run it from the course folder:
    python my-labkit/answers/ast_rule_week02.py
"""
import ast
from pathlib import Path

COURSE = Path(__file__).resolve().parents[2]          # my-labkit/answers/ -> course folder
SNIPPETS = sorted((COURSE / "corpus" / "snippets").glob("S*.py"))


class SilentExceptFinder(ast.NodeVisitor):
    """Visits every node of the tree; we only care about `except` blocks."""

    def __init__(self) -> None:
        self.hits: list[int] = []                     # line numbers of findings

    def visit_ExceptHandler(self, node: ast.ExceptHandler) -> None:
        # `node.body` is the list of statements inside the except block.
        # Look at S07 with show_ast.py to see what such a block looks like in the tree.
        # TODO: if the block contains only a `pass` statement, add node.lineno to self.hits
        self.generic_visit(node)                      # keep visiting the children


def check(path: Path) -> list[int]:
    finder = SilentExceptFinder()
    finder.visit(ast.parse(path.read_text(encoding="utf-8")))
    return finder.hits


if __name__ == "__main__":
    total = 0
    for path in SNIPPETS:
        for line in check(path):
            total += 1
            print(f"{path.stem}  line {line}: except block only says `pass`")
    print(f"{total} finding(s) in {len(SNIPPETS)} snippets")
