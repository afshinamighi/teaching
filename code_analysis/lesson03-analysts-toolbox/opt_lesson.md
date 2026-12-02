# Lesson 03 — Optional parts

These parts go deeper than the lesson. They are **not needed** for the exercises or the hand-in.
Each part is linked from the place in [`lesson.md`](lesson.md) where it fits.

| Part | Linked from |
|---|---|
| [O1 · Proving instead of testing: verifiers](#o1--proving-instead-of-testing-verifiers) | T4 |
| [O2 · Tools used in industry](#o2--tools-used-in-industry) | T4 |
| [O3 · More rules, more findings?](#o3--more-rules-more-findings) | T1, E3.2 |

---

## O1 · Proving instead of testing: verifiers
A test tries some inputs. A **verifier** tries to reason about **all** inputs at once — and either finds an input that breaks the property, or reports that it found none.

**CrossHair** is such a tool for Python. Its documentation describes it as an analysis tool that *blurs the line between testing and type systems*: it looks for counterexamples to functions that have type annotations and **contracts** (statements about what must hold before and after a call). It calls your functions with *symbolic* inputs and uses a solver — a kind of theorem prover — to explore the possible paths through the code.

- Install (optional, not part of the course setup): `python -m pip install crosshair-tool`. CrossHair needs CPython 3.9+.
- ⚠️ On our test machine the installation failed, because a solver package it depends on (`z3-solver`) could not be installed. It may work on your laptop — if not, just read this part.
- Start with `crosshair watch <folder>` (see *Get Started*). Try it on a copy of `S12` after writing down, as a contract, that the final price is never negative.

Compare with Hypothesis: Hypothesis **samples** inputs (fast, simple, may miss rare cases); a verifier **reasons** about paths (stronger, but slower and limited to what it can model). Remember Lesson 02 (O1, Rice's theorem): no verifier can decide every property of every program.

---

## O2 · Tools used in industry
The tools in this lesson are small and free. Companies often add larger platforms:

- **Semgrep** — a code security platform; you can write your **own rules** to enforce coding standards and run scans from the command line. <https://docs.semgrep.dev/>
- **CodeQL** — lets you *query code as though it were data*, so you can search for security flaws and their variants and share those queries. <https://codeql.github.com/docs/>

Both work on the same ideas as Lesson 02: trees, paths, calls and data flow — at a much larger scale. Treat vendor claims about what such tools "catch" critically: the questions from T4 (what does it check, what not, how many false alarms?) apply to them too.

---

## O3 · More rules, more findings?
In the lesson we ran ruff with its **default** rules. Try all of them:
```bash
python -m ruff check --isolated --select ALL corpus/snippets --statistics
```
- On our test run this gave **174** findings for the 24 snippets (ruff 0.17.6), against **3** with the default rules.
- Look at the statistics: which rules fire most? Are they about **problems** or about **style** (docstrings, quotes, line length)?
- Questions: would more findings make the tool more useful, or harder to use? What would a team do with 174 warnings? Connect to Lesson 01: what does this do to the number of **false positives** — and to people's attention?

---

## References (optional reading)
- **CrossHair — Introduction** and **Get Started**. <https://crosshair.readthedocs.io/en/latest/introduction.html> · <https://crosshair.readthedocs.io/en/latest/get_started.html>
- **Semgrep documentation.** <https://docs.semgrep.dev/>
- **CodeQL documentation.** <https://codeql.github.com/docs/>
- **Ruff — rules.** <https://docs.astral.sh/ruff/rules/>
