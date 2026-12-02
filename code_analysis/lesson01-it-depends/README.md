# Lesson 01 — It Depends: When Is Code "OK"?

Students judge the corpus snippets, compare their verdicts in groups, and discover the reasons behind disagreements. The verdict journal starts here.

> ⚠️ **Before the lesson:** finish the [Lesson 01 setup](../setup/README.md#lesson-01-setup). It is checked for everyone at the start (P0).

## Files
| Path | Purpose |
|---|---|
| [`lesson.md`](lesson.md) | Lesson text: Introduction · Theory · Practice · Exercises · Summary · References |
| [`opt_lesson.md`](opt_lesson.md) | Optional parts, linked from `lesson.md` (O1: Fleiss' kappa) |
| [`lab.ipynb`](lab.ipynb) | Notebook for P2–P3: load journal, agreement, reasons side by side, strictness, story flips |
| [`opt_lab.ipynb`](opt_lab.ipynb) | Optional notebook for O1: Fleiss' kappa step by step |
| [`code/make_sheet.py`](code/make_sheet.py) | Adds your empty week-1 rows to `my-labkit/journal/verdicts.csv` (`--stories` for P3) |
| [`code/validate_verdicts.py`](code/validate_verdicts.py) | Checks a journal file for missing / invalid values |
| [`cases/stories.md`](cases/stories.md) | P3: two stories each for S04, S15, S20 |
| [`exercises/answers_week01.md`](exercises/answers_week01.md) | Answers template for E1.2 and E1.3 |
| [`exercises/E1-2_agreement_by_hand.md`](exercises/E1-2_agreement_by_hand.md) | Worksheet for E1.2 |

Uses: [`corpus/snippets/`](../corpus/snippets/), [`corpus/examples/S00.py`](../corpus/examples/S00.py), [`shared/`](../shared/), your `my-labkit/`.

## How to run
From the course folder (`…/course-repo/code_analysis`), with the environment active. Use your own analyst code instead of `A091`.
```bash
python setup/check_setup.py --lesson 1 --analyst A091                 # P0: setup check
python lesson01-it-depends/code/make_sheet.py --analyst A091          # P0: create your rows
python lesson01-it-depends/code/validate_verdicts.py                  # P1: check your file
python lesson01-it-depends/code/make_sheet.py --analyst A091 --stories  # P3
jupyter notebook lesson01-it-depends/lab.ipynb                       # P2, P3
python shared/week.py answers --week 1                               # Exercises: start answers file
python shared/week.py submit --week 1 --analyst A091                 # Hand in: folder + zip
```
