# PyZero: Python from Zero to Professional

An interactive Python course that runs entirely in the browser. Read a lesson, edit and run the examples, solve exercises that are checked by hidden tests, then prove what you know in module exams, level exams and a timed final exam. No installation and no account: real Python 3 runs inside the page.

**Live site:** https://merswil.github.io/python-zero-to-pro/

## Features

- **22 modules, 82 lessons** from first `print()` to testing, algorithms and real projects, with every technical term explained as it appears.
- **81 runnable examples** in editors with line numbers, syntax colouring, autocomplete and `input()` support.
- **222 auto-graded exercises.** Press **Check** to run hidden unit tests and see which checks pass or fail, with hints and model solutions.
- **Exams:**
  - a 6-question exam at the end of every module (132 questions)
  - four timed level exams that mix multiple choice with coding tasks
  - a timed final exam on the whole course (pass mark 70%)
- **Playground** for free experimentation. Popular packages such as `numpy` load automatically when imported.
- **Course self-test** that runs every example, solution and exam answer in your own browser to confirm everything works.
- **Saved progress.** Solved exercises, exam scores and code drafts are stored in the browser.
- **Responsive design** that works on phones, tablets and wide screens, with an illustration for each module.

## Course outline

| Level | Modules |
|---|---|
| Beginner | Getting Started · Variables & Data Types · Numbers & Operators · Strings · Input, Output & f-strings · Conditions & Decisions · Loops |
| Intermediate | Lists & Tuples · Dictionaries & Sets · Functions · Comprehensions & Functional Tools · Errors & Exceptions · Modules & Standard Library · Files, JSON & CSV |
| Advanced | Classes & Objects · Inheritance, Dunders & Dataclasses · Iterators & Generators · Closures & Decorators · Typing, Enums & Modern Python |
| Professional | Testing, Debugging & Professional Practice · Algorithms & Performance · Capstone Projects |

## How it works

| Part | Technology |
|---|---|
| Python runtime | [Pyodide](https://pyodide.org) 0.27 (CPython 3.12 compiled to WebAssembly), running in a Web Worker so long or endless loops can be stopped after 12 seconds |
| Code editor | [CodeMirror 5](https://codemirror.net/5/) |
| Grading | A small Python harness runs your code, captures its output, then runs the exercise's tests against it |
| Hosting | A single static `index.html` on GitHub Pages: no server, no build step, no database |

All code runs locally in your browser. Nothing you type is sent to a server.

## Run it locally

Download `index.html` and open it in a modern browser (Chrome, Edge, Firefox or Safari). An internet connection is needed the first time, to download the Python runtime and the editor.

If your browser blocks features when the file is opened directly, serve the folder instead:

```bash
python -m http.server 8000
```

Then visit http://localhost:8000.

## Project structure

```text
python-zero-to-pro/
├── index.html   # the whole app: lessons, exercises, exams, runtime and styles
└── README.md
```

## Author

Built by **Mokete Merswil**. GitHub: [@merswil](https://github.com/merswil)

Free to use for learning.
