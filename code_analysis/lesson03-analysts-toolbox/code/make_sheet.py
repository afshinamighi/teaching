"""Create your week-3 rows in the verdict journal: tool verdicts you translate yourself.

Usage (from the course folder):
    python lesson03-analysts-toolbox/code/make_sheet.py --analyst A091

Adds 72 rows (24 snippets x ruff, mypy, bandit) and 3 rows for your Hypothesis tests
(S04, S10, S12), plus the example rows of X000 for S00. You fill in verdict / confidence /
reason: your translation of what the tool's output says.
"""
import argparse
import sys
from importlib import metadata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "shared"))
from sheet import add_rows, ensure_example  # noqa: E402
from verdicts import ANALYST_CODE, CORPUS_IDS, EXAMPLE_ANALYST, journal_file  # noqa: E402

TOOLS = ["ruff", "mypy", "bandit"]
HYPOTHESIS_SNIPPETS = ["S04", "S10", "S12"]
EXAMPLE_REASONS = {
    "ruff": "ruff found nothing for its default rules; what the code should do was not checked.",
    "mypy": "mypy found no type errors; behaviour and correctness were not checked.",
    "bandit": "bandit found nothing for its security rules; correctness was not checked.",
    "hypothesis": "Property 'greeting starts with Hello and contains the name' held for all generated names.",
}


def method(tool: str) -> str:
    try:
        return f"{tool} {metadata.version(tool)}"
    except metadata.PackageNotFoundError:
        sys.exit(f"{tool} is not installed. Do the Lesson 03 setup first.")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--analyst", required=True, help="your analyst code, e.g. A091")
    p.add_argument("--journal", default=None)
    args = p.parse_args()
    analyst = args.analyst.strip().upper()
    if not ANALYST_CODE.fullmatch(analyst) or analyst == EXAMPLE_ANALYST:
        sys.exit(f"'{args.analyst}' is not a valid analyst code (e.g. A091).")
    journal = Path(args.journal) if args.journal else journal_file(ROOT)
    if not journal.exists():
        sys.exit(f"{journal} does not exist. Did you do the Lesson 01 setup (my-labkit)?")

    added = skipped = 0
    for tool in TOOLS + ["hypothesis"]:
        snippets = HYPOTHESIS_SNIPPETS if tool == "hypothesis" else CORPUS_IDS
        # the rows carry the tool as analyst; your own code is not needed in the row
        a, s = add_rows(journal, analyst=tool, week=3, method=method(tool), snippets=snippets, source="tool")
        added, skipped = added + a, skipped + s
        ensure_example(journal, {"snippet_id": "S00", "week": 3, "source": "tool", "method": method(tool),
                                 "context": "none", "verdict": "OK", "confidence": 3,
                                 "reason": f"Example ({EXAMPLE_ANALYST}): {EXAMPLE_REASONS[tool]}",
                                 "run_id": ""}, as_analyst=tool)
    print(f"added {added} tool rows to {journal} (skipped {skipped} existing)")


if __name__ == "__main__":
    main()
