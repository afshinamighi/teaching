"""Add rows to the verdict journal (used by each lesson's make_sheet.py)."""
from __future__ import annotations

import csv
from pathlib import Path

from verdicts import COLUMNS, EXAMPLE_ANALYST, load


def _append(journal: Path, rows: list[dict]) -> None:
    write_header = not journal.exists() or journal.stat().st_size == 0
    with open(journal, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS)
        if write_header:
            w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in COLUMNS})


def _key(r: dict) -> tuple:
    return (r["snippet_id"], str(r["week"]), r["source"], r["analyst"], r["method"], r["context"])


def add_rows(journal: Path, analyst: str, week: int, method: str, snippets: list[str],
             contexts=("none",), source: str = "human") -> tuple[int, int]:
    """Append empty rows (verdict/confidence/reason to be filled in). Returns (added, skipped)."""
    existing = load(journal, include_examples=True) if journal.exists() and journal.stat().st_size else []
    have = {_key(r) for r in existing}
    wanted = [{"snippet_id": s, "week": week, "source": source, "analyst": analyst,
               "method": method, "context": c} for s in snippets for c in contexts]
    new = [r for r in wanted if _key(r) not in have]
    _append(journal, new)
    return len(new), len(wanted) - len(new)


def ensure_example(journal: Path, row: dict, as_analyst: str = EXAMPLE_ANALYST) -> bool:
    """Add the example row for this lesson (snippet S00) if it is not there yet.

    Human example rows belong to X000. Tool example rows keep the tool's name as analyst
    (as all tool rows do); they are recognised as examples by snippet S00.
    """
    row = {**row, "analyst": as_analyst}
    existing = load(journal, include_examples=True) if journal.exists() and journal.stat().st_size else []
    if any(_key(r) == _key({k: str(v) for k, v in row.items()}) for r in existing):
        return False
    _append(journal, [row])
    return True
