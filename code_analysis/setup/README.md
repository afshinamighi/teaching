# Setup

> ## ⚠️ Every lesson has its own setup. Finish it **before** the lesson starts.
> At the start of each lesson we check that it works for **everyone**. A lesson cannot start while laptops are still being set up.

| Lesson | Setup | Status |
|---|---|---|
| 01 | [Course folder, git, Python, lab kit](#lesson-01-setup) | ready |
| 02 | [Update the course](#lesson-02-setup) | ready |
| 03 | [Analysis tools](#lesson-03-setup) | ready |
| 04 | [Local LLM runtime + model](#lesson-04-setup) — ⚠️ large download | follows |
| 05 – 09 | Small additions per lesson | follows |

**Every week, before the lesson:** [update the course](#every-week-update-the-course).

---

## Lesson 01 setup

**Goal:** the course files are on your laptop as a git clone, Python works, and you have your own lab kit.
**Time:** 15–30 min. Do it at home; ask for help *before* the lesson if something fails.

Choose your operating system in each step: **macOS / Linux** (Terminal) or **Windows** (PowerShell).

### The folder layout you will create

```
<your home folder>/
└── courses/
    └── code-analysis/              ← your course workspace
        ├── .venv/                  ← Python environment (step 4)
        └── course-repo/            ← the course, cloned from GitHub (step 3) — don't edit these files
            └── code_analysis/      ← the course folder: run all commands from here
                ├── lesson01-it-depends/ …
                ├── labkit/         ← empty template — don't write in it
                └── my-labkit/      ← YOUR work (step 6); git ignores it, `git pull` never touches it
```

### Step 1 — Check git and Python

macOS / Linux:
```bash
git --version
python3 --version
```
Windows (PowerShell):
```powershell
git --version
py --version
```
- You need **git** (any recent version) and **Python 3.10 or newer**.
- Missing? Install from <https://git-scm.com/downloads> and <https://www.python.org/downloads/>.
  - Windows: in the Python installer, tick **"Add python.exe to PATH"**.
- Close and reopen the terminal after installing, then check again.

### Step 2 — Create your course workspace

macOS / Linux:
```bash
mkdir -p ~/courses/code-analysis
cd ~/courses/code-analysis
```
Windows (PowerShell):
```powershell
mkdir $HOME\courses\code-analysis -Force
cd $HOME\courses\code-analysis
```

### Step 3 — Clone the course from GitHub

Same on all systems (you are still in `courses/code-analysis`):
```bash
git clone <COURSE_REPO_URL> course-repo
```
- Use `git clone`, **not** "Download ZIP" — otherwise you cannot get next week's updates.
- `<COURSE_REPO_URL>` is the address your teacher gives you (it ends in `.git`).

### Step 4 — Create and activate a Python environment

A *virtual environment* keeps the course's Python packages separate from the rest of your laptop.

macOS / Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
```
Windows (PowerShell):
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```
- After activating, your prompt starts with `(.venv)`.
- Windows: if PowerShell says *running scripts is disabled*, run this once, then activate again:
  ```powershell
  Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
  ```
- **Every time** you open a new terminal for this course: go to `courses/code-analysis` and activate again.

### Step 5 — Go to the course folder and install the packages

macOS / Linux and Windows:
```bash
cd course-repo/code_analysis
python -m pip install -r setup/requirements.txt
```
(With the environment active, `python` works on every system.)

### Step 6 — Create your own lab kit

Your work goes into **`my-labkit/`**, a copy of the template `labkit/`. Git ignores it, so updates never overwrite your work.

macOS / Linux:
```bash
cp -R labkit my-labkit
```
Windows (PowerShell):
```powershell
Copy-Item -Recurse labkit my-labkit
```
- Do this **once**. Never delete `my-labkit/` — it holds your data for the whole course.
- Tip: make a backup copy of `my-labkit/` now and then (e.g. to your cloud drive).

### Step 7 — Your analyst code

You don't use your name in this course. You use an **analyst code**:

> **First letter of your first name (capital) + last three digits of your student number**
> Example: *Afshin*, student number 1234**091** → **`A091`**

- Write it down. You use the same code in every lesson, for every file you hand in.
- `X000` is reserved for the course's example analyst — never use it.

### Step 8 — Run the setup check

From the course folder (`course-repo/code_analysis`), with the environment active:
```bash
python setup/check_setup.py --lesson 1 --analyst A091
```
(use your own code). Every required line must show **`[OK  ]`**:
```
[OK  ] Python 3.12.1 (need 3.10 or newer)
[OK  ] virtual environment is active
[OK  ] git is installed
[OK  ] course folder is a git clone (so `git pull` works)
[OK  ] corpus snippets found: 24 of 24
[OK  ] personal lab kit exists: …/my-labkit
[OK  ] journal file my-labkit/journal/verdicts.csv has the right columns
[OK  ] folder my-labkit/journal/peers exists
[OK  ] Jupyter Notebook is installed
[OK  ] analyst code 'A091' has the right form
All required checks passed. You are ready.
```
A `[FAIL]` line shows what to do (`→ …`). Fix it and run the check again.

### Troubleshooting
| Problem | Fix |
|---|---|
| `git` or `python` "not found" | Install it (step 1), then **reopen** the terminal |
| `python3 -m venv` fails on Linux | Install the venv package, e.g. `sudo apt install python3-venv` |
| Prompt doesn't show `(.venv)` | Activate again (step 4) |
| `No such file` when running a script | You are in the wrong folder: `cd` to `courses/code-analysis/course-repo/code_analysis` |
| Check says "not a git clone" | You downloaded a ZIP; delete that folder and do step 3 |

---

## Lesson 02 setup

**Goal:** the course is up to date. Nothing new to install.
**Time:** 5–15 min.

1. Update the course as described in [Every week: update the course](#every-week-update-the-course).
2. Run the check from the course folder (use your own analyst code):
   ```bash
   python setup/check_setup.py --lesson 2 --analyst A091
   ```
   All required lines must show `[OK  ]`.

---

## Lesson 03 setup

**Goal:** the analysis tools used in Lesson 03 are installed, in the same versions for everyone.
**Time:** 10–15 min (a small download).

| Tool | What it does (Lesson 03 explains more) |
|---|---|
| `ruff` | Linter: checks style and common mistakes |
| `mypy` | Type checker: checks that types fit together |
| `bandit` | Security scanner: looks for risky patterns |
| `pytest` | Runs tests |
| `hypothesis` | Generates test inputs automatically (property-based testing) |

1. Update the course as described in [Every week: update the course](#every-week-update-the-course). The `pip install` step installs the tools.
2. Run the check (use your own analyst code):
   ```bash
   python setup/check_setup.py --lesson 3 --analyst A091
   ```
   Every tool line must show `[OK  ]`. If a version is wrong, run `python -m pip install -r setup/requirements.txt` again.

---

## Lesson 04 setup

> Follows. It includes a **large download** (a language model of a few GB): plan time and a good internet connection. Check this page again after Lesson 02.

---

## Every week: update the course

Before each lesson, get the new material:

macOS / Linux:
```bash
cd ~/courses/code-analysis
source .venv/bin/activate
cd course-repo/code_analysis
git pull
python -m pip install -r setup/requirements.txt
```
Windows (PowerShell):
```powershell
cd $HOME\courses\code-analysis
.venv\Scripts\Activate.ps1
cd course-repo\code_analysis
git pull
python -m pip install -r setup/requirements.txt
```
- `git pull` complains about *local changes*? You edited a course file. Your own work belongs in `my-labkit/` only. Ask your teacher before discarding anything.
- Then run that lesson's setup check (`python setup/check_setup.py --lesson <n> --analyst <code>`).
