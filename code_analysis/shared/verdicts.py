"""Verdict journal: schema, loading and validation.

Every verdict in the course (from a student, a tool or an LLM) is one row in a
CSV file with the columns below. The same schema is used in every lesson, so
results from different weeks can be compared.
"""
from __future__ import annotations

import csv
from pathlib import Path

COLUMNS = [
    "snippet_id",  # S01 ... S24 (corpus) or H01 ... (held-out, Lesson 08)
    "week",        # lesson number: 1, 2, ...
    "source",      # human | tool | llm
    "analyst",     # your pseudonym (humans), tool name or model tag
    "method",      # how the verdict was produced, e.g. Q0 (the plain question)
    "context",     # none, or a story id such as S20-A
    "verdict",     # OK | NOT_OK | UNSURE
    "confidence",  # 1 (guess) ... 5 (certain); may be empty for tools
    "reason",      # one short sentence
    "run_id",      # LLM run id (from Lesson 04); empty otherwise
]
SOURCES = {"human", "tool", "llm"}
VERDICTS = {"OK", "NOT_OK", "UNSURE"}
CORPUS_IDS = [f"S{i:02d}" for i in range(1, 25)]


def load(paths) -> list[dict]:
    """Read one or more verdict CSV files into a list of row dicts."""
    if isinstance(paths, (str, Path)):
        paths = [paths]
    rows = []
    for path in paths:
        with open(path, newline="", encoding="utf-8") as f:
            for i, row in enumerate(csv.DictReader(f), start=2):
                row = {k.strip(): (v or "").strip() for k, v in row.items() if k}
                row["_file"] = str(path)
                row["_line"] = i
                rows.append(row)
    return rows


def validate(rows: list[dict], require_complete: bool = True) -> list[str]:
    """Return a list of problems (empty list = all good)."""
    problems = []
    if rows:
        missing = [c for c in COLUMNS if c not in rows[0]]
        if missing:
            return [f"missing columns: {', '.join(missing)}"]
    seen = set()
    for r in rows:
        where = f"{Path(r['_file']).name}:{r['_line']} ({r.get('snippet_id', '?')})"
        if r["source"] not in SOURCES:
            problems.append(f"{where}: source must be one of {sorted(SOURCES)}")
        if not r["week"].isdigit():
            problems.append(f"{where}: week must be a number")
        if require_complete and r["verdict"] not in VERDICTS:
            problems.append(f"{where}: verdict must be one of {sorted(VERDICTS)}")
        if r["source"] == "human":
            if not r["analyst"]:
                problems.append(f"{where}: analyst (your pseudonym) is empty")
            if require_complete and r["confidence"] not in {"1", "2", "3", "4", "5"}:
                problems.append(f"{where}: confidence must be 1-5")
            if require_complete and not r["reason"]:
                problems.append(f"{where}: reason is empty")
        key = (r["snippet_id"], r["week"], r["source"], r["analyst"],
               r["method"], r["context"], r["run_id"])
        if key in seen:
            problems.append(f"{where}: duplicate row")
        seen.add(key)
    return problems


def select(rows: list[dict], **criteria) -> list[dict]:
    """Keep rows whose columns equal the given values, e.g. select(rows, week="1")."""
    return [r for r in rows if all(r.get(k) == str(v) for k, v in criteria.items())]
