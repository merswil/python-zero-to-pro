MODULES = []

MODULES.append(dict(
id="getting-started", title="Getting Started", level="Beginner",
blurb="What Python is, how code runs, print(), comments, and reading error messages.",
lessons=[
dict(title="What is Python?", body=r'''
**Python** is a *high-level programming language*: you write instructions in something close to English, and a program called the **interpreter** (a program that reads your code line by line and executes it immediately) turns them into actions the computer performs.

Python is used for web backends (Django, FastAPI), data science (pandas, NumPy), machine learning (PyTorch), automation scripts, and teaching. It is popular because its code is short and readable.

> def: **Source code** is the text you write. A **program** or **script** is a file of source code, usually ending in `.py`. **Running** or **executing** a program means asking the interpreter to perform it.

The editors on this site run *real* Python (CPython 3.12 compiled to WebAssembly by the **Pyodide** project), directly in your browser. Nothing is sent to a server.

```run
print("Hello, world!")
print("Python runs right here in your browser.")
```

Press **Run** (or `Ctrl+Enter`) on the box above. Then change the text and run it again.

> tip: Every code box on this site is editable. Break things on purpose: the error messages teach you a lot.
'''),
dict(title="print() and the order of execution", body=r'''
`print()` is a **built-in function** (a ready-made tool that ships with Python). You *call* it by writing its name followed by parentheses, with the things to show inside. Those things are called **arguments**.

```run
print("one")
print("two", "three")        # several arguments are separated by a space
print("a", "b", sep="-")      # sep= changes the separator
print("no newline", end="")   # end= changes what is printed at the end
print(" ...continued")
print()                       # an empty print() prints a blank line
print(7 * 6)
```

Python runs statements **top to bottom**, one after another. A **statement** is one complete instruction, normally one line.

> def: A **keyword argument** is an argument passed with a name, like `sep="-"`. Positional arguments are matched by position instead.
'''),
dict(title="Comments and style (PEP 8)", body=r'''
A **comment** starts with `#`. Python ignores everything after it on that line. Comments explain *why* the code does something, not *what* it does (the code already says what).

```run
# Calculate the total price including 24% VAT (value-added tax)
price = 100
total = price * 1.24  # Finnish general VAT rate
print(total)
```

> pro: Professional Python follows **PEP 8**, the official style guide (PEP = *Python Enhancement Proposal*, a design document). Key rules: 4 spaces per indentation level, lines up to 79–99 characters, `snake_case` names for variables and functions, `PascalCase` for classes, `UPPER_CASE` for constants, and one space around `=` and operators.

Tools such as **Black** (automatic formatter) and **Ruff** (linter = a tool that flags style problems and likely bugs) enforce PEP 8 automatically in real projects.

```run
import this   # "The Zen of Python": the philosophy behind the language
```
'''),
dict(title="Reading error messages", body=r'''
When Python cannot run your code it raises an **exception** (an error object) and prints a **traceback**: a report showing *where* the problem happened and *what* kind of problem it was. Always read the **last line first**.

```run
print("before the error")
print(undefined_name)
print("this line never runs")
```

Common beginner errors:

| Error | Meaning |
| `SyntaxError` | The code is not valid Python (missing quote, bracket, or colon). |
| `NameError` | You used a name that has not been defined (often a typo). |
| `TypeError` | An operation got a value of the wrong type, e.g. `"3" + 4`. |
| `IndentationError` | The spaces at the start of a line are wrong. |

> warn: Python is **case-sensitive**: `print`, `Print` and `PRINT` are three different names. Only `print` exists.
'''),
],
exercises=[
dict(title="Hello, Python", level=1,
task=r'''Print exactly `Hello, Python!`''',
starter=r'''# Write your code below
''',
tests=r'''check(OUTPUT.strip() == "Hello, Python!", "Output should be exactly: Hello, Python!")''',
solution=r'''print("Hello, Python!")''',
hint="Text goes inside quotes inside print()."),
dict(title="Three lines", level=1,
task=r'''Print the three lines `Red`, `Green`, `Blue`, each on its own line, using three `print()` calls.''',
starter=r'''''',
tests=r'''check(LINES == ["Red", "Green", "Blue"], "Expected three lines: Red, Green, Blue")''',
solution=r'''print("Red")
print("Green")
print("Blue")''',
hint="One print() per line."),
dict(title="Custom separator", level=1,
task=r'''Using **one** `print()` call with the arguments `"2026"`, `"12"`, `"08"`, print `2026-12-08`.''',
starter=r'''print("2026", "12", "08")''',
tests=r'''check(OUTPUT.strip() == "2026-12-08", "Expected 2026-12-08")
check(SOURCE.count("print(") == 1, "Use exactly one print() call")''',
solution=r'''print("2026", "12", "08", sep="-")''',
hint="Use the sep= keyword argument."),
dict(title="Same line", level=1,
task=r'''Use **two** `print()` calls so that the output is the single line `Loading...done`.''',
starter=r'''print("Loading...")
print("done")''',
tests=r'''check(OUTPUT == "Loading...done\n", "Output should be exactly one line: Loading...done")
check(SOURCE.count("print(") == 2, "Use two print() calls")''',
solution=r'''print("Loading...", end="")
print("done")''',
hint="Change the end= of the first print to an empty string."),
dict(title="Fix the syntax error", level=1,
task=r'''This code has two mistakes. Fix it so it prints `I am learning Python`.''',
starter=r'''Print("I am learning Python)''',
tests=r'''check(OUTPUT.strip() == "I am learning Python", "Expected: I am learning Python")''',
solution=r'''print("I am learning Python")''',
hint="Check the capital letter and the closing quote."),
dict(title="Calculator print", level=1,
task=r'''Print the result of `365 * 24` (the number of hours in a year). Do the arithmetic in Python, not in your head.''',
starter=r'''''',
tests=r'''check(OUTPUT.strip() == "8760", "Expected 8760")
check("365" in SOURCE and "24" in SOURCE, "Let Python compute 365 * 24")''',
solution=r'''print(365 * 24)''',
hint="print(365 * 24)"),
dict(title="Box drawing", level=2,
task=r'''Print this exact 3-line box:

```text
+-----+
| Hi! |
+-----+
```''',
starter=r'''''',
tests=r'''check(LINES == ["+-----+", "| Hi! |", "+-----+"], "The box does not match exactly")''',
solution=r'''print("+-----+")
print("| Hi! |")
print("+-----+")''',
hint="Three print() calls; count the dashes (5)."),
dict(title="Mixed arguments", level=2,
task=r'''With one `print()` call, print `Total: 42 items` where `42` is computed as `6 * 7` (a number argument, not text).''',
starter=r'''''',
tests=r'''check(OUTPUT.strip() == "Total: 42 items", "Expected: Total: 42 items")
check("6 * 7" in SOURCE or "6*7" in SOURCE, "Compute 6 * 7 inside print()")''',
solution=r'''print("Total:", 6 * 7, "items")''',
hint="print() puts a space between arguments automatically."),
dict(title="Comment it out", level=1,
task=r'''The program prints three lines. Turn the middle line into a comment (do not delete it) so only `start` and `end` are printed.''',
starter=r'''print("start")
print("debug info")
print("end")''',
tests=r'''check(LINES == ["start", "end"], "Only start and end should be printed")
check("debug info" in SOURCE, "Keep the line, just comment it out with #")''',
solution=r'''print("start")
# print("debug info")
print("end")''',
hint="Put # at the start of the line."),
dict(title="Fix the NameError", level=2,
task=r'''Read the traceback when you run this code, then fix it so it prints `10`.''',
starter=r'''count = 10
print(Count)''',
tests=r'''check(OUTPUT.strip() == "10", "Expected 10")''',
solution=r'''count = 10
print(count)''',
hint="Names are case-sensitive."),
]))

MODULES.append(dict(
id="variables-types", title="Variables & Data Types", level="Beginner",
blurb="Names, assignment, int, float, str, bool, None, type() and conversions.",
lessons=[
dict(title="Variables and assignment", body=r'''
A **variable** is a name that refers to a value stored in memory. You create one with the **assignment operator** `=`: the name goes on the left, the value on the right.

```run
age = 25
name = "Mokete"
age = age + 1          # the right side is computed first, then stored
print(name, "is", age)
```

> def: `=` does **not** mean "equals" as in maths. It means "make this name refer to this value". Equality is tested with `==`.

Naming rules: letters, digits and `_`; cannot start with a digit; cannot be a **keyword** (a reserved word such as `if`, `for`, `class`). Use descriptive `snake_case` names: `total_price`, not `tp`.

```run
x, y = 3, 4           # multiple assignment
x, y = y, x           # swap in one line (tuple unpacking)
print(x, y)
a = b = 0             # chained assignment
print(a, b)
```
'''),
dict(title="The core data types", body=r'''
Every value has a **type**, which decides what you can do with it. `type(value)` tells you the type.

| Type | Meaning | Examples |
| `int` | whole number (integer), any size | `42`, `-7`, `10**100` |
| `float` | number with a decimal point (floating point) | `3.14`, `-0.5`, `1e6` |
| `str` | text (string of characters) | `"hi"`, `'Finland'` |
| `bool` | truth value (Boolean) | `True`, `False` |
| `NoneType` | "no value" | `None` |

```run
print(type(42), type(3.14), type("hi"), type(True), type(None))
big = 2 ** 100
print(big)                       # ints never overflow in Python
print(0.1 + 0.2)                 # floats are approximations!
print(1_000_000)                 # underscores make big numbers readable
```

> warn: `0.1 + 0.2` gives `0.30000000000000004` because floats are stored in binary. For money use the `decimal` module or count in cents with `int`.

Python is **dynamically typed**: a variable has no fixed type; the *value* has a type, and a name can later refer to a value of another type.
'''),
dict(title="Type conversion", body=r'''
**Type conversion** (or **casting**) creates a new value of another type: `int()`, `float()`, `str()`, `bool()`.

```run
print(int("42") + 1)       # str -> int
print(float("3.5") * 2)    # str -> float
print(str(10) + "0")       # int -> str, then string joining
print(int(9.99))           # float -> int truncates (cuts off) the decimals
print(round(9.99))         # round() rounds to nearest
print(bool(0), bool(""), bool("no"), bool(5))
```

> def: **Truthiness**: every value is considered true or false in a condition. `0`, `0.0`, `""`, `None`, and empty collections are **falsy**; almost everything else is **truthy**.

`int("hello")` raises a `ValueError`, because the text is not a number.
'''),
dict(title="Constants and None", body=r'''
Python has no true constants. By convention, a name written in `UPPER_CASE` at the top of a file means "do not change this".

```run
MAX_USERS = 100
VAT_RATE = 0.24
result = None            # "nothing yet"
print(result is None)    # use `is` to compare with None
```

> pro: Compare with `None` using `is` / `is not`, never `==`. `is` checks identity (the very same object), and there is only one `None` object.
'''),
],
exercises=[
dict(title="Create variables", level=1,
task=r'''Create a variable `city` with value `"Vantaa"` and a variable `population` with value `250000`. Then print them as `Vantaa 250000`.''',
starter=r'''''',
tests=r'''check(city == "Vantaa", "city should be 'Vantaa'")
check(population == 250000 and type(population) is int, "population should be the int 250000")
check(OUTPUT.strip() == "Vantaa 250000", "Expected output: Vantaa 250000")''',
solution=r'''city = "Vantaa"
population = 250000
print(city, population)''',
hint="print(city, population)"),
dict(title="Swap", level=1,
task=r'''Swap the values of `a` and `b` using a single line of tuple unpacking.''',
starter=r'''a = "left"
b = "right"
# swap here
print(a, b)''',
tests=r'''check(a == "right" and b == "left", "a and b were not swapped")''',
solution=r'''a = "left"
b = "right"
a, b = b, a
print(a, b)''',
hint="a, b = b, a"),
dict(title="What type is it?", level=1,
task=r'''Set `t1`, `t2`, `t3`, `t4` to the **type objects** of `7`, `7.0`, `"7"` and `False` by calling `type()`.''',
starter=r'''t1 =
t2 =
t3 =
t4 = ''',
tests=r'''check(t1 is int, "t1 should be int")
check(t2 is float, "t2 should be float")
check(t3 is str, "t3 should be str")
check(t4 is bool, "t4 should be bool")''',
solution=r'''t1 = type(7)
t2 = type(7.0)
t3 = type("7")
t4 = type(False)''',
hint="t1 = type(7)"),
dict(title="Text to number", level=1,
task=r'''`a` and `b` are strings. Create `total` as the **integer** sum of their numeric values (should be `30`).''',
starter=r'''a = "12"
b = "18"
total = a + b''',
tests=r'''check(total == 30, "total should be 30, got %r" % (total,))''',
solution=r'''a = "12"
b = "18"
total = int(a) + int(b)''',
hint="Convert with int() before adding."),
dict(title="Number to text", level=1,
task=r'''Build the string `message` = `"Score: 95"` by joining `"Score: "` with the int `score`.''',
starter=r'''score = 95
message = "Score: " + score''',
tests=r'''check(message == "Score: 95", "message should be 'Score: 95'")''',
solution=r'''score = 95
message = "Score: " + str(score)''',
hint="str(score)"),
dict(title="Truncate vs round", level=1,
task=r'''Given `x = 7.6`, set `down` to `int(x)` and `nearest` to `round(x)`. Print both.''',
starter=r'''x = 7.6''',
tests=r'''check(down == 7, "down should be 7")
check(nearest == 8, "nearest should be 8")''',
solution=r'''x = 7.6
down = int(x)
nearest = round(x)
print(down, nearest)''',
hint="int() cuts off decimals; round() rounds."),
dict(title="Truthy or falsy", level=2,
task=r'''Create a list `answers` containing `bool()` of each value in order: `0`, `"0"`, `""`, `[]`, `None`, `-1`.''',
starter=r'''answers = []''',
tests=r'''check(answers == [False, True, False, False, False, True], "Check each truthiness value")''',
solution=r'''answers = [bool(0), bool("0"), bool(""), bool([]), bool(None), bool(-1)]''',
hint="A non-empty string is truthy even if it says \"0\"."),
dict(title="Is it None?", level=1,
task=r'''Set `missing` to `True` if `data` is `None`, using the professional comparison style.''',
starter=r'''data = None
missing = ''',
tests=r'''check(missing is True, "missing should be True")
check(" is None" in SOURCE, "Use `is None`")''',
solution=r'''data = None
missing = data is None''',
hint="data is None"),
dict(title="Big integers", level=2,
task=r'''Set `huge` to 2 raised to the power 64, and `digits` to the number of digits in it (use `len(str(...))`).''',
starter=r'''''',
tests=r'''check(huge == 18446744073709551616, "huge should be 2**64")
check(digits == 20, "digits should be 20")''',
solution=r'''huge = 2 ** 64
digits = len(str(huge))''',
hint="** is the power operator."),
dict(title="Readable constants", level=1,
task=r'''Define constants `SECONDS_PER_MINUTE = 60` and `MINUTES_PER_HOUR = 60`, then `SECONDS_PER_DAY` computed from them (times 24).''',
starter=r'''''',
tests=r'''check(SECONDS_PER_DAY == 86400, "SECONDS_PER_DAY should be 86400")
check("SECONDS_PER_MINUTE *" in SOURCE or "* SECONDS_PER_MINUTE" in SOURCE, "Compute it from the other constants")''',
solution=r'''SECONDS_PER_MINUTE = 60
MINUTES_PER_HOUR = 60
SECONDS_PER_DAY = SECONDS_PER_MINUTE * MINUTES_PER_HOUR * 24''',
hint="Multiply the constants with 24."),
]))

MODULES.append(dict(
id="numbers-operators", title="Numbers & Operators", level="Beginner",
blurb="Arithmetic, integer division, modulo, powers, comparison, logic and the math module.",
lessons=[
dict(title="Arithmetic operators", body=r'''
An **operator** is a symbol that combines values; the values are called **operands**. An **expression** is anything that produces a value, like `2 + 3`.

| Operator | Meaning | `7 ? 2` gives |
| `+` | addition | `9` |
| `-` | subtraction | `5` |
| `*` | multiplication | `14` |
| `/` | true division (always float) | `3.5` |
| `//` | floor division (rounds down) | `3` |
| `%` | modulo (remainder) | `1` |
| `**` | power | `49` |

```run
print(7 / 2, 7 // 2, 7 % 2, 7 ** 2)
print(-7 // 2)      # floor goes DOWN, to -4
print(divmod(17, 5))  # (quotient, remainder) at once
```

> tip: `n % 2 == 0` tests if `n` is even. `n % 10` gives the last digit. `n // 10` removes the last digit.
'''),
dict(title="Precedence and augmented assignment", body=r'''
**Operator precedence** is the order operations are done: `**` first, then `* / // %`, then `+ -`. Use parentheses to make intent obvious.

```run
print(2 + 3 * 4)       # 14
print((2 + 3) * 4)     # 20
print(-2 ** 2)         # -4: ** binds tighter than unary minus
score = 10
score += 5     # same as score = score + 5
score *= 2
score //= 3
print(score)
```

**Augmented assignment** operators (`+=`, `-=`, `*=`, `/=`, `//=`, `%=`, `**=`) update a variable in place.
'''),
dict(title="Comparison and logical operators", body=r'''
**Comparison operators** produce a `bool`: `==`, `!=`, `<`, `<=`, `>`, `>=`. Python allows **chained comparisons** like `0 <= x < 10`.

**Logical operators** combine booleans: `and` (both true), `or` (at least one true), `not` (inverts).

```run
x = 7
print(x > 5 and x < 10)
print(0 <= x < 10)          # chained: same as above, more readable
print(x == 7 or x == 8)
print(not x == 7)
print(None or "default")    # or returns the first truthy operand
```

> def: **Short-circuit evaluation**: `and` stops at the first falsy value, `or` stops at the first truthy value. The rest is never evaluated.
'''),
dict(title="The math module", body=r'''
A **module** is a file of reusable code. `import math` makes its functions available as `math.name`.

```run
import math
print(math.sqrt(16), math.pi, math.floor(2.7), math.ceil(2.1))
print(math.gcd(12, 18), math.factorial(5), math.hypot(3, 4))
print(abs(-5), max(3, 9, 2), min(3, 9, 2), round(3.14159, 2))
print(math.isclose(0.1 + 0.2, 0.3))   # compare floats safely
```

> pro: Never compare floats with `==`. Use `math.isclose(a, b)`.
'''),
],
exercises=[
dict(title="Minutes and seconds", level=1,
task=r'''Convert `total_seconds = 500` into `minutes` and `seconds` (500 s = 8 min 20 s) using `//` and `%`.''',
starter=r'''total_seconds = 500''',
tests=r'''check(minutes == 8 and seconds == 20, "Expected minutes=8, seconds=20")''',
solution=r'''total_seconds = 500
minutes = total_seconds // 60
seconds = total_seconds % 60''',
hint="minutes = total_seconds // 60"),
dict(title="Even check", level=1,
task=r'''Write a function `is_even(n)` that returns `True` if `n` is even, otherwise `False`.''',
starter=r'''def is_even(n):
    return ...''',
tests=r'''for n, exp in [(0, True), (1, False), (10, True), (-3, False), (7, False)]:
    check(is_even(n) == exp, "is_even(%d) should be %s" % (n, exp))''',
solution=r'''def is_even(n):
    return n % 2 == 0''',
hint="Use the modulo operator."),
dict(title="Circle area", level=1,
task=r'''Write `circle_area(r)` returning the area `π·r²` using `math.pi`.''',
starter=r'''import math

def circle_area(r):
    pass''',
tests=r'''import math as _m
check(approx(circle_area(1), _m.pi), "circle_area(1) should be pi")
check(approx(circle_area(2.5), _m.pi * 6.25), "circle_area(2.5) is wrong")''',
solution=r'''import math

def circle_area(r):
    return math.pi * r ** 2''',
hint="math.pi * r ** 2"),
dict(title="Celsius to Fahrenheit", level=1,
task=r'''Write `c_to_f(c)` returning `c * 9/5 + 32`.''',
starter=r'''def c_to_f(c):
    pass''',
tests=r'''check(approx(c_to_f(0), 32), "0°C = 32°F")
check(approx(c_to_f(100), 212), "100°C = 212°F")
check(approx(c_to_f(-40), -40), "-40°C = -40°F")''',
solution=r'''def c_to_f(c):
    return c * 9 / 5 + 32''',
hint="Mind the order: multiply, then add."),
dict(title="Last digit, other digits", level=2,
task=r'''Write `split_last(n)` that returns a tuple `(rest, last)` for a positive int, e.g. `split_last(1234)` → `(123, 4)`.''',
starter=r'''def split_last(n):
    pass''',
tests=r'''check(split_last(1234) == (123, 4), "split_last(1234) should be (123, 4)")
check(split_last(7) == (0, 7), "split_last(7) should be (0, 7)")''',
solution=r'''def split_last(n):
    return n // 10, n % 10''',
hint="return n // 10, n % 10"),
dict(title="In range", level=1,
task=r'''Write `valid_grade(g)` returning `True` when `g` is between 0 and 5 inclusive. Use a chained comparison.''',
starter=r'''def valid_grade(g):
    pass''',
tests=r'''for g, e in [(0, True), (5, True), (3, True), (-1, False), (6, False)]:
    check(valid_grade(g) == e, "valid_grade(%d) should be %s" % (g, e))
check("<= g <=" in SOURCE, "Use a chained comparison like 0 <= g <= 5")''',
solution=r'''def valid_grade(g):
    return 0 <= g <= 5''',
hint="0 <= g <= 5"),
dict(title="Leap year", level=2,
task=r'''Write `is_leap(year)`: a year is a leap year if divisible by 4, except years divisible by 100, unless also divisible by 400.''',
starter=r'''def is_leap(year):
    pass''',
tests=r'''for y, e in [(2024, True), (2023, False), (1900, False), (2000, True), (2100, False)]:
    check(is_leap(y) == e, "is_leap(%d) should be %s" % (y, e))''',
solution=r'''def is_leap(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)''',
hint="Combine with and / or and parentheses."),
dict(title="Hypotenuse", level=1,
task=r'''Write `hypotenuse(a, b)` returning √(a² + b²) using `math.sqrt`.''',
starter=r'''import math

def hypotenuse(a, b):
    pass''',
tests=r'''check(approx(hypotenuse(3, 4), 5), "hypotenuse(3, 4) should be 5")
check(approx(hypotenuse(5, 12), 13), "hypotenuse(5, 12) should be 13")''',
solution=r'''import math

def hypotenuse(a, b):
    return math.sqrt(a ** 2 + b ** 2)''',
hint="math.sqrt(a**2 + b**2)"),
dict(title="Safe float compare", level=2,
task=r'''Write `same(a, b)` that returns whether two floats are (almost) equal, using `math.isclose`.''',
starter=r'''import math

def same(a, b):
    pass''',
tests=r'''check(same(0.1 + 0.2, 0.3) is True, "same(0.1 + 0.2, 0.3) should be True")
check(same(1.0, 1.1) is False, "same(1.0, 1.1) should be False")''',
solution=r'''import math

def same(a, b):
    return math.isclose(a, b)''',
hint="return math.isclose(a, b)"),
dict(title="Compound interest", level=3,
task=r'''Write `grow(principal, rate, years)` returning the balance after yearly compounding: `principal * (1 + rate) ** years`, rounded to 2 decimals.''',
starter=r'''def grow(principal, rate, years):
    pass''',
tests=r'''check(grow(1000, 0.05, 10) == 1628.89, "grow(1000, 0.05, 10) should be 1628.89")
check(grow(500, 0, 3) == 500, "with 0% rate the balance is unchanged")''',
solution=r'''def grow(principal, rate, years):
    return round(principal * (1 + rate) ** years, 2)''',
hint="round(value, 2)"),
dict(title="Digit sum (no strings)", level=3,
task=r'''Write `digit_sum(n)` for a non-negative int using only arithmetic (`%`, `//`) in a loop. `digit_sum(4096)` → `19`.''',
starter=r'''def digit_sum(n):
    total = 0
    # loop while n > 0
    return total''',
tests=r'''check(digit_sum(4096) == 19, "digit_sum(4096) should be 19")
check(digit_sum(0) == 0, "digit_sum(0) should be 0")
check(digit_sum(99999) == 45, "digit_sum(99999) should be 45")
check("str(" not in SOURCE, "Do not convert to a string")''',
solution=r'''def digit_sum(n):
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total''',
hint="Add n % 10, then n //= 10, while n > 0."),
]))
