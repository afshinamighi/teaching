# Lesson 03 — The Analyst's Toolbox: Linters, Scanners and Tests

> **This week the tools join in.** You run three analysis tools and a testing tool on the same corpus — and you decide yourself what their output means.

| | |
|---|---|
| **Estimated time** | 345 min (≈ 5 h 45 min) — see [Lesson flow](#lesson-flow); exercises can be finished at home |
| **Before the lesson** | ⚠️ [Lesson 03 setup](../setup/README.md#lesson-03-setup) finished (tools installed) — checked for everyone in P0 |
| **You need** | Your laptop with the setup done, a spreadsheet program |
| **You produce** | 75 tool rows in `my-labkit/journal/verdicts.csv` (your translations), `test_week03.py`, `answers_week03.md` |
| **Notebook** | [`lab.ipynb`](lab.ipynb) |

---

## Introduction

### Where we are
- Lesson 01: you judged the corpus by **first impression**. Lesson 02: you reviewed six snippets with a **checklist** and learned how analysers read code.
- Today you use **real tools** on the same 24 snippets: a linter, a type checker, a security scanner and a testing tool.
- A tool does not say "OK" or "NOT_OK". It prints **findings**. Turning that output into a verdict is **your** job this week — we call it **translating**.

### Learning goals
After this lesson you can:
1. explain what a linter, a type checker and a security scanner check — and run each one;
2. read a tool finding: rule, place, message, severity;
3. translate tool output into a verdict and explain your choice;
4. write a property-based test with Hypothesis and read a failing example;
5. compare what tools, tests and humans find on the same code.

### Lesson flow
| Step | ET (min) | What |
|---|---|---|
| Introduction | 15 | Where we are, goals |
| P0 | 15 | Setup check for everyone, this week's files and rows |
| T1 | 30 | Meet the tools: ruff, mypy, bandit |
| P1 | 30 | Run the tools on the corpus |
| T2 | 30 | Reading a finding, translating it into a verdict |
| P2 | 30 | Translate four snippets together |
| T3 | 30 | Testing and property-based testing |
| P3 | 45 | Write Hypothesis tests |
| P4 | 30 | Compare: translations, tools and humans |
| T4 | 30 | What tools and tests can tell us — and what not |
| Exercises | 60 | E3.1 – E3.5 and hand in (finish at home if needed) |
| **Total** | **345** | |

ET = estimated time. Each practice below also shows its range (shortest – longest).

---

## Theory

> ### ✅ Before T1: setup check for everyone
> Every student must have **passed the Lesson 03 setup check** (`python setup/check_setup.py --lesson 3 --analyst <your code>` → *"All required checks passed"*).
> We validate this together in **P0**. The lesson continues only when **all** laptops are ready.

**Time to Practice (Perform P0)** — then come back here for T1.

### T1 · Meet the tools: ruff, mypy, bandit
All three are **static** analysers (Lesson 02): they read the code without running it. Each one has its own **rules** — and checks nothing else.

| Tool | Kind | Checks for example | Does **not** check | Run it | Beginner tutorial |
|---|---|---|---|---|---|
| **ruff** | Linter | style, likely mistakes, risky habits (e.g. a file opened without `with`) | what the code is supposed to do | `python -m ruff check --isolated <file>` | [Ruff tutorial](https://docs.astral.sh/ruff/tutorial/) |
| **mypy** | Type checker | do the types fit? (e.g. a function promises `int` but can return `None`) | anything in functions without type hints (by default) | `python -m mypy --ignore-missing-imports <file>` | [mypy: Getting started](https://mypy.readthedocs.io/en/stable/getting_started.html) |
| **bandit** | Security scanner | known risky patterns (e.g. `eval`, `shell=True`, passwords in code) | whether the risk is real in *this* program | `python -m bandit -q <file>` | [Bandit: Getting started](https://bandit.readthedocs.io/en/latest/start.html) |

**ruff — the linter**
- A *linter* checks code against a long list of rules. Each rule has a **code** (e.g. `SIM115`) and a **name** (e.g. `open-file-with-context-handler`). Rules come in groups: `E` and `F` (common errors), `B` (likely bugs), `SIM` (simpler code), `S` (security), and many more.
- By default ruff turns on a selection of rule groups (F, E, B, UP, RUF and many others) and leaves out pure style rules. We run it with `--isolated` so that every laptop uses exactly the same default rules.
- Most rules are **searches in the AST** — exactly what you did in Lesson 02.

**mypy — the type checker**
- Python does not check types before running. mypy does: it reads the **type hints** (`def f(x: int) -> str:`) and reports where they don't fit together.
- Important: by default, mypy does **not** check functions without type hints. So "no errors" can also mean "nothing was checked".

**bandit — the security scanner**
- bandit looks for patterns that are often dangerous. Every finding has a **test id** (e.g. `B602`), a **severity** (how bad it would be) and a **confidence** (how sure bandit is that the pattern is really there), and often a link to a known weakness (CWE).
- bandit knows patterns, not your program: it cannot see whether the input was already checked somewhere else.

**Check yourself** (answers below)
1. mypy reports nothing for a file without any type hints. Does that mean the types are fine?
2. Which of the three tools would you expect to notice `password = "secret123"` in the code?

<details><summary>Answers</summary>

1. **No.** By default mypy skips functions without type hints — nothing was checked.
2. **bandit** (and ruff, if its security rules `S` are switched on).

</details>

**Time to Practice (Perform P1)** — then come back here for T2.

### T2 · Reading a finding, translating it into a verdict

**Anatomy of a finding.** Here is real bandit output for a small example file, [`cases/example_finding.py`](cases/example_finding.py) (not part of the corpus):
```text
>> Issue: [B307:blacklist] Use of possibly insecure function - consider using safer ast.literal_eval.
   Severity: Medium   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_calls.html#b307-eval
   Location: ./example_finding.py:6:11
6	    return eval(expression)
```
| Part | Here | Meaning |
|---|---|---|
| Rule | `B307` | which rule matched; look it up via *More Info* |
| Message | *Use of possibly insecure function* | what the rule thinks is wrong |
| Severity / Confidence | Medium / High | how bad it would be / how sure the tool is that the pattern is there |
| Location | line 6, column 11 | where in the file |

For the same file, **ruff** says `All checks passed!` and **mypy** says `Success: no issues found`. Three tools, one file, three outputs.

The other tools print one line per finding, e.g.
- ruff: `S01.py:9:13: SIM115 Use a context manager for opening files` — file, line, column, rule code, message;
- mypy: `S03.py:18: error: Incompatible return value type (got "int | None", expected "int")  [return-value]` — file, line, message, error code.

**Translating** = deciding which verdict a tool's output gives to our question **Q0: Is this code OK?** — *as far as this tool's output tells us*. It is not your own review of the code; it is your reading of what the tool said.

For each snippet and each tool:
1. **Collect** the tool's findings for this snippet — or note that there is none.
2. **Understand** each finding: look up the rule and say in your own words what it checks.
3. **Decide** the verdict (`OK` / `NOT_OK` / `UNSURE`). Questions that help:
   - Does the finding point to a real problem in *this* code?
   - How sure is the tool (severity, confidence)?
   - What did this tool **not** look at?
4. **Confidence** (1–5): how sure you are about your translation.
5. **Reason**: one sentence — what you based it on, with the rule code(s).

**Examples by X000** (in your journal, snippet `S00`):
| Tool | Verdict | Conf. | Reason |
|---|---|---|---|
| ruff | OK | 3 | ruff found nothing for its default rules; what the code should do was not checked. |
| mypy | OK | 3 | mypy found no type errors; behaviour and correctness were not checked. |
| bandit | OK | 3 | bandit found nothing for its security rules; correctness was not checked. |

And for `example_finding.py`, X000 would translate **bandit** as `NOT_OK`, confidence 4: *"B307: eval() runs whatever text the user types; the docstring says the text comes from the user."* — What would you write for **ruff** and **mypy** on that file? Think about it before P2.

**Time to Practice (Perform P2)** — then come back here for T3.

### T3 · Testing and property-based testing
A **test** runs the code (dynamic analysis, Lesson 02) and checks the result.

**Example-based test** — you pick an input and the expected output:
```python
from S00 import greet

def test_greet_ana():
    assert greet("Ana") == "Hello, Ana!"
```
Run all tests in a file with `python -m pytest <file>`. A test **passes** (✓) or **fails** (✗, with a report). Tutorial: [pytest — Get Started](https://docs.pytest.org/en/stable/getting-started.html).

**Property-based test** — you describe **what must be true for every valid input**, and a tool generates the inputs:
```python
from hypothesis import given, strategies as st

@given(st.text())                      # Hypothesis: "give me many texts"
def test_greeting(name):
    result = greet(name)
    assert result.startswith("Hello, ")
    assert name in result
```
- `@given(...)` says **which inputs** to generate. These *strategies* describe what you consider **valid input**: `st.integers(min_value=1, max_value=5)`, `st.lists(...)`, `st.floats(min_value=0, max_value=100)`, `st.booleans()`, …
- Hypothesis tries many inputs (100 by default). When one breaks the property, it **shrinks** it to the simplest failing input and shows it in the report, e.g. `Failing test case: test_x(price=0.0, ...)`.
- *Analogy:* instead of tasting one spoonful, you let a machine taste a hundred random spoonfuls — and when one is wrong, it tells you the smallest one that shows it.
- Tutorial: [Hypothesis — Quickstart](https://hypothesis.readthedocs.io/en/latest/quickstart.html).

Two things to keep in mind:
- A test can only show a problem for the inputs it tries. **Passing ≠ proven correct.**
- **You** choose what counts as valid input. If you choose differently, the verdict can change.

**Time to Practice (Perform P3 and P4)** — then come back here for T4.

### T4 · What tools and tests can tell us — and what not
*(after P4)*

What you probably saw in P1–P4:
- **Each tool answers its own question.** ruff, mypy and bandit look at different things; on the same snippet they can all be silent, or only one of them speaks.
- **"No finding" means "nothing matched my rules"** — not "this code is OK". A tool is silent about everything it does not check, and about code it skips (mypy and functions without type hints).
- **A rule can match where there is no real danger.** The pattern is there, but the risk was already handled — a **false alarm** (Lesson 01, T2).
- **Some kinds of problems no tool here looks for at all.** Those stay **missed** (false negatives), however quiet the tools are.
- **Translating needs judgment.** The same output, read by different people, can become different verdicts — you measured that in P4.
- **A failing test is strong evidence** — a concrete input that breaks the property. A passing test only says: *not found for the inputs we tried*, and those inputs depend on what *you* called valid.

Connect to Lesson 02 (T5): a tool can be very good at its own rule (it never misses an `eval`), yet tell you nothing about other properties. That is why teams **combine** techniques:

| Technique | Strong at | Blind to |
|---|---|---|
| Human first impression (L01) | quick, uses knowledge of the situation | inconsistent; misses details |
| Checklist review (L02) | systematic; nothing on the list is forgotten | only what is on the list; slow |
| Linter / type checker / scanner (L03) | fast, the same every time, never tired | everything outside their rules; the situation |
| Property-based test (L03) | concrete counterexamples | inputs not generated; properties not written |

> 📎 **Optional — beyond testing and scanning:** proving properties with a verifier, and the tools used in industry: [opt_lesson.md](opt_lesson.md).

Now go on to the [Exercises](#exercises).

---

## Practice

### P0 · Setup check and this week's files
**ET: 15 – 30 min**

*Goal and process.* As every week, all laptops must work before we start. Everyone runs the setup check for Lesson 03 — this time it also checks that the tools are installed in the right versions. Then you create this week's files and journal rows.

1. Open a terminal, go to your course workspace and activate the environment:
   - macOS / Linux: `cd ~/courses/code-analysis && source .venv/bin/activate && cd course-repo/code_analysis`
   - Windows (PowerShell): `cd $HOME\courses\code-analysis; .venv\Scripts\Activate.ps1; cd course-repo\code_analysis`
2. Run the setup check with your analyst code (e.g. `A091`) and show the result to your teacher:
   ```bash
   python setup/check_setup.py --lesson 3 --analyst A091
   ```
3. Create this week's files (answers file, test file):
   ```bash
   python shared/week.py start --week 3
   ```
4. Create your rows for the tool verdicts:
   ```bash
   python lesson03-analysts-toolbox/code/make_sheet.py --analyst A091
   ```
5. Open `my-labkit/journal/verdicts.csv`. New this week — **75 rows**: 24 snippets × 3 tools, plus 3 rows for your Hypothesis tests:

   | Columns | In Lesson 03 |
   |---|---|
   | `snippet_id`, `week` (`3`), `source` (`tool`), `analyst` (**the tool's name**: `ruff`, `mypy`, `bandit`, `hypothesis`), `method` (tool + version, e.g. `bandit 1.9.4`), `context` (`none`) | **prefilled** — don't change them |
   | `run_id` | stays **empty** |
   | `verdict`, `confidence`, `reason` | **you fill these in** — your translation (P2, P3, E3.1, E3.3) |

   The example rows for `S00` (one per tool) show complete translations by X000.

### P1 · Run the tools on the corpus
**ET: 30 – 45 min**

*Goal and process.* You run each tool yourself, first on a single snippet and then on the whole corpus, and look at the raw output — the way developers see it every day. Then a script collects all findings in one table, which you use for the rest of the lesson. You don't translate anything yet.

1. Run each tool on one snippet and read the output:
   ```bash
   python -m ruff check --isolated corpus/snippets/S01.py
   python -m mypy --ignore-missing-imports corpus/snippets/S03.py
   python -m bandit -q corpus/snippets/S16.py
   ```
2. Run each tool on the whole corpus:
   ```bash
   python -m ruff check --isolated corpus/snippets
   python -m mypy --ignore-missing-imports corpus/snippets
   python -m bandit -q -r corpus/snippets
   ```
   Which tool reports the most? Which snippets does nobody mention?
3. Collect all findings in one table (saved as `my-labkit/runs/tools_week03.csv`):
   ```bash
   python lesson03-analysts-toolbox/code/run_tools.py
   ```
4. Open the notebook and run **1 · Setup** and **2 · The findings**:
   ```bash
   jupyter notebook lesson03-analysts-toolbox/lab.ipynb
   ```
5. Pick **two** different rule codes from the table and open their documentation (ruff rules: <https://docs.astral.sh/ruff/rules/>; bandit: the *More Info* link; mypy: <https://mypy.readthedocs.io/en/stable/error_code_list.html>).

### P2 · Translate four snippets together
**ET: 30 – 45 min**

*Goal and process.* You practise translating with the class: first one snippet together with the teacher, then three in your group. For each of the four snippets you translate **all three tools** — also the ones that found nothing. You discuss differences, but everyone fills in their **own** rows. The remaining 20 snippets follow in E3.1.

1. **Together with the teacher: `S01`.** For ruff, mypy and bandit: what did the tool report? What does the rule mean? Which verdict, confidence and reason? Fill in your three `S01` rows.
2. **In your group: `S03`, `S16`, `S19`.** For each snippet and tool, follow the steps from T2. Discuss, then fill in your own rows.
3. Where your group did not agree, write one sentence in `answers_week03.md` (section *P2*) about why.
4. Run notebook section **3 · My translations** to check that your 12 rows are filled in.

### P3 · Write Hypothesis tests
**ET: 30 – 45 min**

*Goal and process.* You write property-based tests for two corpus snippets, run them, and read what Hypothesis reports. A guided test comes first (S04); then you write one yourself (S10), choosing what counts as valid input. Finally you translate the test results into verdicts — exactly like the other tools.

1. Open `my-labkit/answers/test_week03.py` and run it:
   ```bash
   python -m pytest my-labkit/answers/test_week03.py
   ```
   The example test for `S00` passes. The other tests are still empty.
2. **S04 (guided):** complete the `TODO` in `test_s04_average_between_1_and_5`. Run again. Read the report: which input made it fail, and why?
3. **S10 (on your own):** write `test_s10_price_not_negative`. Decide which prices and percentages are valid, write that choice in `answers_week03.md` (section *E3.3*), and run.
4. Translate the results into your `hypothesis` rows for `S04` and `S10` (verdict, confidence, reason — mention the failing input if there was one).
5. Keep the failing tests as they are — a failing test is a result, not a mistake.

### P4 · Compare: translations, tools and humans
**ET: 30 – 45 min**

*Goal and process.* You put your translations next to your group's, and the tools next to your own earlier verdicts. You look for two things: where your group translated the same output differently, and where tools and humans disagree about a snippet. This prepares T4.

1. Share your updated `verdicts.csv` with your group; save theirs in `my-labkit/journal/peers/` (named by analyst code).
2. Run notebook section **4 · Do we translate the same way?** — on which snippets did your group split?
3. Run section **5 · Tools next to humans** — and the last cell: where did you say `NOT_OK` but no tool did, and the other way round?
4. In your group, pick **one** example of each and discuss: who is right — you or the tool? What would you need to know to decide?
5. Then read **T4**.

---

## Exercises

**Where you write your answers**

| Exercise | Write in |
|---|---|
| E3.1 | `my-labkit/journal/verdicts.csv` (tool rows) |
| E3.2, E3.4 | `my-labkit/answers/answers_week03.md` |
| E3.3 | `my-labkit/answers/test_week03.py` + `hypothesis` rows in `verdicts.csv` + `answers_week03.md` |
| E3.5 | `my-labkit/journal/reflections.md` — add a section `## Week 03` |

Did you skip P0 step 3? Create the files now: `python shared/week.py start --week 3`

### E3.1 · Translate all tool rows *(T2, P2)*
- Translate the remaining **20 snippets × 3 tools** (60 rows). **All 72 tool rows** (ruff, mypy, bandit) must be filled in for the hand-in.
- Use the findings table (notebook section 2) and the steps from T2. Also translate the rows where a tool found **nothing**.
- Validate: `python lesson01-it-depends/code/validate_verdicts.py`

### E3.2 · Rules in plain words *(T1, T2)*
In `answers_week03.md`, for **three different** rule codes from the findings (at least two different tools):
- what the rule checks, in your own words;
- why someone would care;
- for one snippet where it matched: is it a real problem there? Why (not)?

### E3.3 · Hypothesis for S12 *(T3, P3)*
1. Write `test_s12_final_price_not_negative` in `test_week03.py` and run it.
2. Fill in the `hypothesis` row for `S12`. **All three** `hypothesis` rows (S04, S10, S12) are required for the hand-in.
3. In `answers_week03.md`: which inputs did you treat as valid for S10 and S12, and why? Would a different choice change the verdict?

### E3.4 · Tools vs. you *(T4, P4)*
In `answers_week03.md`, from notebook section 5:
- **two** snippets where you said `NOT_OK` (Q0) but no tool did — what kind of problem did you see that the tools don't look for?
- **two** snippets where a tool said `NOT_OK` but you said `OK` — was the tool right, or a false alarm? What would you need to know to be sure?

### E3.5 · Reflection
In `reflections.md`, add `## Week 03` and answer briefly:
1. What does it mean when a tool reports **no finding**?
2. Which tool would you run on every commit, and which one would you not trust on its own? Why?
3. Was translating harder than you expected? Where did you hesitate most?

### Hand in
Hand in **one folder**: **`submission_<analyst code>_03`** — e.g. **`submission_A091_03`**.

| The folder contains | From |
|---|---|
| `verdicts.csv` (now incl. your 75 tool rows) | `my-labkit/journal/` |
| `assumptions.md`, `reflections.md` | `my-labkit/journal/` |
| `answers_week03.md`, `test_week03.py` | `my-labkit/answers/` |

1. Check before you build it:
   - [ ] `verdicts.csv`: **all 72** tool rows + **all 3** `hypothesis` rows filled in; validator says OK
   - [ ] `test_week03.py`: tests for S04, S10 and S12 written (they may fail — that is a result)
   - [ ] `answers_week03.md`: P2, E3.2, E3.3 and E3.4 answered
   - [ ] `reflections.md`: *Week 03* filled in
2. Build the folder and `.zip`:
   ```bash
   python shared/week.py submit --week 3 --analyst A091
   ```
3. Hand in the **`.zip`** the way your teacher tells you.

### Before the next lesson
- [ ] **Prepare for Lesson 04:** do the [Lesson 04 setup](../setup/README.md#lesson-04-setup) — it includes a **large download**, so start early — and run its check. It is checked for everyone at the start of Lesson 04.

---

## Summary
- **ruff** (linter), **mypy** (type checker) and **bandit** (security scanner) are static analysers, each with its own rules. Run them the same way every time to get the same findings.
- A **finding** = rule + place + message (+ severity/confidence). **Translating** findings into a verdict needs judgment — and people translate differently.
- **No finding ≠ OK.** A tool is silent about everything outside its rules.
- **Property-based tests** (Hypothesis) check a statement for many generated inputs and show the simplest failing one. Passing only means: nothing found for the inputs you allowed.
- Humans, checklists, tools and tests see different things — combining them is stronger than any one alone.

**Looking ahead.** Next week a new kind of analyst joins: a large language model running on your own laptop.

---

## References
- **Ruff — Tutorial.** Getting started with the Ruff linter and formatter, configuration and rule selection. <https://docs.astral.sh/ruff/tutorial/> · All rules: <https://docs.astral.sh/ruff/rules/>
- **mypy — Getting started.** Type hints, running mypy, and why unannotated functions are not checked by default. <https://mypy.readthedocs.io/en/stable/getting_started.html> · Error codes: <https://mypy.readthedocs.io/en/stable/error_code_list.html>
- **Bandit — Getting Started** and the list of test plugins (B101 … B704). <https://bandit.readthedocs.io/en/latest/start.html> · <https://bandit.readthedocs.io/en/latest/plugins/index.html>
- **pytest — Get Started.** First tests, running them, reading failures. <https://docs.pytest.org/en/stable/getting-started.html>
- **Hypothesis — Quickstart.** A short introduction to writing tests with `@given`. <https://hypothesis.readthedocs.io/en/latest/quickstart.html>
- **MITRE CWE.** The weakness list that bandit's findings link to. <https://cwe.mitre.org/>

**Optional reading** for this lesson is listed in [opt_lesson.md](opt_lesson.md).
