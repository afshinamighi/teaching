# Journal

Your research diary for the whole course. You add to it every week; nothing is deleted.

> You work in **`my-labkit/journal/`** (your copy), not in `labkit/journal/` (the template).

| File | Started in | What goes in |
|---|---|---|
| `verdicts.csv` | Lesson 01 | Every verdict: yours, your peers', tools', the LLM's |
| `assumptions.md` | Lesson 01 | Things someone took for granted when judging code, and your groups of them |
| `reflections.md` | Lesson 01 | Short weekly notes: what surprised you, what you'd do differently |
| `peers/` | Lesson 01 | Copies of your group members' `verdicts.csv`, named by analyst code (e.g. `B123.csv`) |

## `verdicts.csv` — the columns
| Column | Meaning | Values |
|---|---|---|
| `snippet_id` | Which code | `S01` … `S24` (`S00` = example) |
| `week` | Lesson number | `1`, `2`, … |
| `source` | Who gave the verdict | `human`, `tool`, `llm` |
| `analyst` | Your analyst code, a tool name or a model name | e.g. `A091`; for tool rows the tool (`ruff`, `bandit`, …) — the translation is yours |
| `method` | How the verdict was produced | `Q0` = the question "Is this code OK?" (more methods come later) |
| `context` | The situation that was given | `none`, or a story id such as `S20-A` |
| `verdict` | The answer | `OK`, `NOT_OK`, `UNSURE` |
| `confidence` | How sure | `1` (guess) … `5` (certain) |
| `reason` | Why, in one short sentence | free text |
| `run_id` | Id of an LLM run | used from Lesson 05 |

### Lesson 01: what is filled in for you, what you fill in
| Column | Lesson 01 | Who |
|---|---|---|
| `snippet_id`, `week` (`1`), `source` (`human`), `analyst` (your code), `method` (`Q0`), `context` (`none`, or `S04-A` … in P3) | prefilled | `make_sheet.py` |
| `run_id` | stays **empty** | — |
| `verdict`, `confidence`, `reason` | **you** | you |

### The example row (X000)
The first data row belongs to **X000**, the course's example analyst. It shows a complete row for the example snippet [`S00`](../../corpus/examples/S00.py):
```
S00,1,human,X000,Q0,none,OK,4,Short function that only builds a greeting text.,
```
- **Leave it in your file.** The scripts and notebooks skip it.
- In later lessons X000 adds example rows for tools and LLMs, so you can always see what a new kind of row looks like.

## Tips
- Use your analyst code (e.g. `A091`), never your name.
- Edit the file in a spreadsheet program, then save it as **CSV (comma-separated, UTF-8)**.
- Check it with `python lesson01-it-depends/code/validate_verdicts.py` (from the course folder).
