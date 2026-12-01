# Lesson 01 — It Depends: When Is Code "OK"?

Students judge the 24 corpus snippets with one vague question, compare their verdicts in groups, and discover that disagreement comes from hidden assumptions. The verdict journal starts here.

## Files
| Path | Purpose |
|---|---|
| [`lesson.md`](lesson.md) | Lesson text: Introduction · Theory · Practice · Exercises · Summary · References |
| [`lab.ipynb`](lab.ipynb) | Notebook: load journal, agreement, disagreement viewer, strictness, story flips, optional Fleiss' kappa |
| [`code/make_sheet.py`](code/make_sheet.py) | Adds empty week-1 rows to `labkit/journal/verdicts.csv` (`--stories` for Practice 3) |
| [`code/validate_verdicts.py`](code/validate_verdicts.py) | Checks a journal file for missing / invalid values |
| [`cases/stories.md`](cases/stories.md) | Practice 3: two stories each for S04, S15, S20 |
| [`exercises/E1-2_agreement_by_hand.md`](exercises/E1-2_agreement_by_hand.md) | Worksheet for E1.2 |

Uses: [`corpus/snippets/`](../corpus/snippets/), [`shared/verdicts.py`](../shared/verdicts.py), [`shared/agreement.py`](../shared/agreement.py), [`labkit/journal/`](../labkit/journal/).

## How to run
From the repository root (Python 3.10+, no extra packages needed for the scripts):
```bash
python lesson01-it-depends/code/make_sheet.py --analyst A07           # Practice 0
python lesson01-it-depends/code/validate_verdicts.py                  # after Practice 1
python lesson01-it-depends/code/make_sheet.py --analyst A07 --stories # Practice 3
```
Notebook: `pip install notebook`, then `jupyter notebook lesson01-it-depends/lab.ipynb`
(full setup guide follows in `setup/`).
