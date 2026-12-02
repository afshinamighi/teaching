"""Check that your laptop is ready for a lesson.

Usage (from the course folder, with your virtual environment active):
    python setup/check_setup.py --lesson 1 --analyst A091

Every line must show OK before the lesson starts. WARN lines are advice.
"""
import argparse
import importlib.util
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "shared"))

results = []


def check(ok: bool, label: str, fix: str = "", warn_only: bool = False) -> None:
    status = "OK  " if ok else ("WARN" if warn_only else "FAIL")
    results.append((status, label, "" if ok else fix))


def lesson01(analyst) -> None:
    check(sys.version_info >= (3, 10), f"Python {sys.version.split()[0]} (need 3.10 or newer)",
          "Install Python 3.10+ (setup/README.md, step 1).")
    in_venv = sys.prefix != getattr(sys, "base_prefix", sys.prefix)
    check(in_venv, "virtual environment is active" if in_venv else "virtual environment is NOT active",
          "Activate it (setup/README.md, step 4), then run this check again.", warn_only=True)
    git = shutil.which("git")
    check(bool(git), "git is installed", "Install git (setup/README.md, step 1).")
    if git:
        inside = subprocess.run([git, "rev-parse", "--is-inside-work-tree"], cwd=ROOT,
                                capture_output=True, text=True).stdout.strip() == "true"
        check(inside, "course folder is a git clone (so `git pull` works)",
              "Clone the course with `git clone` (setup/README.md, step 3) instead of downloading a ZIP.")
    snippets = sorted((ROOT / "corpus" / "snippets").glob("S*.py"))
    check(len(snippets) == 24, f"corpus snippets found: {len(snippets)} of 24",
          "Run `git pull` in the course folder.")
    try:
        from verdicts import ANALYST_CODE, COLUMNS, EXAMPLE_ANALYST, labkit_dir
    except ImportError:
        check(False, "shared helpers found", "Run this script from the course folder.")
        return
    lab = labkit_dir(ROOT)
    journal = lab / "journal" / "verdicts.csv"
    check(lab.is_dir(), f"personal lab kit exists: {lab}",
          "Create it: copy labkit to my-labkit (setup/README.md, step 6).")
    if lab.is_dir():
        header_ok = journal.exists() and journal.read_text(encoding="utf-8").splitlines()[:1] == [",".join(COLUMNS)]
        check(header_ok, "journal file my-labkit/journal/verdicts.csv has the right columns",
              "Copy it again from labkit/journal/verdicts.csv.")
        check((lab / "journal" / "peers").is_dir(), "folder my-labkit/journal/peers exists",
              "Copy labkit to my-labkit again (setup/README.md, step 6).")
    check(importlib.util.find_spec("notebook") is not None, "Jupyter Notebook is installed",
          "Run: python -m pip install -r setup/requirements.txt")
    if analyst is None:
        check(False, "analyst code given", "Run again with --analyst <your code>, e.g. --analyst A091.")
    else:
        check(bool(ANALYST_CODE.fullmatch(analyst)) and analyst != EXAMPLE_ANALYST,
              f"analyst code '{analyst}' has the right form",
              "First letter of your first name (capital) + last three digits of your student number, e.g. A091.")


def lesson02(analyst) -> None:
    lesson01(analyst)
    check((ROOT / "lesson02-under-the-hood" / "code" / "astkit.py").exists(),
          "Lesson 02 files are there", "Update the course: `git pull` (setup/README.md, 'Every week').")


TOOLS_L03 = {"ruff": "0.17.6", "mypy": "2.4.1", "bandit": "1.9.4", "pytest": "9.2.0", "hypothesis": "6.168.5"}


def lesson03(analyst) -> None:
    lesson02(analyst)
    from importlib import metadata
    for tool, wanted in TOOLS_L03.items():
        try:
            have = metadata.version(tool)
        except metadata.PackageNotFoundError:
            have = None
        check(have == wanted, f"{tool} {wanted} installed" + ("" if have in (None, wanted) else f" (found {have})"),
              "Run: python -m pip install -r setup/requirements.txt")
    for tool in ["ruff", "mypy", "bandit"]:
        try:
            ok = subprocess.run([sys.executable, "-m", tool, "--version"], capture_output=True,
                                text=True, timeout=60).returncode == 0
        except (OSError, subprocess.TimeoutExpired):
            ok = False
        check(ok, f"`python -m {tool}` runs", "Run: python -m pip install -r setup/requirements.txt")


LESSONS = {1: lesson01, 2: lesson02, 3: lesson03}


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--lesson", type=int, required=True, choices=sorted(LESSONS))
    p.add_argument("--analyst", help="your analyst code, e.g. A091")
    args = p.parse_args()
    LESSONS[args.lesson](args.analyst)

    print(f"\nSetup check for Lesson {args.lesson:02d}\n" + "-" * 40)
    for status, label, fix in results:
        print(f"[{status}] {label}")
        if fix:
            print(f"         → {fix}")
    failed = sum(s == "FAIL" for s, _, _ in results)
    print("-" * 40)
    print("All required checks passed. You are ready." if not failed
          else f"{failed} check(s) failed. Fix them before the lesson.")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
