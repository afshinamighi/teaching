# Lesson 03 — The Analyst's Toolbox: Linters, Scanners and Tests

Students run analysis tools and property-based tests on the corpus snippets, translate the output into verdicts, and compare it with their own verdicts.

> ⚠️ **Before the lesson:** finish the [Lesson 03 setup](../setup/README.md#lesson-03-setup) (tools installed). It is checked for everyone at the start (P0).

## Files
| Path | Purpose |
|---|---|
| [`lesson.md`](lesson.md) | Lesson text: Introduction · Theory · Practice · Exercises · Summary · References |
| [`opt_lesson.md`](opt_lesson.md) | Optional parts (O1 verifiers, O2 industry tools, O3 more rules) |
| [`lab.ipynb`](lab.ipynb) | Notebook: findings, my translations, translation agreement, tools next to humans |
| [`code/run_tools.py`](code/run_tools.py) | Runs ruff, mypy and bandit on the corpus the same way for everyone; saves `my-labkit/runs/tools_week03.csv` |
| [`code/make_sheet.py`](code/make_sheet.py) | Adds your 75 tool rows to `my-labkit/journal/verdicts.csv` |
| [`cases/example_finding.py`](cases/example_finding.py) | Small example used in T2 |
| [`exercises/`](exercises/) | Templates: answers, Hypothesis test file |

Uses: [`corpus/`](../corpus/), [`shared/`](../shared/), your `my-labkit/`.

## How to run
From the course folder (`…/course-repo/code_analysis`), with the environment active. Use your own analyst code instead of `A091`.
```bash
python setup/check_setup.py --lesson 3 --analyst A091                     # P0
python shared/week.py start --week 3                                      # P0: this week's files
python lesson03-analysts-toolbox/code/make_sheet.py --analyst A091        # P0: tool rows
python -m ruff check --isolated corpus/snippets                           # P1
python -m mypy --ignore-missing-imports corpus/snippets                   # P1
python -m bandit -q -r corpus/snippets                                    # P1
python lesson03-analysts-toolbox/code/run_tools.py                        # P1: findings table
jupyter notebook lesson03-analysts-toolbox/lab.ipynb                     # P1–P4
python -m pytest my-labkit/answers/test_week03.py                         # P3, E3.3
python shared/week.py submit --week 3 --analyst A091                      # Hand in
```
