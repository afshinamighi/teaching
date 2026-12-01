"""Create your week-1 rows in the verdict journal, ready to fill in.

Usage (from the repository root):
    python lesson01-it-depends/code/make_sheet.py --analyst A07
    python lesson01-it-depends/code/make_sheet.py --analyst A07 --stories

The first command adds 24 empty rows (S01-S24, question Q0, no context).
The second adds the rows for Practice 3 (each story snippet under story A and B).
Then open labkit/journal/verdicts.csv in a spreadsheet program, fill in
verdict / confidence / reason, and save it again as CSV.
"""
import argparse
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "shared"))
from verdicts import COLUMNS, CORPUS_IDS, load  # noqa: E402

STORY_SNIPPETS = ["S04", "S15", "S20"]


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--analyst", required=True, help="your pseudonym, e.g. A07")
    p.add_argument("--stories", action="store_true", help="add the Practice 3 rows")
    p.add_argument("--journal", default=ROOT / "labkit" / "journal" / "verdicts.csv")
    args = p.parse_args()

    journal = Path(args.journal)
    existing = load(journal) if journal.exists() and journal.stat().st_size else []
    have = {(r["snippet_id"], r["analyst"], r["context"]) for r in existing}

    if args.stories:
        wanted = [(s, f"{s}-{v}") for s in STORY_SNIPPETS for v in "AB"]
    else:
        wanted = [(s, "none") for s in CORPUS_IDS]
    new = [(s, c) for s, c in wanted if (s, args.analyst, c) not in have]

    write_header = not journal.exists() or journal.stat().st_size == 0
    with open(journal, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS)
        if write_header:
            w.writeheader()
        for sid, ctx in new:
            w.writerow({"snippet_id": sid, "week": 1, "source": "human",
                        "analyst": args.analyst, "method": "Q0", "context": ctx,
                        "verdict": "", "confidence": "", "reason": "", "run_id": ""})
    print(f"added {len(new)} rows to {journal} (skipped {len(wanted) - len(new)} existing)")


if __name__ == "__main__":
    main()
