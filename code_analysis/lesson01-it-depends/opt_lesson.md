# Lesson 01 — Optional parts

These parts go deeper than the lesson. They are **not needed** for the exercises or the hand-in.
Each part is linked from the place in [`lesson.md`](lesson.md) where it fits.

| Part | Linked from |
|---|---|
| [O1 · Agreement by chance: Fleiss' kappa](#o1--agreement-by-chance-fleiss-kappa) | T4, E1.2 (step 4) |

---

## O1 · Agreement by chance: Fleiss' kappa

> Read **T4 · Pairwise agreement** in [`lesson.md`](lesson.md#t4--measuring-agreement) first. This part builds on it.
> Notebook: [`opt_lab.ipynb`](opt_lab.ipynb).

### The problem with plain agreement
Two people can agree *without thinking at all*.
Imagine three analysts who don't read the code and simply answer `OK` almost every time. They will "agree" very often — not because they judged well, but because they all say the same thing anyway. Plain agreement cannot tell this apart from real, careful agreement.

### What Fleiss' kappa is
*Fleiss' kappa* (κ, the Greek letter "kappa") is a number that answers:

> *How much better do these analysts agree than they would **by pure chance**?*

It was proposed by the statistician Joseph Fleiss in 1971 and works for any number of analysts.

### How it works — three steps

| Step | Name | What it is |
|---|---|---|
| 1 | **Observed agreement** (P̄) | The mean pairwise agreement — exactly what you computed above |
| 2 | **Chance agreement** (Pₑ) | How often two analysts would agree if each just picked verdicts at random, *in the same proportions as the group really used them* |
| 3 | **Kappa** | κ = (P̄ − Pₑ) ÷ (1 − Pₑ) |

- Step 2 in practice: take the share of each verdict over **all** answers, square each share, and add them up.
  If 90 % of all answers are `OK` and 10 % `NOT_OK`: Pₑ = 0.9² + 0.1² = 0.82 → two random answers match 82 % of the time.
- Step 3 in words: **of the room above chance (1 − Pₑ), how much did the group actually use (P̄ − Pₑ)?**

### Reading κ

| κ | Meaning |
|---|---|
| 1 | Perfect agreement |
| around 0 | No better than chance |
| below 0 | Worse than chance — the group systematically splits |

A widely used rough guide (Landis & Koch, 1977): 0.01–0.20 *slight* · 0.21–0.40 *fair* · 0.41–0.60 *moderate* · 0.61–0.80 *substantial* · 0.81–1.00 *almost perfect*. These are conventions, not laws.

### Worked example — same plain agreement, very different κ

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

**Take-away.** Plain agreement says "83 %" for both groups. Kappa shows that Group 1's agreement is what you would expect even without looking at the code. The optional notebook [`opt_lab.ipynb`](opt_lab.ipynb) prints P̄, Pₑ and κ for your group.

**Back to the lesson:** [T4](lesson.md#t4--measuring-agreement) · [E1.2](lesson.md#e12--agreement-t4-p2)

---

## References (optional reading)
- **Fleiss, J. L. (1971). Measuring nominal scale agreement among many raters.** *Psychological Bulletin*, 76(5), 378–382. https://doi.org/10.1037/h0031619 — where Fleiss' kappa was introduced.
- **Landis, J. R. & Koch, G. G. (1977). The measurement of observer agreement for categorical data.** *Biometrics*, 33(1), 159–174 — source of the rough guide for reading κ.
