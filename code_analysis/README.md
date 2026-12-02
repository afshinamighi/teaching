# LLM-based Code Analysis — Part 1

> Status: **in development** — Lesson 01 drafted; the other lessons follow.

## About this course
Students learn to analyse code with different techniques, including large language models (LLMs), and to measure how far each verdict can be trusted.

## Required background
- Object-oriented programming in Python (classes, methods, simple inheritance)
- Running Python scripts from the command line
- Basic use of git
- No prior knowledge of security, AI or statistics needed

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

Part 2 (later): analysing privacy and data-leak risks in code.

## Repository layout
| Path | Purpose |
|---|---|
| `setup/` | Install guide, requirements, environment check |
| `labkit/` | Template for your own lab kit (`my-labkit/`, created in the setup) |
| `corpus/` | The fixed set of code snippets used all course |
| `shared/` | Helpers that grow per lesson |
| `lessonNN-*/` | One folder per lesson: `README.md`, `lesson.md`, `lab.ipynb`, `code/`, `cases/`, `exercises/` |

## Getting started
1. **Before each lesson:** do that lesson's setup in [`setup/`](setup/README.md) — it is checked at the start of the lesson.
2. Then open the lesson folder, starting with [Lesson 01](lesson01-it-depends/).
