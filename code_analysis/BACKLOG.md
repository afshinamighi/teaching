# Backlog — LLM-based Code Analysis, Part 1

Last updated: 2026-12-01 (Lesson 01 draft) · Owner: Afshin

Legend: **D-** = decision (Afshin decides) · **T-** = task · status `open` / `in progress` / `done`

---

## Decided
| ID | Decision | Date |
|---|---|---|
| X-01 | Part 1 has 8 lessons (titles in `README.md`) | 2026-12-01 |
| X-02 | Format: Markdown lessons + notebooks; one folder per lesson with `README.md`, `lesson.md`, `lab.ipynb`, `code/`, `cases/`, `exercises/` | 2026-12-01 |
| X-03 | Each lesson has: Introduction · Theory · Practice · Exercises · Summary · References | 2026-12-01 |
| X-04 | `instructor/` is git-ignored and not published | 2026-12-01 |
| X-05 | Property card is **not** given upfront: pain built up in L04–L05 (reproduce / swap / change-request / drift tasks), retrospective at end of L05, card + prompt template introduced at start of L06 | 2026-12-01 |
| X-06 | Card (what to check) and prompt template (how to ask) are kept separate | 2026-12-01 |
| X-07 | One dataset grows from week 1 (`labkit/journal/verdicts.csv`); labels released in L06; held-out set released in L08 | 2026-12-01 |
| X-08 | Part 1 examples are privacy-flavoured but cover diverse properties; Part 2 (later) focuses on privacy data leaks + 3 more models | 2026-12-01 |
| X-09 | Student verdicts are **not** used as research data (for now); revisit with consent + ethics approval if that changes | 2026-12-01 |

---

## Open decisions
| ID | Question | Options / proposal | Blocks | Status |
|---|---|---|---|---|
| D-01 | Final property set | Proposal PR1–PR7 (resources closed · no crash on valid input · no swallowed errors · price never negative · no hard-coded secrets · no injection · no personal-data leak). **Provisionally applied** in corpus v0.1 — confirm or change | T-01, T-02 | open (provisional) |
| D-02 | Corpus size and domains | 24 snippets + ~7 held out; 4 domains (clinic, webshop, library, filetools). **Provisionally applied** in corpus v0.1 — confirm or change | T-01, T-03 | open (provisional) |
| D-03 | Who labels the corpus | Afshin alone / Afshin + second annotator (agreement check) | T-02 | open |
| D-04 | Structure of the instructor card | Follow exp02 threat-model structure / simpler version for Part 1 | T-02 | open |
| D-05 | Pinned model tag | `qwen3:4b` (currently = thinking-2507 build) / `qwen3:4b-instruct-2507` (proposal: instruct as default, thinking compared in L04); record digest | T-04, L03–L08 | open |
| D-06 | Lesson timing | e.g. 90 min theory + 2–3 h lab per week? | all lessons | open |
| D-07 | Minimum student hardware / OS support | e.g. ≥ 8 GB RAM, ~5 GB disk; Win / macOS / Linux | T-04 | open |
| D-08 | Python version + pinned tools | e.g. Python 3.11+; ruff, mypy, bandit, hypothesis, pytest, semgrep?, CrossHair? | T-04, L02 | open |
| D-09 | What goes in `lesson.md` vs `lab.ipynb` | e.g. theory in md, practice + analysis in notebook | all lessons | open |
| D-10 | Agreement metric in L01/L06 | Implemented: pairwise % agreement (main) + Fleiss' κ (optional notebook section). Keep κ, drop it, or make it required? | L01, L06 | open |
| D-11 | Use exp02 findings (threat model effect) as a classroom example in L05 | yes / no | L05 | open |
| D-13 | Assessment | graded deliverables? which (journal, final report L08)? | L08 | open |
| D-14 | Licence for the public repo | e.g. CC BY 4.0 (content) + MIT (code) | publishing | open |
| D-15 | Existing file `paca_tutorial_01.md` | keep / move / part of this course? | — | open |
| D-17 | Do we still need full mini-apps (`corpus/apps/`, T-03), or are self-contained snippets enough? | Snippets are self-contained now; apps only useful if L02 tests need runnable code | T-03 | open |
| D-16 | Part 2 scope | which 3 models, which leak cases | Part 2 | open (later) |

---

## Tasks
| ID | Task | Depends on | Status |
|---|---|---|---|
| T-01 | Corpus S01–S24 **draft v0.1 done** (`corpus/snippets/`, design rationale in `instructor/notes/corpus_design.md`); held-out set still to do | D-01, D-02 | in progress |
| T-02 | Write instructor card + contexts; label every (snippet, property, context) with rationale | D-03, D-04, T-01 | open |
| T-03 | Write mini-apps (`corpus/apps/`) | D-02 | open |
| T-04 | Setup: install guide, `requirements.txt`, `check_env.py`, pre-lab checklist | D-05, D-07, D-08 | open |
| T-05 | Lab kit templates: `verdicts.csv` schema (`shared/verdicts.py`), `assumptions.md`, `reflections.md`, `peers/` | — | done |
| T-06 | `shared/ask.py`: student scaffold + reference solution (in `instructor/solutions/`) | D-05 | open |
| T-07 | Analysis helpers: agreement + Fleiss' κ done (`shared/agreement.py`); stability, confusion matrix later | D-10 | in progress |
| T-08 | Pilot: run the corpus through qwen3 to check it really produces disagreement / instability before the course | T-01, T-06 | open |
| T-09 | Design the L04–L05 "pain" tasks (reproduce, swap, change request, drift) + retrospective guide | T-01 | open |
| T-10 | Guiding questions + fallback examples per lesson (`instructor/notes/`); L01 done | — | in progress |
| T-11 | Verify all references and URLs; verify Qwen3-4B architecture numbers and recommended sampling settings | — | open |
| T-L01 | Lesson 01 content **draft done**: lesson.md, lab.ipynb, code/, cases/, exercises/, instructor notes + solutions | — | done (draft, review by Afshin) |
| T-L02 … T-L08 | Write lesson content (lesson.md, lab.ipynb, code, cases, exercises) | T-01 … T-07 | open |
| T-13 | Review corpus v0.1 + Lesson 01 draft (wording, difficulty, 1.5 min per snippet realistic?) | T-L01 | open (Afshin) |
| T-14 | Review notebook in real Jupyter (generated without Jupyter; code cells tested by script) | T-L01 | open (Afshin) |
| T-12 | Initialise git + GitHub repo; check `instructor/` stays out | — | open (Afshin) |
