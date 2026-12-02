# Review checklist CL1

A short checklist for reviewing a piece of code by hand. Go through **every item** for the snippet, then give your overall verdict.

For each item write: **✓** no problem · **✗** problem (say which) · **?** can't tell · **–** not applicable

| # | Item | Ask yourself |
|---|---|---|
| 1 | Purpose | Does the code do what its description (docstring, names) says? |
| 2 | Readability | Are names clear? Is the code easy to follow? |
| 3 | Edge cases | What happens with empty, zero, negative, missing or very large input? |
| 4 | Errors | When something goes wrong, is the error handled or reported — not hidden? |
| 5 | Resources | Are files, connections and similar resources always closed? |
| 6 | Outside input | Is input from users, files or the network checked before it is used? |
| 7 | Secrets and data | Are passwords or keys written in the code? Is data printed, logged, stored or sent somewhere? |
| 8 | Tests | Would it be easy to write a test for this code? |

**Overall verdict** for the snippet: `OK` / `NOT_OK` / `UNSURE`, with confidence (1–5) and a one-sentence reason.

Inspired by Google's *What to look for in a code review* (see the lesson's References). This checklist is for practice: keep your notes in your review log.
