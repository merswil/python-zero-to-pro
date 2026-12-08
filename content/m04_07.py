MODULES = []

MODULES.append(dict(
id="strings", title="Strings", level="Beginner",
blurb="Indexing, slicing, string methods, immutability and escape sequences.",
lessons=[
dict(title="Creating strings and escape sequences", body=r'''
A **string** (`str`) is an ordered sequence of characters. Use single `'...'` or double `"..."` quotes; triple quotes `"""..."""` allow multiple lines.

```run
a = 'single'
b = "double: it's easy"
c = """multi
line"""
print(a, b)
print(c)
print("tab\there\nnew line, quote: \" and backslash: \\")
print(r"C:\new\folder")    # raw string: backslashes are kept literally
```

> def: An **escape sequence** is a backslash plus a character that means something special: `\n` new line, `\t` tab, `\\` a backslash, `\"` a quote.
'''),
dict(title="Indexing and slicing", body=r'''
Each character has an **index** (position number) starting at `0`. Negative indexes count from the end: `-1` is the last character.

```text
 P  y  t  h  o  n
 0  1  2  3  4  5
-6 -5 -4 -3 -2 -1
```

A **slice** `s[start:stop:step]` takes characters from `start` up to but **not including** `stop`.

```run
s = "Python"
print(s[0], s[-1], len(s))
print(s[0:2], s[2:], s[:4], s[-3:])
print(s[::2])     # every 2nd character
print(s[::-1])    # reversed
```

> warn: Strings are **immutable** (cannot be changed after creation). `s[0] = "J"` raises a `TypeError`. Instead create a new string: `"J" + s[1:]`.
'''),
dict(title="String methods", body=r'''
A **method** is a function that belongs to a value; call it with a dot: `value.method()`. String methods always return a *new* string.

```run
s = "  Hello, World  "
print(s.strip())                 # remove surrounding whitespace
print(s.lower(), s.upper())
print(s.strip().replace("World", "Python"))
print("a,b,c".split(","))        # split into a list
print("-".join(["2026", "12", "08"]))   # join a list into a string
print("hello".startswith("he"), "file.py".endswith(".py"))
print("banana".count("a"), "banana".find("n"), "banana".find("z"))
print("hello world".title(), "hello".capitalize())
print("abc123".isalnum(), "123".isdigit(), "abc".isalpha())
print("World" in s)              # membership test
```

> pro: Build long strings with `"".join(parts)` instead of `+=` in a loop: joining is much faster for many pieces.
'''),
dict(title="Iterating over characters", body=r'''
A `for` loop can visit each character in turn (loops are covered in depth later):

```run
word = "level"
vowels = 0
for ch in word:
    if ch in "aeiou":
        vowels += 1
print("vowels:", vowels)
print("palindrome:", word == word[::-1])
print(ord("A"), chr(66))   # character <-> Unicode code number
```
'''),
],
exercises=[
dict(title="First and last", level=1,
task=r'''Write `ends(s)` returning a string made of the first and last character of `s`. `ends("Python")` → `"Pn"`.''',
starter=r'''def ends(s):
    pass''',
tests=r'''check(ends("Python") == "Pn", "ends('Python') should be 'Pn'")
check(ends("ab") == "ab", "ends('ab') should be 'ab'")''',
solution=r'''def ends(s):
    return s[0] + s[-1]''',
hint="s[0] and s[-1]"),
dict(title="Reverse", level=1,
task=r'''Write `reverse(s)` using a slice.''',
starter=r'''def reverse(s):
    pass''',
tests=r'''check(reverse("abc") == "cba", "reverse('abc') should be 'cba'")
check(reverse("") == "", "reverse('') should be ''")''',
solution=r'''def reverse(s):
    return s[::-1]''',
hint="step -1"),
dict(title="Palindrome", level=2,
task=r'''Write `is_palindrome(s)` that ignores case and spaces. `"Never odd or even"` → `True`.''',
starter=r'''def is_palindrome(s):
    pass''',
tests=r'''check(is_palindrome("Never odd or even") is True, "'Never odd or even' is a palindrome")
check(is_palindrome("racecar") is True, "racecar is a palindrome")
check(is_palindrome("python") is False, "python is not a palindrome")''',
solution=r'''def is_palindrome(s):
    clean = s.replace(" ", "").lower()
    return clean == clean[::-1]''',
hint="Clean with replace() and lower(), then compare with the reverse."),
dict(title="Count vowels", level=1,
task=r'''Write `count_vowels(s)` counting a, e, i, o, u (upper or lower case).''',
starter=r'''def count_vowels(s):
    pass''',
tests=r'''check(count_vowels("Programming") == 3, "Programming has 3 vowels")
check(count_vowels("AEIOU xyz") == 5, "AEIOU xyz has 5 vowels")
check(count_vowels("") == 0, "empty string has 0")''',
solution=r'''def count_vowels(s):
    total = 0
    for ch in s.lower():
        if ch in "aeiou":
            total += 1
    return total''',
hint="Loop over s.lower() and test `ch in \"aeiou\"`."),
dict(title="Initials", level=1,
task=r'''Write `initials(name)` → uppercase initials joined with dots. `"mokete merswil akama"` → `"M.M.A."`.''',
starter=r'''def initials(name):
    pass''',
tests=r'''check(initials("mokete merswil akama") == "M.M.A.", "expected M.M.A.")
check(initials("ada lovelace") == "A.L.", "expected A.L.")''',
solution=r'''def initials(name):
    return "".join(part[0].upper() + "." for part in name.split())''',
hint="split() the name, take part[0] of each."),
dict(title="Clean input", level=1,
task=r'''Write `normalize(email)` that strips spaces around and lowercases it.''',
starter=r'''def normalize(email):
    pass''',
tests=r'''check(normalize("  Mokete@Example.COM ") == "mokete@example.com", "expected mokete@example.com")''',
solution=r'''def normalize(email):
    return email.strip().lower()''',
hint="Chain methods: email.strip().lower()"),
dict(title="Word count", level=1,
task=r'''Write `word_count(text)` returning the number of words (separated by any whitespace).''',
starter=r'''def word_count(text):
    pass''',
tests=r'''check(word_count("the quick  brown\tfox") == 4, "expected 4")
check(word_count("   ") == 0, "only spaces means 0 words")''',
solution=r'''def word_count(text):
    return len(text.split())''',
hint="split() with no argument splits on any whitespace."),
dict(title="Censor", level=2,
task=r'''Write `censor(text, word)` replacing every occurrence of `word` with `*` repeated `len(word)` times.''',
starter=r'''def censor(text, word):
    pass''',
tests=r'''check(censor("bad code is bad", "bad") == "*** code is ***", "expected '*** code is ***'")''',
solution=r'''def censor(text, word):
    return text.replace(word, "*" * len(word))''',
hint="\"*\" * 3 gives \"***\"."),
dict(title="Caesar cipher", level=3,
task=r'''Write `caesar(text, shift)` that shifts lowercase letters a–z by `shift` positions, wrapping around (z+1 → a). Other characters stay the same.''',
starter=r'''def caesar(text, shift):
    result = ""
    return result''',
tests=r'''check(caesar("abc xyz", 1) == "bcd yza", "caesar('abc xyz', 1) should be 'bcd yza'")
check(caesar("hello, world!", 3) == "khoor, zruog!", "expected 'khoor, zruog!'")
check(caesar(caesar("python", 7), -7) == "python", "shifting back should restore the text")''',
solution=r'''def caesar(text, shift):
    result = ""
    for ch in text:
        if "a" <= ch <= "z":
            result += chr((ord(ch) - ord("a") + shift) % 26 + ord("a"))
        else:
            result += ch
    return result''',
hint="Use ord() and chr() with % 26."),
dict(title="Mask a card", level=2,
task=r'''Write `mask(number)` that keeps the last 4 characters and replaces the others with `#`. `"1234567890"` → `"######7890"`.''',
starter=r'''def mask(number):
    pass''',
tests=r'''check(mask("1234567890") == "######7890", "expected ######7890")
check(mask("123") == "123", "short strings are unchanged")''',
solution=r'''def mask(number):
    return "#" * max(len(number) - 4, 0) + number[-4:]''',
hint="\"#\" * (len - 4) + number[-4:]"),
dict(title="Capitalize words", level=2,
task=r'''Write `title_case(s)` that uppercases the first letter of each word and lowercases the rest **without** using `.title()`.''',
starter=r'''def title_case(s):
    pass''',
tests=r'''check(title_case("hELLO wORLD") == "Hello World", "expected 'Hello World'")
check(".title(" not in SOURCE, "Do not use .title()")''',
solution=r'''def title_case(s):
    return " ".join(w[:1].upper() + w[1:].lower() for w in s.split(" "))''',
hint="Split on spaces, fix each word, join."),
]))

MODULES.append(dict(
id="io-formatting", title="Input, Output & f-strings", level="Beginner",
blurb="input(), converting input, f-strings and format specifications.",
lessons=[
dict(title="Reading input", body=r'''
`input(prompt)` shows the prompt, waits for the user to type a line, and **returns it as a string**.

On this site, type input values in the **Input** box under the editor: one line per `input()` call.

```run:Mokete|25
name = input("Your name: ")
age = int(input("Your age: "))   # convert text to a number
print(f"Hi {name}, next year you will be {age + 1}.")
```

> warn: `input()` always returns `str`. `"20" + 1` is a `TypeError`; convert first with `int()` or `float()`.
'''),
dict(title="f-strings", body=r'''
An **f-string** (formatted string literal) starts with `f` and evaluates any expression inside `{}`.

```run
name, price, qty = "Coffee", 3.5, 4
print(f"{name}: {qty} x {price} = {qty * price}")
print(f"{name!r}")          # !r uses repr(): shows quotes
x = 42
print(f"{x = }")            # debug form: prints 'x = 42'
```

> pro: Prefer f-strings over `%` formatting and `.format()`: they are faster and more readable. All modern style guides recommend them.
'''),
dict(title="Format specifications", body=r'''
After a colon inside the braces you can add a **format spec**, a mini-language that controls width, alignment and number formatting.

| Spec | Meaning | Example → result |
| `.2f` | 2 decimal places | `f"{3.14159:.2f}"` → `3.14` |
| `,` | thousands separator | `f"{1234567:,}"` → `1,234,567` |
| `%` | percentage | `f"{0.256:.1%}"` → `25.6%` |
| `>10` | right-align in 10 chars | `f"{'hi':>10}"` |
| `<10` / `^10` | left / centre | `f"{'hi':^10}"` |
| `05d` | zero-pad integer to 5 | `f"{42:05d}"` → `00042` |
| `b`, `x` | binary, hexadecimal | `f"{255:b}"` → `11111111` |

```run
items = [("Coffee", 3.5), ("Croissant", 2.25), ("Juice", 4)]
print(f"{'Item':<12}{'Price':>8}")
print("-" * 20)
for name, p in items:
    print(f"{name:<12}{p:>8.2f}")
print(f"{'TOTAL':<12}{sum(p for _, p in items):>8.2f}")
```
'''),
],
exercises=[
dict(title="Greeting from input", level=1,
task=r'''Read a name with `input()` and print `Hello, <name>!`. The Input box is pre-filled with `Ada`.''',
starter=r'''name = input()
''',
stdin="Ada",
tests=r'''check(run_with("Ada").strip() == "Hello, Ada!", "With input Ada expected: Hello, Ada!")
check(run_with("Linus").strip() == "Hello, Linus!", "With input Linus expected: Hello, Linus!")''',
solution=r'''name = input()
print(f"Hello, {name}!")''',
hint="print(f\"Hello, {name}!\")"),
dict(title="Add two numbers", level=1,
task=r'''Read two integers (one per line) and print their sum.''',
starter=r'''a = input()
b = input()
print(a + b)''',
stdin="3\n4",
tests=r'''check(run_with("3\n4").strip() == "7", "3 and 4 should print 7")
check(run_with("10\n-2").strip() == "8", "10 and -2 should print 8")''',
solution=r'''a = int(input())
b = int(input())
print(a + b)''',
hint="Convert with int()."),
dict(title="Two decimals", level=1,
task=r'''Write `money(x)` returning `x` formatted with exactly 2 decimals and a euro sign after: `money(3.5)` → `"3.50 €"`.''',
starter=r'''def money(x):
    pass''',
tests=r'''check(money(3.5) == "3.50 €", "money(3.5) should be '3.50 €'")
check(money(10) == "10.00 €", "money(10) should be '10.00 €'")''',
solution=r'''def money(x):
    return f"{x:.2f} €"''',
hint="f\"{x:.2f} €\""),
dict(title="Thousands", level=1,
task=r'''Write `pretty(n)` returning `n` with comma thousands separators.''',
starter=r'''def pretty(n):
    pass''',
tests=r'''check(pretty(1234567) == "1,234,567", "expected 1,234,567")
check(pretty(999) == "999", "expected 999")''',
solution=r'''def pretty(n):
    return f"{n:,}"''',
hint="f\"{n:,}\""),
dict(title="Percentage", level=1,
task=r'''Write `pct(part, whole)` returning the share as a percentage with 1 decimal: `pct(1, 3)` → `"33.3%"`.''',
starter=r'''def pct(part, whole):
    pass''',
tests=r'''check(pct(1, 3) == "33.3%", "pct(1, 3) should be '33.3%'")
check(pct(1, 4) == "25.0%", "pct(1, 4) should be '25.0%'")''',
solution=r'''def pct(part, whole):
    return f"{part / whole:.1%}"''',
hint="The % spec multiplies by 100 for you."),
dict(title="Zero padding", level=1,
task=r'''Write `ticket(n)` returning `"TCK-"` followed by `n` padded to 5 digits: `ticket(42)` → `"TCK-00042"`.''',
starter=r'''def ticket(n):
    pass''',
tests=r'''check(ticket(42) == "TCK-00042", "expected TCK-00042")
check(ticket(123456) == "TCK-123456", "longer numbers are not cut")''',
solution=r'''def ticket(n):
    return f"TCK-{n:05d}"''',
hint=":05d"),
dict(title="Receipt line", level=2,
task=r'''Write `line(name, price)` returning the name left-aligned in 15 characters followed by the price right-aligned in 8 characters with 2 decimals.''',
starter=r'''def line(name, price):
    pass''',
tests=r'''check(line("Coffee", 3.5) == "Coffee             3.50", "format is wrong: %r" % line("Coffee", 3.5))
check(len(line("Tea", 1)) == 23, "the line should be 23 characters long")''',
solution=r'''def line(name, price):
    return f"{name:<15}{price:>8.2f}"''',
hint="{name:<15}{price:>8.2f}"),
dict(title="Binary and hex", level=2,
task=r'''Write `bases(n)` returning a tuple `(binary, hexadecimal)` of strings without prefixes. `bases(255)` → `("11111111", "ff")`.''',
starter=r'''def bases(n):
    pass''',
tests=r'''check(bases(255) == ("11111111", "ff"), "bases(255) should be ('11111111', 'ff')")
check(bases(10) == ("1010", "a"), "bases(10) should be ('1010', 'a')")''',
solution=r'''def bases(n):
    return f"{n:b}", f"{n:x}"''',
hint="Use the b and x format specs."),
dict(title="Centered banner", level=2,
task=r'''Write `banner(text)` returning `text` centred in 20 characters, padded with `*`. `banner("HI")` → `"*********HI*********"`.''',
starter=r'''def banner(text):
    pass''',
tests=r'''check(banner("HI") == "*********HI*********", "expected *********HI*********")''',
solution=r'''def banner(text):
    return f"{text:*^20}"''',
hint="A fill character goes before the alignment sign: {text:*^20}"),
dict(title="BMI calculator", level=2,
task=r'''Read weight (kg) and height (m) as floats, one per line, and print `BMI: 22.9` (1 decimal). BMI = weight / height².''',
starter=r'''''',
stdin="70\n1.75",
tests=r'''check(run_with("70\n1.75").strip() == "BMI: 22.9", "70 kg, 1.75 m should print BMI: 22.9")
check(run_with("90\n1.8").strip() == "BMI: 27.8", "90 kg, 1.8 m should print BMI: 27.8")''',
solution=r'''weight = float(input())
height = float(input())
print(f"BMI: {weight / height ** 2:.1f}")''',
hint="float(input()), then f\"{bmi:.1f}\""),
]))

MODULES.append(dict(
id="conditions", title="Conditions & Decisions", level="Beginner",
blurb="if / elif / else, nested conditions, conditional expressions and match-case.",
lessons=[
dict(title="if, elif, else", body=r'''
An `if` statement runs a **block** of code only when its condition is truthy. A block is the group of lines **indented** (4 spaces) under a line ending with `:`.

```run
temperature = -12
if temperature < -20:
    print("Extreme cold")
elif temperature < 0:
    print("Freezing: wear a hat")
elif temperature < 15:
    print("Cool")
else:
    print("Warm")
print("done")   # not indented: always runs
```

Python checks the conditions top to bottom and runs only the **first** block whose condition is true. `elif` means "else if".

> warn: Indentation is part of Python's grammar. Mixing tabs and spaces, or inconsistent indent, gives an `IndentationError`.
'''),
dict(title="Combining conditions", body=r'''
```run
age, has_ticket = 19, True
if age >= 18 and has_ticket:
    print("Enter")
if not has_ticket or age < 18:
    print("Denied")

username = ""
if not username:          # truthiness: empty string is falsy
    print("Username required")

role = "admin"
if role in ("admin", "owner"):   # membership instead of many ors
    print("Full access")
```

> pro: Write `if items:` rather than `if len(items) > 0:`, and `if flag:` rather than `if flag == True:`. This is the idiomatic (natural, community-standard) style.
'''),
dict(title="Conditional expression", body=r'''
A **conditional expression** (ternary operator) picks one of two values in a single line: `A if condition else B`.

```run
n = 7
kind = "even" if n % 2 == 0 else "odd"
print(kind)
print("adult" if 20 >= 18 else "minor")
```

Use it for simple value choices only. If there is any logic, use a normal `if` statement.
'''),
dict(title="match-case (structural pattern matching)", body=r'''
Since Python 3.10, `match` compares a value against **patterns** (shapes a value may have). The `_` pattern matches anything (the default case).

```run
def http_status(code):
    match code:
        case 200:
            return "OK"
        case 301 | 302:
            return "Redirect"
        case 404:
            return "Not Found"
        case code if 500 <= code < 600:
            return "Server Error"
        case _:
            return "Unknown"

for c in (200, 302, 404, 503, 999):
    print(c, http_status(c))

point = (0, 5)
match point:
    case (0, 0):
        print("origin")
    case (0, y):
        print(f"on the y-axis at {y}")
    case (x, y):
        print(f"at {x}, {y}")
```

> def: A **guard** is the `if ...` after a pattern: the case matches only when the guard is also true.
'''),
],
exercises=[
dict(title="Sign of a number", level=1,
task=r'''Write `sign(n)` returning `"positive"`, `"negative"` or `"zero"`.''',
starter=r'''def sign(n):
    pass''',
tests=r'''check(sign(5) == "positive", "sign(5)")
check(sign(-2) == "negative", "sign(-2)")
check(sign(0) == "zero", "sign(0)")''',
solution=r'''def sign(n):
    if n > 0:
        return "positive"
    elif n < 0:
        return "negative"
    else:
        return "zero"''',
hint="if / elif / else"),
dict(title="Grade", level=1,
task=r'''Write `grade(points)` for 0–100: ≥90 → `"A"`, ≥80 → `"B"`, ≥70 → `"C"`, ≥60 → `"D"`, otherwise `"F"`.''',
starter=r'''def grade(points):
    pass''',
tests=r'''for p, g in [(95, "A"), (90, "A"), (85, "B"), (70, "C"), (61, "D"), (12, "F")]:
    check(grade(p) == g, "grade(%d) should be %s" % (p, g))''',
solution=r'''def grade(points):
    if points >= 90:
        return "A"
    elif points >= 80:
        return "B"
    elif points >= 70:
        return "C"
    elif points >= 60:
        return "D"
    return "F"''',
hint="Check from the highest band downward."),
dict(title="Max of three", level=1,
task=r'''Write `max3(a, b, c)` using `if` statements only (no `max()`).''',
starter=r'''def max3(a, b, c):
    pass''',
tests=r'''for args in [(1, 2, 3), (3, 2, 1), (2, 3, 1), (5, 5, 1), (-1, -5, -3)]:
    check(max3(*args) == sorted(args)[-1], "max3%s is wrong" % (args,))
check("max(" not in SOURCE, "Do not use max()")''',
solution=r'''def max3(a, b, c):
    biggest = a
    if b > biggest:
        biggest = b
    if c > biggest:
        biggest = c
    return biggest''',
hint="Keep a running 'biggest' variable."),
dict(title="Ticket price", level=2,
task=r'''Write `ticket_price(age, student)`: under 7 free (0), 7–17 → 5, 65+ → 7, otherwise 12; students aged 18+ get 3 off the adult price (9).''',
starter=r'''def ticket_price(age, student):
    pass''',
tests=r'''cases = [((5, False), 0), ((10, True), 5), ((30, False), 12), ((22, True), 9), ((70, False), 7), ((70, True), 7)]
for args, exp in cases:
    check(ticket_price(*args) == exp, "ticket_price%s should be %d" % (args, exp))''',
solution=r'''def ticket_price(age, student):
    if age < 7:
        return 0
    if age < 18:
        return 5
    if age >= 65:
        return 7
    return 9 if student else 12''',
hint="Return early for each age band."),
dict(title="Odd or even (one line)", level=1,
task=r'''Write `parity(n)` that returns `"even"` or `"odd"` with a single conditional expression.''',
starter=r'''def parity(n):
    return ''',
tests=r'''check(parity(4) == "even" and parity(7) == "odd", "parity is wrong")
check(" if " in SOURCE and " else " in SOURCE, "Use a conditional expression")''',
solution=r'''def parity(n):
    return "even" if n % 2 == 0 else "odd"''',
hint="\"even\" if ... else \"odd\""),
dict(title="Triangle type", level=2,
task=r'''Write `triangle(a, b, c)` returning `"invalid"` if the sides can't form a triangle (any side ≥ sum of the other two), else `"equilateral"`, `"isosceles"` or `"scalene"`.''',
starter=r'''def triangle(a, b, c):
    pass''',
tests=r'''cases = [((3, 3, 3), "equilateral"), ((3, 3, 5), "isosceles"), ((3, 4, 5), "scalene"), ((1, 2, 3), "invalid"), ((1, 1, 10), "invalid")]
for args, exp in cases:
    check(triangle(*args) == exp, "triangle%s should be %s" % (args, exp))''',
solution=r'''def triangle(a, b, c):
    if a >= b + c or b >= a + c or c >= a + b:
        return "invalid"
    if a == b == c:
        return "equilateral"
    if a == b or b == c or a == c:
        return "isosceles"
    return "scalene"''',
hint="Check invalid first."),
dict(title="Day type with match", level=2,
task=r'''Write `day_type(day)` using `match`: `"Sat"` or `"Sun"` → `"weekend"`, `"Mon"`…`"Fri"` → `"weekday"`, anything else → `"invalid"`.''',
starter=r'''def day_type(day):
    match day:
        case _:
            return "invalid"''',
tests=r'''check(day_type("Sat") == "weekend" and day_type("Sun") == "weekend", "weekend days")
check(all(day_type(d) == "weekday" for d in ["Mon", "Tue", "Wed", "Thu", "Fri"]), "weekdays")
check(day_type("Funday") == "invalid", "invalid day")
check("match" in SOURCE, "Use match-case")''',
solution=r'''def day_type(day):
    match day:
        case "Sat" | "Sun":
            return "weekend"
        case "Mon" | "Tue" | "Wed" | "Thu" | "Fri":
            return "weekday"
        case _:
            return "invalid"''',
hint="Use | to combine patterns."),
dict(title="Calculator with match", level=2,
task=r'''Write `calc(a, op, b)` supporting `+ - * /`. Division by zero returns `None`. Unknown operator returns `None`.''',
starter=r'''def calc(a, op, b):
    pass''',
tests=r'''check(calc(2, "+", 3) == 5 and calc(2, "-", 3) == -1 and calc(2, "*", 3) == 6, "+ - *")
check(calc(7, "/", 2) == 3.5, "7 / 2 = 3.5")
check(calc(1, "/", 0) is None, "division by zero -> None")
check(calc(1, "^", 2) is None, "unknown op -> None")''',
solution=r'''def calc(a, op, b):
    match op:
        case "+":
            return a + b
        case "-":
            return a - b
        case "*":
            return a * b
        case "/" if b != 0:
            return a / b
        case _:
            return None''',
hint="Use a guard: case \"/\" if b != 0:"),
dict(title="Quadrant", level=2,
task=r'''Write `quadrant(point)` for a tuple `(x, y)` using `match`: `"origin"`, `"x-axis"`, `"y-axis"`, or `"Q1"`–`"Q4"`.''',
starter=r'''def quadrant(point):
    pass''',
tests=r'''cases = [((0, 0), "origin"), ((3, 0), "x-axis"), ((0, -2), "y-axis"), ((1, 1), "Q1"), ((-1, 1), "Q2"), ((-1, -1), "Q3"), ((1, -1), "Q4")]
for p, e in cases:
    check(quadrant(p) == e, "quadrant%s should be %s" % (p, e))''',
solution=r'''def quadrant(point):
    match point:
        case (0, 0):
            return "origin"
        case (_, 0):
            return "x-axis"
        case (0, _):
            return "y-axis"
        case (x, y) if x > 0 and y > 0:
            return "Q1"
        case (x, y) if x < 0 < y:
            return "Q2"
        case (x, y) if x < 0 and y < 0:
            return "Q3"
        case _:
            return "Q4"''',
hint="Patterns like (_, 0) and guards."),
dict(title="Login check", level=1,
task=r'''Write `can_login(user, password)`: returns `True` only if `user` is non-empty (truthy) **and** `password` has at least 8 characters.''',
starter=r'''def can_login(user, password):
    pass''',
tests=r'''check(can_login("ada", "longpassword") is True, "valid login")
check(can_login("", "longpassword") is False, "empty user")
check(can_login("ada", "short") is False, "short password")''',
solution=r'''def can_login(user, password):
    return bool(user) and len(password) >= 8''',
hint="bool(user) and len(password) >= 8"),
]))

MODULES.append(dict(
id="loops", title="Loops", level="Beginner",
blurb="for, while, range(), break, continue, loop-else, nested loops and enumerate/zip.",
lessons=[
dict(title="for loops and range()", body=r'''
A **loop** repeats a block. A `for` loop takes each item of an **iterable** (anything you can loop over: strings, lists, ranges, files...) one at a time.

`range(stop)`, `range(start, stop)`, `range(start, stop, step)` generate numbers; `stop` is **excluded**.

```run
for i in range(5):
    print(i, end=" ")
print()
for i in range(2, 11, 2):
    print(i, end=" ")
print()
for i in range(10, 0, -3):
    print(i, end=" ")
print()
total = 0
for n in range(1, 101):
    total += n
print("sum 1..100 =", total)
```

> def: Each pass through the loop body is called an **iteration**. The variable (`i`, `n`) is the **loop variable**.
'''),
dict(title="while loops", body=r'''
A `while` loop repeats **as long as** its condition is true. Use it when you don't know in advance how many iterations are needed.

```run
n = 27
steps = 0
while n != 1:                 # Collatz sequence
    n = n // 2 if n % 2 == 0 else 3 * n + 1
    steps += 1
print("steps:", steps)
```

> warn: If the condition never becomes false you get an **infinite loop**. On this site a run is stopped automatically after a few seconds.
'''),
dict(title="break, continue and else", body=r'''
- `break` leaves the loop immediately.
- `continue` skips the rest of this iteration and moves to the next.
- A loop's `else` block runs only if the loop finished **without** `break`.

```run
for n in range(1, 10):
    if n % 2 == 0:
        continue          # skip even numbers
    if n > 7:
        break             # stop completely
    print(n, end=" ")
print()

def is_prime(n):
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            break
    else:
        return True       # no divisor found
    return False

print([n for n in range(30) if is_prime(n)])
```
'''),
dict(title="enumerate, zip and nested loops", body=r'''
`enumerate(items)` gives `(index, item)` pairs. `zip(a, b)` walks several iterables in parallel.

```run
fruits = ["apple", "banana", "cherry"]
prices = [1.2, 0.5, 3.0]
for i, fruit in enumerate(fruits, start=1):
    print(i, fruit)
for fruit, price in zip(fruits, prices):
    print(f"{fruit}: {price}")

for row in range(1, 4):           # nested loops: a multiplication table
    for col in range(1, 4):
        print(f"{row * col:3}", end="")
    print()
```

> pro: Never write `for i in range(len(items)):` just to get items. Use `for item in items:` or `enumerate` when you need the index too.
'''),
],
exercises=[
dict(title="Countdown", level=1,
task=r'''Print the numbers 10 down to 1, one per line, then `Liftoff!`.''',
starter=r'''''',
tests=r'''check(LINES == [str(i) for i in range(10, 0, -1)] + ["Liftoff!"], "Expected 10..1 then Liftoff!")''',
solution=r'''for i in range(10, 0, -1):
    print(i)
print("Liftoff!")''',
hint="range(10, 0, -1)"),
dict(title="Sum of evens", level=1,
task=r'''Write `sum_evens(n)` returning the sum of all even numbers from 0 to `n` inclusive.''',
starter=r'''def sum_evens(n):
    pass''',
tests=r'''check(sum_evens(10) == 30, "sum_evens(10) should be 30")
check(sum_evens(1) == 0, "sum_evens(1) should be 0")
check(sum_evens(7) == 12, "sum_evens(7) should be 12")''',
solution=r'''def sum_evens(n):
    total = 0
    for i in range(0, n + 1, 2):
        total += i
    return total''',
hint="range(0, n + 1, 2)"),
dict(title="Factorial", level=1,
task=r'''Write `factorial(n)` with a loop (no `math`). `factorial(0)` is 1.''',
starter=r'''def factorial(n):
    pass''',
tests=r'''check(factorial(0) == 1 and factorial(1) == 1, "base cases")
check(factorial(5) == 120 and factorial(10) == 3628800, "5! and 10!")
check("math" not in SOURCE, "Do not use the math module")''',
solution=r'''def factorial(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result''',
hint="Multiply result by every i from 2 to n."),
dict(title="FizzBuzz", level=2,
task=r'''Write `fizzbuzz(n)` returning a **list of strings** for 1..n: multiples of 3 → `"Fizz"`, of 5 → `"Buzz"`, of both → `"FizzBuzz"`, otherwise the number as a string.''',
starter=r'''def fizzbuzz(n):
    result = []
    return result''',
tests=r'''check(fizzbuzz(5) == ["1", "2", "Fizz", "4", "Buzz"], "fizzbuzz(5) is wrong")
check(fizzbuzz(15)[-1] == "FizzBuzz", "15 should be FizzBuzz")
check(len(fizzbuzz(100)) == 100, "fizzbuzz(100) should have 100 items")''',
solution=r'''def fizzbuzz(n):
    result = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(i))
    return result''',
hint="Test for 15 first."),
dict(title="Collatz steps", level=2,
task=r'''Write `collatz_steps(n)` returning how many steps it takes to reach 1 (even → n/2, odd → 3n+1).''',
starter=r'''def collatz_steps(n):
    pass''',
tests=r'''check(collatz_steps(1) == 0, "collatz_steps(1) == 0")
check(collatz_steps(6) == 8, "collatz_steps(6) == 8")
check(collatz_steps(27) == 111, "collatz_steps(27) == 111")''',
solution=r'''def collatz_steps(n):
    steps = 0
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        steps += 1
    return steps''',
hint="while n != 1:"),
dict(title="Prime check", level=2,
task=r'''Write `is_prime(n)` testing divisors up to √n.''',
starter=r'''def is_prime(n):
    pass''',
tests=r'''primes = [2, 3, 5, 7, 11, 13, 97, 7919]
non = [0, 1, 4, 9, 15, 100, 7917]
check(all(is_prime(p) for p in primes), "some primes were rejected")
check(not any(is_prime(x) for x in non), "some non-primes were accepted")''',
solution=r'''def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True''',
hint="Return False as soon as a divisor is found."),
dict(title="Multiplication table", level=1,
task=r'''Print the 5 times table from `5 x 1 = 5` to `5 x 10 = 50`.''',
starter=r'''''',
tests=r'''check(LINES == ["5 x %d = %d" % (i, 5 * i) for i in range(1, 11)], "Lines should look like: 5 x 1 = 5")''',
solution=r'''for i in range(1, 11):
    print(f"5 x {i} = {5 * i}")''',
hint="f\"5 x {i} = {5 * i}\""),
dict(title="Triangle pattern", level=2,
task=r'''Write `triangle(n)` that **prints** a right triangle of `*` with `n` rows (row i has i stars).''',
starter=r'''def triangle(n):
    pass

triangle(4)''',
tests=r'''_, out = capture(triangle, 3)
check(out.splitlines() == ["*", "**", "***"], "triangle(3) should print *, **, ***")''',
solution=r'''def triangle(n):
    for i in range(1, n + 1):
        print("*" * i)

triangle(4)''',
hint="print(\"*\" * i)"),
dict(title="First negative", level=2,
task=r'''Write `first_negative(nums)` returning the index of the first negative number, or `-1` if there is none. Use `enumerate` and `break`/`return`.''',
starter=r'''def first_negative(nums):
    pass''',
tests=r'''check(first_negative([3, 5, -1, -7]) == 2, "expected 2")
check(first_negative([1, 2]) == -1, "expected -1")
check(first_negative([]) == -1, "empty list -> -1")''',
solution=r'''def first_negative(nums):
    for i, n in enumerate(nums):
        if n < 0:
            return i
    return -1''',
hint="for i, n in enumerate(nums):"),
dict(title="Guessing game logic", level=2,
task=r'''Write `guess_feedback(secret, guesses)` that returns a list of `"higher"`, `"lower"` or `"correct"` for each guess, stopping after the first correct guess.''',
starter=r'''def guess_feedback(secret, guesses):
    result = []
    return result''',
tests=r'''check(guess_feedback(7, [5, 9, 7, 3]) == ["higher", "lower", "correct"], "stop after correct")
check(guess_feedback(1, [2, 3]) == ["lower", "lower"], "never correct")''',
solution=r'''def guess_feedback(secret, guesses):
    result = []
    for g in guesses:
        if g < secret:
            result.append("higher")
        elif g > secret:
            result.append("lower")
        else:
            result.append("correct")
            break
    return result''',
hint="break after appending 'correct'."),
dict(title="Dot product", level=2,
task=r'''Write `dot(a, b)` returning the sum of `a[i] * b[i]` using `zip`.''',
starter=r'''def dot(a, b):
    pass''',
tests=r'''check(dot([1, 2, 3], [4, 5, 6]) == 32, "dot([1,2,3],[4,5,6]) should be 32")
check(dot([], []) == 0, "empty vectors -> 0")
check("zip(" in SOURCE, "Use zip")''',
solution=r'''def dot(a, b):
    total = 0
    for x, y in zip(a, b):
        total += x * y
    return total''',
hint="for x, y in zip(a, b):"),
dict(title="Number pyramid", level=3,
task=r'''Write `pyramid(n)` returning a list of strings where row i (1-based) is the numbers 1..i joined by spaces and centred to width `2*n - 1`. `pyramid(3)` → `["  1  ", " 1 2 ", "1 2 3"]`.''',
starter=r'''def pyramid(n):
    pass''',
tests=r'''check(pyramid(3) == ["  1  ", " 1 2 ", "1 2 3"], "pyramid(3) is wrong: %r" % (pyramid(3),))
check(len(pyramid(5)) == 5 and pyramid(5)[-1] == "1 2 3 4 5", "pyramid(5) last row")''',
solution=r'''def pyramid(n):
    rows = []
    width = 2 * n - 1
    for i in range(1, n + 1):
        row = " ".join(str(k) for k in range(1, i + 1))
        rows.append(row.center(width))
    return rows''',
hint="str.center(width)"),
]))
