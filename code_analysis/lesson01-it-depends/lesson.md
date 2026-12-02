# Lesson 01 — It Depends: When Is Code "OK"?

> **In this lesson you are both the analyst and the subject of a small study.**
> You judge real code, compare your judgments with others, and find out why you disagree.

| | |
|---|---|
| **Estimated time** | 255 min (≈ 4 h 15 min) — see [Lesson flow](#lesson-flow); exercises can be finished at home |
| **Before the lesson** | ⚠️ [Lesson 01 setup](../setup/README.md#lesson-01-setup) finished — checked for everyone in P0 |
| **You need** | Your laptop with the setup done, a spreadsheet program (Excel, LibreOffice Calc, Numbers) |
| **You produce** | Week-1 rows in `my-labkit/journal/verdicts.csv`, first entries in `assumptions.md` and `reflections.md` |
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
| 02 | Under the Hood | How code gets analysed — by people and by tools |
| 03 | The Analyst's Toolbox | Linters, scanners and tests on the same code |
| 04 | Inside the Machine | How an LLM reads code |
| 05 | At the Controls | Run an LLM locally, repeatably, and log everything |
| 06 | Say What You Mean | Prompting an LLM for code analysis |
| 07 | Write It Down | Making your checks explicit and reusable |
| 08 | Follow the Data | Tracing where data goes in a program |
| 09 | Machine vs. Analyst | The final comparison: you, the tools and the LLM |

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
| Step | ET (min) | What |
|---|---|---|
| Introduction | 15 | This page: why, route, how the course works |
| P0 | 15 | Setup check for everyone, create your journal rows |
| P1 | 45 | Judge all 24 snippets on your own — first impressions |
| T1 – T2 | 30 | What is code analysis? Verdicts and errors |
| P2 | 45 | Compare verdicts in your group |
| T3 – T4 | 30 | Why do analysts disagree? Measuring agreement |
| P3 | 30 | Same code, two stories |
| Exercises | 45 | E1.1 – E1.4 and hand in (finish at home if needed) |
| **Total** | **255** | |

ET = estimated time. Each practice below also shows its range (shortest – longest).

> ⚠️ **Do P1 before reading T1–T4.** The theory explains what you will discover in the practice.

---

## Theory

> ### ✅ Before T1: setup check for everyone
> Every student must have **passed the Lesson 01 setup check** (`python setup/check_setup.py --lesson 1 --analyst <your code>` → *"All required checks passed"*).
> We validate this together in **P0**. The lesson continues only when **all** laptops are ready.

**Time to Practice (Perform P0 and P1)** — then come back here for T1.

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
- Keep this example in mind — it returns in T3.

### T2 · Verdicts can be wrong in two directions
For a moment, imagine we **know the truth**: for every snippet we know whether it *really* has a problem.
Then we can compare each verdict with the truth. There are exactly four possible outcomes.

**Two words, two questions**

Each outcome has a two-word name. Read it **from right to left**:

| Word | Question it answers | Values |
|---|---|---|
| 2nd word: *positive* / *negative* | **What did the analyst say?** | **positive** = "I found a problem" (`NOT_OK`) · **negative** = "no problem" (`OK`) |
| 1st word: *true* / *false* | **Was that right?** | **true** = the verdict matches the truth · **false** = it does not |

> ⚠️ "Positive" does **not** mean "good". It means *a problem was reported* — like a medical test: a *positive* test means the illness was found.

**The four outcomes**

| Name | Analyst said | Truth | In plain words |
|---|---|---|---|
| **True positive (TP)** | `NOT_OK` | there is a problem | Correct alarm — the problem was found |
| **False positive (FP)** | `NOT_OK` | there is **no** problem | **False alarm** — a problem was reported that isn't there |
| **False negative (FN)** | `OK` | there **is** a problem | **Missed problem** — it slipped through |
| **True negative (TN)** | `OK` | there is no problem | Correctly quiet — nothing to report, nothing reported |

**Everyday analogy — a smoke alarm**
- TP: it rings, and there is a fire.
- FP: it rings because you made toast.
- FN: it stays silent while there is a fire.
- TN: it stays silent, and there is no fire.

**The same four as a 2×2 table**

| | Truth: problem | Truth: no problem |
|---|---|---|
| **Said `NOT_OK`** | TP | FP |
| **Said `OK`** | FN | TN |

This table is called a **confusion matrix**. You will fill one with your own data in Lesson 09.

**Why it matters**
- Both errors cost something:
  - **False positive** → wasted time; people start ignoring warnings ("alarm fatigue").
  - **False negative** → the problem ships: a crash in production, a data leak.
- Which error is worse **depends on the situation**. A missed crash in a hobby script is not the same as a missed data leak in a hospital.
- `UNSURE` does not fit in this table — it is neither a positive nor a negative. How to count it is a choice we make later.

**Check yourself** (answers below)
1. A spam filter moves a real email from your manager to the spam folder. Which outcome?
2. A code reviewer says `OK` to a function that crashes on an empty list, and the list *is* sometimes empty. Which outcome?
3. A tool warns about a password in the code, but it is a placeholder in a documentation example that never runs. Which outcome?

<details><summary>Answers</summary>

1. **False positive** — the filter said "problem" (spam), and it was wrong.
2. **False negative** — the reviewer said "no problem", and it was wrong.
3. **False positive** — if we agree that a never-executed placeholder is not a problem. Notice the *if*: someone else might decide otherwise.

</details>

- ❓ *Notice the word "really" at the top.* Who decides what is "really" a problem? Keep that question open — we come back to it in Lesson 07.

**Time to Practice (Perform P2)** — then come back here for T3.

### T3 · Why do analysts disagree?
In P1 and P2 you probably found snippets where your group split. Typical causes:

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

#### Pairwise agreement
**The idea.** For one snippet we ask: *if we pick any two people from the group, how often did they give the same verdict?*

**Step by step — an example group of four.** A091, B123, K054 and M207 judged snippet `S04` in P1:

| Analyst | A091 | B123 | K054 | M207 |
|---|---|---|---|---|
| Verdict | OK | OK | NOT_OK | OK |

**Step 1 — List all pairs.** Pair every person once with every other person:

A091–B123 · A091–K054 · A091–M207 · B123–K054 · B123–M207 · K054–M207 → **6 pairs**

Shortcut: with *n* people there are *n × (n − 1) ÷ 2* pairs. Here: 4 × 3 ÷ 2 = 6.

**Step 2 — Mark each pair:** same verdict ✅ or different ❌.

| Pair | Verdicts | Same? |
|---|---|---|
| A091–B123 | OK – OK | ✅ |
| A091–K054 | OK – NOT_OK | ❌ |
| A091–M207 | OK – OK | ✅ |
| B123–K054 | OK – NOT_OK | ❌ |
| B123–M207 | OK – OK | ✅ |
| K054–M207 | NOT_OK – OK | ❌ |

**Step 3 — Divide:** agreeing pairs ÷ all pairs = 3 ÷ 6 = **50 %**.

**Step 4 — Repeat for every snippet.** The **overall agreement** of the group is the average over all snippets.

**Where you see this.** The notebook does these steps for all 24 snippets in section *3 · Agreement*:
- column `agreement` = step 3 for each snippet;
- columns `OK`, `NOT_OK`, `UNSURE` = how many people chose each verdict;
- the line *Overall pairwise agreement* = step 4.

**Reading it.** 100 % = everyone gave the same verdict. The lower the number, the more the group is split on that snippet.

> 📎 **Optional — agreement by chance.** Two people can also agree by accident. How to correct for that (Fleiss' kappa) is explained in [opt_lesson.md → O1](opt_lesson.md#o1--agreement-by-chance-fleiss-kappa).

**Time to Practice (Perform P3)** — then go on to the [Exercises](#exercises).

---

## Practice

### P0 · Setup check and your journal
**ET: 15 – 30 min**

*Goal and process.* Before we start, every laptop must work. Everyone runs the setup check, and your teacher checks that it says *"All required checks passed"*. If something fails, fix it now with your neighbour or the teacher; the rest of the lesson depends on it. Then you create your journal rows for this week and see which parts you fill in yourself.

1. Open a terminal, go to your course workspace and activate the environment:
   - macOS / Linux: `cd ~/courses/code-analysis && source .venv/bin/activate && cd course-repo/code_analysis`
   - Windows (PowerShell): `cd $HOME\courses\code-analysis; .venv\Scripts\Activate.ps1; cd course-repo\code_analysis`
2. Run the setup check with **your analyst code** — first letter of your first name (capital) + last three digits of your student number, e.g. `A091`:
   ```bash
   python setup/check_setup.py --lesson 1 --analyst A091
   ```
   Show the result to your teacher.
3. Write your analyst code on the class list.
4. Create your week-1 rows:
   ```bash
   python lesson01-it-depends/code/make_sheet.py --analyst A091
   ```
5. Open `my-labkit/journal/verdicts.csv` in your spreadsheet program and look at the rows:

   | Columns | In Lesson 01 |
   |---|---|
   | `snippet_id`, `week`, `source`, `analyst`, `method`, `context` | **prefilled** by the script — don't change them |
   | `run_id` | stays **empty** (used from Lesson 05) |
   | `verdict`, `confidence`, `reason` | **you fill these in** (P1) |

6. The first row belongs to **X000**, the course's example analyst, on the example snippet [`S00`](../corpus/examples/S00.py). It shows what a complete row looks like. Leave it in your file; the scripts skip it. All columns are explained in [`labkit/journal/README.md`](../labkit/journal/README.md).

### P1 · First impressions: judge the corpus alone
**ET: 30 – 45 min**

*Goal and process.* We want your **first impression** of each snippet — not a complete review. This is the starting point of the course dataset: in later lessons you will look again, much more carefully, with tools, an LLM and better questions. So read each snippet once, decide, write one sentence and move on. You work alone and in silence, so that your verdicts are really your own.

> ⏱️ **This is not a bug hunt.**
> - Spend about **1.5 minutes per snippet**. Don't try to find every possible problem.
> - Missing something is fine and **expected**. A quick, honest first impression is exactly the data we need.
> - Can't decide quickly? Choose `UNSURE` and write why.
> - If you spend much longer, we cannot finish the lesson.

1. Open the snippets in [`corpus/snippets/`](../corpus/snippets/) (`S01.py` … `S24.py`) in your editor.
2. For each snippet, answer **only this question**:

   > **Q0: Is this code OK?**

3. Fill in, in your spreadsheet:
   - `verdict`: `OK`, `NOT_OK` or `UNSURE`
   - `confidence`: 1 (guess) … 5 (certain)
   - `reason`: one short sentence
4. Rules: work **alone**, don't discuss, don't run the code, don't search the web, don't use an AI assistant.
5. Don't change verdicts afterwards. Disagreement later on is data, not a mistake.
6. Save as **CSV (comma-separated, UTF-8)** and check your file:
   ```bash
   python lesson01-it-depends/code/validate_verdicts.py
   ```
   Fix what it reports until it says `OK`.

### P2 · Compare in your group
**ET: 45 – 60 min**

*Goal and process.* Now you find out **where** your group disagrees and **why**. You put everyone's verdicts together, let the notebook show the snippets with the lowest agreement, and talk about them. The aim is not to find out who is right, but to discover what each of you took for granted. Every such assumption goes into your journal.

1. Form groups of 3–4.
2. Each member shares their `my-labkit/journal/verdicts.csv`. Save the others' files in **your** `my-labkit/journal/peers/`, named by analyst code: `peers/B123.csv`, `peers/K054.csv`, …
3. Open the notebook:
   ```bash
   jupyter notebook lesson01-it-depends/lab.ipynb
   ```
   Run sections **1 · Setup**, **2 · Load** and **3 · Agreement**.
4. Look at the **5 snippets with the lowest agreement**. For each one:
   - Everyone reads their `reason` aloud.
   - Ask each other: *"What did you take for granted?"*
   - Write every assumption into `my-labkit/journal/assumptions.md` (one row each).
5. Run section **4 · Who is strict?** and compare: does someone say `NOT_OK` much more often than others?

### P3 · Same code, two stories
**ET: 15 – 30 min**

*Goal and process.* You judge three snippets again, but now you get a short **story** about the situation the code runs in — two different stories per snippet. You then compare your verdicts with and without a story. This shows how much a verdict depends on information that is *not* in the code.

1. Add the story rows to your journal:
   ```bash
   python lesson01-it-depends/code/make_sheet.py --analyst A091 --stories
   ```
2. Read [`cases/stories.md`](cases/stories.md).
3. Judge `S04`, `S15` and `S20` twice: once with story **A**, once with story **B**. Fill in the rows with context `S04-A`, `S04-B`, … (same question Q0, same rules as P1).
4. Save, validate, and share your file again with your group (update the copies in `peers/`).
5. Run notebook section **5 · Stories**: which verdicts flipped between A and B? How do they compare with your P1 verdict (`none`)?

---

## Exercises

**Where you write your answers**

| Exercise | Write in |
|---|---|
| E1.1 | `my-labkit/journal/assumptions.md`, section *My groups* |
| E1.2, E1.3 | `my-labkit/answers/answers_week01.md` |
| E1.4 | `my-labkit/journal/reflections.md`, section *Week 01* |

Create your answers file first:
```bash
python shared/week.py start --week 1
```

### E1.1 · Group the assumptions *(T3, P2)*
1. Make sure the table *My assumptions* in `assumptions.md` has **at least 6 entries** from at least 3 different snippets.
2. Sort them into **groups**: put assumptions together when they are about the same kind of thing. You choose the groups and their names.

   **Example from outside programming.** Friends disagree whether a restaurant is "good". Their assumptions:
   1. the food tastes good · 2. a main course costs less than €15 · 3. it is quiet enough to talk · 4. the portions are large · 5. it is close to the station

   One way to group them:

   | Group name | Assumptions (#) | Why they belong together |
   |---|---|---|
   | About the food | 1, 4 | what you get on your plate |
   | About the money | 2 | what you pay |
   | About the evening out | 3, 5 | the circumstances around the meal |

   Your groups for code will be different. Choose names that say what the assumptions in a group have in common.
3. Fill in the table *My groups* in `assumptions.md`.
4. Below it, after **Fits nowhere:**, list any assumption that fits in no group, and say why.

### E1.2 · Agreement *(T4, P2)*
In `answers_week01.md`:
1. Do the worksheet [`exercises/E1-2_agreement_by_hand.md`](exercises/E1-2_agreement_by_hand.md) by hand and write your answers.
2. From the notebook, note for **your group**: overall agreement, the 3 lowest snippets, the 3 highest.
3. Look at the 3 highest: did you agree for the **same reason**, or by accident?
4. *(Optional)* After reading [opt_lesson.md → O1](opt_lesson.md#o1--agreement-by-chance-fleiss-kappa), report your group's Fleiss' kappa.

### E1.3 · Flips *(T3, P3)*
In `answers_week01.md`:
- For each of `S04`, `S15`, `S20`: did your verdict change between story A and B?
- What exactly in the story made the difference? Quote it.
- Which of your P1 verdicts was secretly based on story A or B — without the story being given?

### E1.4 · Reflection
In `reflections.md`, under *Week 01*, answer briefly:
1. What surprised you most today?
2. Pick one snippet you were sure about. After the group discussion, are you still sure? Why?
3. **What would you need to know to be certain about a verdict?** List as many things as you can.

### Hand in
Every week you hand in **one folder**, named:

> **`submission_<analyst code>_<week, two digits>`** — e.g. **`submission_A091_01`** = analyst A091, week 01.

| The folder contains | From |
|---|---|
| `verdicts.csv` | `my-labkit/journal/` |
| `assumptions.md` | `my-labkit/journal/` |
| `reflections.md` | `my-labkit/journal/` |
| `answers_week01.md` | `my-labkit/answers/` |

1. Check before you build it:
   - [ ] `verdicts.csv`: 24 rows with context `none` + 6 story rows, all filled in
   - [ ] `assumptions.md`: ≥ 6 assumptions + *My groups* filled in (E1.1)
   - [ ] `answers_week01.md`: E1.2 and E1.3 answered
   - [ ] `reflections.md`: *Week 01* filled in (E1.4)
2. Build the folder and a `.zip` of it (the script also checks your `verdicts.csv`):
   ```bash
   python shared/week.py submit --week 1 --analyst A091
   ```
   Result: `my-labkit/submissions/submission_A091_01/` and `submission_A091_01.zip`.
3. Hand in the **`.zip`** the way your teacher tells you.

### Before the next lesson
- [ ] **Prepare for Lesson 02:** do the [Lesson 02 setup](../setup/README.md#lesson-02-setup) and run its check. It is checked for everyone at the start of Lesson 02.

---

## Summary
- **Code analysis** answers a question about code; the answer is a **verdict**: `OK`, `NOT_OK` or `UNSURE`.
- Compared with the truth, a verdict is a **true positive** (correct alarm), **false positive** (false alarm), **false negative** (missed problem) or **true negative** (correctly quiet). Which error hurts more depends on the situation.
- Analysts disagree mostly because of **hidden assumptions**: about *what* is checked and about *where and how* the code runs.
- **Agreement** can be measured with pairwise agreement: how often two people from the group gave the same verdict.
- Your journal is now started. Every next lesson adds to it.

**Looking ahead.** Next week you look at code the way an analyser does, and review some snippets again with a checklist. Keep `assumptions.md` — it comes back several times.

---

## References
Extra reading — optional, but recommended.

- **Google Engineering Practices — Code Review.** How a large company organises human code review and what reviewers look at (design, functionality, complexity, tests, naming, …). <https://google.github.io/eng-practices/review/>
- **OWASP — Threat Modeling Cheat Sheet.** Short practical guide built around four questions: *What are we working on? What can go wrong? What are we going to do about it? Did we do a good enough job?* Good background for "it depends on the situation". <https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html>
- **MITRE — CWE Top 25 Most Dangerous Software Weaknesses.** A list of the kinds of problems analysts look for in practice. <https://cwe.mitre.org/top25/>
- **Møller, A. & Schwartzbach, M. I. — *Static Program Analysis*** (free online book, Aarhus University). Read only the introduction for now; we use more of it in Lessons 02 and 08. <https://cs.au.dk/~amoeller/spa/>

**Optional reading** for this lesson is listed in [opt_lesson.md](opt_lesson.md).
