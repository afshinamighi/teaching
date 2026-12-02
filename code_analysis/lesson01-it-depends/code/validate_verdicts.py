"""Check a verdict journal for missing or invalid values.

Usage (from the course folder):
    python lesson01-it-depends/code/validate_verdicts.py
    python lesson01-it-depends/code/validate_verdicts.py my-labkit/journal/peers/B123.csv
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "shared"))
from verdicts import journal_file, load, validate  # noqa: E402


def main() -> None:
    paths = sys.argv[1:] or [journal_file(ROOT)]
    rows = load(paths)
    problems = validate(rows)
    if problems:
        print(f"{len(problems)} problem(s) found:")
        for prob in problems[:15]:
            print("  -", prob)
        if len(problems) > 15:
            print(f"  ... and {len(problems) - 15} more (fill in all rows, then run again)")
        sys.exit(1)
    print(f"OK: {len(rows)} rows, no problems.")


if __name__ == "__main__":
    main()
