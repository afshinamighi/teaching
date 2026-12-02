"""Weekly helpers: start the week's files, build your submission.

Usage (from the course folder):
    python shared/week.py start  --week 2
    python shared/week.py submit --week 2 --analyst A091

start  : copies this week's templates into my-labkit (never overwrites):
           lessonNN-*/exercises/answers_weekNN.md      -> my-labkit/answers/
           lessonNN-*/exercises/templates/answers/*    -> my-labkit/answers/
           lessonNN-*/exercises/templates/journal/*    -> my-labkit/journal/
submit : collects your files into my-labkit/submissions/submission_<code>_<NN>/
           journal: verdicts.csv, assumptions.md, reflections.md
           answers: every file in my-labkit/answers/ whose name contains _weekNN
         and makes a .zip of that folder, ready to hand in.
("answers" is an older name for "start".)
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


def cmd_start(week: int) -> None:
    ex = lesson_dir(week) / "exercises"
    lab = labkit_dir(ROOT)
    if not lab.is_dir():
        sys.exit(f"{lab} does not exist. See setup/README.md, Lesson 01 setup, step 6.")
    plan = []
    main = ex / f"answers_week{week:02d}.md"
    if main.exists():
        plan.append((main, lab / "answers" / main.name))
    for kind in ["answers", "journal"]:
        folder = ex / "templates" / kind
        if folder.is_dir():
            plan += [(f, lab / kind / f.name) for f in sorted(folder.iterdir()) if f.is_file()]
    if not plan:
        sys.exit(f"No templates found for week {week:02d}.")
    for src, dst in plan:
        dst.parent.mkdir(parents=True, exist_ok=True)
        if dst.exists():
            print(f"already there, not overwritten: {dst}")
        else:
            shutil.copy(src, dst)
            print(f"created: {dst}")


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
    tag = f"_week{week:02d}"
    answers = sorted(f for f in (lab / "answers").glob(f"*{tag}*") if f.is_file())
    missing = [str(lab / "journal" / n) for n in JOURNAL_FILES if not (lab / "journal" / n).exists()]
    if not any(f.name == f"answers{tag}.md" for f in answers):
        missing.append(str(lab / "answers" / f"answers{tag}.md"))
    if missing:
        sys.exit("Missing file(s):\n  " + "\n  ".join(missing) +
                 f"\n(Did you run: python shared/week.py start --week {week}?)")

    name = f"submission_{analyst}_{week:02d}"
    folder = lab / "submissions" / name
    if folder.exists():
        shutil.rmtree(folder)
    folder.mkdir(parents=True)
    for n in JOURNAL_FILES:
        shutil.copy(lab / "journal" / n, folder / n)
    for f in answers:
        shutil.copy(f, folder / f.name)
    zip_path = shutil.make_archive(str(folder), "zip", root_dir=folder.parent, base_dir=name)
    print(f"Submission folder: {folder}")
    print(f"Ready to hand in:  {zip_path}")
    for f in sorted(folder.iterdir()):
        print(f"  - {f.name}")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="cmd", required=True)
    for name in ["start", "answers"]:
        a = sub.add_parser(name, help="copy this week's templates into my-labkit")
        a.add_argument("--week", type=int, required=True)
    s = sub.add_parser("submit", help="build your submission folder + zip")
    s.add_argument("--week", type=int, required=True)
    s.add_argument("--analyst", required=True)
    args = p.parse_args()
    if args.cmd in ("start", "answers"):
        cmd_start(args.week)
    else:
        cmd_submit(args.week, args.analyst)


if __name__ == "__main__":
    main()
