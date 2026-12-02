# Lesson 01 — It Depends: When Is Code "OK"?

Students judge the 24 corpus snippets with one vague question, compare their verdicts in groups, and discover that disagreement comes from hidden assumptions. The verdict journal starts here.

> ⚠️ **Before the lesson:** finish the [Lesson 01 setup](../setup/README.md#lesson-01-setup). It is checked for everyone at the start (P0).

## Files
| Path | Purpose |
|---|---|
| [`lesson.md`](lesson.md) | Lesson text: Introduction · Theory · Practice · Exercises · Summary · References |
| [`lab.ipynb`](lab.ipynb) | Notebook: load journal, agreement, disagreement viewer, strictness, story flips, optional Fleiss' kappa |
| [`code/make_sheet.py`](code/make_sheet.py) | Adds your empty week-1 rows to `my-labkit/journal/verdicts.csv` (`--stories` for P3) |
| [`code/validate_verdicts.py`](code/validate_verdicts.py) | Checks a journal file for missing / invalid values |
| [`cases/stories.md`](cases/stories.md) | P3: two stories each for S04, S15, S20 |
| [`exercises/E1-2_agreement_by_hand.md`](exercises/E1-2_agreement_by_hand.md) | Worksheet for E1.2 |

Uses: [`corpus/snippets/`](../corpus/snippets/), [`shared/verdicts.py`](../shared/verdicts.py), [`shared/agreement.py`](../shared/agreement.py), your `my-labkit/journal/`.

## How to run
From the course folder (`courses/code-analysis/course-repo/code_analysis`), with the environment active:
```bash
python setup/check_setup.py --lesson 1 --analyst A67              # P0: setup check
python lesson01-it-depends/code/make_sheet.py --analyst A67       # P0: create your rows
python lesson01-it-depends/code/validate_verdicts.py              # P1: check your file
python lesson01-it-depends/code/make_sheet.py --analyst A67 --stories   # P3
jupyter notebook lesson01-it-depends/lab.ipynb                    # P2, P3
```
Use your own analyst code instead of `A67`.
