# Lesson 02 — Under the Hood: How Code Gets Analysed

Students review snippets with a checklist and look at code the way an analyser does: as a tree, as paths and calls, and as flowing data.

> ⚠️ **Before the lesson:** finish the [Lesson 02 setup](../setup/README.md#lesson-02-setup). It is checked for everyone at the start (P0).

## Files
| Path | Purpose |
|---|---|
| [`lesson.md`](lesson.md) | Lesson text: Introduction · Theory · Practice · Exercises · Summary · References |
| [`opt_lesson.md`](opt_lesson.md) | Optional parts, linked from `lesson.md` (O1: Rice's theorem, O2: your own analyser) |
| [`lab.ipynb`](lab.ipynb) | Notebook: AST, finding patterns, call graphs, checklist vs. first impression |
| [`code/astkit.py`](code/astkit.py) | Small helpers around Python's `ast` module (used by the scripts and the notebook) |
| [`code/show_ast.py`](code/show_ast.py) | Print the AST of a file or one function |
| [`code/find_calls.py`](code/find_calls.py) | Find every call to a name in the corpus (and whether it is inside `with`) |
| [`code/show_calls.py`](code/show_calls.py) | Print a simple call graph of a file |
| [`code/make_sheet.py`](code/make_sheet.py) | Adds your 6 checklist rows (`CL1`) to `my-labkit/journal/verdicts.csv` |
| [`cases/checklist.md`](cases/checklist.md) | Review checklist CL1 (P1, E2.1) |
| [`cases/trace.md`](cases/trace.md) | Worksheet for tracing a value (P4) |
| [`exercises/`](exercises/) | Templates: answers, review log, starter code for E2.3 |

Uses: [`corpus/`](../corpus/), [`shared/`](../shared/), your `my-labkit/`.

## How to run
From the course folder (`…/course-repo/code_analysis`), with the environment active. Use your own analyst code instead of `A091`.
```bash
python setup/check_setup.py --lesson 2 --analyst A091                      # P0
python shared/week.py start --week 2                                       # P0: this week's files
python lesson02-under-the-hood/code/make_sheet.py --analyst A091           # P0: CL1 rows
jupyter notebook lesson02-under-the-hood/lab.ipynb                        # P2, P3, E2.5
python lesson02-under-the-hood/code/show_ast.py corpus/snippets/S07.py --function run
python lesson02-under-the-hood/code/find_calls.py open
python lesson02-under-the-hood/code/show_calls.py corpus/snippets/S24.py
python my-labkit/answers/ast_rule_week02.py                               # E2.3
python shared/week.py submit --week 2 --analyst A091                      # Hand in
```
