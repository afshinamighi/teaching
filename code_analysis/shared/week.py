"""Weekly helpers: start your exercise answers, build your submission.

Usage (from the course folder):
    python shared/week.py answers --week 1
    python shared/week.py submit  --week 1 --analyst A091

answers : copies the answers template of that lesson to my-labkit/answers/answers_weekNN.md
submit  : collects your files into my-labkit/submissions/submission_<code>_<NN>/
          and makes a .zip of that folder, ready to hand in
"""
import argparse
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "shared"))
from verdicts import ANALYST_CODE, EXAMPLE_ANALYST, journal_file, labkit_dir, load, validate  # noqa: E402

JOURNAL_FILES = ["verdicts.csv", "assumptions.md", "reflections.md"]


def lesson_dir(week: int) -> Path:
    hits = sorted(ROOT.glob(f"lesson{week:02d}-*"))
    if not hits:
        sys.exit(f"No lesson folder found for week {week:02d}.")
    return hits[0]


def cmd_answers(week: int) -> None:
    template = lesson_dir(week) / "exercises" / f"answers_week{week:02d}.md"
    if not template.exists():
        sys.exit(f"No answers template for week {week:02d} ({template}).")
    target = labkit_dir(ROOT) / "answers" / template.name
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        print(f"Already there, not overwritten: {target}")
        return
    shutil.copy(template, target)
    print(f"Created {target} — write your answers there.")


def cmd_submit(week: int, analyst: str) -> None:
    analyst = analyst.strip().upper()
    if not ANALYST_CODE.fullmatch(analyst) or analyst == EXAMPLE_ANALYST:
        sys.exit(f"'{analyst}' is not a valid analyst code (e.g. A091).")
    lab = labkit_dir(ROOT)
    problems = validate(load(journal_file(ROOT)))
    if problems:
        print("Your verdicts.csv still has problems — fix them first:")
        for prob in problems[:15]:
            print("  -", prob)
        sys.exit(1)
    answers = lab / "answers" / f"answers_week{week:02d}.md"
    missing = [str(f) for f in [answers] + [lab / "journal" / n for n in JOURNAL_FILES] if not f.exists()]
    if missing:
        sys.exit("Missing file(s):\n  " + "\n  ".join(missing))

    name = f"submission_{analyst}_{week:02d}"
    folder = lab / "submissions" / name
    if folder.exists():
        shutil.rmtree(folder)
    folder.mkdir(parents=True)
    for n in JOURNAL_FILES:
        shutil.copy(lab / "journal" / n, folder / n)
    shutil.copy(answers, folder / answers.name)
    zip_path = shutil.make_archive(str(folder), "zip", root_dir=folder.parent, base_dir=name)
    print(f"Submission folder: {folder}")
    print(f"Ready to hand in:  {zip_path}")
    for f in sorted(folder.iterdir()):
        print(f"  - {f.name}")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("answers", help="start your answers file for a week")
    a.add_argument("--week", type=int, required=True)
    s = sub.add_parser("submit", help="build your submission folder + zip")
    s.add_argument("--week", type=int, required=True)
    s.add_argument("--analyst", required=True)
    args = p.parse_args()
    if args.cmd == "answers":
        cmd_answers(args.week)
    else:
        cmd_submit(args.week, args.analyst)


if __name__ == "__main__":
    main()
