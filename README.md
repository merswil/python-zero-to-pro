# PyZero: Python from Zero to Professional

An interactive Python course that runs entirely in the browser. Read a lesson, run and step through the examples, solve exercises that are checked by hidden tests, then prove what you know in module exams, level exams and a timed final exam that earns a certificate. No installation and no account: real Python 3 runs inside the page, and the course keeps working offline after the first visit.

**Live site:** https://merswil.github.io/python-zero-to-pro/

![PyZero preview](static/og.png)

## Features

- **27 modules, 93 lessons**, from the first `print()` to testing, algorithms and real projects. Every technical term is explained where it first appears.
- **499 auto-graded exercises** (about 20 per module). Press **Check** to run hidden tests; a failed check shows what was called, the expected value and what your code returned, with the difference highlighted.
- **Three-level hints:** a nudge, then the "ingredients" the solution needs, then the model solution, which unlocks after two attempts.
- **Projects level:** build real systems one step at a time. Each step adds to the code from the step before, and **Continue with my code** carries your own work forward:
  - a calculator library, from `add`, `subtract`, `multiply` and `divide` up to a command-line calculator
  - a text toolkit, and a bank system built from classes and custom exceptions
  - modules and imports: your first module, `from … import`, aliases, `__name__ == "__main__"`, `__all__`, packages, relative imports and fixing a circular import
  - a GradeBook program split across several files, then refactored into a package
- **Multi-file editor:** projects open with file tabs (`main.py`, `calc.py`, a package folder …); you can add and delete files, and errors jump to the file and line that caused them.
- **Step-by-step visualiser:** press **Step** to walk through any program line by line and watch variables, lists, dicts and objects change.
- **Exams:**
  - a 6-question exam after every module (162 questions)
  - five timed level exams mixing theory questions with coding tasks
  - a timed final exam on the whole course (pass mark 70%), which unlocks a downloadable **certificate**
- **Playground** with `turtle` drawings and `matplotlib` charts shown under your code; packages such as `numpy` load automatically.
- **Works offline** after the first visit, and can be installed like an app (Progressive Web App).
- **Progress backup:** export and import your progress as a file, to move it between devices.
- **English or French interface.** Lessons and exercises are in English.
- **Course self-test:** runs every example, solution and exam answer (1235 checks) in your own browser.
- **Accessible:** keyboard navigation, screen-reader labels, a skip link, and reduced motion when the device asks for it.

## Course outline

| Level | Modules |
|---|---|
| Beginner | Getting Started · Variables & Data Types · Numbers & Operators · Strings · Input, Output & f-strings · Conditions & Decisions · Loops |
| Intermediate | Lists & Tuples · Dictionaries & Sets · Functions · Comprehensions & Functional Tools · Errors & Exceptions · Modules & Standard Library · Files, JSON & CSV |
| Advanced | Classes & Objects · Inheritance, Dunders & Dataclasses · Iterators & Generators · Closures & Decorators · Typing, Enums & Modern Python |
| Professional | Testing, Debugging & Professional Practice · Algorithms & Performance · Capstone Projects |
| Projects | Build a Calculator · Build a Text Toolkit · Build a Bank System · Modules, Imports & Packages · Build a GradeBook (multi-file) |

## Project structure

```text
python-zero-to-pro/
├── content/                  # the course itself: edit these to change lessons and exercises
│   ├── m01_03.py … m20_22.py # modules: lessons + core exercises
│   ├── m23_27_projects.py    # Projects level: step-by-step system builds and imports
│   ├── x1_beginner.py …      # extra exercises, added to modules by id
│   └── quiz.py               # module exam questions and exam-only coding tasks
├── src/                      # the app
│   ├── template.html         # page markup and styles
│   ├── app.js                # app logic (editors, exams, visualiser, certificate…)
│   ├── i18n.js               # English and French interface text
│   ├── illustrations.js      # hand-drawn SVG illustrations
│   ├── harness.py            # runs and grades Python code (in the browser and in the build)
│   ├── worker.js             # Web Worker that hosts Python
│   ├── sw.js                 # service worker for offline use
│   ├── manifest.webmanifest  # app install information
│   └── verify.py             # checks every example, solution and question
├── static/                   # favicon, app icons, social preview image
├── tools/make_assets.py      # regenerates the images in static/
├── build.py                  # verifies the content and builds the site into dist/
└── .github/workflows/deploy.yml  # automatic check + build + publish on every push
```

## How publishing works

Every push to `main` starts the **Build and deploy PyZero** workflow on GitHub Actions:

1. It sets up Python 3.12, the same version the browser uses.
2. `build.py` runs every lesson example, model solution, starter template and exam question. Each solution must pass its tests and no starter may pass by accident.
3. If everything is correct, it builds the site into `dist/` and publishes it to GitHub Pages. If anything fails, the live site stays unchanged.

One-time setup: in the repository go to **Settings → Pages** and set **Source** to **GitHub Actions**.

## Build locally

Requires Python 3.10 or newer; 3.12 is recommended because it matches the browser.

```bash
python build.py          # verify everything, then build dist/
python build.py --fast   # build without verifying (quicker while editing text)
python -m http.server 8000 --directory dist
```

Then open http://localhost:8000.

## Adding an exercise

Add an entry to the right list in `content/x*.py`:

```python
X("Title", 2, "def my_func(x)", r'''Task text with `code` and **bold**.''',
  r'''check(my_func(2) == 4, "my_func(2) should be 4")''',   # tests
  r'''def my_func(x):
    return x * 2''',                                          # model solution
  "Hint text")
```

`check(a == b, "message")` automatically shows learners the expected and actual values when it fails. Run `python build.py` to confirm that the solution passes and the starter doesn't.

## How it works

| Part | Technology |
|---|---|
| Python runtime | [Pyodide](https://pyodide.org) 0.27 (CPython 3.12 compiled to WebAssembly) in a Web Worker, so runaway loops can be stopped after 12 seconds |
| Code editor | [CodeMirror 5](https://codemirror.net/5/) |
| Grading | `src/harness.py` runs your code, captures its output and runs the exercise's tests; `sys.settrace` powers the visualiser |
| Offline | A service worker caches the site and the Python runtime |
| Hosting | Static files on GitHub Pages, built and published by GitHub Actions |

All code runs locally in the browser. Nothing you type is sent to a server.

## Author

Built by **Mokete Merswil**. GitHub: [@merswil](https://github.com/merswil)

Free to use for learning.
