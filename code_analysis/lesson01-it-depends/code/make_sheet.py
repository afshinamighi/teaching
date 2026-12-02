"""Create your week-1 rows in the verdict journal, ready to fill in.

Usage (from the course folder):
    python lesson01-it-depends/code/make_sheet.py --analyst A091
    python lesson01-it-depends/code/make_sheet.py --analyst A091 --stories

The first command adds 24 empty rows (S01-S24, question Q0, no context).
The second adds the rows for Practice 3 (each story snippet under story A and B).
Then open my-labkit/journal/verdicts.csv in a spreadsheet program, fill in
verdict / confidence / reason, and save it again as CSV.
"""
import argparse
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "shared"))
from verdicts import ANALYST_CODE, COLUMNS, CORPUS_IDS, EXAMPLE_ANALYST, journal_file, load  # noqa: E402

STORY_SNIPPETS = ["S04", "S15", "S20"]


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--analyst", required=True, help="your analyst code, e.g. A091")
    p.add_argument("--stories", action="store_true", help="add the Practice 3 rows")
    p.add_argument("--journal", default=None, help="journal file (default: my-labkit/journal/verdicts.csv)")
    args = p.parse_args()

    analyst = args.analyst.strip().upper()
    if not ANALYST_CODE.fullmatch(analyst):
        sys.exit(f"'{args.analyst}' is not a valid analyst code. Use the first letter of your "
                 "first name + the last three digits of your student number, e.g. A091.")
    if analyst == EXAMPLE_ANALYST:
        sys.exit(f"{EXAMPLE_ANALYST} is reserved for the course's example analyst. Use your own code.")

    journal = Path(args.journal) if args.journal else journal_file(ROOT)
    if not journal.parent.exists():
        sys.exit(f"{journal.parent} does not exist. Did you create my-labkit? "
                 "See setup/README.md, Lesson 01 setup, step 6.")

    existing = load(journal) if journal.exists() and journal.stat().st_size else []
    have = {(r["snippet_id"], r["analyst"], r["context"]) for r in existing}

    if args.stories:
        wanted = [(s, f"{s}-{v}") for s in STORY_SNIPPETS for v in "AB"]
    else:
        wanted = [(s, "none") for s in CORPUS_IDS]
    new = [(s, c) for s, c in wanted if (s, analyst, c) not in have]

    write_header = not journal.exists() or journal.stat().st_size == 0
    with open(journal, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS)
        if write_header:
            w.writeheader()
        for sid, ctx in new:
            w.writerow({"snippet_id": sid, "week": 1, "source": "human",
                        "analyst": analyst, "method": "Q0", "context": ctx,
                        "verdict": "", "confidence": "", "reason": "", "run_id": ""})
    print(f"added {len(new)} rows to {journal} (skipped {len(wanted) - len(new)} existing)")


if __name__ == "__main__":
    main()
