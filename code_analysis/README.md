# LLM-based Code Analysis — Part 1

> Status: **in development**. Lesson 01 drafted (2026-12-01); corpus v0.1 drafted; other lessons are skeletons. Open work and decisions: [`BACKLOG.md`](BACKLOG.md).

## Course in one line
Students learn to check code against a property, first by hand, then with tools and a local LLM (Ollama + qwen3), and to measure how far each verdict can be trusted.

## Audience
Applied-school software development students; know OO in Python.

## Lessons
| # | Folder | Title |
|---|---|---|
| 01 | [`lesson01-it-depends`](lesson01-it-depends/) | It Depends: When Is Code "OK"? |
| 02 | [`lesson02-analysts-toolbox`](lesson02-analysts-toolbox/) | The Analyst's Toolbox: Reviews, Tests, Tools and Proofs |
| 03 | [`lesson03-inside-the-machine`](lesson03-inside-the-machine/) | Inside the Machine: How LLMs Read Code |
| 04 | [`lesson04-at-the-controls`](lesson04-at-the-controls/) | At the Controls: Running LLMs Locally and Reproducibly |
| 05 | [`lesson05-say-what-you-mean`](lesson05-say-what-you-mean/) | Say What You Mean: Prompting for Analysis |
| 06 | [`lesson06-write-it-down`](lesson06-write-it-down/) | Write It Down: Property Cards and Prompt Templates |
| 07 | [`lesson07-follow-the-data`](lesson07-follow-the-data/) | Follow the Data: Sources, Sinks and Flows |
| 08 | [`lesson08-machine-vs-analyst`](lesson08-machine-vs-analyst/) | Machine vs. Analyst: The Final Verdict |

Part 2 (later): privacy data-leak domain, experiments with 3 more models.

## Repository layout
| Path | Purpose |
|---|---|
| `setup/` | Install guide, requirements, environment check |
| `labkit/` | Students' working copy: journal, LLM runs, property card, prompts |
| `corpus/` | Fixed snippet corpus + small OO apps used all course |
| `shared/` | Helpers that grow per lesson (`ask.py`, logging, analysis) |
| `lessonNN-*/` | One folder per lesson: `README.md`, `lesson.md`, `lab.ipynb`, `code/`, `cases/`, `exercises/` |
| `instructor/` | Labels, instructor card, held-out set, solutions — **git-ignored, not published** |
| `BACKLOG.md` | To-dos and open decisions |

## Getting started
_TODO_ (see `setup/`)
