"""Small helpers to look at Python code the way an analyser does.

Used by show_ast.py, find_calls.py, show_calls.py and the Lesson 02 notebook.
Only the standard library module `ast` is used.
"""
from __future__ import annotations

import ast
from pathlib import Path

LABEL_FIELDS = ("name", "id", "attr", "arg", "module")
SKIP_FIELDS = {"ctx", "type_ignores", "type_comment", "kind"}


def parse_file(path) -> ast.Module:
    """Read a Python file and return its abstract syntax tree (AST)."""
    return ast.parse(Path(path).read_text(encoding="utf-8"), filename=str(path))


def find_function(tree: ast.AST, name: str):
    """Return the first function or method called `name` (or None)."""
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name == name:
            return node
    return None


def _label(node: ast.AST) -> str:
    parts = [type(node).__name__]
    for f in LABEL_FIELDS:
        v = getattr(node, f, None)
        if isinstance(v, str):
            parts.append(f"{f}={v!r}")
    if isinstance(node, ast.Constant):
        text = repr(node.value)
        if len(text) > 40:
            text = text[:36] + "..." + (text[-1] if text[-1] in "'\"" else "")
        parts.append(f"value={text}")
    for f in ("op",):
        v = getattr(node, f, None)
        if isinstance(v, ast.AST):
            parts.append(f"op={type(v).__name__}")
    if hasattr(node, "lineno"):
        parts.append(f"(line {node.lineno})")
    return " ".join(parts)


def tree_lines(node: ast.AST, max_depth: int | None = None, _depth: int = 0, _prefix: str = "") -> list[str]:
    """The tree as indented text lines: one node per line, children below it."""
    lines = [_prefix + _label(node)]
    if max_depth is not None and _depth >= max_depth:
        return lines
    pad = "    " * (_depth + 1)
    for field, value in ast.iter_fields(node):
        if field in SKIP_FIELDS or field == "op":
            continue
        if isinstance(value, ast.AST):
            lines += tree_lines(value, max_depth, _depth + 1, f"{pad}{field}: ")
        elif isinstance(value, list) and value and all(isinstance(v, ast.AST) for v in value):
            lines.append(f"{pad}{field}: [{len(value)}]")
            for v in value:
                lines += tree_lines(v, max_depth, _depth + 1, pad + "  - ")
    return lines


def _short(expr: ast.AST) -> str:
    """Name of what is called, with inner calls shortened: a.b(...).c"""
    if isinstance(expr, ast.Call):
        return _short(expr.func) + "(...)"
    if isinstance(expr, ast.Attribute):
        return f"{_short(expr.value)}.{expr.attr}"
    if isinstance(expr, ast.Name):
        return expr.id
    return ast.unparse(expr)


def _call_name(call: ast.Call) -> str:
    return _short(call.func)


def find_calls(tree: ast.AST, name: str) -> list[dict]:
    """All calls whose function name ends with `name`, e.g. 'open' or 'execute'.

    Each hit: line, code, and whether the call is the context of a `with` statement.
    """
    with_contexts = {id(item.context_expr) for node in ast.walk(tree)
                     if isinstance(node, (ast.With, ast.AsyncWith)) for item in node.items}
    hits = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            func = node.func
            last = func.attr if isinstance(func, ast.Attribute) else getattr(func, "id", None)
            if last == name:
                hits.append({"line": node.lineno, "code": ast.unparse(node),
                             "in_with": id(node) in with_contexts})
    return sorted(hits, key=lambda h: h["line"])


def call_graph(tree: ast.Module) -> dict[str, list[str]]:
    """{function or Class.method: [names it calls, in order]} for one file.

    Calls like self.add(...) inside a class are shown as Class.add.
    Only calls that are written as calls in the code are found.
    """
    graph: dict[str, list[str]] = {}

    def visit_function(fn, owner: str | None) -> None:
        key = f"{owner}.{fn.name}" if owner else fn.name
        methods = methods_of.get(owner, set())
        calls: list[str] = []
        for node in ast.walk(fn):
            if isinstance(node, ast.Call):
                text = _call_name(node)
                if owner and text.startswith("self.") and text[5:] in methods:
                    text = f"{owner}.{text[5:]}"
                if text not in calls:
                    calls.append(text)
        graph[key] = calls

    methods_of = {c.name: {f.name for f in c.body if isinstance(f, (ast.FunctionDef, ast.AsyncFunctionDef))}
                  for c in tree.body if isinstance(c, ast.ClassDef)}
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            visit_function(node, None)
        elif isinstance(node, ast.ClassDef):
            for item in node.body:
                if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    visit_function(item, node.name)
    return graph


def format_call_graph(graph: dict[str, list[str]]) -> str:
    lines = []
    for fn, calls in graph.items():
        lines.append(fn)
        if calls:
            lines += [f"    └─ calls {c}" for c in calls]
        else:
            lines.append("    (no calls)")
    return "\n".join(lines)
