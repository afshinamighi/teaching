# Lesson 01 — It Depends: When Is Code "OK"?

> **In this lesson you are both the analyst and the subject of a small study.**
> You judge real code, compare your judgments with others, and find out why you disagree.

| | |
|---|---|
| **Suggested time** | 90 min session + 2 h lab |
| **You need** | Laptop with Python 3.10+, this repository, a spreadsheet program (Excel, LibreOffice, Numbers) |
| **You produce** | Week-1 rows in `labkit/journal/verdicts.csv`, first entries in `assumptions.md` and `reflections.md` |
| **Notebook** | [`lab.ipynb`](lab.ipynb) |

---

## Introduction

### Why this course?
- More and more code is written fast — and some of it by AI assistants.
- Someone has to decide whether that code is **OK** before it runs on real systems with real data.
- Human reviewers are slow and expensive. Tools and AI models promise to help.
- **The question of this course:** *How do we check code — and how far can we trust each way of checking, including a large language model (LLM) running on your own laptop?*

### The route
| # | Lesson | In one line |
|---|---|---|
| 01 | It Depends | What does "OK" even mean? |
| 02 | The Analyst's Toolbox | Reviews, tests, tools and proofs — what each one checks |
| 03 | Inside the Machine | How an LLM reads code |
| 04 | At the Controls | Run an LLM locally, repeatably, and log everything |
| 05 | Say What You Mean | Prompting an LLM for code analysis |
| 06 | Write It Down | Making your checks explicit and reusable |
| 07 | Follow the Data | Tracing where data goes in a program |
| 08 | Machine vs. Analyst | The final comparison: you, the tools and the LLM |

### How this course works
- There is **one set of code snippets** (the *corpus*, `S01`–`S24`) that you analyse **every week**.
- Each week you add new verdicts to the **same journal**: your own, then tools', then an LLM's.
- In the last lesson you analyse your own collected data. The better you record now, the better that final analysis.

### Learning goals
After this lesson you can:
1. explain what code analysis is and what a *verdict* is;
2. describe the four ways a verdict can be right or wrong;
3. measure how much a group of analysts agrees;
4. explain, with examples from your own data, **why** analysts judge the same code differently.

### Lesson flow
| Step | Time | What |
|---|---|---|
| Introduction | 15 min | This page, set up the lab kit (Practice 0) |
| Practice 1 | 40 min | Judge all 24 snippets on your own |
| Theory 1–2 | 20 min | What is code analysis? Verdicts and errors |
| Practice 2 | 45 min | Compare verdicts in your group |
| Theory 3–4 | 20 min | Why do analysts disagree? Measuring agreement |
| Practice 3 | 30 min | Same code, two stories |
| Exercises | 40 min | E1.1 – E1.4 |

> ⚠️ **Do Practice 1 before reading Theory 3.** Theory 3 is about what you will discover in Practice 1–2.

---

## Theory

### T1 · What is code analysis?
- **Code analysis** = answering a question about a program, by looking at it, running it, or reasoning about it.
- Typical questions:
  - Can this function crash?
  - Is every file that is opened also closed?
  - Can a user's input change this database query?
  - Does this code send personal data somewhere it shouldn't?
- The answer to such a question is a **verdict**. In this course we use three:

| Verdict | Means |
|---|---|
| `OK` | I see no problem |
| `NOT_OK` | I see a problem |
| `UNSURE` | I can't decide with what I know |

- `UNSURE` is an **honest** answer, not a failure. A forced guess hides what you don't know.

**Small example**

```python
def average(values):
    return sum(values) / len(values)
```

- *Is it OK?* Most people say "yes" at first.
- Then someone asks: *what if `values` is empty?* → `ZeroDivisionError`.
- And someone else asks: *can it ever be empty where this is used?*
- Keep this example in mind — it returns in Theory 3.

### T2 · Verdicts can be wrong in two directions
Suppose we somehow knew the truth: the code *really* has a problem or not.

| | Code really has a problem | Code really is fine |
|---|---|---|
| **Verdict `NOT_OK`** | ✅ true positive (TP) | ❌ **false positive** (FP) — a false alarm |
| **Verdict `OK`** | ❌ **false negative** (FN) — a missed problem | ✅ true negative (TN) |

- Both errors cost something:
  - **False positive** → wasted time; people start ignoring warnings ("alarm fatigue").
  - **False negative** → the problem ships: a crash in production, a data leak.
- Which error is worse **depends on the situation**. A missed crash in a hobby script is not a missed data leak in a hospital.
- ❓ *Notice the word "really" in the table.* Who decides what is "really" a problem? Keep that question open — we come back to it in Lesson 06.

### T3 · Why do analysts disagree? *(read after Practice 2)*
In Practice 1–2 you probably found snippets where your group split. Typical causes:

- **Different questions.** You were all asked "Is this code OK?" — but OK *for what*?
  One person checked for crashes, another for security, a third for style.
- **Different situations.** The same line can be harmless or harmful depending on **where the code runs and who can see its output**.

  ```python
  print(f"Login failed for {user.email}")
  ```
  - In a script on your own laptop: you see your own email. Fine.
  - On a shared server whose output is collected by another company: someone else's email ends up in their hands.
- **Different knowledge.** Not everyone knows that a certain library call is dangerous, or that a hash can sometimes be reversed by guessing.
- **Different strictness.** "It's probably fine" vs. "it *could* go wrong, so it's not OK".

Back to the `average` example from T1:
- *"It crashes on an empty list"* — a statement about the **code**.
- *"The list is never empty here"* — a statement about the **situation**.
- Both can be true. The verdict depends on which one you include.

> **Key idea of this lesson:** a verdict is never about the code alone. It always rests on things the analyst takes for granted — **assumptions**. When assumptions are hidden, analysts disagree without knowing why.

### T4 · Measuring agreement
To talk about disagreement with numbers, we use **pairwise agreement**:

1. For one snippet, list every **pair** of analysts.
2. Count the pairs that gave the **same** verdict.
3. Agreement = agreeing pairs ÷ all pairs.

**Example** — three analysts judge one snippet: `OK`, `OK`, `NOT_OK`

| Pair | Same? |
|---|---|
| 1–2 (OK, OK) | ✅ |
| 1–3 (OK, NOT_OK) | ❌ |
| 2–3 (OK, NOT_OK) | ❌ |

→ agreement = 1 / 3 ≈ **33 %**. Overall agreement = the mean over all snippets.

**Optional: agreement by chance.** Even analysts who flip coins agree sometimes. *Fleiss' kappa* corrects for that:
- κ = 1 → perfect agreement; κ ≈ 0 → no better than chance; κ < 0 → worse than chance.
- The notebook computes it for you. You don't need the formula for this course.

---

## Practice

### P0 · Set up your lab kit (Introduction)
1. Pick a **pseudonym**, e.g. `A07`. Use it all course. Don't use your name.
2. From the repository root, create your week-1 rows:
   ```bash
   python lesson01-it-depends/code/make_sheet.py --analyst A07
   ```
3. Open `labkit/journal/verdicts.csv` in a spreadsheet program. You'll see 24 rows with empty `verdict`, `confidence`, `reason`.

### P1 · Judge the corpus — alone
- Open the snippets in [`corpus/snippets/`](../corpus/snippets/) (`S01.py` … `S24.py`).
- For each snippet answer **only one question**:

  > **Q0: Is this code OK?**

- Fill in `verdict` (`OK` / `NOT_OK` / `UNSURE`), `confidence` (1–5) and a one-sentence `reason`.
- Rules:
  - Work **alone**, don't discuss yet, don't search the web, don't use an AI assistant.
  - About **1.5 minutes per snippet**. Your first judgment is the data we want.
  - Don't change verdicts afterwards — disagreement is data, not a mistake.
- Save as CSV and check:
  ```bash
  python lesson01-it-depends/code/validate_verdicts.py
  ```

### P2 · Compare in your group (3–4 people)
1. Each member copies their `verdicts.csv` into the others' `labkit/journal/peers/` as `<pseudonym>.csv` (e.g. `peers/A03.csv`).
2. Open [`lab.ipynb`](lab.ipynb) and run the sections **Load** and **Agreement**.
3. Look at the **5 snippets with the lowest agreement**. For each:
   - Everyone reads their `reason` aloud.
   - Ask each other: *"What did you take for granted?"*
   - Write every assumption you find into `labkit/journal/assumptions.md`.
4. Then read **Theory 3–4**.

### P3 · Same code, two stories
1. Add the story rows:
   ```bash
   python lesson01-it-depends/code/make_sheet.py --analyst A07 --stories
   ```
2. Read [`cases/stories.md`](cases/stories.md). Judge `S04`, `S15` and `S20` again — once with story **A**, once with story **B** (context `S04-A`, `S04-B`, …).
3. Run the notebook section **Stories**: which verdicts flipped between A and B? Compare with your Practice 1 verdict (`context = none`).

---

## Exercises

### E1.1 · Hidden assumptions *(Theory 3, Practice 2)*
- Make sure `assumptions.md` has **at least 6 entries** from at least 3 different snippets.
- Then sort your assumptions into **groups of your own choosing**. Give each group a name.
- Write down: how many groups did you need? Is there an assumption that fits nowhere?

### E1.2 · Agreement *(Theory 4, Practice 2)*
1. Do the worksheet [`exercises/E1-2_agreement_by_hand.md`](exercises/E1-2_agreement_by_hand.md) by hand.
2. From the notebook, note for **your group**: overall agreement, the 3 lowest snippets, the 3 highest.
3. Look at the 3 highest: did you agree for the **same reason**, or by accident?
4. *(Optional)* Report Fleiss' kappa. Is it much lower than the plain agreement? Why could that be?

### E1.3 · Flips *(Theory 3, Practice 3)*
- For each of `S04`, `S15`, `S20`: did your verdict change between story A and B?
- What exactly in the story made the difference? Underline it.
- Which of your Practice 1 verdicts was secretly based on story A or B — without the story being given?

### E1.4 · Reflection
In `labkit/journal/reflections.md`, under *Week 01*, answer briefly:
1. What surprised you most today?
2. Pick one snippet you were sure about. After the group discussion, are you still sure? Why?
3. **What would you need to know to be certain about a verdict?** List as many things as you can.

### Hand in / check before next lesson
- [ ] `verdicts.csv`: 24 rows with context `none` + 6 story rows, validator says OK
- [ ] `assumptions.md`: ≥ 6 entries + your grouping (E1.1)
- [ ] `reflections.md`: Week 01 filled in (E1.4)
- [ ] Group agreement numbers noted (E1.2)

---

## Summary
- **Code analysis** answers a question about code; the answer is a **verdict**: `OK`, `NOT_OK` or `UNSURE`.
- A verdict can be wrong in two ways: a **false alarm** (FP) or a **missed problem** (FN). Which one hurts more depends on the situation.
- Analysts disagree mostly because of **hidden assumptions**: about *what* is checked and about *where and how* the code runs.
- **Agreement** can be measured: pairwise agreement, optionally corrected for chance (Fleiss' kappa).
- Your journal is now started. Every next lesson adds to it.

**Looking ahead.** Next week you run tools on the same snippets and see what *they* assume. Keep `assumptions.md` — it comes back several times.

---

## References
Extra reading — optional, but recommended.

- **Google Engineering Practices — Code Review.** How a large company organises human code review and what reviewers look at (design, functionality, complexity, tests, naming, …). <https://google.github.io/eng-practices/review/>
- **OWASP — Threat Modeling Cheat Sheet.** Short practical guide built around four questions: *What are we working on? What can go wrong? What are we going to do about it? Did we do a good enough job?* Good background for "it depends on the situation". <https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html>
- **MITRE — CWE Top 25 Most Dangerous Software Weaknesses.** A list of the kinds of problems analysts look for in practice. <https://cwe.mitre.org/top25/>
- **Møller, A. & Schwartzbach, M. I. — *Static Program Analysis*** (free online book, Aarhus University). Read only the introduction for now; we use more of it in Lesson 07. <https://cs.au.dk/~amoeller/spa/>
- **Fleiss, J. L. (1971). Measuring nominal scale agreement among many raters.** *Psychological Bulletin*, 76(5), 378–382. https://doi.org/10.1037/h0031619 — the origin of Fleiss' kappa *(optional, for the curious)*.
