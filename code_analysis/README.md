# LLM-based Code Analysis — Part 1

> Status: **in development** — Lessons 01–03 drafted; the other lessons follow.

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
| 02 | [`lesson02-under-the-hood`](lesson02-under-the-hood/) | Under the Hood: How Code Gets Analysed |
| 03 | [`lesson03-analysts-toolbox`](lesson03-analysts-toolbox/) | The Analyst's Toolbox: Linters, Scanners and Tests |
| 04 | [`lesson04-inside-the-machine`](lesson04-inside-the-machine/) | Inside the Machine: How LLMs Read Code |
| 05 | [`lesson05-at-the-controls`](lesson05-at-the-controls/) | At the Controls: Running LLMs Locally and Reproducibly |
| 06 | [`lesson06-say-what-you-mean`](lesson06-say-what-you-mean/) | Say What You Mean: Prompting for Analysis |
| 07 | [`lesson07-write-it-down`](lesson07-write-it-down/) | Write It Down: Property Cards and Prompt Templates |
| 08 | [`lesson08-follow-the-data`](lesson08-follow-the-data/) | Follow the Data: Sources, Sinks and Flows |
| 09 | [`lesson09-machine-vs-analyst`](lesson09-machine-vs-analyst/) | Machine vs. Analyst: The Final Verdict |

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
