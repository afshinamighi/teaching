# Lesson 02 — Optional parts

These parts go deeper than the lesson. They are **not needed** for the exercises or the hand-in.
Each part is linked from the place in [`lesson.md`](lesson.md) where it fits.

| Part | Linked from |
|---|---|
| [O1 · Why no analyser can be perfect: Rice's theorem](#o1--why-no-analyser-can-be-perfect-rices-theorem) | T5 |
| [O2 · Write your own analyser with `ast.NodeVisitor`](#o2--write-your-own-analyser-with-astnodevisitor) | E2.3 (for after the exercise) |

---

## O1 · Why no analyser can be perfect: Rice's theorem

> Read **T5** in [`lesson.md`](lesson.md#t5--what-can-be-checked--and-what-not) first.

### The result in plain words
In 1953 the mathematician H. G. Rice proved a result now known as **Rice's theorem**. In everyday words:

> For **any** interesting property of what a program **does**, there is **no** program that can decide — correctly, for **every** program — whether it has that property.

Two words matter:
- **"what a program does"** — its *behaviour* (what it prints, returns, writes, sends), not *how it is written*. "No line is longer than 100 characters" is about how it is written; that one *can* be checked exactly.
- **"interesting"** — some programs have the property and some don't. (A property that all or no programs have is trivial.)

### Why — a small story
An older result (Alan Turing, 1936) shows that no program can decide, for every program, whether it **finishes** or runs forever — the *halting problem*.

Now imagine a perfect checker for *"does this program ever print the password?"*. Take any program `P` and build:
```python
def tricky():
    P()                # run any program P
    print(PASSWORD)    # only reached if P finishes
```
`tricky` prints the password **exactly when `P` finishes**. A perfect password checker would therefore tell us whether `P` finishes — which is impossible. So the perfect password checker cannot exist. The same trick works for almost any behaviour you could ask about.

### What it means for this course
- Every analyser for an interesting property **approximates**: it raises false alarms (*sound* side), or it misses problems (*complete* side), or it only works for some programs, or it gives up and says "don't know".
- That is **not** a reason to stop using tools. It is a reason to know **which side** a tool errs on — exactly what you will measure for tools in Lesson 03 and for an LLM later in the course.

**Back to the lesson:** [T5](lesson.md#t5--what-can-be-checked--and-what-not)

---

## O2 · Write your own analyser with `ast.NodeVisitor`

> Do **E2.3** first. This part shows how the same idea grows into a small tool.

`ast.NodeVisitor` walks through every node of a tree. For each node it looks for a method called `visit_<NodeType>`; if there is none, it simply visits the children (`generic_visit`).

```python
import ast
from pathlib import Path

class CallCounter(ast.NodeVisitor):
    """Collects every call in a file, with its line number."""

    def __init__(self):
        self.calls = []

    def visit_Call(self, node):
        self.calls.append((node.lineno, ast.unparse(node.func)))
        self.generic_visit(node)          # also look inside the arguments

tree = ast.parse(Path("corpus/snippets/S13.py").read_text())
counter = CallCounter()
counter.visit(tree)
for line, name in counter.calls:
    print(line, name)
```

Things to try:
1. Report every `Call` to `open` that is **not** the context of a `with` (compare with `find_calls.py`).
2. Report every assignment of a **text constant** to a name that contains `password`, `token` or `key`.
3. Report every `print(...)` call inside a **class method**.

For each rule: run it on the corpus, then ask *which findings are real problems?* and *what would it miss?*

Tip: if you don't need to know where a node sits in the tree, `ast.walk(tree)` gives you every node in a simple loop.

**Back to the lesson:** [E2.3](lesson.md#e23--your-first-analysis-rule-t2-p2)

---

## References (optional reading)
- **Rice, H. G. (1953). Classes of recursively enumerable sets and their decision problems.** *Transactions of the American Mathematical Society*, 74(2), 358–366. https://doi.org/10.1090/S0002-9947-1953-0053041-6 — the original paper (mathematical).
- **Turing, A. M. (1936). On computable numbers, with an application to the Entscheidungsproblem.** *Proceedings of the London Mathematical Society*, s2-42, 230–265 — the halting problem (mathematical).
- **Møller, A. & Schwartzbach, M. I. — *Static Program Analysis*** (free online book and lecture slides). The introduction presents Rice's theorem and the trade-off between soundness (*don't miss any errors*) and completeness (*don't raise false alarms*). <https://cs.au.dk/~amoeller/spa/>
- **Python documentation — `ast.NodeVisitor` and `ast.walk`.** <https://docs.python.org/3/library/ast.html>
