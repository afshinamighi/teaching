"""Run ruff, mypy and bandit on the corpus and collect their findings in one table.

Usage (from the course folder):
    python lesson03-analysts-toolbox/code/run_tools.py
    python lesson03-analysts-toolbox/code/run_tools.py --snippet S16

Writes my-labkit/runs/tools_week03.csv (one row per finding) and prints an overview
per snippet. The tools are run in the same way for everyone:
    ruff   : python -m ruff check --isolated <files>      (default rules, no config files)
    mypy   : python -m mypy --ignore-missing-imports <files>
    bandit : python -m bandit -q -f json <files>
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import subprocess
import sys
import tempfile
from importlib import metadata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "shared"))
from verdicts import labkit_dir  # noqa: E402

TOOLS = ["ruff", "mypy", "bandit"]
FIELDS = ["tool", "version", "snippet_id", "line", "rule", "severity", "message"]
MYPY_LINE = re.compile(r"^(?P<file>[^:]+):(?P<line>\d+): (?P<sev>error|warning|note): (?P<msg>.*?)(?:\s+\[(?P<code>[\w-]+)\])?$")


def version(tool: str) -> str:
    try:
        return metadata.version(tool)
    except metadata.PackageNotFoundError:
        return "not installed"


def _run(args: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-m", *args], capture_output=True, text=True, cwd=ROOT)


def run_ruff(files: list[Path]) -> list[dict]:
    out = _run(["ruff", "check", "--isolated", "--no-cache", "--output-format", "json", *map(str, files)])
    return [{"tool": "ruff", "snippet_id": Path(f["filename"]).stem, "line": f["location"]["row"],
             "rule": f["code"], "severity": "", "message": f["message"]} for f in json.loads(out.stdout or "[]")]


def run_mypy(files: list[Path]) -> list[dict]:
    with tempfile.TemporaryDirectory() as cache:
        out = _run(["mypy", "--ignore-missing-imports", "--no-error-summary", "--cache-dir", cache, *map(str, files)])
    found = []
    for line in out.stdout.splitlines():
        m = MYPY_LINE.match(line.strip())
        if m and m["sev"] != "note":
            found.append({"tool": "mypy", "snippet_id": Path(m["file"]).stem, "line": int(m["line"]),
                          "rule": m["code"] or "", "severity": m["sev"], "message": m["msg"]})
    return found


def run_bandit(files: list[Path]) -> list[dict]:
    out = _run(["bandit", "-q", "-f", "json", *map(str, files)])
    data = json.loads(out.stdout or "{}")
    return [{"tool": "bandit", "snippet_id": Path(r["filename"]).stem, "line": r["line_number"],
             "rule": r["test_id"], "severity": f"{r['issue_severity']}/{r['issue_confidence']}",
             "message": r["issue_text"]} for r in data.get("results", [])]


def collect(files: list[Path]) -> list[dict]:
    rows = []
    for tool, runner in [("ruff", run_ruff), ("mypy", run_mypy), ("bandit", run_bandit)]:
        v = version(tool)
        rows += [{**r, "version": v} for r in runner(files)]
    return sorted(rows, key=lambda r: (r["snippet_id"], r["tool"], r["line"]))


def load_findings(path: Path) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def overview(findings: list[dict], snippets: list[str]) -> str:
    head = f"{'snippet':<8}" + "".join(f"{t:<26}" for t in TOOLS)
    lines = [head, "-" * len(head)]
    for s in snippets:
        cells = []
        for t in TOOLS:
            hits = [f"{r['rule']}@{r['line']}" for r in findings if r["snippet_id"] == s and r["tool"] == t]
            cells.append(", ".join(hits) if hits else "–")
        lines.append(f"{s:<8}" + "".join(f"{c:<26}" for c in cells))
    return "\n".join(lines)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--snippet", help="only this snippet, e.g. S16 (the CSV is then not written)")
    args = p.parse_args()
    folder = ROOT / "corpus" / "snippets"
    files = [folder / f"{args.snippet}.py"] if args.snippet else sorted(folder.glob("S*.py"))
    missing = [t for t in TOOLS if version(t) == "not installed"]
    if missing:
        sys.exit(f"Not installed: {', '.join(missing)}. Do the Lesson 03 setup first.")
    findings = collect(files)
    print(overview(findings, [f.stem for f in files]))
    print(f"\n{len(findings)} finding(s). Tool versions: " + ", ".join(f"{t} {version(t)}" for t in TOOLS))
    if not args.snippet:
        out = labkit_dir(ROOT) / "runs" / "tools_week03.csv"
        out.parent.mkdir(parents=True, exist_ok=True)
        with open(out, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=FIELDS)
            w.writeheader()
            w.writerows(findings)
        print(f"Saved: {out}")


if __name__ == "__main__":
    main()
