"""Projects level: build complete systems step by step, from a function library to multi-file packages.

Chained modules: every step's starter is the previous step's model solution plus a new stub, so the learner grows
one program. build_chain() assembles the files from small "segments" so each step only states what it adds:
    ("top", code, stub)              a new top-level block (function, constant, class...)
    ("class", name, header)          a new class (its methods arrive with "method" segments)
    ("method", class_name, code, stub)  a method inserted into that class
build_files_chain() does the same for multi-file programs: each step adds new files or appends to existing ones,
or replaces a file entirely ("replace")."""


def _render(segs):
    parts = []
    for seg in segs:
        if seg[0] == "top":
            parts.append(seg[1].strip("\n"))
        else:
            _, name, header, methods = seg
            body = "\n\n".join(m.strip("\n") for m in methods) if methods else "    pass"
            parts.append(header.strip("\n") + "\n" + body)
    return "\n\n\n".join(parts) + "\n"


def build_chain(steps):
    out, done = [], []
    for i, st in enumerate(steps):
        def apply(version):
            segs = [["class", s[1], s[2], list(s[3])] if s[0] == "class" else list(s) for s in done]
            for item in st["add"]:
                if item[0] == "top":
                    segs.append(["top", item[1] if version == "code" else item[2]])
                elif item[0] == "class":
                    segs.append(["class", item[1], item[2], []])
                else:
                    cls = next(s for s in segs if s[0] == "class" and s[1] == item[1])
                    cls[3].append(item[2] if version == "code" else item[3])
            return segs
        sol, sta = apply("code"), apply("stub")
        append_only = all(it[0] == "top" for it in st["add"])
        stub = "\n\n\n".join(it[2].strip("\n") for it in st["add"]) + "\n" if append_only and i > 0 else None
        out.append(dict(title=st["title"], level=st["level"], task=st["task"], starter=_render(sta), solution=_render(sol),
                        tests=st["tests"], hint=st["hint"], stub=stub, step=[i + 1, len(steps)], stdin=st.get("stdin", "")))
        done = sol
    return out


def build_files_chain(steps, entry="main.py"):
    out, done = [], {}
    for i, st in enumerate(steps):
        sol, sta = dict(done), dict(done)
        for f, (code, stub) in st.get("files", {}).items():
            if f in done:
                sol[f] = done[f].rstrip("\n") + "\n\n\n" + code.strip("\n") + "\n"
                sta[f] = done[f].rstrip("\n") + "\n\n\n" + stub.strip("\n") + "\n"
            else:
                sol[f], sta[f] = code.strip("\n") + "\n", stub.strip("\n") + "\n"
        for f, (code, stub) in st.get("replace", {}).items():
            sol[f], sta[f] = code.strip("\n") + "\n", stub.strip("\n") + "\n"
        for f in st.get("remove", []):
            sol.pop(f, None)
        stub = {f: s for f, (c, s) in st.get("files", {}).items()} if i > 0 and not st.get("replace") and not st.get("remove") else None
        out.append(dict(title=st["title"], level=st["level"], task=st["task"], starter=sta, solution=sol, entry=entry,
                        tests=st["tests"], hint=st["hint"], stub=stub, step=[i + 1, len(steps)], stdin=st.get("stdin", "")))
        done = sol
    return out


def MF(title, level, task, starter, solution, tests, hint, entry="main.py", stdin=""):
    """A standalone multi-file exercise: starter and solution are dicts of filename -> code."""
    return dict(title=title, level=level, task=task, starter=starter, solution=solution, tests=tests, hint=hint, entry=entry, stdin=stdin)


MODULES = []

# ====================================================================== 23. Calculator library
CALC = [
dict(title="add()", level=1, task=r'''This project builds **PyCalc**, a small calculator library, one function per step. Start with `add(a, b)` returning the sum.''',
add=[("top", r'''def add(a, b):
    """Return a + b."""
    return a + b''', r'''def add(a, b):
    """Return a + b."""
    pass''')],
tests=r'''check(add(2, 3) == 5, "add(2, 3) should be 5")
check(add(-1.5, 1.5) == 0, "add(-1.5, 1.5) should be 0")''', hint="return a + b"),
dict(title="subtract()", level=1, task=r'''Add `subtract(a, b)` returning `a - b`. Your `add` from step 1 stays above it.''',
add=[("top", r'''def subtract(a, b):
    """Return a - b."""
    return a - b''', r'''def subtract(a, b):
    """Return a - b."""
    pass''')],
tests=r'''check(subtract(10, 4) == 6, "subtract(10, 4) should be 6")
check(subtract(4, 10) == -6, "subtract(4, 10) should be -6")''', hint="return a - b"),
dict(title="multiply()", level=1, task=r'''Add `multiply(a, b)`.''',
add=[("top", r'''def multiply(a, b):
    """Return a * b."""
    return a * b''', r'''def multiply(a, b):
    """Return a * b."""
    pass''')],
tests=r'''check(multiply(6, 7) == 42, "multiply(6, 7) should be 42")
check(multiply(-2, 0.5) == -1, "multiply(-2, 0.5) should be -1")''', hint="return a * b"),
dict(title="divide() with a clear error", level=2, task=r'''Add `divide(a, b)`. When `b` is 0, **raise** `ZeroDivisionError("cannot divide by zero")` yourself so the message is friendly. Library functions raise errors; they don't print them.''',
add=[("top", r'''def divide(a, b):
    """Return a / b. Raises ZeroDivisionError when b is 0."""
    if b == 0:
        raise ZeroDivisionError("cannot divide by zero")
    return a / b''', r'''def divide(a, b):
    """Return a / b. Raises ZeroDivisionError when b is 0."""
    pass''')],
tests=r'''check(divide(10, 4) == 2.5, "divide(10, 4) should be 2.5")
try:
    divide(1, 0)
    check(False, "divide(1, 0) should raise ZeroDivisionError")
except ZeroDivisionError as e:
    check(str(e) == "cannot divide by zero", "the message should be 'cannot divide by zero'")''', hint="if b == 0: raise ZeroDivisionError(\"cannot divide by zero\")"),
dict(title="power()", level=1, task=r'''Add `power(base, exponent)`.''',
add=[("top", r'''def power(base, exponent):
    """Return base raised to exponent."""
    return base ** exponent''', r'''def power(base, exponent):
    """Return base raised to exponent."""
    pass''')],
tests=r'''check(power(2, 10) == 1024, "power(2, 10) should be 1024")
check(power(9, 0.5) == 3, "power(9, 0.5) should be 3")''', hint="**"),
dict(title="average() of any count", level=2, task=r'''Add `average(*numbers)`. With no numbers, raise `ValueError("average needs at least one number")`. Reuse your own `divide`.''',
add=[("top", r'''def average(*numbers):
    """Return the mean of the numbers."""
    if not numbers:
        raise ValueError("average needs at least one number")
    return divide(sum(numbers), len(numbers))''', r'''def average(*numbers):
    """Return the mean of the numbers."""
    pass''')],
tests=r'''check(average(2, 4, 9) == 5, "average(2, 4, 9) should be 5")
check(raises(ValueError, average), "average() with no numbers should raise ValueError")
check("divide(" in SOURCE.split("def average")[1], "reuse divide() inside average")''', hint="divide(sum(numbers), len(numbers))"),
dict(title="percent()", level=1, task=r'''Add `percent(part, whole)` returning what percentage `part` is of `whole`, reusing `divide` and `multiply`.''',
add=[("top", r'''def percent(part, whole):
    """Return part as a percentage of whole."""
    return multiply(divide(part, whole), 100)''', r'''def percent(part, whole):
    """Return part as a percentage of whole."""
    pass''')],
tests=r'''check(percent(1, 4) == 25, "percent(1, 4) should be 25")
check(raises(ZeroDivisionError, percent, 1, 0), "a whole of 0 should raise ZeroDivisionError")''', hint="multiply(divide(part, whole), 100)"),
dict(title="Dispatch table: calculate()", level=2, task=r'''Create a dictionary `OPERATIONS` mapping `"+"`, `"-"`, `"*"`, `"/"`, `"^"` to your functions, and `calculate(a, op, b)` that looks the operator up. Unknown operators raise `ValueError("unknown operator: <op>")`.

A **dispatch table** (a dict of functions) replaces a long `if/elif` chain and is easy to extend.''',
add=[("top", r'''OPERATIONS = {"+": add, "-": subtract, "*": multiply, "/": divide, "^": power}


def calculate(a, op, b):
    """Apply the operator op to a and b."""
    if op not in OPERATIONS:
        raise ValueError(f"unknown operator: {op}")
    return OPERATIONS[op](a, b)''', r'''OPERATIONS = {}


def calculate(a, op, b):
    """Apply the operator op to a and b."""
    pass''')],
tests=r'''check(calculate(6, "*", 7) == 42 and calculate(2, "^", 3) == 8 and calculate(9, "-", 4) == 5, "calculate gives wrong results")
check(OPERATIONS["/"] is divide, "OPERATIONS['/'] should be your divide function itself (no parentheses)")
try:
    calculate(1, "%", 2)
    check(False, "an unknown operator should raise ValueError")
except ValueError as e:
    check(str(e) == "unknown operator: %", "message should be 'unknown operator: %'")''', hint="OPERATIONS[op](a, b) calls the function stored in the dict."),
dict(title="format_number()", level=2, task=r'''Add `format_number(x)`: whole-number results show without decimals (`5.0` → `"5"`), others are rounded to at most 4 decimals (`10/3` → `"3.3333"`).''',
add=[("top", r'''def format_number(x):
    """Format a result for display."""
    if float(x).is_integer():
        return str(int(x))
    return str(round(x, 4))''', r'''def format_number(x):
    """Format a result for display."""
    pass''')],
tests=r'''check(format_number(5.0) == "5", "5.0 -> '5'")
check(format_number(10 / 3) == "3.3333", "10/3 -> '3.3333'")
check(format_number(-2.5) == "-2.5", "-2.5 -> '-2.5'")''', hint="float(x).is_integer()"),
dict(title="parse() an expression", level=2, task=r'''Add `parse(text)` turning `"12 * 3"` into `(12.0, "*", 3.0)`. If the text doesn't have exactly three parts, raise `ValueError("expected: number operator number")`.''',
add=[("top", r'''def parse(text):
    """Split 'a op b' into (float, str, float)."""
    parts = text.split()
    if len(parts) != 3:
        raise ValueError("expected: number operator number")
    a, op, b = parts
    return float(a), op, float(b)''', r'''def parse(text):
    """Split 'a op b' into (float, str, float)."""
    pass''')],
tests=r'''check(parse("12 * 3") == (12.0, "*", 3.0), "parse('12 * 3')")
check(parse("  2.5  ^  2 ") == (2.5, "^", 2.0), "extra spaces should be fine")
check(raises(ValueError, parse, "1 +"), "two parts should raise ValueError")''', hint="text.split() then unpack the three parts."),
dict(title="evaluate_line() never crashes", level=3, task=r'''Add `evaluate_line(text)` returning the formatted result of the expression, or `"error: <message>"` if parsing or calculating fails (catch `ValueError` and `ZeroDivisionError`).''',
add=[("top", r'''def evaluate_line(text):
    """Evaluate one line of input and return text to display."""
    try:
        return format_number(calculate(*parse(text)))
    except (ValueError, ZeroDivisionError) as e:
        return f"error: {e}"''', r'''def evaluate_line(text):
    """Evaluate one line of input and return text to display."""
    pass''')],
tests=r'''check(evaluate_line("12 * 3") == "36", "12 * 3")
check(evaluate_line("10 / 4") == "2.5", "10 / 4")
check(evaluate_line("1 / 0") == "error: cannot divide by zero", "division by zero")
check(evaluate_line("2 % 3") == "error: unknown operator: %", "unknown operator")
check(evaluate_line("hello") == "error: expected: number operator number", "bad input")''', hint="calculate(*parse(text)) unpacks the tuple into three arguments."),
dict(title="The program: main()", level=3, task=r'''Finish PyCalc with `main()`: print `PyCalc: type an expression or quit`, then repeatedly read a line with `input("> ")`, stop on `quit`, otherwise print `evaluate_line(line)`. Call `main()` only under `if __name__ == "__main__":`.

Try it: the Input box is pre-filled with a session.''',
add=[("top", r'''def main():
    """Interactive calculator loop."""
    print("PyCalc: type an expression or quit")
    while True:
        line = input("> ")
        if line.strip().lower() == "quit":
            print("Bye!")
            break
        print(evaluate_line(line))


if __name__ == "__main__":
    main()''', r'''def main():
    """Interactive calculator loop."""
    pass


if __name__ == "__main__":
    main()''')],
stdin="2 + 3\n10 / 4\n1 / 0\nquit",
tests=r'''out = run_with("2 + 3\n10 / 4\n1 / 0\nquit")
check(out.startswith("PyCalc: type an expression or quit"), "start by printing the welcome line")
check("5" in out and "2.5" in out and "error: cannot divide by zero" in out, "each line's result should be printed")
check("Bye!" in out, "print Bye! when the user types quit")
check('if __name__ == "__main__":' in SOURCE or "if __name__ == '__main__':" in SOURCE, "guard the call with if __name__ == \"__main__\":")''', hint="while True: line = input(\"> \") … break on quit"),
]

MODULES.append(dict(
id="build-calculator", title="Build: Calculator Library", level="Projects",
blurb="Grow one program step by step: arithmetic functions, error handling, a dispatch table, parsing and an interactive loop.",
lessons=[
dict(title="How the Projects level works", body=r'''
In this level every module is **one program that grows step by step**. Each exercise adds one piece. Its starter code contains everything from the previous steps (the model solution), plus an empty **stub** (a function with `pass`) for you to fill in.

> tip: If you solved the previous step your own way, press **Continue with my code** above the editor: it loads *your* earlier program and adds the new stub to it.

This is how professionals build software: start with small, tested building blocks, then combine them. By the end of this module the pieces become a working calculator you can talk to.

```text
add, subtract, multiply, divide, power      <- building blocks
average, percent                            <- reuse the blocks
OPERATIONS + calculate()                    <- dispatch table
format_number(), parse()                    <- input and output
evaluate_line() -> main()                   <- the program
```
'''),
dict(title="Designing a function library", body=r'''
A **library** is a collection of reusable functions. Good library functions:

- do **one job** and have a verb name (`divide`, `parse`, `format_number`);
- **return** results instead of printing them, so other code can use them;
- **raise** exceptions for bad input instead of printing an error, so the caller decides what to do;
- have a **docstring** saying what they return.

Input and output (`input()`, `print()`) belong at the *edges* of the program, in `main()`.

```run
def divide(a, b):
    """Return a / b."""
    if b == 0:
        raise ZeroDivisionError("cannot divide by zero")
    return a / b

for a, b in [(10, 4), (1, 0)]:
    try:
        print(divide(a, b))
    except ZeroDivisionError as e:
        print("error:", e)
```

> pro: Functions are objects, so you can store them in a dict. `{"+": add}["+"](2, 3)` calls `add(2, 3)`. This **dispatch table** pattern keeps code open for extension: a new operator is one new dict entry.
'''),
],
exercises=build_chain(CALC)))

# ====================================================================== 24. Text toolkit
TEXT = [
dict(title="count_words()", level=1, task=r'''This project builds **TextKit**, a text-analysis toolkit. Start with `count_words(text)`.''',
add=[("top", r'''def count_words(text):
    """Return the number of whitespace-separated words."""
    return len(text.split())''', r'''def count_words(text):
    """Return the number of whitespace-separated words."""
    pass''')],
tests=r'''check(count_words("The cat  sat.") == 3, "3 words")
check(count_words("   ") == 0, "only spaces: 0 words")''', hint="len(text.split())"),
dict(title="clean_words()", level=2, task=r'''Add `clean_words(text)` returning a list of lowercase words with surrounding punctuation `.,!?;:"'()` removed. Drop anything that becomes empty.''',
add=[("top", r'''PUNCTUATION = ".,!?;:\"'()"


def clean_words(text):
    """Return lowercase words without surrounding punctuation."""
    words = (w.strip(PUNCTUATION).lower() for w in text.split())
    return [w for w in words if w]''', r'''PUNCTUATION = ".,!?;:\"'()"


def clean_words(text):
    """Return lowercase words without surrounding punctuation."""
    pass''')],
tests=r'''check(clean_words('The cat (black) said: "Hi!" -- ok.') == ["the", "cat", "black", "said", "hi", "--", "ok"], "clean_words result")
check(clean_words("...") == [], "punctuation only gives []")''', hint="w.strip(PUNCTUATION).lower()"),
dict(title="word_frequencies()", level=1, task=r'''Add `word_frequencies(text)` returning a dict word → count, built on `clean_words`.''',
add=[("top", r'''def word_frequencies(text):
    """Return a dict mapping each clean word to how often it appears."""
    counts = {}
    for w in clean_words(text):
        counts[w] = counts.get(w, 0) + 1
    return counts''', r'''def word_frequencies(text):
    """Return a dict mapping each clean word to how often it appears."""
    pass''')],
tests=r'''check(word_frequencies("The cat. the CAT!") == {"the": 2, "cat": 2}, "frequencies")''', hint="counts.get(w, 0) + 1"),
dict(title="top_words()", level=2, task=r'''Add `top_words(text, n=3)` returning the `n` most common `(word, count)` pairs, most common first, ties in alphabetical order.''',
add=[("top", r'''def top_words(text, n=3):
    """Return the n most common (word, count) pairs."""
    pairs = word_frequencies(text).items()
    return sorted(pairs, key=lambda kv: (-kv[1], kv[0]))[:n]''', r'''def top_words(text, n=3):
    """Return the n most common (word, count) pairs."""
    pass''')],
tests=r'''check(top_words("b a b c a b", 2) == [("b", 3), ("a", 2)], "top 2")
check(top_words("z y x", 2) == [("x", 1), ("y", 1)], "ties are alphabetical")''', hint="sorted(..., key=lambda kv: (-kv[1], kv[0]))"),
dict(title="count_sentences()", level=2, task=r'''Add `count_sentences(text)`: the number of non-empty pieces after splitting on runs of `.`, `!` or `?` (use the `re` module: `re.split(r"[.!?]+", text)`).''',
add=[("top", r'''import re


def count_sentences(text):
    """Return the number of sentences."""
    return len([s for s in re.split(r"[.!?]+", text) if s.strip()])''', r'''import re


def count_sentences(text):
    """Return the number of sentences."""
    pass''')],
tests=r'''check(count_sentences("Hi. How are you?! Fine...") == 3, "3 sentences")
check(count_sentences("no punctuation") == 1 and count_sentences("") == 0, "1 and 0")''', hint="Keep only pieces where s.strip() is not empty."),
dict(title="reading_time()", level=1, task=r'''Add `reading_time(text, wpm=200)` returning minutes rounded **up** (`math.ceil`); empty text is 0 minutes.''',
add=[("top", r'''import math


def reading_time(text, wpm=200):
    """Return estimated reading time in whole minutes."""
    return math.ceil(count_words(text) / wpm)''', r'''import math


def reading_time(text, wpm=200):
    """Return estimated reading time in whole minutes."""
    pass''')],
tests=r'''check(reading_time("word " * 450) == 3 and reading_time("") == 0 and reading_time("a b", wpm=1) == 2, "reading_time is wrong")''', hint="math.ceil(count_words(text) / wpm)"),
dict(title="slugify()", level=2, task=r'''Add `slugify(title)` for web addresses: lowercase, any run of characters that are not letters or digits becomes one `-`, no `-` at either end. `"Hello, World! 2026"` → `"hello-world-2026"`.''',
add=[("top", r'''def slugify(title):
    """Make a URL-friendly slug."""
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")''', r'''def slugify(title):
    """Make a URL-friendly slug."""
    pass''')],
tests=r'''check(slugify("Hello, World! 2026") == "hello-world-2026", "slugify")
check(slugify("  --Python  Tips--  ") == "python-tips", "no dashes at the ends")''', hint="re.sub(r\"[^a-z0-9]+\", \"-\", ...)"),
dict(title="truncate()", level=1, task=r'''Add `truncate(text, limit)`: return the text unchanged if it fits; otherwise cut it so that, with a final `…` added, it is at most `limit` characters (strip trailing spaces before the `…`).''',
add=[("top", r'''def truncate(text, limit):
    """Shorten text to at most limit characters, ending with … when cut."""
    if len(text) <= limit:
        return text
    return text[:limit - 1].rstrip() + "…"''', r'''def truncate(text, limit):
    """Shorten text to at most limit characters, ending with … when cut."""
    pass''')],
tests=r'''check(truncate("short", 10) == "short", "fits")
check(truncate("hello wonderful world", 12) == "hello wonde…" and len(truncate("hello wonderful world", 12)) <= 12, "cut")
check(truncate("hello world", 7) == "hello…", "strip the space before …")''', hint="text[:limit - 1].rstrip() + \"…\""),
dict(title="censor()", level=3, task=r'''Add `censor(text, banned)` replacing each whole word from the list `banned` (any case) with `*` of the same length. Use `re.sub` with `\b` word boundaries and `flags=re.IGNORECASE`.''',
add=[("top", r'''def censor(text, banned):
    """Replace banned whole words with asterisks."""
    for word in banned:
        text = re.sub(r"\b" + re.escape(word) + r"\b", "*" * len(word), text, flags=re.IGNORECASE)
    return text''', r'''def censor(text, banned):
    """Replace banned whole words with asterisks."""
    pass''')],
tests=r'''check(censor("Darn it, DARN. Darned!", ["darn"]) == "**** it, ****. Darned!", "whole words only, any case")''', hint="re.escape(word) protects special characters."),
dict(title="analyze()", level=2, task=r'''Add `analyze(text)` combining your tools into a dict with keys `"words"`, `"sentences"`, `"minutes"` and `"top"` (the 3 top words).''',
add=[("top", r'''def analyze(text):
    """Return a summary dict of the text."""
    return {
        "words": count_words(text),
        "sentences": count_sentences(text),
        "minutes": reading_time(text),
        "top": top_words(text, 3),
    }''', r'''def analyze(text):
    """Return a summary dict of the text."""
    pass''')],
tests=r'''r = analyze("The cat sat. The cat ran! The end?")
check(r == {"words": 8, "sentences": 3, "minutes": 1, "top": [("the", 3), ("cat", 2), ("end", 1)]}, "analyze result: %r" % (r,))''', hint="Call the functions you already wrote."),
dict(title="format_report()", level=2, task=r'''Finish TextKit with `format_report(text)` returning exactly these four lines (no trailing newline):

```text
Words: 8
Sentences: 3
Reading time: 1 min
Top words: the (3), cat (2), end (1)
```''',
add=[("top", r'''def format_report(text):
    """Return a printable report about the text."""
    r = analyze(text)
    top = ", ".join(f"{w} ({c})" for w, c in r["top"])
    return "\n".join([
        f"Words: {r['words']}",
        f"Sentences: {r['sentences']}",
        f"Reading time: {r['minutes']} min",
        f"Top words: {top}",
    ])''', r'''def format_report(text):
    """Return a printable report about the text."""
    pass''')],
tests=r'''exp = "Words: 8\nSentences: 3\nReading time: 1 min\nTop words: the (3), cat (2), end (1)"
check(format_report("The cat sat. The cat ran! The end?") == exp, "report text is wrong")''', hint="\"\\n\".join([...]) and a generator for the top words."),
]

MODULES.append(dict(
id="build-text-toolkit", title="Build: Text Toolkit", level="Projects",
blurb="Build a text-analysis library: cleaning words, frequencies, sentences, slugs, censoring and a final report.",
lessons=[
dict(title="Composing small functions", body=r'''
**Composition** means building bigger functions out of smaller ones. In TextKit, `word_frequencies` uses `clean_words`, `top_words` uses `word_frequencies`, and `analyze` uses almost everything.

```run
def clean(text):
    return [w.strip(".,!?").lower() for w in text.split()]

def frequencies(text):
    counts = {}
    for w in clean(text):
        counts[w] = counts.get(w, 0) + 1
    return counts

print(frequencies("The cat. The hat!"))
```

> pro: When a later function is wrong, fix the smallest function that causes it. Because the pieces are tested one by one, you always know which piece to trust.
'''),
dict(title="Regular expressions in one page", body=r'''
A **regular expression** (regex) is a pattern for matching text. Python's `re` module uses them.

| Pattern | Matches |
| `\d` | a digit |
| `\w` | a letter, digit or `_` |
| `\b` | a word boundary (the edge of a word) |
| `[.!?]` | one of these characters |
| `+` | one or more of the previous item |
| `[^a-z0-9]` | any character that is NOT a lowercase letter or digit |

```run
import re
print(re.findall(r"\d+", "Rooms 12 and 305"))
print(re.split(r"[.!?]+", "Hi. Bye! Ok?"))
print(re.sub(r"[^a-z0-9]+", "-", "hello, world!".lower()))
print(re.sub(r"\bcat\b", "dog", "cat catalog cat", flags=re.IGNORECASE))
```

> tip: Write regex patterns as **raw strings** (`r"..."`) so backslashes reach `re` unchanged.
'''),
],
exercises=build_chain(TEXT)))

# ====================================================================== 25. Bank system (classes)
ACC_H = r'''class Account:
    """A bank account with a balance and a transaction history."""'''
BANK_H = r'''class Bank:
    """Holds accounts and moves money between them."""'''
BANK = [
dict(title="Account basics", level=1, task=r'''This project builds **PyBank**. Create class `Account` with `__init__(self, number, owner, balance=0.0)` storing all three plus an empty list `history`.''',
add=[("class", "Account", ACC_H), ("method", "Account", r'''    def __init__(self, number, owner, balance=0.0):
        self.number = number
        self.owner = owner
        self.balance = balance
        self.history = []''', r'''    def __init__(self, number, owner, balance=0.0):
        pass''')],
tests=r'''a = Account(1001, "Ann", 50)
check((a.number, a.owner, a.balance, a.history) == (1001, "Ann", 50, []), "attributes")
check(Account(1, "Bo").balance == 0.0, "default balance")''', hint="Store each argument on self."),
dict(title="deposit()", level=1, task=r'''Add method `deposit(amount)`: raise `ValueError("amount must be positive")` for amounts ≤ 0; otherwise add to the balance and append `("deposit", amount)` to `history`.''',
add=[("method", "Account", r'''    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("amount must be positive")
        self.balance += amount
        self.history.append(("deposit", amount))''', r'''    def deposit(self, amount):
        pass''')],
tests=r'''a = Account(1, "Ann")
a.deposit(40); a.deposit(10)
check(a.balance == 50 and a.history == [("deposit", 40), ("deposit", 10)], "deposit")
check(raises(ValueError, a.deposit, 0), "0 must raise ValueError")''', hint="Validate first, then change state."),
dict(title="InsufficientFunds and withdraw()", level=2, task=r'''Create the exception class `InsufficientFunds(Exception)` (above `Account`, it is fine anywhere at top level) and add `withdraw(amount)`: same validation as deposit, raise `InsufficientFunds("balance too low")` if the amount is larger than the balance, otherwise subtract and record `("withdraw", amount)`.''',
add=[("top", r'''class InsufficientFunds(Exception):
    """Raised when an account does not have enough money."""''', r'''class InsufficientFunds(Exception):
    """Raised when an account does not have enough money."""'''),
     ("method", "Account", r'''    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("amount must be positive")
        if amount > self.balance:
            raise InsufficientFunds("balance too low")
        self.balance -= amount
        self.history.append(("withdraw", amount))''', r'''    def withdraw(self, amount):
        pass''')],
tests=r'''a = Account(1, "Ann", 100)
a.withdraw(30)
check(a.balance == 70 and a.history == [("withdraw", 30)], "withdraw")
check(raises(InsufficientFunds, a.withdraw, 500) and a.balance == 70, "too much must raise InsufficientFunds and change nothing")
check(issubclass(InsufficientFunds, Exception), "InsufficientFunds must subclass Exception")''', hint="Check both conditions before changing the balance."),
dict(title="__str__ and statement()", level=2, task=r'''Add `__str__` returning `"#1001 Ann: 70.00"` and `statement()` returning a list of lines like `"deposit +40.00"` / `"withdraw -30.00"` from the history.''',
add=[("method", "Account", r'''    def __str__(self):
        return f"#{self.number} {self.owner}: {self.balance:.2f}"''', r'''    def __str__(self):
        pass'''),
     ("method", "Account", r'''    def statement(self):
        lines = []
        for kind, amount in self.history:
            sign = "+" if kind == "deposit" else "-"
            lines.append(f"{kind} {sign}{amount:.2f}")
        return lines''', r'''    def statement(self):
        pass''')],
tests=r'''a = Account(1001, "Ann")
a.deposit(100); a.withdraw(30)
check(str(a) == "#1001 Ann: 70.00", "__str__")
check(a.statement() == ["deposit +100.00", "withdraw -30.00"], "statement")''', hint="f\"{amount:.2f}\""),
dict(title="Bank opens accounts", level=2, task=r'''Create class `Bank` with `__init__` (a dict `accounts` and `next_number = 1001`) and `open_account(owner, initial=0)` that creates an `Account` with the next number, deposits `initial` if it is positive, stores it and returns it.''',
add=[("class", "Bank", BANK_H), ("method", "Bank", r'''    def __init__(self):
        self.accounts = {}
        self.next_number = 1001''', r'''    def __init__(self):
        pass'''),
     ("method", "Bank", r'''    def open_account(self, owner, initial=0):
        account = Account(self.next_number, owner)
        if initial > 0:
            account.deposit(initial)
        self.accounts[account.number] = account
        self.next_number += 1
        return account''', r'''    def open_account(self, owner, initial=0):
        pass''')],
tests=r'''b = Bank()
a1, a2 = b.open_account("Ann", 50), b.open_account("Bo")
check((a1.number, a2.number) == (1001, 1002) and a1.balance == 50 and a1.history == [("deposit", 50)], "open_account")
check(b.accounts == {1001: a1, 1002: a2}, "accounts are stored by number")''', hint="Use self.next_number, then increase it."),
dict(title="get() with a helpful error", level=1, task=r'''Add `get(number)` returning the account, or raising `KeyError(f"no account {number}")`.''',
add=[("method", "Bank", r'''    def get(self, number):
        if number not in self.accounts:
            raise KeyError(f"no account {number}")
        return self.accounts[number]''', r'''    def get(self, number):
        pass''')],
tests=r'''b = Bank(); a = b.open_account("Ann")
check(b.get(1001) is a, "get existing")
check(raises(KeyError, b.get, 9999), "unknown number raises KeyError")''', hint="if number not in self.accounts: raise KeyError(...)"),
dict(title="Atomic transfer()", level=3, task=r'''Add `transfer(src, dst, amount)` (account numbers). It must be **atomic**: either both accounts change or neither does. Look both accounts up first, withdraw from the source (which may raise), then deposit into the destination.''',
add=[("method", "Bank", r'''    def transfer(self, src, dst, amount):
        source, target = self.get(src), self.get(dst)
        source.withdraw(amount)
        target.deposit(amount)''', r'''    def transfer(self, src, dst, amount):
        pass''')],
tests=r'''b = Bank(); a = b.open_account("Ann", 100); c = b.open_account("Bo")
b.transfer(1001, 1002, 40)
check(a.balance == 60 and c.balance == 40, "balances after transfer")
check(raises(InsufficientFunds, b.transfer, 1001, 1002, 500) and (a.balance, c.balance) == (60, 40), "failed transfer changes nothing")
check(raises(KeyError, b.transfer, 1001, 9999, 10) and a.balance == 60, "unknown destination changes nothing")''', hint="Look up BOTH accounts before withdrawing."),
dict(title="total() and richest()", level=2, task=r'''Add `total()` (sum of all balances) and `richest()` (the account with the largest balance, or `None` with no accounts).''',
add=[("method", "Bank", r'''    def total(self):
        return sum(a.balance for a in self.accounts.values())''', r'''    def total(self):
        pass'''),
     ("method", "Bank", r'''    def richest(self):
        if not self.accounts:
            return None
        return max(self.accounts.values(), key=lambda a: a.balance)''', r'''    def richest(self):
        pass''')],
tests=r'''b = Bank()
check(b.total() == 0 and b.richest() is None, "empty bank")
b.open_account("Ann", 30); bo = b.open_account("Bo", 80)
check(b.total() == 110 and b.richest() is bo, "total and richest")''', hint="max(..., key=lambda a: a.balance)"),
dict(title="report()", level=2, task=r'''Add `report()` returning a string with one line per account (`str(account)`), sorted by balance (largest first), then a last line `Total: 110.00`.''',
add=[("method", "Bank", r'''    def report(self):
        lines = [str(a) for a in sorted(self.accounts.values(), key=lambda a: a.balance, reverse=True)]
        lines.append(f"Total: {self.total():.2f}")
        return "\n".join(lines)''', r'''    def report(self):
        pass''')],
tests=r'''b = Bank(); b.open_account("Ann", 30); b.open_account("Bo", 80)
check(b.report() == "#1002 Bo: 80.00\n#1001 Ann: 30.00\nTotal: 110.00", "report text")''', hint="sorted(..., reverse=True), then join with newlines."),
dict(title="Save to JSON", level=3, task=r'''Add `to_json()` returning a JSON string of `{"next_number": ..., "accounts": [{"number", "owner", "balance", "history"}, ...]}`, and a `@classmethod from_json(cls, text)` that rebuilds an equal bank (history entries come back as lists; turn them into tuples).''',
add=[("top", r'''import json''', r'''import json'''),
     ("method", "Bank", r'''    def to_json(self):
        data = {
            "next_number": self.next_number,
            "accounts": [{"number": a.number, "owner": a.owner, "balance": a.balance, "history": a.history}
                         for a in self.accounts.values()],
        }
        return json.dumps(data)''', r'''    def to_json(self):
        pass'''),
     ("method", "Bank", r'''    @classmethod
    def from_json(cls, text):
        data = json.loads(text)
        bank = cls()
        bank.next_number = data["next_number"]
        for d in data["accounts"]:
            account = Account(d["number"], d["owner"], d["balance"])
            account.history = [tuple(h) for h in d["history"]]
            bank.accounts[account.number] = account
        return bank''', r'''    @classmethod
    def from_json(cls, text):
        pass''')],
tests=r'''b = Bank(); b.open_account("Ann", 30); b.open_account("Bo", 80); b.transfer(1002, 1001, 5)
c = Bank.from_json(b.to_json())
check(c.report() == b.report() and c.next_number == 1003, "round trip keeps accounts and numbering")
check(c.get(1001).history == [("deposit", 30), ("deposit", 5)], "history comes back as tuples")
check(c.open_account("Cy").number == 1003, "numbering continues")''', hint="json.loads gives lists: [tuple(h) for h in ...]"),
]

MODULES.append(dict(
id="build-bank", title="Build: Bank System", level="Projects",
blurb="Grow a class-based system: accounts, validation, custom exceptions, atomic transfers, reports and JSON persistence.",
lessons=[
dict(title="Modelling with classes", body=r'''
In PyBank, an `Account` owns its **state** (balance, history) and the **rules** for changing it (`deposit`, `withdraw`). A `Bank` coordinates many accounts. This split is called **separation of responsibilities**: each class has one clear job.

```run
class Account:
    def __init__(self, owner, balance=0):
        self.owner, self.balance = owner, balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("amount must be positive")
        self.balance += amount

a = Account("Ann")
a.deposit(25)
print(a.owner, a.balance)
```

In these steps the starter shows the whole class with the new method stubbed out, so you add methods *inside* the class.
'''),
dict(title="Invariants and atomic operations", body=r'''
An **invariant** is something that must always be true, such as "a balance is never negative" or "money is never created or lost in a transfer".

An operation is **atomic** if it either completes fully or changes nothing. The safe recipe:

1. look everything up and validate (this may raise errors);
2. only then change state.

```run
accounts = {"A": 100, "B": 0}

def transfer(src, dst, amount):
    if src not in accounts or dst not in accounts:
        raise KeyError("unknown account")
    if accounts[src] < amount:
        raise ValueError("insufficient funds")
    accounts[src] -= amount      # nothing above can fail any more
    accounts[dst] += amount

for args in [("A", "B", 30), ("A", "X", 10), ("A", "B", 500)]:
    try:
        transfer(*args)
    except (KeyError, ValueError) as e:
        print("refused:", e)
print(accounts)
```
'''),
],
exercises=build_chain(BANK)))

# ====================================================================== 26. Modules & imports (multi-file)
MODS = [
MF("Your first module", 1, r'''Programs grow into several files. Each `.py` file is a **module**. Fill in `mathlib.py` with `add`, `sub`, `mul` and `div`, then in `main.py` use `import mathlib` and print `mathlib.add(2, 3)` and `mathlib.mul(4, 5)`.

Switch between files with the **tabs** above the editor.''',
{"main.py": "# import your module and use it\n", "mathlib.py": '"""Basic arithmetic."""\n\n\ndef add(a, b):\n    pass\n\n\ndef sub(a, b):\n    pass\n\n\ndef mul(a, b):\n    pass\n\n\ndef div(a, b):\n    pass\n'},
{"main.py": "import mathlib\n\nprint(mathlib.add(2, 3))\nprint(mathlib.mul(4, 5))\n",
 "mathlib.py": '"""Basic arithmetic."""\n\n\ndef add(a, b):\n    return a + b\n\n\ndef sub(a, b):\n    return a - b\n\n\ndef mul(a, b):\n    return a * b\n\n\ndef div(a, b):\n    return a / b\n'},
r'''import mathlib
check(mathlib.add(2, 3) == 5 and mathlib.sub(5, 7) == -2 and mathlib.mul(4, 5) == 20 and mathlib.div(9, 2) == 4.5, "mathlib functions")
check(LINES == ["5", "20"], "main.py should print 5 and 20")
check("import mathlib" in FILES["main.py"], "main.py should use import mathlib")''', "In main.py: import mathlib, then mathlib.add(2, 3)."),
MF("from … import …", 1, r'''Rewrite `main.py` to use `from mathlib import add, mul` so you can call `add(...)` and `mul(...)` directly. Print `add(10, 5)` and `mul(3, 3)`.''',
{"main.py": "import mathlib\n\nprint(mathlib.add(10, 5))\nprint(mathlib.mul(3, 3))\n", "mathlib.py": "def add(a, b):\n    return a + b\n\n\ndef mul(a, b):\n    return a * b\n"},
{"main.py": "from mathlib import add, mul\n\nprint(add(10, 5))\nprint(mul(3, 3))\n", "mathlib.py": "def add(a, b):\n    return a + b\n\n\ndef mul(a, b):\n    return a * b\n"},
r'''check(LINES == ["15", "9"], "print 15 and 9")
check("from mathlib import add, mul" in FILES["main.py"] and "mathlib." not in FILES["main.py"], "use from mathlib import add, mul and call the names directly")''', "from mathlib import add, mul"),
MF("Import with an alias", 1, r'''Create `geometry.py` with `circle_area(r)` (use `math.pi`) and `rectangle_area(w, h)`. In `main.py` import it as `geo` (`import geometry as geo`) and print `round(geo.circle_area(2), 2)` and `geo.rectangle_area(3, 4)`.''',
{"main.py": "# import geometry as geo\n", "geometry.py": "import math\n\n\ndef circle_area(r):\n    pass\n\n\ndef rectangle_area(w, h):\n    pass\n"},
{"main.py": "import geometry as geo\n\nprint(round(geo.circle_area(2), 2))\nprint(geo.rectangle_area(3, 4))\n", "geometry.py": "import math\n\n\ndef circle_area(r):\n    return math.pi * r ** 2\n\n\ndef rectangle_area(w, h):\n    return w * h\n"},
r'''check(LINES == ["12.57", "12"], "print 12.57 and 12")
check("import geometry as geo" in FILES["main.py"], "use import geometry as geo")''', "import geometry as geo"),
MF("A settings module", 2, r'''Put shared constants in `config.py`: `VAT_RATE = 0.24` and `CURRENCY = "€"`. In `pricing.py`, `import config` and write `with_vat(price)` (rounded to 2 decimals) and `label(price)` → `"12.40 €"` (price **with** VAT, 2 decimals, then the currency). `main.py` prints `label(10)`.''',
{"main.py": "from pricing import label\n\nprint(label(10))\n", "config.py": "# constants go here\n", "pricing.py": "import config\n\n\ndef with_vat(price):\n    pass\n\n\ndef label(price):\n    pass\n"},
{"main.py": "from pricing import label\n\nprint(label(10))\n", "config.py": 'VAT_RATE = 0.24\nCURRENCY = "€"\n', "pricing.py": 'import config\n\n\ndef with_vat(price):\n    return round(price * (1 + config.VAT_RATE), 2)\n\n\ndef label(price):\n    return f"{with_vat(price):.2f} {config.CURRENCY}"\n'},
r'''import pricing, config
check(config.VAT_RATE == 0.24 and config.CURRENCY == "€", "config constants")
check(pricing.with_vat(100) == 124.0 and pricing.label(10) == "12.40 €", "pricing functions")
check(OUTPUT.strip() == "12.40 €", "main prints 12.40 €")
config.VAT_RATE = 0.1
check(pricing.with_vat(100) == 110.0, "read config.VAT_RATE when called (use config.VAT_RATE, not a copied value)")''', "Write config.VAT_RATE inside the function."),
MF("The __name__ guard", 2, r'''`greetings.py` prints a demo whenever it is imported, which spams `main.py`'s output. Move the demo under `if __name__ == "__main__":` so it only runs when `greetings.py` is run directly. `main.py` should print just `Hello, Ann!`.''',
{"main.py": 'from greetings import greet\n\nprint(greet("Ann"))\n', "greetings.py": 'def greet(name):\n    return f"Hello, {name}!"\n\n\nprint("demo:", greet("test"))\n'},
{"main.py": 'from greetings import greet\n\nprint(greet("Ann"))\n', "greetings.py": 'def greet(name):\n    return f"Hello, {name}!"\n\n\nif __name__ == "__main__":\n    print("demo:", greet("test"))\n'},
r'''check(OUTPUT.strip() == "Hello, Ann!", "main.py output should be only Hello, Ann!")
check("__name__" in FILES["greetings.py"] and "demo" in FILES["greetings.py"], "keep the demo, but guard it")''', 'if __name__ == "__main__":'),
MF("Public names and __all__", 2, r'''In `units.py`, define a private helper `_round2(x)` (leading underscore = internal) and public `km_to_miles(km)` and `miles_to_km(mi)` that use it. Add `__all__ = ["km_to_miles", "miles_to_km"]`. `main.py` uses `from units import *` and prints `km_to_miles(10)` (6.21).''',
{"main.py": "from units import *\n\nprint(km_to_miles(10))\n", "units.py": "# 1 mile = 1.609344 km\n"},
{"main.py": "from units import *\n\nprint(km_to_miles(10))\n", "units.py": '# 1 mile = 1.609344 km\n__all__ = ["km_to_miles", "miles_to_km"]\n\n\ndef _round2(x):\n    return round(x, 2)\n\n\ndef km_to_miles(km):\n    return _round2(km / 1.609344)\n\n\ndef miles_to_km(mi):\n    return _round2(mi * 1.609344)\n'},
r'''import units
check(OUTPUT.strip() == "6.21", "main prints 6.21")
check(units.miles_to_km(1) == 1.61 and units._round2(1.234) == 1.23, "units functions")
check(units.__all__ == ["km_to_miles", "miles_to_km"], "__all__ lists the public names")
check("_round2" not in globals() and "miles_to_km" in globals(), "from units import * must not import _round2")''', "__all__ = [\"km_to_miles\", \"miles_to_km\"]"),
MF("Your first package", 2, r'''A **package** is a folder of modules with an `__init__.py` file. Create `shapes/__init__.py` (it can be empty), `shapes/circle.py` with `area(r)` and `shapes/square.py` with `area(side)`. In `main.py`, `import shapes.circle` and `import shapes.square`, then print `round(shapes.circle.area(1), 2)` and `shapes.square.area(3)`.

Use **+ File** to create files; type a name like `shapes/circle.py`.''',
{"main.py": "# import shapes.circle and shapes.square\n"},
{"main.py": "import shapes.circle\nimport shapes.square\n\nprint(round(shapes.circle.area(1), 2))\nprint(shapes.square.area(3))\n", "shapes/__init__.py": '"""Shape formulas."""\n', "shapes/circle.py": "import math\n\n\ndef area(r):\n    return math.pi * r ** 2\n", "shapes/square.py": "def area(side):\n    return side ** 2\n"},
r'''import shapes.circle, shapes.square
check("shapes/__init__.py" in FILES, "create shapes/__init__.py")
check(round(shapes.circle.area(2), 2) == 12.57 and shapes.square.area(4) == 16, "area functions")
check(LINES == ["3.14", "9"], "main prints 3.14 and 9")''', "Folder names go in the file name: shapes/circle.py"),
MF("Re-export with relative imports", 3, r'''Make the package easier to use. In `shapes/__init__.py`, use **relative imports** to re-export: `from .circle import area as circle_area` and `from .square import area as square_area`. Then `main.py` only needs `import shapes` and can call `shapes.circle_area(1)`.''',
{"main.py": "import shapes\n\nprint(round(shapes.circle_area(1), 2))\nprint(shapes.square_area(3))\n", "shapes/__init__.py": "# re-export the functions here\n", "shapes/circle.py": "import math\n\n\ndef area(r):\n    return math.pi * r ** 2\n", "shapes/square.py": "def area(side):\n    return side ** 2\n"},
{"main.py": "import shapes\n\nprint(round(shapes.circle_area(1), 2))\nprint(shapes.square_area(3))\n", "shapes/__init__.py": '"""Shape formulas."""\nfrom .circle import area as circle_area\nfrom .square import area as square_area\n', "shapes/circle.py": "import math\n\n\ndef area(r):\n    return math.pi * r ** 2\n", "shapes/square.py": "def area(side):\n    return side ** 2\n"},
r'''import shapes
check(LINES == ["3.14", "9"], "main prints 3.14 and 9")
check("from .circle import" in FILES["shapes/__init__.py"], "use a relative import: from .circle import ...")''', "The dot means 'from this package'."),
MF("Fix the circular import", 3, r'''`orders.py` imports `customers`, and `customers.py` imports `orders`: a **circular import**, so `main.py` crashes. Both only need `format_money`. Move `format_money` into a new module `money.py`, import it from there in both files, and remove the imports between `orders` and `customers`.''',
{"main.py": "from orders import order_line\nfrom customers import customer_line\n\nprint(order_line(\"Tea\", 2.5))\nprint(customer_line(\"Ann\", 12))\n",
 "orders.py": "from customers import format_money\n\n\ndef order_line(item, price):\n    return f\"{item}: {format_money(price)}\"\n",
 "customers.py": "from orders import order_line\n\n\ndef format_money(x):\n    return f\"{x:.2f} €\"\n\n\ndef customer_line(name, balance):\n    return f\"{name} owes {format_money(balance)}\"\n"},
{"main.py": "from orders import order_line\nfrom customers import customer_line\n\nprint(order_line(\"Tea\", 2.5))\nprint(customer_line(\"Ann\", 12))\n",
 "money.py": "def format_money(x):\n    return f\"{x:.2f} €\"\n",
 "orders.py": "from money import format_money\n\n\ndef order_line(item, price):\n    return f\"{item}: {format_money(price)}\"\n",
 "customers.py": "from money import format_money\n\n\ndef customer_line(name, balance):\n    return f\"{name} owes {format_money(balance)}\"\n"},
r'''check(LINES == ["Tea: 2.50 €", "Ann owes 12.00 €"], "main output")
check("money.py" in FILES and "import" not in FILES["money.py"], "create money.py with format_money")
check("customers" not in FILES["orders.py"] and "orders" not in FILES["customers.py"], "orders and customers must not import each other")''', "Shared helpers belong in a module that imports neither side."),
MF("Modules are shared objects", 2, r'''A module is loaded **once**; every importer gets the same object. Write `counter.py` with a module variable `count = 0` and `increment()` that adds 1 (use `global count`) and returns it. In `main.py`, call `counter.increment()` twice through `import counter` and once through `from counter import increment`, then print `counter.count` (3).''',
{"main.py": "import counter\nfrom counter import increment\n\n# call increment three times, then print counter.count\n", "counter.py": "count = 0\n\n\ndef increment():\n    pass\n"},
{"main.py": "import counter\nfrom counter import increment\n\ncounter.increment()\ncounter.increment()\nincrement()\nprint(counter.count)\n", "counter.py": "count = 0\n\n\ndef increment():\n    global count\n    count += 1\n    return count\n"},
r'''check(OUTPUT.strip() == "3", "print 3")
import counter
check(counter.count == 3, "both import styles share one module")''', "global count; count += 1"),
MF("Tests in their own file", 2, r'''Professional projects keep tests in separate files. Write `test_mathlib.py` with a `unittest.TestCase` called `TestMathlib` containing **at least three** tests for `mathlib.add`, `mathlib.div` and that `div(1, 0)` raises `ZeroDivisionError`. `main.py` runs them.''',
{"main.py": "import unittest\nimport test_mathlib\n\nsuite = unittest.defaultTestLoader.loadTestsFromModule(test_mathlib)\nresult = unittest.TextTestRunner(verbosity=1).run(suite)\nprint(\"OK\" if result.wasSuccessful() else \"FAILED\")\n", "mathlib.py": "def add(a, b):\n    return a + b\n\n\ndef div(a, b):\n    return a / b\n", "test_mathlib.py": "import unittest\n\nimport mathlib\n"},
{"main.py": "import unittest\nimport test_mathlib\n\nsuite = unittest.defaultTestLoader.loadTestsFromModule(test_mathlib)\nresult = unittest.TextTestRunner(verbosity=1).run(suite)\nprint(\"OK\" if result.wasSuccessful() else \"FAILED\")\n", "mathlib.py": "def add(a, b):\n    return a + b\n\n\ndef div(a, b):\n    return a / b\n",
 "test_mathlib.py": "import unittest\n\nimport mathlib\n\n\nclass TestMathlib(unittest.TestCase):\n    def test_add(self):\n        self.assertEqual(mathlib.add(2, 3), 5)\n\n    def test_div(self):\n        self.assertEqual(mathlib.div(9, 2), 4.5)\n\n    def test_div_zero(self):\n        with self.assertRaises(ZeroDivisionError):\n            mathlib.div(1, 0)\n"},
r'''import unittest as _u, io as _io, test_mathlib, mathlib
r = _u.TextTestRunner(stream=_io.StringIO()).run(_u.defaultTestLoader.loadTestsFromTestCase(test_mathlib.TestMathlib))
check(r.testsRun >= 3 and r.wasSuccessful(), "need at least 3 passing tests in TestMathlib")
_orig = mathlib.div
mathlib.div = lambda a, b: 0
bad = _u.TextTestRunner(stream=_io.StringIO()).run(_u.defaultTestLoader.loadTestsFromTestCase(test_mathlib.TestMathlib))
mathlib.div = _orig
check(not bad.wasSuccessful(), "your tests should fail for a broken div")
check(OUTPUT.strip().endswith("OK"), "main.py should report OK")''', "self.assertRaises(ZeroDivisionError) as a context manager"),
MF("A calculator package with a CLI", 3, r'''Combine everything: build a package `calc` with `calc/operations.py` (`add`, `sub`, `mul`, `div` raising `ZeroDivisionError("cannot divide by zero")`), `calc/parser.py` with `evaluate(text)` that splits `"a op b"` and calls the right operation (use a dict and relative imports: `from .operations import add, sub, mul, div`), and `calc/__init__.py` re-exporting `evaluate`. `main.py` reads lines with `input()` until `quit` and prints `evaluate(line)` or `error: <message>` for `ValueError`/`ZeroDivisionError`.''',
{"main.py": "from calc import evaluate\n\n# read lines until quit\n", "calc/__init__.py": "", "calc/operations.py": "", "calc/parser.py": ""},
{"main.py": 'from calc import evaluate\n\nwhile True:\n    line = input("> ")\n    if line.strip() == "quit":\n        break\n    try:\n        print(evaluate(line))\n    except (ValueError, ZeroDivisionError) as e:\n        print(f"error: {e}")\n',
 "calc/__init__.py": "from .parser import evaluate\n",
 "calc/operations.py": 'def add(a, b):\n    return a + b\n\n\ndef sub(a, b):\n    return a - b\n\n\ndef mul(a, b):\n    return a * b\n\n\ndef div(a, b):\n    if b == 0:\n        raise ZeroDivisionError("cannot divide by zero")\n    return a / b\n',
 "calc/parser.py": 'from .operations import add, sub, mul, div\n\nOPS = {"+": add, "-": sub, "*": mul, "/": div}\n\n\ndef evaluate(text):\n    a, op, b = text.split()\n    if op not in OPS:\n        raise ValueError(f"unknown operator: {op}")\n    return OPS[op](float(a), float(b))\n'},
r'''import calc
check(calc.evaluate("6 * 7") == 42 and calc.evaluate("10 / 4") == 2.5, "calc.evaluate")
check(raises(ValueError, calc.evaluate, "1 % 2"), "unknown operator raises ValueError")
out = run_with("2 + 3\n1 / 0\nquit")
check("5.0" in out and "error: cannot divide by zero" in out, "the CLI prints results and errors")
check("from ." in FILES["calc/parser.py"], "use a relative import inside the package")''', "Write calc/operations.py first, then calc/parser.py, then calc/__init__.py.", stdin="2 + 3\n1 / 0\nquit"),
]

MODULES.append(dict(
id="modules-imports", title="Modules, Imports & Packages", level="Projects",
blurb="Split programs into files: import styles, aliases, the __name__ guard, __all__, packages, relative imports and circular imports.",
lessons=[
dict(title="Every file is a module", body=r'''
When a program grows, you split it into several files. Each `.py` file is a **module**, and its name (without `.py`) is what you import. Python looks for modules on the **module search path** (`sys.path`), which starts with the folder of the program being run.

The code box below has **tabs**, one per file. `main.py` is the **entry point**: the file that runs.

```files
# --- main.py ---
import mathlib                     # the whole module: mathlib.add(...)
from mathlib import mul            # one name: mul(...)
import mathlib as ml               # an alias: ml.add(...)

print(mathlib.add(2, 3), mul(4, 5), ml.add(1, 1))
print(mathlib.__name__, mathlib.PI)
# --- mathlib.py ---
"""A tiny maths library."""
PI = 3.14159


def add(a, b):
    return a + b


def mul(a, b):
    return a * b
```

> def: An **import** runs the module's file once, creates a module object, and binds a name to it. Later imports reuse the same object (it is cached in `sys.modules`).

> pro: Put imports at the top of each file, one per line, grouped as: standard library, third-party packages, your own modules.
'''),
dict(title="__name__ and the entry point", body=r'''
Every module has a variable `__name__`. It is `"__main__"` in the file being run, and the module's own name in imported files. Code under `if __name__ == "__main__":` therefore runs only when the file is run directly, not when it's imported. That makes a module both **importable** and **runnable**.

```files
# --- main.py ---
import tools
print("main sees:", tools.double(21))
# --- tools.py ---
def double(x):
    return x * 2


print("tools.__name__ is", __name__)

if __name__ == "__main__":
    print("this demo only runs when tools.py is the program")
```
'''),
dict(title="Packages and relative imports", body=r'''
A **package** is a folder of modules containing an `__init__.py` file (it can be empty). Inside a package, modules import each other with **relative imports**: `from .circle import area` means "from the module `circle` in *this* package".

```files
# --- main.py ---
import shapes                       # runs shapes/__init__.py
print(round(shapes.circle_area(1), 2), shapes.square_area(3))
# --- shapes/__init__.py ---
"""Public API of the shapes package."""
from .circle import area as circle_area
from .square import area as square_area
# --- shapes/circle.py ---
import math


def area(r):
    return math.pi * r ** 2
# --- shapes/square.py ---
def area(side):
    return side ** 2
```

> warn: A **circular import** happens when module A imports B and B imports A. Python may give you a half-built module and raise `ImportError`. The fix is design: move what both need into a third module that imports neither.

> tip: Use **+ File** above the editor to add files. Type a folder path in the name (like `shapes/circle.py`) to create a package module.
'''),
],
exercises=MODS))

# ====================================================================== 27. Grades app (multi-file chain)
GRADES = [
dict(title="models.py: the Student class", level=2, task=r'''This project builds **GradeBook**, a multi-file app. Start in `models.py`: the `Student` dataclass has `name` and `grades`. Add a read-only property `average` (rounded to 2 decimals, `0.0` with no grades). `main.py` already uses it.''',
files={"models.py": (r'''from dataclasses import dataclass, field


@dataclass
class Student:
    """A student and their grades (0-5)."""
    name: str
    grades: list[int] = field(default_factory=list)

    @property
    def average(self) -> float:
        return round(sum(self.grades) / len(self.grades), 2) if self.grades else 0.0''', r'''from dataclasses import dataclass, field


@dataclass
class Student:
    """A student and their grades (0-5)."""
    name: str
    grades: list[int] = field(default_factory=list)

    # add a read-only property `average` here'''),
       "main.py": (r'''from models import Student

ann = Student("Ann", [5, 4, 5])
print(ann.name, ann.average)''', r'''from models import Student

ann = Student("Ann", [5, 4, 5])
print(ann.name, ann.average)''')},
tests=r'''import models
check(models.Student("Ann", [5, 4]).average == 4.5 and models.Student("Bo").average == 0.0, "average")
check(isinstance(models.Student.__dict__.get("average"), property), "average should be a @property")
check(OUTPUT.strip() == "Ann 4.67", "main prints Ann 4.67")''', hint="@property def average(self): ..."),
dict(title="stats.py: class statistics", level=2, task=r'''Create `stats.py` that imports `Student` from `models` and defines `class_average(students)` (mean of the students' averages, 2 decimals, `0.0` if empty) and `top_student(students)` (highest average or `None`).''',
files={"stats.py": (r'''from models import Student


def class_average(students: list[Student]) -> float:
    if not students:
        return 0.0
    return round(sum(s.average for s in students) / len(students), 2)


def top_student(students: list[Student]) -> Student | None:
    return max(students, key=lambda s: s.average, default=None)''', r'''from models import Student


def class_average(students: list[Student]) -> float:
    pass


def top_student(students: list[Student]) -> Student | None:
    pass''')},
tests=r'''import stats
from models import Student
s = [Student("Ann", [5, 4, 5]), Student("Bo", [3, 3])]
check(stats.class_average(s) == 3.83 and stats.class_average([]) == 0.0, "class_average")
check(stats.top_student(s).name == "Ann" and stats.top_student([]) is None, "top_student")''', hint="max(..., key=..., default=None)"),
dict(title="stats.py: letter grades", level=1, task=r'''Append `letter_grade(avg)` to `stats.py`: ≥4.5 `"A"`, ≥3.5 `"B"`, ≥2.5 `"C"`, ≥1.5 `"D"`, otherwise `"F"`.''',
files={"stats.py": (r'''def letter_grade(avg: float) -> str:
    for limit, letter in ((4.5, "A"), (3.5, "B"), (2.5, "C"), (1.5, "D")):
        if avg >= limit:
            return letter
    return "F"''', r'''def letter_grade(avg: float) -> str:
    pass''')},
tests=r'''import stats
check([stats.letter_grade(x) for x in (5, 4.5, 4.0, 3.0, 2.0, 0.5)] == ["A", "A", "B", "C", "D", "F"], "letter_grade")''', hint="Check limits from the highest down."),
dict(title="storage.py: save and load", level=2, task=r'''Create `storage.py` with `to_json(students)` (a JSON list of `{"name", "grades"}` objects) and `from_json(text)` returning a list of `Student` objects.''',
files={"storage.py": (r'''import json

from models import Student


def to_json(students: list[Student]) -> str:
    return json.dumps([{"name": s.name, "grades": s.grades} for s in students])


def from_json(text: str) -> list[Student]:
    return [Student(d["name"], d["grades"]) for d in json.loads(text)]''', r'''import json

from models import Student


def to_json(students: list[Student]) -> str:
    pass


def from_json(text: str) -> list[Student]:
    pass''')},
tests=r'''import storage
from models import Student
s = [Student("Ann", [5, 4]), Student("Bo", [])]
check(storage.from_json(storage.to_json(s)) == s, "round trip")
check(storage.to_json([Student("Cy", [3])]) == '[{"name": "Cy", "grades": [3]}]', "JSON format")''', hint="json.dumps a list of dicts."),
dict(title="report.py: the report", level=2, task=r'''Create `report.py` that imports from `stats` and defines `format_report(students)` returning lines sorted by average (best first), then the class average and the top student:

```text
Name       Avg  Grade
Ann       4.67  A
Bo        3.00  C
Class average: 3.83
Top student: Ann
```

Row format: `f"{name:<8}{avg:>6.2f}  {letter}"`; header: `f"{'Name':<8}{'Avg':>6}  Grade"`.''',
files={"report.py": (r'''from stats import class_average, letter_grade, top_student


def format_report(students) -> str:
    lines = [f"{'Name':<8}{'Avg':>6}  Grade"]
    for s in sorted(students, key=lambda s: s.average, reverse=True):
        lines.append(f"{s.name:<8}{s.average:>6.2f}  {letter_grade(s.average)}")
    lines.append(f"Class average: {class_average(students):.2f}")
    best = top_student(students)
    lines.append(f"Top student: {best.name if best else '-'}")
    return "\n".join(lines)''', r'''from stats import class_average, letter_grade, top_student


def format_report(students) -> str:
    pass''')},
tests=r'''import report
from models import Student
exp = "Name       Avg  Grade\nAnn       4.67  A\nBo        3.00  C\nClass average: 3.83\nTop student: Ann"
check(report.format_report([Student("Bo", [3, 3]), Student("Ann", [5, 4, 5])]) == exp, "report text")''', hint="Build a list of lines, then join them."),
dict(title="main.py: the command loop", level=3, task=r'''Replace `main.py` with the app. `handle(command, students)` understands `add <name> <grades…>` (reply `added <name>`, or `error: grades must be whole numbers`), `report`, `save` (prints the JSON) and anything else → `error: unknown command`. `main()` reads commands with `input("> ")` until `quit`. Guard it with `if __name__ == "__main__":`.''',
replace={"main.py": (r'''from models import Student
from report import format_report
from storage import to_json


def handle(command, students):
    """Run one command and return the text to show."""
    parts = command.split()
    if not parts:
        return ""
    if parts[0] == "add" and len(parts) >= 2:
        try:
            grades = [int(g) for g in parts[2:]]
        except ValueError:
            return "error: grades must be whole numbers"
        students.append(Student(parts[1], grades))
        return f"added {parts[1]}"
    if parts[0] == "report":
        return format_report(students)
    if parts[0] == "save":
        return to_json(students)
    return "error: unknown command"


def main():
    students = []
    while True:
        command = input("> ").strip()
        if command == "quit":
            break
        print(handle(command, students))


if __name__ == "__main__":
    main()''', r'''from models import Student
from report import format_report
from storage import to_json


def handle(command, students):
    """Run one command and return the text to show."""
    pass


def main():
    pass


if __name__ == "__main__":
    main()''')},
stdin="add Ann 5 4 5\nadd Bo 3 3\nreport\nquit",
tests=r'''s = []
check(handle("add Ann 5 4", s) == "added Ann" and s[0].grades == [5, 4], "add")
check(handle("add Bo x", s) == "error: grades must be whole numbers" and handle("dance", s) == "error: unknown command", "errors")
out = run_with("add Ann 5 4 5\nadd Bo 3 3\nreport\nsave\nquit")
check("Top student: Ann" in out and '"name": "Bo"' in out, "the app prints the report and the saved JSON")''', hint="Return strings from handle(); print them in main()."),
dict(title="Refactor into a package", level=3, task=r'''Turn the modules into a **package** called `gradebook`: create `gradebook/models.py`, `gradebook/stats.py`, `gradebook/storage.py` and `gradebook/report.py` (copy the code across, changing imports between them to **relative** ones such as `from .models import Student`), plus `gradebook/__init__.py` re-exporting `Student`, `format_report`, `to_json` and `from_json`. Delete the old top-level module files with the **×** on their tabs, and make `main.py` import from `gradebook`.''',
files={"gradebook/__init__.py": (r'''"""GradeBook: student grades, statistics and reports."""
from .models import Student
from .report import format_report
from .storage import from_json, to_json''', r'''"""GradeBook: student grades, statistics and reports."""''')},
replace={},
remove=["models.py", "stats.py", "storage.py", "report.py"],
stdin="add Ann 5 4 5\nadd Bo 3 3\nreport\nquit",
tests=r'''import gradebook
check(sorted(f for f in FILES if f.endswith(".py")) == ["gradebook/__init__.py", "gradebook/models.py", "gradebook/report.py", "gradebook/stats.py", "gradebook/storage.py", "main.py"], "files should be main.py plus the gradebook package only (delete the old top-level modules)")
check(all("from ." in FILES[f] for f in ("gradebook/stats.py", "gradebook/storage.py", "gradebook/report.py")), "use relative imports inside the package")
check(gradebook.Student("A", [4]).average == 4 and callable(gradebook.format_report) and callable(gradebook.from_json), "gradebook re-exports the API")
check("from gradebook import" in FILES["main.py"], "main.py imports from gradebook")
check("Top student: Ann" in run_with("add Ann 5 4 5\nreport\nquit"), "the app still works")''', hint="Create each file with + File, paste the code, then fix the imports."),
]


def _package_solution(chain):
    """The last step's solution is the package version of the previous step's files."""
    last = chain[-1]
    prev = dict(chain[-2]["solution"])
    sol = {"main.py": prev["main.py"].replace("from models import Student\nfrom report import format_report\nfrom storage import to_json",
                                              "from gradebook import Student, format_report, to_json")}
    sol["gradebook/__init__.py"] = last["solution"]["gradebook/__init__.py"]
    for name in ("models", "stats", "storage", "report"):
        code = prev[name + ".py"]
        for other in ("models", "stats", "storage", "report"):
            code = code.replace("from %s import" % other, "from .%s import" % other)
        sol["gradebook/%s.py" % name] = code
    last["solution"] = sol
    return chain


MODULES.append(dict(
id="build-gradebook", title="Build: GradeBook App (multi-file)", level="Projects",
blurb="A complete multi-file application: models, statistics, storage, report and a command loop, finally refactored into a package.",
lessons=[
dict(title="Planning a multi-file app", body=r'''
Before writing code, decide **which module owns what**. A common layout separates the data model, the logic, storage and the user interface, so each file has one reason to change.

```text
main.py      user interface: reads commands, prints results
report.py    turns data into text          -> uses stats
storage.py   saves and loads JSON          -> uses models
stats.py     calculations                  -> uses models
models.py    the Student data class        -> uses nothing of ours
```

Arrows point one way, **down** towards `models.py`. Because no module imports "upwards", there are no circular imports.

> pro: This is the same idea as layered architecture in big systems: the user interface depends on the logic, the logic depends on the data model, never the reverse.
'''),
dict(title="From modules to a package", body=r'''
When several modules belong together, put them in a **package** and give it a small public **API** (the names other code should use) in `__init__.py`.

```files
# --- main.py ---
from gradebook import Student, format_report

print(format_report([Student("Ann", [5, 4]), Student("Bo", [3])]))
# --- gradebook/__init__.py ---
from .models import Student
from .report import format_report
# --- gradebook/models.py ---
from dataclasses import dataclass, field


@dataclass
class Student:
    name: str
    grades: list[int] = field(default_factory=list)

    @property
    def average(self) -> float:
        return round(sum(self.grades) / len(self.grades), 2) if self.grades else 0.0
# --- gradebook/report.py ---
def format_report(students) -> str:
    return "\n".join(f"{s.name}: {s.average}" for s in students)
```

Code outside the package only imports from `gradebook`, so you can reorganise the files inside later without breaking it.
'''),
],
exercises=_package_solution(build_files_chain(GRADES))))
