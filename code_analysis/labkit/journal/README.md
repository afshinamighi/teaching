# Journal

Your research diary for the whole course. You add to it every week; nothing is deleted.

| File | Started in | What goes in |
|---|---|---|
| `verdicts.csv` | Lesson 01 | Every verdict: yours, your peers', tools', the LLM's |
| `assumptions.md` | Lesson 01 | Things someone took for granted when judging code |
| `reflections.md` | Lesson 01 | Short weekly notes: what surprised you, what you'd do differently |
| `peers/` | Lesson 01 | Copies of your group members' `verdicts.csv` (one file per person, e.g. `A03.csv`) |

## `verdicts.csv` columns
| Column | Meaning | Allowed values |
|---|---|---|
| `snippet_id` | Which code | `S01` … `S24` |
| `week` | Lesson number | `1`, `2`, … |
| `source` | Who gave the verdict | `human`, `tool`, `llm` |
| `analyst` | Your pseudonym, a tool name or a model name | e.g. `A07` |
| `method` | How the verdict was produced | `Q0` = the plain question "Is this code OK?" (more methods come later) |
| `context` | The situation you assumed was given | `none`, or a story id such as `S20-A` |
| `verdict` | Your answer | `OK`, `NOT_OK`, `UNSURE` |
| `confidence` | How sure you are | `1` (guess) … `5` (certain) |
| `reason` | Why, in one short sentence | free text |
| `run_id` | LLM run id | empty until Lesson 04 |

Tips
- Use a pseudonym (e.g. `A07`), not your name.
- Edit the file in a spreadsheet program, then save it as **CSV (comma-separated, UTF-8)**.
- Check it with `python lesson01-it-depends/code/validate_verdicts.py`.
