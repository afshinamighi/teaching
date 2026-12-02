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
| Step | ET (min) | What |
|---|---|---|
| Introduction | 15 | This page: why, route, how the course works |
| P0 | 15 | Setup check for everyone, create your journal rows |
| P1 | 45 | Judge all 24 snippets on your own — first impressions |
| T1 – T2 | 30 | What is code analysis? Verdicts and errors |
| P2 | 45 | Compare verdicts in your group |
| T3 – T4 | 30 | Why do analysts disagree? Measuring agreement |
| P3 | 30 | Same code, two stories |
| Exercises | 45 | E1.1 – E1.4 (finish at home if needed) |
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

This table is called a **confusion matrix**. You will fill one with your own data in Lesson 08.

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

- ❓ *Notice the word "really" at the top.* Who decides what is "really" a problem? Keep that question open — we come back to it in Lesson 06.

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

#### Agreement by chance: Fleiss' kappa *(optional)*

**The problem with plain agreement.** Two people can agree *without thinking at all*.
Imagine three analysts who don't read the code and simply answer `OK` almost every time. They will "agree" very often — not because they judged well, but because they all say the same thing anyway. Plain agreement cannot tell this apart from real, careful agreement.

**What Fleiss' kappa is.** *Fleiss' kappa* (κ, the Greek letter "kappa") is a number that answers:

> *How much better do these analysts agree than they would **by pure chance**?*

It was proposed by the statistician Joseph Fleiss in 1971 and works for any number of analysts.

**How it works — three steps**

| Step | Name | What it is |
|---|---|---|
| 1 | **Observed agreement** (P̄) | The mean pairwise agreement — exactly what you computed above |
| 2 | **Chance agreement** (Pₑ) | How often two analysts would agree if each just picked verdicts at random, *in the same proportions as the group really used them* |
| 3 | **Kappa** | κ = (P̄ − Pₑ) ÷ (1 − Pₑ) |

- Step 2 in practice: take the share of each verdict over **all** answers, square each share, and add them up.
  If 90 % of all answers are `OK` and 10 % `NOT_OK`: Pₑ = 0.9² + 0.1² = 0.82 → two random answers match 82 % of the time.
- Step 3 in words: **of the room above chance (1 − Pₑ), how much did the group actually use (P̄ − Pₑ)?**

**Reading κ**

| κ | Meaning |
|---|---|
| 1 | Perfect agreement |
| around 0 | No better than chance |
| below 0 | Worse than chance — the group systematically splits |

A widely used rough guide (Landis & Koch, 1977): 0.01–0.20 *slight* · 0.21–0.40 *fair* · 0.41–0.60 *moderate* · 0.61–0.80 *substantial* · 0.81–1.00 *almost perfect*. These are conventions, not laws.

**Worked example — same plain agreement, very different κ**

Three analysts, four snippets.

*Group 1 — almost always says OK*

| Snippet | Verdicts | Pairwise agreement |
|---|---|---|
| a | OK, OK, OK | 100 % |
| b | OK, OK, OK | 100 % |
| c | OK, OK, NOT_OK | 33 % |
| d | OK, OK, OK | 100 % |

- Observed P̄ = (1 + 1 + 0.333 + 1) / 4 ≈ **0.833**
- Shares: `OK` 11 of 12, `NOT_OK` 1 of 12 → Pₑ = (11/12)² + (1/12)² ≈ **0.847**
- κ = (0.833 − 0.847) / (1 − 0.847) ≈ **−0.09** → *no better than chance*, despite 83 % agreement.

*Group 2 — uses both verdicts*

| Snippet | Verdicts | Pairwise agreement |
|---|---|---|
| a | OK, OK, OK | 100 % |
| b | NOT_OK, NOT_OK, NOT_OK | 100 % |
| c | OK, OK, NOT_OK | 33 % |
| d | NOT_OK, NOT_OK, NOT_OK | 100 % |

- Observed P̄ ≈ **0.833** (the same!)
- Shares: `OK` 5 of 12, `NOT_OK` 7 of 12 → Pₑ = (5/12)² + (7/12)² ≈ **0.514**
- κ = (0.833 − 0.514) / (1 − 0.514) ≈ **0.66** → *substantial* agreement.

**Take-away.** Plain agreement says "83 %" for both groups. Kappa shows that Group 1's agreement is what you would expect even without looking at the code. The notebook (section 6) prints P̄, Pₑ and κ for your group.

**Time to Practice (Perform P3)** — then go on to the [Exercises](#exercises).

---

## Practice

### P0 · Setup check and your journal
**ET: 15 – 30 min**

*Goal and process.* Before we start, every laptop must work. Everyone runs the setup check, and your teacher checks that it says *"All required checks passed"*. If something fails, fix it now with your neighbour or the teacher; the rest of the lesson depends on it. Then you create your empty journal rows for this week.

1. Open a terminal, go to your course workspace and activate the environment:
   - macOS / Linux: `cd ~/courses/code-analysis && source .venv/bin/activate && cd course-repo/code_analysis`
   - Windows (PowerShell): `cd $HOME\courses\code-analysis; .venv\Scripts\Activate.ps1; cd course-repo\code_analysis`
2. Run the setup check with **your analyst code** (first letter of your first name + last two digits of your student number, e.g. `A67`):
   ```bash
   python setup/check_setup.py --lesson 1 --analyst A67
   ```
   Show the result to your teacher.
3. Say your analyst code out loud or write it on the class list. If two people have the same code, the second adds the third-last digit of their student number (`A567`).
4. Create your week-1 rows:
   ```bash
   python lesson01-it-depends/code/make_sheet.py --analyst A67
   ```
5. Open `my-labkit/journal/verdicts.csv` in your spreadsheet program. You should see 24 rows with empty `verdict`, `confidence` and `reason`.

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
2. Each member shares their `my-labkit/journal/verdicts.csv`. Save the others' files in **your** `my-labkit/journal/peers/`, named by analyst code: `peers/B12.csv`, `peers/K05.csv`, …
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
   python lesson01-it-depends/code/make_sheet.py --analyst A67 --stories
   ```
2. Read [`cases/stories.md`](cases/stories.md).
3. Judge `S04`, `S15` and `S20` twice: once with story **A**, once with story **B**. Fill in the rows with context `S04-A`, `S04-B`, … (same question Q0, same rules as P1).
4. Save, validate, and share your file again with your group (update the copies in `peers/`).
5. Run notebook section **5 · Stories**: which verdicts flipped between A and B? How do they compare with your P1 verdict (`none`)?

---

## Exercises

### E1.1 · Hidden assumptions *(T3, P2)*
- Make sure `assumptions.md` has **at least 6 entries** from at least 3 different snippets.
- Then sort your assumptions into **groups of your own choosing**. Give each group a name.
- Write down: how many groups did you need? Is there an assumption that fits nowhere?

### E1.2 · Agreement *(T4, P2)*
1. Do the worksheet [`exercises/E1-2_agreement_by_hand.md`](exercises/E1-2_agreement_by_hand.md) by hand.
2. From the notebook, note for **your group**: overall agreement, the 3 lowest snippets, the 3 highest.
3. Look at the 3 highest: did you agree for the **same reason**, or by accident?
4. *(Optional)* Report Fleiss' kappa. Is it much lower than the plain agreement? Why could that be?

### E1.3 · Flips *(T3, P3)*
- For each of `S04`, `S15`, `S20`: did your verdict change between story A and B?
- What exactly in the story made the difference? Underline it.
- Which of your P1 verdicts was secretly based on story A or B — without the story being given?

### E1.4 · Reflection
In `my-labkit/journal/reflections.md`, under *Week 01*, answer briefly:
1. What surprised you most today?
2. Pick one snippet you were sure about. After the group discussion, are you still sure? Why?
3. **What would you need to know to be certain about a verdict?** List as many things as you can.

### Hand in / check before next lesson
- [ ] `my-labkit/journal/verdicts.csv`: 24 rows with context `none` + 6 story rows, validator says OK
- [ ] `assumptions.md`: ≥ 6 entries + your grouping (E1.1)
- [ ] `reflections.md`: Week 01 filled in (E1.4)
- [ ] Group agreement numbers noted (E1.2)

---

## Summary
- **Code analysis** answers a question about code; the answer is a **verdict**: `OK`, `NOT_OK` or `UNSURE`.
- Compared with the truth, a verdict is a **true positive** (correct alarm), **false positive** (false alarm), **false negative** (missed problem) or **true negative** (correctly quiet). Which error hurts more depends on the situation.
- Analysts disagree mostly because of **hidden assumptions**: about *what* is checked and about *where and how* the code runs.
- **Agreement** can be measured: pairwise agreement, and — optionally — Fleiss' kappa, which shows how much of it is better than chance.
- Your journal is now started. Every next lesson adds to it.

**Looking ahead.** Next week you run tools on the same snippets and see what *they* assume. Keep `assumptions.md` — it comes back several times.

---

## References
Extra reading — optional, but recommended.

- **Google Engineering Practices — Code Review.** How a large company organises human code review and what reviewers look at (design, functionality, complexity, tests, naming, …). <https://google.github.io/eng-practices/review/>
- **OWASP — Threat Modeling Cheat Sheet.** Short practical guide built around four questions: *What are we working on? What can go wrong? What are we going to do about it? Did we do a good enough job?* Good background for "it depends on the situation". <https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html>
- **MITRE — CWE Top 25 Most Dangerous Software Weaknesses.** A list of the kinds of problems analysts look for in practice. <https://cwe.mitre.org/top25/>
- **Møller, A. & Schwartzbach, M. I. — *Static Program Analysis*** (free online book, Aarhus University). Read only the introduction for now; we use more of it in Lesson 07. <https://cs.au.dk/~amoeller/spa/>
- **Landis, J. R. & Koch, G. G. (1977). The measurement of observer agreement for categorical data.** *Biometrics*, 33(1), 159–174 — source of the rough guide for reading κ *(optional)*.
- **Fleiss, J. L. (1971). Measuring nominal scale agreement among many raters.** *Psychological Bulletin*, 76(5), 378–382. https://doi.org/10.1037/h0031619 — the origin of Fleiss' kappa *(optional, for the curious)*.
