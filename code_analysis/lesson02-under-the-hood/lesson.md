# Lesson 02 — Under the Hood: How Code Gets Analysed

> **Last week you judged code by first impression. This week you look at code the way an analyser does** — as a tree, as paths, as calls and as flowing data — and you review code with a checklist.

| | |
|---|---|
| **Estimated time** | 390 min (≈ 6 h 30 min) — see [Lesson flow](#lesson-flow); exercises can be finished at home |
| **Before the lesson** | ⚠️ [Lesson 02 setup](../setup/README.md#lesson-02-setup) finished — checked for everyone in P0 |
| **You need** | Your laptop with the setup done, a spreadsheet program, paper and pen (for drawing graphs) |
| **You produce** | 6 checklist rows (`CL1`) in `my-labkit/journal/verdicts.csv`, your review log, `answers_week02.md`, `ast_rule_week02.py` |
| **Notebook** | [`lab.ipynb`](lab.ipynb) |

---

## Introduction

### Where we are
- In Lesson 01 you judged 24 snippets with one question and compared your verdicts in a group.
- Today you learn **how analysis works inside**: what a tool actually "sees" when it reads code, and what it can and cannot find out.
- You also try a classic human technique: **reviewing with a checklist**.
- Next lesson you use real tools — today's ideas explain what those tools do.

### Learning goals
After this lesson you can:
1. explain the difference between **static** and **dynamic** analysis;
2. review code with a checklist and record the result;
3. read the **abstract syntax tree (AST)** of a small Python function and find a pattern in it;
4. draw a **control flow graph** and a **call graph** for a small piece of code;
5. **trace a value** through code by hand (data flow);
6. tell which kinds of properties a tool can check from the code alone, and which it cannot.

### Lesson flow
| Step | ET (min) | What |
|---|---|---|
| Introduction | 15 | Where we are, goals |
| P0 | 15 | Setup check for everyone, this week's files and rows |
| T1 | 30 | What static analysis means |
| P1 | 30 | Review six snippets with a checklist |
| T2 | 30 | Code as a tree: the AST |
| P2 | 45 | Explore the AST, find a pattern |
| T3 | 30 | Paths and calls: control flow graphs and call graphs |
| P3 | 30 | Draw a control flow graph and a call graph |
| T4 | 30 | Following data: data flow and information flow |
| P4 | 30 | Trace a value by hand |
| T5 | 30 | What can be checked — and what not |
| Exercises | 45 | E2.1 – E2.5 and hand in (finish at home if needed) |
| **Total** | **390** | |

ET = estimated time. Each practice below also shows its range (shortest – longest).

---

## Theory

> ### ✅ Before T1: setup check for everyone
> Every student must have **passed the Lesson 02 setup check** (`python setup/check_setup.py --lesson 2 --analyst <your code>` → *"All required checks passed"*).
> We validate this together in **P0**. The lesson continues only when **all** laptops are ready.

**Time to Practice (Perform P0)** — then come back here for T1.

### T1 · What static analysis means
**Static analysis** = finding out something about a program **without running it**, only by reading its code.
**Dynamic analysis** = finding out something by **running** the program and watching what happens.

*Everyday analogy:* checking a recipe by **reading** it ("there is no step that turns the oven off") is static. **Cooking** it and seeing whether the cake burns is dynamic.

| | Static analysis | Dynamic analysis |
|---|---|---|
| Runs the code? | No | Yes |
| Looks at | the code text and its structure | what actually happens for chosen inputs |
| Covers | in principle **all** paths through the code | only the paths the chosen inputs take |
| Typical examples | code review, linters, type checkers, security scanners | tests, debugging, logging, measuring speed |
| Typical weakness | does not know real values → must guess, can raise false alarms | can only see what it runs → can miss problems |

- What you did in Lesson 01 — reading code and judging it — was **static analysis by a human**.
- A tool does the same thing, but with **rules** applied to the **structure** of the code (T2–T4).
- A tool's output is a list of **findings**: a rule, a place (file and line) and a message. Turning findings into a verdict is a step of its own — you will do that in Lesson 03.

**Human review with a checklist.** Teams often review each other's code before it is accepted. A checklist helps reviewers not to forget things. In P1 you try one: [`cases/checklist.md`](cases/checklist.md).

**Check yourself** (answers below)
1. You run `pytest` and all tests pass. Static or dynamic?
2. A colleague reads your pull request and comments on a missing `close()`. Static or dynamic?
3. Why can't a test prove that a function *never* crashes?

<details><summary>Answers</summary>

1. **Dynamic** — the code was run.
2. **Static** — the code was read, not run.
3. A test only runs the inputs you chose. A crash for another input stays unseen.

</details>

**Time to Practice (Perform P1)** — then come back here for T2.

### T2 · Code as a tree: the AST
Before a tool (or Python itself) can work with code, it turns the text into a **tree**:

1. **Tokens** — the text is cut into "words": `total`, `=`, `price`, `*`, `2`.
2. **Parsing** — the tokens are arranged by the grammar of Python into a tree.

That tree is called the **abstract syntax tree (AST)**. *Abstract* because spaces, comments and brackets are left out; only the structure remains.

*Analogy:* a sentence diagram at school — *subject*, *verb*, *object* — shows the structure of a sentence, not its spelling.

**Example** — the line `total = price * 2`:
```
Assign                         ← an assignment
├─ targets: Name 'total'       ← the variable that gets a value
└─ value:   BinOp  op=Mult     ← a calculation: something × something
            ├─ left:  Name 'price'
            └─ right: Constant 2
```

How to read it:
- Each box is a **node** with a **type** (`Assign`, `Name`, `BinOp`, `Call`, `Constant`, …).
- The words before `:` (`targets`, `value`, `left`, …) say which **role** a child plays.
- A function call like `open(path)` becomes a `Call` node with `func` (what is called) and `args` (the arguments).

**Why tools use the AST**
- A rule can say: *"report every `Call` whose `func` is named `open` and that is not inside a `with`"*. Spaces, comments and line breaks don't matter any more.
- Python can give you the AST of any file with its built-in `ast` module.

**What the AST does not show:** values. The tree knows that `price * 2` is computed, but not what `price` will be when the program runs.

**Time to Practice (Perform P2)** — then come back here for T3.

### T3 · Paths and calls: control flow graphs and call graphs
The AST shows the **structure**. For many questions we need to know the **order** in which things can happen.

**Control flow graph (CFG).** Boxes = steps of the code; arrows = "what can come next". An `if` splits into two arrows; a loop has an arrow back; when an **error** can happen, there is an extra arrow that jumps out.

```python
def grade(score_text):
    score = int(score_text)      # (1)  may raise ValueError
    if score >= 55:              # (2)
        result = "pass"          # (3)
    else:
        result = "fail"          # (4)
    return result                # (5)
```
```
 (1) score = int(...) ──error──────────────────► leaves the function with ValueError
  │
 (2) score >= 55 ?
  ├── yes ─► (3) result = "pass" ─┐
  └── no ──► (4) result = "fail" ─┤
                                  ▼
                           (5) return result
```
- A **path** is one way through the graph from start to end. Here there are three: via (3), via (4), and the error path.
- Many questions are questions about **all paths**: *"is the file closed on every path?"*, *"is the input checked on every path before it is used?"*

**Call graph.** Boxes = functions and methods; arrows = "calls".
```python
def load(path):  return parse(read(path))
def read(path):  ...
def parse(text): ...
```
```
load ──► read
  └────► parse
```
- A call graph tells an analyser **where to look next**: to understand `load`, you must also understand `read` and `parse`.
- In a class, `self.add(...)` means: call the method `add` of the same object.

**Time to Practice (Perform P3)** — then come back here for T4.

### T4 · Following data: data flow and information flow
**Data flow** = following a **value**: where does it come from, and where is it used?
```python
def welcome(user):
    name = user.name.strip()      # 2: the value enters (from user.name) and is cleaned
    message = "Hi " + name        # 3: it is combined into a new value
    print(message)                # 4: it leaves the program: shown on screen
```
- Line 2 **defines** `name`; line 3 **uses** it and defines `message`; line 4 uses `message`.
- Following these links is called **tracing** a value.

**Information flow** = data flow with a question attached: *can information from **here** end up **there**?*
- **Source** — where data enters: user input, a file, a database, the network.
- **Sink** — where data leaves or has an effect: the screen, a log file, an exported file, a database query, another system.
- In the example: source `user.name` → sink `print`.

Why this matters:
- Many security and privacy problems are information-flow problems: data from one place ends up somewhere it should not be, or has an effect it should not have.
- To follow data across functions, an analyser combines the **call graph** (T3) with **data flow** inside each function.

> Today you only follow values **directly** (copied, combined, passed on). In Lesson 08 you go further.

**Time to Practice (Perform P4)** — then come back here for T5.

### T5 · What can be checked — and what not
Different properties need different knowledge. The more a property depends on **values**, **all possible paths** or **the world outside the code**, the harder it is to check automatically.

| Kind of property | Example | What the analyser needs | Can a tool decide it from the code alone? |
|---|---|---|---|
| Text / pattern | "no `print()` in library code" · "no `except: pass`" | the text or the AST | **Yes**, exactly |
| Types | "`len()` is only called on things that have a length" | AST + type information | Mostly; needs type hints for certainty |
| Resources | "every database connection is closed on every path" | control flow graph incl. error paths | Approximately |
| Information flow | "a password typed by the user is never written to a log" | data flow + call graph | Approximately |
| Functional | "`average()` always returns a value between the smallest and the largest input" | reasoning about **values** | Rarely in general; tests and verifiers help |
| Depends on the situation | "printing the customer's address on this page is allowed" | knowledge **outside** the code: who sees the page? | **No** — the code does not contain the answer |

**Why "approximately"?** A tool does not run the code, so it does not know the real values or which paths really happen. It must **guess on the safe side** or **on the quiet side**:

- **Sound** analysis: never misses a real problem of the kind it checks — but may raise **false alarms** (false positives).
- **Complete** analysis: every reported problem is real — but it may **miss** problems (false negatives).
- For interesting properties a tool usually cannot be both. *(Connect to Lesson 01: sound = no false negatives, complete = no false positives.)*

> Note: books and tools do not all use these two words the same way. In this course we use the definitions above — the same as Møller & Schwartzbach (see References): soundness = *don't miss any errors*, completeness = *don't raise false alarms*.

**What a tool — or a human analyst — needs to know**
- **The language**: what each statement does, including hidden steps. Example: in `f"{patient!r}"` Python calls the method `__repr__` — there is no visible call in the code, and a simple call graph does not show it.
- **The libraries**: what `sqlite3.connect`, `open` or `logging` really do.
- **The property**: what exactly is being checked.
- **The situation**: where the code runs, who sees its output, what input is possible.

> 📎 **Optional — why no tool can be perfect.** A famous result from 1953 shows that no program can decide every interesting property of every other program: [opt_lesson.md → O1](opt_lesson.md#o1--why-no-analyser-can-be-perfect-rices-theorem).

**Check yourself** (answers below)
1. A tool warns about every `open()` call, even the ones inside `with`. Sound, complete, or neither?
2. Which needs knowledge outside the code: "this variable is never `None`" or "this phone number may be shown on this screen"?

<details><summary>Answers</summary>

1. It reports every real problem (sound for this rule), but also many false alarms — so **not complete**.
2. The **phone number** question: whether showing it is allowed depends on the situation, not on the code.

</details>

Now go on to the [Exercises](#exercises).

---

## Practice

### P0 · Setup check and this week's files
**ET: 15 – 30 min**

*Goal and process.* As every week, all laptops must work before we start. Everyone runs the setup check for Lesson 02, and your teacher checks the result. Then you create this week's files in your lab kit and your journal rows for the checklist review.

1. Open a terminal, go to your course workspace and activate the environment:
   - macOS / Linux: `cd ~/courses/code-analysis && source .venv/bin/activate && cd course-repo/code_analysis`
   - Windows (PowerShell): `cd $HOME\courses\code-analysis; .venv\Scripts\Activate.ps1; cd course-repo\code_analysis`
2. Run the setup check with your analyst code (e.g. `A091`) and show the result to your teacher:
   ```bash
   python setup/check_setup.py --lesson 2 --analyst A091
   ```
3. Create this week's files (review log, answers file, starter code):
   ```bash
   python shared/week.py start --week 2
   ```
4. Create your rows for the checklist review:
   ```bash
   python lesson02-under-the-hood/code/make_sheet.py --analyst A091
   ```
5. Open `my-labkit/journal/verdicts.csv`. New this week:

   | Columns | In Lesson 02 |
   |---|---|
   | `snippet_id` (S01, S04, S07, S12, S16, S20), `week` (`2`), `source` (`human`), `analyst`, `method` (`CL1` = checklist review), `context` (`none`) | **prefilled** — don't change them |
   | `run_id` | stays **empty** |
   | `verdict`, `confidence`, `reason` | **you fill these in** (P1, E2.1) |

   Your week-1 rows stay as they are. The example analyst **X000** has a new example row for `S00` with method `CL1`.

### P1 · Review six snippets with a checklist
**ET: 30 – 45 min**

*Goal and process.* You review six snippets again — but this time **item by item with a checklist**, instead of by first impression. For each snippet you go through all checklist items, write short notes in your review log, and then give an overall verdict in your journal. Later (notebook section 5) you compare these verdicts with your week-1 first impressions. Work alone.

> ⏱️ About **5–7 minutes per snippet**. Not finished with all six? **Continue in E2.1** — all six are required for the hand-in.

1. Open the checklist [`cases/checklist.md`](cases/checklist.md) and your review log `my-labkit/journal/review_log.md`.
2. Look at the filled-in example for `S00` (by X000) at the top of the review log.
3. For each of `S01`, `S04`, `S07`, `S12`, `S16`, `S20` (in [`corpus/snippets/`](../corpus/snippets/)):
   - go through **all 8 items** and mark each one: ✓ ✗ ? or –, with a short note;
   - decide your **overall verdict**, confidence and a one-sentence reason.
4. Enter the overall verdict in the snippet's `CL1` row in `verdicts.csv`.
5. Don't look back at your week-1 verdicts while reviewing.
6. Save as CSV and check: `python lesson01-it-depends/code/validate_verdicts.py`

### P2 · Explore the AST, find a pattern
**ET: 30 – 45 min**

*Goal and process.* You look at real code the way a tool does: as a tree. You first read the tree of the example snippet, then of a corpus snippet, and finally you let a small search find a pattern in all 24 snippets. The aim is to see that a tool's "rule" is a search for a shape in the tree.

1. Open the notebook:
   ```bash
   jupyter notebook lesson02-under-the-hood/lab.ipynb
   ```
2. Run **1 · Setup** and **2 · The tree of a program**. For `S00`: find the `FunctionDef`, its argument `name`, and the `Return`.
3. For `S04` (`average_rating`): find the division (`BinOp op=Div`) and the two calls under it. Which call is on the left, which on the right?
4. In the *Try it yourself* cell, look at `S07` (`run`). Find the `Try` node and its `handlers`. What is inside the `ExceptHandler`?
5. Run **3 · Finding a pattern**. Which snippets call `open` outside a `with`? Search for two more names of your choice.
6. The same works in the terminal:
   ```bash
   python lesson02-under-the-hood/code/show_ast.py corpus/snippets/S07.py --function run
   python lesson02-under-the-hood/code/find_calls.py open
   ```

### P3 · Draw a control flow graph and a call graph
**ET: 30 – 45 min**

*Goal and process.* You draw two graphs **by hand** on paper — this is how you learn to see paths and calls. Then you compare your call graph with what a small tool finds. Work in pairs; each of you draws, then you compare.

1. **Control flow graph of `S01` (`LogReader.tail`)**:
   - one box per statement, arrows for "what comes next";
   - think about each statement: **can it fail?** If yes, draw an extra arrow for the error.
   - Count the paths from start to end.
2. **Call graph of `S24`**: one box per method (`Patient.__init__`, `Patient.__repr__`, `Scheduler.__init__`, `Scheduler.book`); an arrow for every call you can find.
3. Compare your call graph with the tool's — notebook section **4 · Call graphs**, or:
   ```bash
   python lesson02-under-the-hood/code/show_calls.py corpus/snippets/S24.py
   ```
4. Discuss with your partner: do your drawing and the tool's output agree? If not, who is right?
5. Keep your drawings (photo) — you may use them in E2.4.

### P4 · Trace a value by hand
**ET: 15 – 30 min**

*Goal and process.* You follow one value through the code, line by line, from where it enters to where it ends up — the basis of information flow. You do it on paper with a small table, for two snippets.

1. Open [`cases/trace.md`](cases/trace.md) and read the example.
2. **Trace 1 — `S16`**: follow `term` from the start of `by_title()` to where it ends up. Fill in the table.
3. **Trace 2 — `S20`**: follow `member.email` from the start of `register()`. Fill in the table.
4. For each trace, answer the two questions under the table.
5. Compare with a neighbour. Did you both find the same end point?

---

## Exercises

**Where you write your answers**

| Exercise | Write in |
|---|---|
| E2.1 | `my-labkit/journal/review_log.md` (notes) + `verdicts.csv` (6 `CL1` rows) |
| E2.2, E2.4 | `my-labkit/answers/answers_week02.md` (drawings may also be `graphs_week02.png` / `.jpg` in `my-labkit/answers/`) |
| E2.3 | `my-labkit/answers/ast_rule_week02.py` |
| E2.5 | `my-labkit/journal/reflections.md` — add a section `## Week 02` |

Did you skip P0 step 3? Create the files now: `python shared/week.py start --week 2`

### E2.1 · Finish the checklist reviews *(T1, P1)*
- **All six** snippets (`S01`, `S04`, `S07`, `S12`, `S16`, `S20`) must be reviewed for the hand-in.
- Finish the ones you did not complete in P1: all 8 items in your review log, then the overall verdict, confidence and reason in the `CL1` row.
- Validate your file: `python lesson01-it-depends/code/validate_verdicts.py`

### E2.2 · What can be checked? *(T5)*
Fill in the table in `answers_week02.md`: for each of the 8 properties, give
- the **kind** (from the T5 table),
- **what an analyser needs** (text, AST, control flow graph, call graph, data flow, values, knowledge outside the code),
- whether a tool can decide it from the code alone: **always**, **approximately** or **no** — and why.

### E2.3 · Your first analysis rule *(T2, P2)*
1. Open `my-labkit/answers/ast_rule_week02.py`. It visits every `except` block of every snippet.
2. Complete the `TODO`: report the block when it contains **only** `pass`.
   Tip: run `show_ast.py` on `S07` (function `run`) to see what such a block looks like in the tree.
3. Run it from the course folder:
   ```bash
   python my-labkit/answers/ast_rule_week02.py
   ```
4. In `answers_week02.md`: list the findings, compare them with your `CL1` notes, and give one case your rule would **miss** or report **wrongly**.

> 📎 **Optional — more rules.** How the same idea grows into a small tool: [opt_lesson.md → O2](opt_lesson.md#o2--write-your-own-analyser-with-astnodevisitor).

### E2.4 · Graphs for S03 *(T3, P3)*
- Draw the **control flow graph** of `OrderRepository.add` and the **call graph** of `S03`.
- Compare your call graph with `python lesson02-under-the-hood/code/show_calls.py corpus/snippets/S03.py`.
- Put both in `answers_week02.md` (ASCII), or as a photo `my-labkit/answers/graphs_week02.png` (or `.jpg`).

### E2.5 · Reflection
In `reflections.md`, add `## Week 02` and answer briefly:
1. Run notebook section **5**. Did the checklist change any of your verdicts compared with week 1? Which, and why?
2. Was the checklist review easier or harder than the first impression? What did the checklist make you look at that you skipped last week?
3. Which kind of property from T5 would you trust a tool with most, and least?

### Hand in
Hand in **one folder**: **`submission_<analyst code>_02`** — e.g. **`submission_A091_02`**.

| The folder contains | From |
|---|---|
| `verdicts.csv` (now incl. your 6 `CL1` rows) | `my-labkit/journal/` |
| `assumptions.md`, `reflections.md` | `my-labkit/journal/` |
| `answers_week02.md`, `ast_rule_week02.py`, and any `graphs_week02.*` | `my-labkit/answers/` |

Your review log stays with you — it is not handed in.

1. Check before you build it:
   - [ ] `verdicts.csv`: **all 6** `CL1` rows filled in (verdict, confidence, reason); validator says OK
   - [ ] `answers_week02.md`: E2.2, E2.3 and E2.4 answered
   - [ ] `ast_rule_week02.py`: runs and reports its findings
   - [ ] `reflections.md`: *Week 02* filled in
2. Build the folder and `.zip`:
   ```bash
   python shared/week.py submit --week 2 --analyst A091
   ```
3. Hand in the **`.zip`** the way your teacher tells you.

### Before the next lesson
- [ ] **Prepare for Lesson 03:** do the [Lesson 03 setup](../setup/README.md#lesson-03-setup) (it installs the analysis tools) and run its check. It is checked for everyone at the start of Lesson 03.

---

## Summary
- **Static analysis** reads code without running it; **dynamic analysis** runs it and watches. Human review is static analysis by a person; a **checklist** makes it more systematic.
- Tools work on the **AST**: the code as a tree of typed nodes. A rule is a search for a shape in that tree.
- A **control flow graph** shows the possible paths, including error paths; a **call graph** shows who calls whom.
- **Data flow** follows a value; **information flow** asks whether data from a **source** can reach a **sink**.
- Some properties can be checked exactly from the code; many only **approximately**; some **not at all**, because the answer lies outside the code. **Sound** = no missed problems, **complete** = no false alarms — rarely both.

**Looking ahead.** Next week you run real tools on the corpus and translate their findings into verdicts.

---

## References
- **Python documentation — `ast`: Abstract syntax trees.** The official reference for the `ast` module (`ast.parse`, `ast.dump`, `ast.walk`, `ast.NodeVisitor`). <https://docs.python.org/3/library/ast.html>
- **Green Tree Snakes — the missing Python AST docs.** A practical field guide to working with Python ASTs, complementing the official docs. <https://greentreesnakes.readthedocs.io/>
- **Google Engineering Practices — What to look for in a code review.** Design, functionality, complexity, tests, naming, comments, style, consistency, documentation, every line, context, good things. <https://google.github.io/eng-practices/review/reviewer/looking-for.html>
- **Python Tutor.** Free online tool that runs Python step by step and shows variables and objects — useful to check a hand trace (P4). <https://pythontutor.com/>
- **Møller, A. & Schwartzbach, M. I. — *Static Program Analysis*** (free online book, Aarhus University). For the curious: the chapters on control flow graphs and data flow analysis go much deeper than this lesson. <https://cs.au.dk/~amoeller/spa/>

**Optional reading** for this lesson is listed in [opt_lesson.md](opt_lesson.md).
