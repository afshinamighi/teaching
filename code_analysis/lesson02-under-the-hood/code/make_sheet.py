"""Create your week-2 rows in the verdict journal: the checklist review (P1).

Usage (from the course folder):
    python lesson02-under-the-hood/code/make_sheet.py --analyst A091

Adds 6 empty rows (method CL1 = checklist review) for the snippets you review in P1,
plus one example row of the example analyst X000. Then open
my-labkit/journal/verdicts.csv in a spreadsheet program and fill in
verdict / confidence / reason for the CL1 rows.
"""
import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "shared"))
from sheet import add_rows, ensure_example  # noqa: E402
from verdicts import ANALYST_CODE, EXAMPLE_ANALYST, journal_file  # noqa: E402

CHECKLIST_SNIPPETS = ["S01", "S04", "S07", "S12", "S16", "S20"]
EXAMPLE_ROW = {"snippet_id": "S00", "week": 2, "source": "human", "method": "CL1", "context": "none",
               "verdict": "OK", "confidence": 4,
               "reason": "Checklist: all items OK or not applicable; nothing to report.", "run_id": ""}


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--analyst", required=True, help="your analyst code, e.g. A091")
    p.add_argument("--journal", default=None, help="journal file (default: my-labkit/journal/verdicts.csv)")
    args = p.parse_args()
    analyst = args.analyst.strip().upper()
    if not ANALYST_CODE.fullmatch(analyst) or analyst == EXAMPLE_ANALYST:
        sys.exit(f"'{args.analyst}' is not a valid analyst code (first letter of your first name "
                 "+ last three digits of your student number, e.g. A091).")
    journal = Path(args.journal) if args.journal else journal_file(ROOT)
    if not journal.exists():
        sys.exit(f"{journal} does not exist. Did you do the Lesson 01 setup (my-labkit)?")
    added, skipped = add_rows(journal, analyst, week=2, method="CL1", snippets=CHECKLIST_SNIPPETS)
    ex = ensure_example(journal, EXAMPLE_ROW)
    print(f"added {added} CL1 rows to {journal} (skipped {skipped} existing)"
          + ("; added the X000 example row" if ex else ""))


if __name__ == "__main__":
    main()
