MODULES = []

MODULES.append(dict(
id="exceptions", title="Errors & Exceptions", level="Intermediate",
blurb="try/except/else/finally, raising, custom exceptions, and defensive coding.",
lessons=[
dict(title="Handling exceptions", body=r'''
An **exception** is an error raised while the program runs. If nothing **handles** (catches) it, the program stops. `try` runs risky code; `except` handles a specific exception type.

```run:abc|10|0
def read_number():
    text = input("Number: ")
    try:
        return int(text)
    except ValueError:
        print(f"'{text}' is not a whole number")
        return None

read_number()
n = read_number()
try:
    print(100 / int(input("Divide by: ")))
except ZeroDivisionError as e:      # `as e` gives you the exception object
    print("Cannot divide by zero:", e)
```

> pro: Catch the **most specific** exception you can. A bare `except:` or `except Exception:` hides bugs (even typos) and makes debugging painful.
'''),
dict(title="else and finally", body=r'''
- `else` runs only if the `try` block raised **no** exception.
- `finally` **always** runs: use it for cleanup (closing files, releasing connections).

```run
def parse(text):
    try:
        value = float(text)
    except ValueError:
        print("bad:", text)
    else:
        print("ok:", value)
    finally:
        print("  (checked)")

parse("3.5")
parse("x")

try:
    {}["key"]
except (KeyError, IndexError) as e:   # several types at once
    print("lookup failed:", type(e).__name__)
```
'''),
dict(title="Raising and custom exceptions", body=r'''
`raise` signals an error yourself. Define **custom exceptions** by subclassing `Exception` (inheritance is covered in the OOP modules), so callers can catch your specific error.

```run
class InsufficientFunds(Exception):
    """Raised when a withdrawal exceeds the balance."""

def withdraw(balance: float, amount: float) -> float:
    if amount <= 0:
        raise ValueError("amount must be positive")
    if amount > balance:
        raise InsufficientFunds(f"need {amount - balance:.2f} more")
    return balance - amount

for amt in (50, -5, 500):
    try:
        print("new balance:", withdraw(100, amt))
    except InsufficientFunds as e:
        print("Declined:", e)
    except ValueError as e:
        print("Invalid:", e)
```

> def: **EAFP** ("easier to ask forgiveness than permission") is the Pythonic style: try the operation and handle the exception, instead of checking every condition first (**LBYL**, "look before you leap").
'''),
],
exercises=[
dict(title="Safe int", level=1,
task=r'''Write `safe_int(text, default=0)` returning `int(text)` or `default` if conversion fails.''',
starter=r'''def safe_int(text, default=0):
    pass''',
tests=r'''check(safe_int("42") == 42 and safe_int("x") == 0 and safe_int("x", -1) == -1, "safe_int is wrong")
check("except ValueError" in SOURCE, "Catch ValueError specifically")''',
solution=r'''def safe_int(text, default=0):
    try:
        return int(text)
    except ValueError:
        return default''',
hint="try / except ValueError"),
dict(title="Safe divide", level=1,
task=r'''Write `safe_div(a, b)` returning `a / b`, or `None` on division by zero.''',
starter=r'''def safe_div(a, b):
    pass''',
tests=r'''check(safe_div(6, 3) == 2 and safe_div(1, 0) is None, "safe_div is wrong")''',
solution=r'''def safe_div(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None''',
hint="except ZeroDivisionError"),
dict(title="Validate age", level=1,
task=r'''Write `set_age(age)` that raises `ValueError` if `age` is negative or above 150, otherwise returns it.''',
starter=r'''def set_age(age):
    pass''',
tests=r'''check(set_age(30) == 30, "valid age")
check(raises(ValueError, set_age, -1) and raises(ValueError, set_age, 200), "invalid ages must raise ValueError")''',
solution=r'''def set_age(age):
    if not 0 <= age <= 150:
        raise ValueError(f"invalid age: {age}")
    return age''',
hint="raise ValueError(...)"),
dict(title="Custom exception", level=2,
task=r'''Define `OutOfStock(Exception)` and write `buy(stock, item)` that decreases `stock[item]` by 1 and returns the new count, raising `OutOfStock` when the count is 0 or the item is missing.''',
starter=r'''def buy(stock, item):
    pass''',
tests=r'''s = {"tea": 1}
check(buy(s, "tea") == 0 and s["tea"] == 0, "buying should decrease stock")
check(raises(OutOfStock, buy, s, "tea"), "count 0 must raise OutOfStock")
check(raises(OutOfStock, buy, s, "cake"), "missing item must raise OutOfStock")
check(issubclass(OutOfStock, Exception), "OutOfStock must subclass Exception")''',
solution=r'''class OutOfStock(Exception):
    pass

def buy(stock, item):
    if stock.get(item, 0) <= 0:
        raise OutOfStock(item)
    stock[item] -= 1
    return stock[item]''',
hint="class OutOfStock(Exception): pass"),
dict(title="Collect errors", level=2,
task=r'''Write `parse_all(items)` returning `(numbers, errors)`: a list of parsed floats and a list of the items that failed.''',
starter=r'''def parse_all(items):
    pass''',
tests=r'''check(parse_all(["1", "x", "2.5", ""]) == ([1.0, 2.5], ["x", ""]), "parse_all is wrong")''',
solution=r'''def parse_all(items):
    numbers, errors = [], []
    for item in items:
        try:
            numbers.append(float(item))
        except ValueError:
            errors.append(item)
    return numbers, errors''',
hint="Append to one list in try, the other in except."),
dict(title="finally always runs", level=2,
task=r'''Write `process(log, fail)` that appends `"start"` to `log`, raises `RuntimeError` if `fail` is true, and **always** appends `"end"` (use `finally`). Do not catch the error.''',
starter=r'''def process(log, fail):
    pass''',
tests=r'''log = []
process(log, False)
check(log == ["start", "end"], "normal run")
log2 = []
check(raises(RuntimeError, process, log2, True), "must raise RuntimeError")
check(log2 == ["start", "end"], "'end' must be logged even on error")''',
solution=r'''def process(log, fail):
    log.append("start")
    try:
        if fail:
            raise RuntimeError("failed")
    finally:
        log.append("end")''',
hint="try: ... finally: log.append(\"end\")"),
dict(title="Lookup with default (EAFP)", level=1,
task=r'''Write `deep_get(d, k1, k2)` returning `d[k1][k2]` or `None` if any key is missing, using try/except.''',
starter=r'''def deep_get(d, k1, k2):
    pass''',
tests=r'''d = {"a": {"b": 1}}
check(deep_get(d, "a", "b") == 1 and deep_get(d, "a", "z") is None and deep_get(d, "x", "b") is None, "deep_get is wrong")''',
solution=r'''def deep_get(d, k1, k2):
    try:
        return d[k1][k2]
    except KeyError:
        return None''',
hint="except KeyError"),
dict(title="Re-raise with context", level=3,
task=r'''Define `ConfigError(Exception)`. Write `port_from(config)` returning `int(config["port"])`; if the key is missing **or** not a number, raise `ConfigError` chained from the original error (`raise ... from e`).''',
starter=r'''def port_from(config):
    pass''',
tests=r'''check(port_from({"port": "8080"}) == 8080, "valid port")
for bad in ({}, {"port": "abc"}):
    try:
        port_from(bad)
        check(False, "should raise ConfigError for %r" % (bad,))
    except ConfigError as e:
        check(e.__cause__ is not None, "use `raise ConfigError(...) from e`")''',
solution=r'''class ConfigError(Exception):
    pass

def port_from(config):
    try:
        return int(config["port"])
    except (KeyError, ValueError) as e:
        raise ConfigError("invalid port setting") from e''',
hint="except (KeyError, ValueError) as e: raise ConfigError(...) from e"),
dict(title="Retry", level=3,
task=r'''Write `retry(func, attempts)` that calls `func()` up to `attempts` times, returning the first successful result. If all attempts raise, re-raise the last exception.''',
starter=r'''def retry(func, attempts):
    pass''',
tests=r'''calls = {"n": 0}
def flaky():
    calls["n"] += 1
    if calls["n"] < 3:
        raise ConnectionError("down")
    return "ok"
check(retry(flaky, 5) == "ok" and calls["n"] == 3, "should succeed on the 3rd try")
def always():
    raise ConnectionError("down")
check(raises(ConnectionError, retry, always, 2), "should re-raise after the last attempt")''',
solution=r'''def retry(func, attempts):
    last = None
    for _ in range(attempts):
        try:
            return func()
        except Exception as e:
            last = e
    raise last''',
hint="Store the last exception and raise it after the loop."),
]))

MODULES.append(dict(
id="stdlib", title="Modules & Standard Library", level="Intermediate",
blurb="import styles, collections, itertools, datetime, random, string and writing your own modules.",
lessons=[
dict(title="Importing", body=r'''
A **module** is a `.py` file; a **package** is a folder of modules. The **standard library** ("batteries included") is the large set of modules that ships with Python.

```run
import math                       # use as math.sqrt
from math import sqrt, pi         # import specific names
import datetime as dt             # alias
print(sqrt(2), pi, dt.date.today().year)
```

When a file runs directly, its `__name__` is `"__main__"`. When imported, it is the module name. That gives the standard **entry point** idiom:

```py
def main() -> None:
    ...

if __name__ == "__main__":
    main()
```

> pro: Put imports at the top of the file, grouped as standard library, third-party, then your own modules. Never use `from module import *`: it hides where names come from.
'''),
dict(title="collections", body=r'''
```run
from collections import Counter, defaultdict, deque, namedtuple

c = Counter("mississippi")
print(c.most_common(2))

groups = defaultdict(list)     # missing keys get a default value automatically
for word in ["apple", "avocado", "bean"]:
    groups[word[0]].append(word)
print(dict(groups))

q = deque([1, 2, 3])           # fast appends/pops at both ends
q.appendleft(0); q.append(4); q.popleft()
print(q)

Point = namedtuple("Point", "x y")
p = Point(3, 4)
print(p.x, p.y, p)
```

> def: A **deque** ("deck", double-ended queue) supports O(1) adds and removes at both ends, whereas `list.pop(0)` is O(n) (it shifts every element).
'''),
dict(title="itertools, random, datetime", body=r'''
```run
import itertools, random
from datetime import date, datetime, timedelta

print(list(itertools.permutations("abc", 2)))
print(list(itertools.combinations([1, 2, 3, 4], 2)))
print(list(itertools.accumulate([1, 2, 3, 4])))
print(list(itertools.chain([1, 2], [3])))

random.seed(42)                         # reproducible randomness
print(random.randint(1, 6), random.choice("abc"), random.sample(range(10), 3))

d = date(2026, 12, 8)
print(d + timedelta(days=30), d.strftime("%d.%m.%Y"), d.weekday())
print(datetime.strptime("2026-01-31 14:05", "%Y-%m-%d %H:%M"))
print((date(2027, 1, 1) - d).days, "days to new year")
```
'''),
],
exercises=[
dict(title="Most common letter", level=1,
task=r'''Write `most_common_letter(text)` using `Counter`, ignoring spaces.''',
starter=r'''from collections import Counter

def most_common_letter(text):
    pass''',
tests=r'''check(most_common_letter("hello world") == "l", "expected 'l'")''',
solution=r'''from collections import Counter

def most_common_letter(text):
    return Counter(text.replace(" ", "")).most_common(1)[0][0]''',
hint="Counter(...).most_common(1)[0][0]"),
dict(title="Group with defaultdict", level=1,
task=r'''Write `by_length(words)` returning a `defaultdict(list)` mapping length → words.''',
starter=r'''from collections import defaultdict

def by_length(words):
    pass''',
tests=r'''r = by_length(["a", "bb", "cc", "d"])
check(dict(r) == {1: ["a", "d"], 2: ["bb", "cc"]}, "grouping is wrong")''',
solution=r'''from collections import defaultdict

def by_length(words):
    groups = defaultdict(list)
    for w in words:
        groups[len(w)].append(w)
    return groups''',
hint="groups[len(w)].append(w)"),
dict(title="Days until", level=1,
task=r'''Write `days_between(a, b)` for two `"YYYY-MM-DD"` strings, returning the number of days from a to b.''',
starter=r'''from datetime import date

def days_between(a, b):
    pass''',
tests=r'''check(days_between("2026-12-08", "2027-01-01") == 24, "expected 24")
check(days_between("2024-02-28", "2024-03-01") == 2, "leap year: expected 2")''',
solution=r'''from datetime import date

def days_between(a, b):
    return (date.fromisoformat(b) - date.fromisoformat(a)).days''',
hint="date.fromisoformat()"),
dict(title="Finnish date format", level=1,
task=r'''Write `fi_date(iso)` converting `"2026-12-08"` into `"8.12.2026"` (no leading zeros).''',
starter=r'''def fi_date(iso):
    pass''',
tests=r'''check(fi_date("2026-12-08") == "8.12.2026" and fi_date("2027-01-31") == "31.1.2027", "fi_date is wrong")''',
solution=r'''from datetime import date

def fi_date(iso):
    d = date.fromisoformat(iso)
    return f"{d.day}.{d.month}.{d.year}"''',
hint="Use d.day, d.month, d.year."),
dict(title="Sliding window with deque", level=2,
task=r'''Write `moving_average(nums, k)` returning a list of averages of each window of `k` consecutive numbers, using `deque(maxlen=k)`.''',
starter=r'''from collections import deque

def moving_average(nums, k):
    pass''',
tests=r'''check(moving_average([1, 2, 3, 4, 5], 3) == [2.0, 3.0, 4.0], "expected [2.0, 3.0, 4.0]")
check("deque" in SOURCE, "Use a deque")''',
solution=r'''from collections import deque

def moving_average(nums, k):
    window = deque(maxlen=k)
    out = []
    for n in nums:
        window.append(n)
        if len(window) == k:
            out.append(sum(window) / k)
    return out''',
hint="deque(maxlen=k) drops old items automatically."),
dict(title="All pairs", level=1,
task=r'''Write `matchups(teams)` returning all unique pairs as a list of tuples using `itertools.combinations`.''',
starter=r'''import itertools

def matchups(teams):
    pass''',
tests=r'''check(matchups(["A", "B", "C"]) == [("A", "B"), ("A", "C"), ("B", "C")], "matchups is wrong")''',
solution=r'''import itertools

def matchups(teams):
    return list(itertools.combinations(teams, 2))''',
hint="itertools.combinations(teams, 2)"),
dict(title="Named tuple", level=1,
task=r'''Create a namedtuple type `Book` with fields `title`, `author`, `year` and set `b` to `Book("Dune", "Herbert", 1965)`.''',
starter=r'''from collections import namedtuple
''',
tests=r'''check(b.title == "Dune" and b.year == 1965 and b._fields == ("title", "author", "year"), "Book is wrong")''',
solution=r'''from collections import namedtuple

Book = namedtuple("Book", "title author year")
b = Book("Dune", "Herbert", 1965)''',
hint="namedtuple(\"Book\", \"title author year\")"),
dict(title="Reproducible dice", level=2,
task=r'''Write `roll_dice(n, seed)` returning a list of `n` dice rolls (1–6) using a **local** `random.Random(seed)` instance, so results are reproducible and do not affect global randomness.''',
starter=r'''import random

def roll_dice(n, seed):
    pass''',
tests=r'''a = roll_dice(10, 7)
check(a == roll_dice(10, 7), "same seed must give the same rolls")
check(len(a) == 10 and all(1 <= x <= 6 for x in a), "rolls must be 1..6")
check("random.Random(" in SOURCE, "Use random.Random(seed)")''',
solution=r'''import random

def roll_dice(n, seed):
    rng = random.Random(seed)
    return [rng.randint(1, 6) for _ in range(n)]''',
hint="rng = random.Random(seed); rng.randint(1, 6)"),
dict(title="Password generator", level=2,
task=r'''Write `make_password(length)` using `secrets.choice` over `string.ascii_letters + string.digits`. It must have exactly `length` characters.''',
starter=r'''import secrets
import string

def make_password(length):
    pass''',
tests=r'''import string as _s
p = make_password(16)
check(len(p) == 16 and all(c in _s.ascii_letters + _s.digits for c in p), "password is wrong")
check("secrets" in SOURCE, "Use the secrets module (cryptographically secure randomness)")''',
solution=r'''import secrets
import string

def make_password(length):
    alphabet = string.ascii_letters + string.digits
    return "".join(secrets.choice(alphabet) for _ in range(length))''',
hint="\"\".join(secrets.choice(alphabet) for _ in range(length))"),
dict(title="Weekday name", level=1,
task=r'''Write `weekday_name(iso)` returning the English weekday name, e.g. `"2026-12-08"` → `"Tuesday"`.''',
starter=r'''from datetime import date

def weekday_name(iso):
    pass''',
tests=r'''check(weekday_name("2026-12-08") == "Tuesday", "2026-12-08 is a Tuesday")''',
solution=r'''from datetime import date

def weekday_name(iso):
    return date.fromisoformat(iso).strftime("%A")''',
hint="strftime(\"%A\")"),
]))

MODULES.append(dict(
id="files", title="Files, JSON & CSV", level="Intermediate",
blurb="Reading and writing files with context managers, pathlib, JSON and CSV.",
lessons=[
dict(title="Reading and writing text files", body=r'''
`open(path, mode)` returns a **file object**. Modes: `"r"` read (default), `"w"` write (overwrites), `"a"` append, `"x"` create only if new; add `"b"` for binary.

The `with` statement is a **context manager**: it guarantees the file is closed when the block ends, even if an error happens.

```run
with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("first line\n")
    f.write("second line\n")

with open("notes.txt", "a", encoding="utf-8") as f:
    print("third line", file=f)       # print can write to files

with open("notes.txt", encoding="utf-8") as f:
    for line_no, line in enumerate(f, start=1):   # iterate line by line
        print(line_no, line.rstrip("\n"))
```

> pro: Always use `with` and always pass `encoding="utf-8"` for text files. The default encoding differs between operating systems.

(This site gives Python a virtual in-memory file system, so files you create disappear when the page reloads.)
'''),
dict(title="pathlib", body=r'''
`pathlib.Path` is the modern, object-oriented way to work with file system paths.

```run
from pathlib import Path

base = Path("project")
(base / "data").mkdir(parents=True, exist_ok=True)   # / joins paths
p = base / "data" / "hello.txt"
p.write_text("Hei maailma!", encoding="utf-8")
print(p.read_text(encoding="utf-8"))
print(p.name, p.stem, p.suffix, p.parent, p.exists())
for f in base.rglob("*.txt"):                        # recursive search
    print("found", f)
```
'''),
dict(title="JSON", body=r'''
**JSON** (JavaScript Object Notation) is the standard text format for data exchange in web APIs. The `json` module converts between JSON text and Python dicts/lists.

```run
import json

user = {"name": "Mokete", "skills": ["Python", "Java"], "active": True, "id": None}
text = json.dumps(user, indent=2)        # Python -> JSON string
print(text)
back = json.loads(text)                  # JSON string -> Python
print(back["skills"][0])

with open("user.json", "w", encoding="utf-8") as f:
    json.dump(user, f)                   # write to a file
with open("user.json", encoding="utf-8") as f:
    print(json.load(f))
```

> def: **Serialization** turns an object into text or bytes for storage or sending; **deserialization** turns it back.
'''),
dict(title="CSV", body=r'''
**CSV** (comma-separated values) is a simple table format used by spreadsheets. `csv.DictReader` gives each row as a dict keyed by the header row.

```run
import csv, io

data = """name,course,grade
Ann,DSA,5
Bo,Python,4
Cy,DSA,3
"""
with open("grades.csv", "w", encoding="utf-8", newline="") as f:
    f.write(data)

with open("grades.csv", encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))
print(rows[0])
dsa = [int(r["grade"]) for r in rows if r["course"] == "DSA"]
print("DSA average:", sum(dsa) / len(dsa))

with open("out.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["name", "passed"])
    w.writerows([["Ann", True], ["Bo", True]])
print(open("out.csv", encoding="utf-8").read())
```
'''),
],
exercises=[
dict(title="Write and count lines", level=1,
task=r'''Write `write_lines(path, lines)` that writes each string on its own line, and `count_lines(path)` that returns the number of lines.''',
starter=r'''def write_lines(path, lines):
    pass

def count_lines(path):
    pass''',
tests=r'''import os as _o
if _o.path.exists("t1.txt"):
    _o.remove("t1.txt")
write_lines("t1.txt", ["a", "b", "c"])
check(open("t1.txt", encoding="utf-8").read() == "a\nb\nc\n", "file content should be 'a\\nb\\nc\\n'")
check(count_lines("t1.txt") == 3, "count_lines should be 3")
check("with open" in SOURCE, "Use with open(...)")''',
solution=r'''def write_lines(path, lines):
    with open(path, "w", encoding="utf-8") as f:
        for line in lines:
            f.write(line + "\n")

def count_lines(path):
    with open(path, encoding="utf-8") as f:
        return sum(1 for _ in f)''',
hint="Iterating over a file yields lines."),
dict(title="Append a log entry", level=1,
task=r'''Write `log(path, message)` that **appends** `message` plus a newline to the file.''',
starter=r'''def log(path, message):
    pass''',
tests=r'''import os as _o
if _o.path.exists("t2.log"):
    _o.remove("t2.log")
log("t2.log", "start"); log("t2.log", "stop")
check(open("t2.log", encoding="utf-8").read() == "start\nstop\n", "log file content is wrong")''',
solution=r'''def log(path, message):
    with open(path, "a", encoding="utf-8") as f:
        f.write(message + "\n")''',
hint="mode \"a\""),
dict(title="Longest line", level=2,
task=r'''Write `longest_line(path)` returning the longest line in a file without its newline.''',
starter=r'''def longest_line(path):
    pass''',
tests=r'''with open("t3.txt", "w", encoding="utf-8") as f:
    f.write("short\nthe longest one\nmid size\n")
check(longest_line("t3.txt") == "the longest one", "expected 'the longest one'")''',
solution=r'''def longest_line(path):
    with open(path, encoding="utf-8") as f:
        return max((line.rstrip("\n") for line in f), key=len)''',
hint="max(..., key=len)"),
dict(title="Save and load JSON", level=1,
task=r'''Write `save(path, data)` and `load(path)` using the `json` module.''',
starter=r'''import json

def save(path, data):
    pass

def load(path):
    pass''',
tests=r'''d = {"a": [1, 2], "b": {"c": True}}
save("t4.json", d)
check(load("t4.json") == d, "round trip failed")''',
solution=r'''import json

def save(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f)

def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)''',
hint="json.dump / json.load"),
dict(title="Pretty JSON", level=1,
task=r'''Write `pretty(data)` returning a JSON string with indent 2 and **sorted keys**.''',
starter=r'''import json

def pretty(data):
    pass''',
tests=r'''check(pretty({"b": 1, "a": 2}) == '{\n  "a": 2,\n  "b": 1\n}', "pretty output is wrong")''',
solution=r'''import json

def pretty(data):
    return json.dumps(data, indent=2, sort_keys=True)''',
hint="sort_keys=True"),
dict(title="CSV totals", level=2,
task=r'''A CSV with header `product,qty,price` is at `path`. Write `revenue(path)` returning the total of `qty * price` as a float.''',
starter=r'''import csv

def revenue(path):
    pass''',
tests=r'''with open("t5.csv", "w", encoding="utf-8", newline="") as f:
    f.write("product,qty,price\ntea,2,2.5\ncake,1,4\n")
check(approx(revenue("t5.csv"), 9.0), "revenue should be 9.0")''',
solution=r'''import csv

def revenue(path):
    total = 0.0
    with open(path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            total += int(row["qty"]) * float(row["price"])
    return total''',
hint="csv.DictReader gives strings: convert them."),
dict(title="Write a CSV", level=2,
task=r'''Write `export(path, people)` where `people` is a list of dicts with `name` and `age`; write a CSV with header `name,age`.''',
starter=r'''import csv

def export(path, people):
    pass''',
tests=r'''import os as _o
if _o.path.exists("t6.csv"):
    _o.remove("t6.csv")
export("t6.csv", [{"name": "Ann", "age": 30}, {"name": "Bo", "age": 25}])
check(open("t6.csv", encoding="utf-8").read().replace("\r\n", "\n") == "name,age\nAnn,30\nBo,25\n", "CSV content is wrong")''',
solution=r'''import csv

def export(path, people):
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "age"])
        writer.writeheader()
        writer.writerows(people)''',
hint="csv.DictWriter with fieldnames"),
dict(title="pathlib inventory", level=2,
task=r'''Write `list_py(folder)` returning a **sorted list of file names** (not paths) of all `.py` files directly in `folder`, using `pathlib`.''',
starter=r'''from pathlib import Path

def list_py(folder):
    pass''',
tests=r'''from pathlib import Path as _P
d = _P("t7dir"); d.mkdir(exist_ok=True)
for n in ["b.py", "a.py", "c.txt"]:
    (d / n).write_text("x", encoding="utf-8")
check(list_py("t7dir") == ["a.py", "b.py"], "expected ['a.py', 'b.py']")''',
solution=r'''from pathlib import Path

def list_py(folder):
    return sorted(p.name for p in Path(folder).glob("*.py"))''',
hint="Path(folder).glob(\"*.py\")"),
dict(title="Word count file", level=2,
task=r'''Write `top_words(path, n)` returning the `n` most common lowercase words in the file as a list of `(word, count)` tuples.''',
starter=r'''from collections import Counter

def top_words(path, n):
    pass''',
tests=r'''with open("t8.txt", "w", encoding="utf-8") as f:
    f.write("The cat\nthe dog the END\ncat")
check(top_words("t8.txt", 2) == [("the", 3), ("cat", 2)], "top_words is wrong")''',
solution=r'''from collections import Counter

def top_words(path, n):
    with open(path, encoding="utf-8") as f:
        return Counter(f.read().lower().split()).most_common(n)''',
hint="Counter(...).most_common(n)"),
dict(title="Missing file", level=2,
task=r'''Write `read_or_default(path, default="")` returning the file's text, or `default` if it does not exist (`FileNotFoundError`).''',
starter=r'''def read_or_default(path, default=""):
    pass''',
tests=r'''check(read_or_default("no_such_file.txt", "none") == "none", "missing file -> default")
with open("t9.txt", "w", encoding="utf-8") as f:
    f.write("hi")
check(read_or_default("t9.txt") == "hi", "existing file -> content")''',
solution=r'''def read_or_default(path, default=""):
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return default''',
hint="except FileNotFoundError"),
]))

MODULES.append(dict(
id="oop-basics", title="Classes & Objects", level="Advanced",
blurb="Classes, __init__, attributes, methods, class vs instance data, properties and encapsulation.",
lessons=[
dict(title="Classes and instances", body=r'''
**Object-oriented programming** (OOP) groups data and the functions that work on it into **objects**. A **class** is a blueprint; an **instance** (object) is one thing built from it.

```run
class BankAccount:
    """A simple bank account."""

    def __init__(self, owner: str, balance: float = 0.0) -> None:
        self.owner = owner          # instance attributes
        self.balance = balance

    def deposit(self, amount: float) -> None:     # a method
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self.balance += amount

    def __str__(self) -> str:
        return f"{self.owner}: {self.balance:.2f} €"

acc = BankAccount("Mokete")
acc.deposit(150)
other = BankAccount("Ada", 1000)
print(acc)
print(other.balance)
```

> def: `__init__` is the **initializer** (often called the constructor): it runs when you create an instance. `self` is the instance the method is called on; Python passes it automatically.
'''),
dict(title="Class attributes and methods", body=r'''
A **class attribute** is shared by all instances. A `@classmethod` receives the class (`cls`) instead of an instance; it is often used as an **alternative constructor**. A `@staticmethod` receives neither: it's a plain function living in the class namespace.

```run
class Student:
    school = "UEF"              # class attribute
    count = 0

    def __init__(self, name: str, credits: int = 0):
        self.name = name
        self.credits = credits
        Student.count += 1

    @classmethod
    def from_csv(cls, line: str) -> "Student":
        name, credits = line.split(",")
        return cls(name, int(credits))

    @staticmethod
    def is_valid_credit(n: int) -> bool:
        return 0 <= n <= 400

s1 = Student("Ann")
s2 = Student.from_csv("Bo,120")
print(s2.name, s2.credits, s2.school, Student.count, Student.is_valid_credit(500))
```
'''),
dict(title="Encapsulation and properties", body=r'''
**Encapsulation** means hiding internal details and exposing a safe interface. Python has no `private` keyword; by convention a leading underscore `_name` means "internal, don't touch".

A `@property` lets you run code when an attribute is read or set, while users still write `obj.attr`.

```run
class Temperature:
    def __init__(self, celsius: float):
        self.celsius = celsius        # goes through the setter below

    @property
    def celsius(self) -> float:
        return self._celsius

    @celsius.setter
    def celsius(self, value: float) -> None:
        if value < -273.15:
            raise ValueError("below absolute zero")
        self._celsius = value

    @property
    def fahrenheit(self) -> float:    # computed, read-only
        return self._celsius * 9 / 5 + 32

t = Temperature(20)
t.celsius = 25
print(t.celsius, t.fahrenheit)
try:
    t.celsius = -300
except ValueError as e:
    print("rejected:", e)
```

> pro: Start with plain public attributes. Switch to a `@property` later only when you need validation or computation; callers' code does not change.
'''),
],
exercises=[
dict(title="Rectangle class", level=1,
task=r'''Create a class `Rectangle` with `width` and `height` attributes and methods `area()` and `perimeter()`.''',
starter=r'''class Rectangle:
    pass''',
tests=r'''r = Rectangle(3, 4)
check(r.width == 3 and r.height == 4, "attributes")
check(r.area() == 12 and r.perimeter() == 14, "area/perimeter")''',
solution=r'''class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)''',
hint="Store width/height in __init__ using self."),
dict(title="Counter class", level=1,
task=r'''Create `Counter` with `increment()`, `reset()` and a `value` attribute starting at 0.''',
starter=r'''class Counter:
    pass''',
tests=r'''c = Counter()
c.increment(); c.increment()
check(c.value == 2, "value should be 2")
c.reset()
check(c.value == 0, "value should be 0 after reset")
check(Counter().value == 0, "new counters start at 0")''',
solution=r'''class Counter:
    def __init__(self):
        self.value = 0

    def increment(self):
        self.value += 1

    def reset(self):
        self.value = 0''',
hint="self.value += 1"),
dict(title="Bank account", level=2,
task=r'''Create `Account(owner, balance=0)` with `deposit(amount)`, `withdraw(amount)` (raise `ValueError` for non-positive amounts or insufficient funds) and a `__str__` returning e.g. `"Ann: 50.00"`.''',
starter=r'''class Account:
    pass''',
tests=r'''a = Account("Ann")
a.deposit(80); a.withdraw(30)
check(a.balance == 50, "balance should be 50")
check(str(a) == "Ann: 50.00", "str should be 'Ann: 50.00'")
check(raises(ValueError, a.withdraw, 100), "overdraw must raise ValueError")
check(raises(ValueError, a.deposit, -5), "negative deposit must raise ValueError")''',
solution=r'''class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("amount must be positive")
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0 or amount > self.balance:
            raise ValueError("invalid amount")
        self.balance -= amount

    def __str__(self):
        return f"{self.owner}: {self.balance:.2f}"''',
hint="Validate, then change self.balance."),
dict(title="Instance counter", level=2,
task=r'''Create `Robot(name)` where the class attribute `population` counts how many robots were created.''',
starter=r'''class Robot:
    pass''',
tests=r'''start = Robot.population
Robot("a"); Robot("b")
check(Robot.population == start + 2, "population should grow by 2")
check(Robot("c").name == "c", "name attribute")''',
solution=r'''class Robot:
    population = 0

    def __init__(self, name):
        self.name = name
        Robot.population += 1''',
hint="Increment Robot.population in __init__."),
dict(title="Alternative constructor", level=2,
task=r'''Create `Point(x, y)` with a `@classmethod from_string(cls, s)` that parses `"3,4"`, and a method `distance_to_origin()`.''',
starter=r'''class Point:
    pass''',
tests=r'''p = Point.from_string("3,4")
check(isinstance(p, Point) and p.x == 3 and p.y == 4, "from_string is wrong")
check(approx(p.distance_to_origin(), 5), "distance should be 5")''',
solution=r'''class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    @classmethod
    def from_string(cls, s):
        x, y = s.split(",")
        return cls(float(x), float(y))

    def distance_to_origin(self):
        return (self.x ** 2 + self.y ** 2) ** 0.5''',
hint="return cls(float(x), float(y))"),
dict(title="Validated property", level=2,
task=r'''Create `Person(name, age)` where `age` is a property that raises `ValueError` when set to a negative number.''',
starter=r'''class Person:
    pass''',
tests=r'''p = Person("Ann", 30)
p.age = 31
check(p.age == 31, "age setter")
def setbad():
    p.age = -1
check(raises(ValueError, setbad), "negative age must raise ValueError")
check(raises(ValueError, Person, "Bo", -5), "constructor must validate too")''',
solution=r'''class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if value < 0:
            raise ValueError("age cannot be negative")
        self._age = value''',
hint="Assign self.age in __init__ so the setter validates it."),
dict(title="Read-only computed property", level=1,
task=r'''Create `Circle(radius)` with read-only properties `area` and `diameter`.''',
starter=r'''import math

class Circle:
    pass''',
tests=r'''import math as _m
c = Circle(2)
check(approx(c.area, _m.pi * 4) and c.diameter == 4, "area/diameter")
def setit():
    c.area = 1
check(raises(AttributeError, setit), "area must be read-only")''',
solution=r'''import math

class Circle:
    def __init__(self, radius):
        self.radius = radius

    @property
    def area(self):
        return math.pi * self.radius ** 2

    @property
    def diameter(self):
        return 2 * self.radius''',
hint="A property without a setter is read-only."),
dict(title="Shopping cart", level=3,
task=r'''Create `Cart` with `add(name, price, qty=1)`, `remove(name)`, `total()` and `count()` (total quantity). Adding an existing item increases its quantity.''',
starter=r'''class Cart:
    pass''',
tests=r'''c = Cart()
c.add("tea", 2.5, 2); c.add("cake", 4); c.add("tea", 2.5)
check(c.count() == 4, "count should be 4")
check(approx(c.total(), 11.5), "total should be 11.5")
c.remove("tea")
check(c.count() == 1 and approx(c.total(), 4), "after removing tea")''',
solution=r'''class Cart:
    def __init__(self):
        self.items = {}

    def add(self, name, price, qty=1):
        if name in self.items:
            self.items[name][1] += qty
        else:
            self.items[name] = [price, qty]

    def remove(self, name):
        self.items.pop(name, None)

    def total(self):
        return sum(price * qty for price, qty in self.items.values())

    def count(self):
        return sum(qty for _, qty in self.items.values())''',
hint="Store name -> [price, qty] in a dict."),
dict(title="Static helper", level=1,
task=r'''Add a `@staticmethod is_valid(email)` to class `User` that returns whether the email contains exactly one `@` with text on both sides.''',
starter=r'''class User:
    def __init__(self, email):
        self.email = email''',
tests=r'''check(User.is_valid("a@b.fi") is True, "a@b.fi is valid")
check(User.is_valid("@b.fi") is False and User.is_valid("a@@b") is False and User.is_valid("ab") is False, "invalid emails")''',
solution=r'''class User:
    def __init__(self, email):
        self.email = email

    @staticmethod
    def is_valid(email):
        parts = email.split("@")
        return len(parts) == 2 and all(parts)''',
hint="split(\"@\") must give two non-empty parts."),
dict(title="Stack class", level=2,
task=r'''Implement `Stack` with `push(x)`, `pop()` (raise `IndexError` when empty), `peek()`, `is_empty()` and `__len__`.''',
starter=r'''class Stack:
    pass''',
tests=r'''s = Stack()
check(s.is_empty() and len(s) == 0, "new stack is empty")
s.push(1); s.push(2)
check(s.peek() == 2 and len(s) == 2, "peek/len")
check(s.pop() == 2 and s.pop() == 1, "LIFO order")
check(raises(IndexError, s.pop), "pop on empty must raise IndexError")''',
solution=r'''class Stack:
    def __init__(self):
        self._items = []

    def push(self, x):
        self._items.append(x)

    def pop(self):
        if not self._items:
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        return self._items[-1]

    def is_empty(self):
        return not self._items

    def __len__(self):
        return len(self._items)''',
hint="Wrap a list."),
]))
