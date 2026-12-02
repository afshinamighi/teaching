# Answers — week 02 (Lesson 02)

Analyst code:

> E2.1 goes in `verdicts.csv` (CL1 rows) and your review log, E2.3 in `ast_rule_week02.py`, E2.5 in `reflections.md` (*Week 02*).

## E2.2 · What can be checked?

| # | Property | Kind | What does an analyser need? | Can a tool decide it from the code alone? (always / approximately / no) | Why |
|---|---|---|---|---|---|
| 1 | No line is longer than 100 characters |  |  |  |  |
| 2 | Every function has a docstring |  |  |  |  |
| 3 | Every opened file is closed, also when an error happens |  |  |  |  |
| 4 | Text typed by a user never reaches `cursor.execute(...)` unchanged |  |  |  |  |
| 5 | `average_rating()` is never called while the list of ratings is empty |  |  |  |  |
| 6 | `final_price()` never returns a negative number |  |  |  |  |
| 7 | This program finishes for every possible input |  |  |  |  |
| 8 | Writing the patient list to this file is allowed |  |  |  |  |

## E2.3 · My AST rule
- Findings of my rule (snippet + line):
- Does bandit or a human reviewer find the same? (compare with your CL1 notes)
- One case my rule would miss, or report wrongly:

## E2.4 · Control flow and call graph for S03
Draw both (ASCII here, or a photo/drawing saved as `my-labkit/answers/graphs_week02.png` or `.jpg`).

### Control flow graph of `OrderRepository.add`


### Call graph of S03


### Compare with `show_calls.py`: anything different?

