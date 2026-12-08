MODULES = []

MODULES.append(dict(
id="professional", title="Testing, Debugging & Professional Practice", level="Professional",
blurb="unittest, pytest style, doctest, logging, assertions, project layout, virtual environments, packaging and concurrency concepts.",
lessons=[
dict(title="Why and how to test", body=r'''
**Automated tests** are code that checks your code. They catch **regressions** (things that used to work breaking after a change) and let you change code with confidence.

- **Unit test**: checks one small piece (a function or class) in isolation.
- **Integration test**: checks several pieces working together.
- **TDD** (test-driven development): write the failing test first, then the code to make it pass, then clean up (**refactor**).

The standard library includes `unittest`:

```run
import unittest

def slugify(title: str) -> str:
    return "-".join(title.lower().split())

class TestSlugify(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(slugify("Hello World"), "hello-world")

    def test_extra_spaces(self):
        self.assertEqual(slugify("  A   B "), "a-b")

    def test_empty(self):
        self.assertEqual(slugify(""), "")

unittest.main(argv=["x"], exit=False, verbosity=2)
```
'''),
dict(title="pytest style", body=r'''
In industry the most popular framework is **pytest** (a third-party package installed with `pip install pytest`). Tests are plain functions using `assert`; pytest finds files named `test_*.py` and runs every `test_*` function.

```py
# test_pricing.py
import pytest
from pricing import apply_discount

def test_ten_percent():
    assert apply_discount(100, 0.1) == 90

@pytest.mark.parametrize("price, rate, expected", [(50, 0, 50), (80, 0.25, 60)])
def test_many(price, rate, expected):
    assert apply_discount(price, rate) == expected

def test_invalid_rate():
    with pytest.raises(ValueError):
        apply_discount(100, 1.5)
```

```text
$ pytest -q
....                                       [100%]
4 passed in 0.02s
```

> def: A **fixture** in pytest is a function providing test setup (a temporary folder, a database connection) that tests receive as parameters.

**doctest** runs examples written inside docstrings:

```run
def square(n: int) -> int:
    """Return n squared.

    >>> square(4)
    16
    >>> square(-3)
    9
    """
    return n * n

import doctest
print(doctest.testmod(verbose=False))
```
'''),
dict(title="Logging instead of print", body=r'''
`print()` is for program output. For diagnostic messages, professionals use the `logging` module: messages have **levels** (DEBUG < INFO < WARNING < ERROR < CRITICAL), timestamps, and can be routed to files or monitoring systems, and switched off without editing code.

```run
import logging, sys

logging.basicConfig(level=logging.INFO, stream=sys.stdout,
                    format="%(levelname)-8s %(name)s: %(message)s", force=True)
log = logging.getLogger("orders")

def place_order(qty: int) -> None:
    log.debug("not shown: level is INFO")
    if qty <= 0:
        log.warning("rejected order with qty=%d", qty)
        return
    log.info("order placed: %d items", qty)

place_order(3)
place_order(0)
try:
    1 / 0
except ZeroDivisionError:
    log.exception("unexpected failure")   # logs the traceback too
```

> pro: Pass values as arguments (`log.info("x=%d", x)`) instead of f-strings, so formatting only happens if the message is actually emitted.
'''),
dict(title="Debugging", body=r'''
- Read the traceback from the bottom up.
- Reproduce the bug with the smallest possible input, then write a test for it.
- Use `breakpoint()` to pause in the **debugger** `pdb` (or your IDE's debugger) and inspect variables step by step.
- `assert condition, "message"` documents assumptions; it raises `AssertionError` when false. (Asserts can be disabled with `python -O`, so never use them to validate user input.)

```run
def average(values):
    assert values, "average() needs at least one value"
    return sum(values) / len(values)

print(average([2, 4]))
try:
    average([])
except AssertionError as e:
    print("caught:", e)
```
'''),
dict(title="Project structure and tooling", body=r'''
A professional Python project typically looks like this (the **src layout**):

```text
my_project/
├── pyproject.toml        # project metadata, dependencies, tool settings
├── README.md
├── src/
│   └── my_project/
│       ├── __init__.py   # marks the folder as a package
│       ├── core.py
│       └── cli.py
└── tests/
    └── test_core.py
```

A **virtual environment** is an isolated folder containing its own Python and packages, so projects don't conflict:

```text
python -m venv .venv               # create
source .venv/bin/activate          # activate (Windows: .venv\Scripts\activate)
pip install requests pytest        # install packages from PyPI
pip freeze > requirements.txt      # record exact versions
```

> def: **PyPI** (Python Package Index) is the public repository of third-party packages. **pip** is the installer. Newer tools like **uv** and **Poetry** manage environments and dependencies together.

> pro: The usual quality toolchain: **Ruff** (lint + format), **mypy** (types), **pytest** (tests), **pre-commit** (runs all of these before every git commit), and **GitHub Actions** CI running them on every push.
'''),
dict(title="Concurrency concepts", body=r'''
**Concurrency** means making progress on several tasks at once. Python offers three models (they need a real machine, so these examples are read-only here):

| Tool | Best for | How |
| `threading` | I/O-bound work (network, disk) | OS threads; the **GIL** (Global Interpreter Lock) lets only one thread run Python bytecode at a time |
| `multiprocessing` | CPU-bound work (heavy maths) | separate processes, each with its own interpreter, so true parallelism |
| `asyncio` | many network connections | one thread, cooperative tasks that `await` while waiting |

```py
import asyncio

async def fetch(name: str, delay: float) -> str:
    await asyncio.sleep(delay)          # pretend network wait
    return f"{name} done"

async def main() -> None:
    results = await asyncio.gather(fetch("a", 1), fetch("b", 1), fetch("c", 1))
    print(results)                      # takes ~1 s total, not 3 s

asyncio.run(main())
```

```py
from concurrent.futures import ThreadPoolExecutor

def download(url: str) -> int:
    ...  # e.g. requests.get(url).status_code

with ThreadPoolExecutor(max_workers=8) as pool:
    codes = list(pool.map(download, urls))
```

> def: **I/O-bound** = the program mostly waits for input/output. **CPU-bound** = the program mostly computes.
'''),
],
exercises=[
dict(title="Write unittest tests", level=2,
task=r'''Complete `TestMaxOf` with at least **three** test methods for the given `max_of` function (normal list, negatives, single item). The checker runs your tests and also tests your test class against a broken implementation.''',
starter=r'''import unittest

def max_of(values):
    best = values[0]
    for v in values[1:]:
        if v > best:
            best = v
    return best

class TestMaxOf(unittest.TestCase):
    def test_normal(self):
        pass
''',
tests=r'''import unittest as _u, io as _io
def _run(cls):
    suite = _u.defaultTestLoader.loadTestsFromTestCase(cls)
    return _u.TextTestRunner(stream=_io.StringIO(), verbosity=0).run(suite)
r = _run(TestMaxOf)
check(r.testsRun >= 3, "write at least 3 test methods (found %d)" % r.testsRun)
check(r.wasSuccessful(), "your tests should pass for the correct max_of")
_g = TestMaxOf.test_normal.__globals__
_orig = _g["max_of"]
_g["max_of"] = lambda values: values[0]
bad = _run(TestMaxOf)
_g["max_of"] = _orig
check(not bad.wasSuccessful(), "your tests should FAIL for a broken max_of that returns the first item")''',
solution=r'''import unittest

def max_of(values):
    best = values[0]
    for v in values[1:]:
        if v > best:
            best = v
    return best

class TestMaxOf(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(max_of([3, 9, 2]), 9)

    def test_negatives(self):
        self.assertEqual(max_of([-5, -2, -9]), -2)

    def test_single(self):
        self.assertEqual(max_of([7]), 7)''',
hint="self.assertEqual(max_of([3, 9, 2]), 9)"),
dict(title="assertRaises", level=2,
task=r'''Write `TestWithdraw` with a test method using `self.assertRaises(ValueError)` as a context manager for `withdraw(10, 20)`, and one checking a valid withdrawal.''',
starter=r'''import unittest

def withdraw(balance, amount):
    if amount > balance:
        raise ValueError("insufficient funds")
    return balance - amount
''',
tests=r'''import unittest as _u, io as _io
r = _u.TextTestRunner(stream=_io.StringIO()).run(_u.defaultTestLoader.loadTestsFromTestCase(TestWithdraw))
check(r.testsRun >= 2 and r.wasSuccessful(), "need 2 passing tests")
check("assertRaises" in SOURCE, "use assertRaises")''',
solution=r'''import unittest

def withdraw(balance, amount):
    if amount > balance:
        raise ValueError("insufficient funds")
    return balance - amount

class TestWithdraw(unittest.TestCase):
    def test_too_much(self):
        with self.assertRaises(ValueError):
            withdraw(10, 20)

    def test_ok(self):
        self.assertEqual(withdraw(10, 3), 7)''',
hint="with self.assertRaises(ValueError):"),
dict(title="Doctest", level=1,
task=r'''Add a docstring with at least two `>>>` examples to `cube(n)` that pass under `doctest`.''',
starter=r'''def cube(n):
    return n ** 3''',
tests=r'''import doctest as _d
finder = _d.DocTestFinder()
runner = _d.DocTestRunner(verbose=False)
tests_found = finder.find(cube, "cube", globs={"cube": cube})
n = sum(len(t.examples) for t in tests_found)
for t in tests_found:
    runner.run(t, out=lambda s: None)
check(n >= 2, "write at least two >>> examples")
check(runner.failures == 0, "your doctest examples must pass")''',
solution=r'''def cube(n):
    """Return n cubed.

    >>> cube(2)
    8
    >>> cube(-3)
    -27
    """
    return n ** 3''',
hint=">>> cube(2)\n8"),
dict(title="Find the bug", level=2,
task=r'''`median` gives wrong answers for even-length lists and modifies the caller's list. Fix both bugs.''',
starter=r'''def median(values):
    values.sort()
    mid = len(values) // 2
    return values[mid]''',
tests=r'''data = [5, 1, 3]
check(median(data) == 3, "odd length")
check(data == [5, 1, 3], "must not modify the input list")
check(median([4, 1, 3, 2]) == 2.5, "even length: average of the two middle values")''',
solution=r'''def median(values):
    ordered = sorted(values)
    mid = len(ordered) // 2
    if len(ordered) % 2 == 0:
        return (ordered[mid - 1] + ordered[mid]) / 2
    return ordered[mid]''',
hint="sorted() returns a copy; handle even lengths."),
dict(title="Use logging", level=2,
task=r'''Rewrite `process(items)` to use a logger named `"app"`: log `"processing N items"` at INFO and each negative item at WARNING (`"negative item: X"`). Return the sum of non-negative items. Do not use print.''',
starter=r'''import logging

def process(items):
    print("processing", len(items), "items")
    total = 0
    for x in items:
        if x < 0:
            print("negative item:", x)
            continue
        total += x
    return total''',
tests=r'''import logging as _l
class _H(_l.Handler):
    def __init__(self):
        super().__init__(); self.records = []
    def emit(self, record):
        self.records.append((record.levelname, record.getMessage()))
h = _H(); lg = _l.getLogger("app"); lg.addHandler(h); lg.setLevel(_l.DEBUG)
res = process([1, -2, 3])
lg.removeHandler(h)
check(res == 4, "result should be 4")
check(("INFO", "processing 3 items") in h.records, "INFO 'processing 3 items' missing")
check(("WARNING", "negative item: -2") in h.records, "WARNING 'negative item: -2' missing")
check("print(" not in SOURCE, "do not use print")''',
solution=r'''import logging

log = logging.getLogger("app")

def process(items):
    log.info("processing %d items", len(items))
    total = 0
    for x in items:
        if x < 0:
            log.warning("negative item: %s", x)
            continue
        total += x
    return total''',
hint="log = logging.getLogger(\"app\"); log.info(...)"),
dict(title="Refactor duplicated code", level=2,
task=r'''Refactor: replace the three near-identical functions with one function `fmt_price(amount, currency)` supporting `"EUR"` → `"12.50 €"`, `"USD"` → `"$12.50"`, `"GBP"` → `"£12.50"`, raising `ValueError` for others.''',
starter=r'''def eur(a):
    return f"{a:.2f} €"

def usd(a):
    return f"${a:.2f}"

def gbp(a):
    return f"£{a:.2f}"''',
tests=r'''check(fmt_price(12.5, "EUR") == "12.50 €" and fmt_price(12.5, "USD") == "$12.50" and fmt_price(12.5, "GBP") == "£12.50", "formats")
check(raises(ValueError, fmt_price, 1, "XYZ"), "unknown currency must raise ValueError")''',
solution=r'''FORMATS = {"EUR": "{:.2f} €", "USD": "${:.2f}", "GBP": "£{:.2f}"}

def fmt_price(amount, currency):
    try:
        return FORMATS[currency].format(amount)
    except KeyError:
        raise ValueError(f"unsupported currency: {currency}") from None''',
hint="A dict of format templates."),
dict(title="Defensive config loader", level=3,
task=r'''Write `load_config(text)` parsing lines `key=value` into a dict. Skip blank lines and lines starting with `#`. Strip spaces. Raise `ValueError` with the **line number** in the message (e.g. `"line 3: missing '='"`) for malformed lines.''',
starter=r'''def load_config(text):
    pass''',
tests=r'''cfg = load_config("# comment\nhost = uef.fi\n\nport=8080\n")
check(cfg == {"host": "uef.fi", "port": "8080"}, "parsed config is wrong: %r" % (cfg,))
try:
    load_config("a=1\nb=2\nbroken")
    check(False, "malformed line should raise ValueError")
except ValueError as e:
    check("line 3" in str(e), "message should mention line 3")''',
solution=r'''def load_config(text):
    config = {}
    for number, line in enumerate(text.splitlines(), start=1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            raise ValueError(f"line {number}: missing '='")
        key, value = line.split("=", 1)
        config[key.strip()] = value.strip()
    return config''',
hint="enumerate(text.splitlines(), start=1)"),
dict(title="Parametrized checks", level=2,
task=r'''Write `run_cases(func, cases)` where `cases` is a list of `(args_tuple, expected)`. Return a list of indexes of failing cases (wrong result or exception).''',
starter=r'''def run_cases(func, cases):
    pass''',
tests=r'''def div(a, b):
    return a / b
check(run_cases(div, [((6, 3), 2), ((1, 0), 0), ((5, 2), 3)]) == [1, 2], "expected [1, 2]")''',
solution=r'''def run_cases(func, cases):
    failures = []
    for i, (args, expected) in enumerate(cases):
        try:
            if func(*args) != expected:
                failures.append(i)
        except Exception:
            failures.append(i)
    return failures''',
hint="for i, (args, expected) in enumerate(cases):"),
]))

MODULES.append(dict(
id="algorithms", title="Algorithms & Performance", level="Professional",
blurb="Big-O, searching, sorting, recursion vs iteration, heapq, bisect, graphs and profiling.",
lessons=[
dict(title="Big-O notation", body=r'''
**Big-O notation** describes how an algorithm's running time (or memory) grows as the input size `n` grows, ignoring constant factors.

| Big-O | Name | Example |
| O(1) | constant | dict lookup, `list.append` |
| O(log n) | logarithmic | binary search |
| O(n) | linear | `x in list`, one loop |
| O(n log n) | linearithmic | `sorted()` (Timsort) |
| O(n²) | quadratic | nested loops over the same data |
| O(2ⁿ) | exponential | naive recursive Fibonacci |

```run
import time
data_list = list(range(200_000))
data_set = set(data_list)

t = time.perf_counter()
for _ in range(200):
    199_999 in data_list           # O(n) each
print(f"list: {time.perf_counter() - t:.4f}s")
t = time.perf_counter()
for _ in range(200):
    199_999 in data_set            # O(1) each
print(f"set:  {time.perf_counter() - t:.6f}s")
```

> pro: Choosing the right data structure (set/dict instead of list for lookups) is usually the biggest performance win in Python.
'''),
dict(title="Searching and sorting", body=r'''
```run
import bisect

def binary_search(items: list[int], target: int) -> int:
    lo, hi = 0, len(items) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

def insertion_sort(a: list[int]) -> list[int]:
    a = a[:]
    for i in range(1, len(a)):
        key, j = a[i], i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a

nums = [1, 4, 7, 9, 13]
print(binary_search(nums, 9), insertion_sort([5, 2, 8, 1]))
bisect.insort(nums, 8)                 # keep a list sorted while inserting
print(nums, bisect.bisect_left(nums, 9))
```
'''),
dict(title="Heaps and graphs", body=r'''
A **heap** is a tree-based structure where the smallest item is always at the top. `heapq` implements a min-heap on a plain list: push/pop in O(log n). Used for priority queues and "top k" problems.

A **graph** is a set of **nodes** (vertices) connected by **edges**. In Python it is usually stored as an **adjacency list**: a dict mapping each node to its neighbours. **BFS** (breadth-first search) explores level by level and finds shortest paths in unweighted graphs.

```run
import heapq
from collections import deque

tasks = []
heapq.heappush(tasks, (2, "write tests"))
heapq.heappush(tasks, (1, "fix bug"))
heapq.heappush(tasks, (3, "refactor"))
print(heapq.heappop(tasks), heapq.nlargest(2, [5, 1, 9, 3]))

graph = {"A": ["B", "C"], "B": ["D"], "C": ["D", "E"], "D": ["F"], "E": ["F"], "F": []}

def bfs_path(g: dict, start: str, goal: str) -> list[str] | None:
    queue = deque([[start]])
    seen = {start}
    while queue:
        path = queue.popleft()
        if path[-1] == goal:
            return path
        for nxt in g[path[-1]]:
            if nxt not in seen:
                seen.add(nxt)
                queue.append(path + [nxt])
    return None

print(bfs_path(graph, "A", "F"))
```
'''),
dict(title="Measuring performance", body=r'''
Never guess what is slow: **measure**. `timeit` times small snippets reliably; `cProfile` shows where a whole program spends its time.

```run
import timeit
print(timeit.timeit("''.join(str(i) for i in range(1000))", number=500))
print(timeit.timeit("s = ''\nfor i in range(1000): s += str(i)", number=500))
print(timeit.timeit("[i*i for i in range(1000)]", number=500))
print(timeit.timeit("list(map(lambda i: i*i, range(1000)))", number=500))
```
'''),
],
exercises=[
dict(title="Linear search", level=1,
task=r'''Write `linear_search(items, target)` returning the index or `-1` (no `.index()`).''',
starter=r'''def linear_search(items, target):
    pass''',
tests=r'''check(linear_search([4, 2, 7], 7) == 2 and linear_search([], 1) == -1 and linear_search([1], 3) == -1, "linear_search is wrong")
check(".index(" not in SOURCE, "do not use .index()")''',
solution=r'''def linear_search(items, target):
    for i, item in enumerate(items):
        if item == target:
            return i
    return -1''',
hint="enumerate"),
dict(title="Iterative binary search", level=2,
task=r'''Write `binary_search(items, target)` (iterative) returning the index or `-1`.''',
starter=r'''def binary_search(items, target):
    pass''',
tests=r'''data = list(range(0, 100, 3))
check(all(binary_search(data, v) == i for i, v in enumerate(data)), "found indexes")
check(binary_search(data, 4) == -1 and binary_search([], 4) == -1, "missing -> -1")''',
solution=r'''def binary_search(items, target):
    lo, hi = 0, len(items) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1''',
hint="lo, hi pointers; while lo <= hi."),
dict(title="Bubble sort", level=1,
task=r'''Write `bubble_sort(items)` returning a new sorted list. Stop early if a pass makes no swaps.''',
starter=r'''def bubble_sort(items):
    pass''',
tests=r'''import random as _r
d = [_r.randint(0, 99) for _ in range(50)]
check(bubble_sort(d) == sorted(d), "result is not sorted correctly")
check(bubble_sort([]) == [], "empty")
check("sorted(" not in SOURCE and ".sort(" not in SOURCE, "implement it yourself")''',
solution=r'''def bubble_sort(items):
    a = list(items)
    for end in range(len(a) - 1, 0, -1):
        swapped = False
        for i in range(end):
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                swapped = True
        if not swapped:
            break
    return a''',
hint="Swap neighbours that are out of order."),
dict(title="Merge sort", level=3,
task=r'''Write recursive `merge_sort(items)` (O(n log n)) returning a new list.''',
starter=r'''def merge_sort(items):
    pass''',
tests=r'''import random as _r
d = [_r.randint(-50, 50) for _ in range(200)]
check(merge_sort(d) == sorted(d) and merge_sort([]) == [] and merge_sort([1]) == [1], "merge_sort is wrong")
check("sorted(" not in SOURCE and ".sort(" not in SOURCE, "implement it yourself")''',
solution=r'''def merge_sort(items):
    if len(items) <= 1:
        return list(items)
    mid = len(items) // 2
    left, right = merge_sort(items[:mid]), merge_sort(items[mid:])
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    return out + left[i:] + right[j:]''',
hint="Split, sort both halves recursively, merge."),
dict(title="Top k with heapq", level=2,
task=r'''Write `top_k(nums, k)` returning the `k` largest numbers in descending order using `heapq`.''',
starter=r'''import heapq

def top_k(nums, k):
    pass''',
tests=r'''check(top_k([5, 1, 9, 3, 7], 3) == [9, 7, 5], "expected [9, 7, 5]")
check("heapq" in SOURCE, "use heapq")''',
solution=r'''import heapq

def top_k(nums, k):
    return heapq.nlargest(k, nums)''',
hint="heapq.nlargest"),
dict(title="Priority task queue", level=2,
task=r'''Write class `TaskQueue` with `add(priority, name)` and `next()` returning the name with the **lowest** priority number (ties: the earliest added). Use `heapq`.''',
starter=r'''import heapq

class TaskQueue:
    pass''',
tests=r'''q = TaskQueue()
q.add(2, "b"); q.add(1, "a"); q.add(2, "c"); q.add(1, "z")
check([q.next() for _ in range(4)] == ["a", "z", "b", "c"], "order is wrong")''',
solution=r'''import heapq
import itertools

class TaskQueue:
    def __init__(self):
        self._heap = []
        self._counter = itertools.count()

    def add(self, priority, name):
        heapq.heappush(self._heap, (priority, next(self._counter), name))

    def next(self):
        return heapq.heappop(self._heap)[2]''',
hint="Push (priority, counter, name) so ties keep insertion order."),
dict(title="Shortest path (BFS)", level=3,
task=r'''Write `shortest_path_len(graph, start, goal)` returning the number of edges on the shortest path in an unweighted graph (adjacency dict), or `-1` if unreachable.''',
starter=r'''from collections import deque

def shortest_path_len(graph, start, goal):
    pass''',
tests=r'''g = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": ["E"], "E": [], "X": []}
check(shortest_path_len(g, "A", "E") == 3, "A->E should be 3")
check(shortest_path_len(g, "A", "A") == 0, "A->A should be 0")
check(shortest_path_len(g, "A", "X") == -1, "unreachable -> -1")''',
solution=r'''from collections import deque

def shortest_path_len(graph, start, goal):
    queue = deque([(start, 0)])
    seen = {start}
    while queue:
        node, dist = queue.popleft()
        if node == goal:
            return dist
        for nxt in graph.get(node, []):
            if nxt not in seen:
                seen.add(nxt)
                queue.append((nxt, dist + 1))
    return -1''',
hint="BFS with (node, distance) pairs."),
dict(title="Count islands (DFS)", level=3,
task=r'''Write `count_islands(grid)` for a list of strings of `"#"` (land) and `"."` (water); count groups of land connected up/down/left/right.''',
starter=r'''def count_islands(grid):
    pass''',
tests=r'''g = ["##..#",
     "#...#",
     "..#..",
     "....#"]
check(count_islands(g) == 4, "expected 4 islands")
check(count_islands([]) == 0, "empty grid")''',
solution=r'''def count_islands(grid):
    rows = len(grid)
    cols = len(grid[0]) if rows else 0
    seen = set()

    def sink(r, c):
        stack = [(r, c)]
        while stack:
            r, c = stack.pop()
            if (r, c) in seen or not (0 <= r < rows and 0 <= c < cols) or grid[r][c] != "#":
                continue
            seen.add((r, c))
            stack.extend([(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)])

    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "#" and (r, c) not in seen:
                count += 1
                sink(r, c)
    return count''',
hint="For each unvisited land cell, flood-fill its island and count 1."),
dict(title="O(n) duplicate check", level=1,
task=r'''Write `has_duplicates(items)` in O(n) time using a set.''',
starter=r'''def has_duplicates(items):
    pass''',
tests=r'''check(has_duplicates([1, 2, 3, 2]) is True and has_duplicates([1, 2, 3]) is False, "has_duplicates is wrong")
import time as _t
big = list(range(300_000))
t0 = _t.perf_counter(); has_duplicates(big)
check(_t.perf_counter() - t0 < 1.0, "too slow: use a set")''',
solution=r'''def has_duplicates(items):
    return len(set(items)) != len(items)''',
hint="Compare len(set(items)) with len(items)."),
dict(title="Memoized grid paths", level=3,
task=r'''Write `grid_paths(r, c)` = number of paths from top-left to bottom-right of an r×c grid moving only right or down. Must handle `grid_paths(18, 18)` quickly (use `functools.lru_cache` or dynamic programming).''',
starter=r'''def grid_paths(r, c):
    pass''',
tests=r'''check(grid_paths(2, 2) == 2 and grid_paths(3, 3) == 6 and grid_paths(1, 5) == 1, "small grids")
check(grid_paths(18, 18) == 2333606220, "grid_paths(18, 18)")''',
solution=r'''from functools import lru_cache

@lru_cache(maxsize=None)
def grid_paths(r, c):
    if r == 1 or c == 1:
        return 1
    return grid_paths(r - 1, c) + grid_paths(r, c - 1)''',
hint="paths(r, c) = paths(r-1, c) + paths(r, c-1)"),
]))

MODULES.append(dict(
id="capstone", title="Capstone Projects", level="Professional",
blurb="Bigger, realistic projects that combine everything: classes, data structures, files, errors and tests.",
lessons=[
dict(title="How to approach a project", body=r'''
Professional developers break a project into steps:

1. **Clarify requirements**: what goes in, what comes out, what are the edge cases (empty input, invalid data, duplicates)?
2. **Design the data model**: which classes or data structures hold the state?
3. **Write the public interface** (function and method signatures with type hints and docstrings) before the bodies.
4. **Implement in small steps**, running the tests after each one.
5. **Refactor**: remove duplication, improve names, keep functions short.

The projects below each have a specification and a hidden test suite, like a real code review. Press **Check** often.

> tip: Read the task twice and copy the exact method names. A test suite talks to your code only through its public interface.
'''),
],
exercises=[
dict(title="Library management system", level=3,
task=r'''Build a library:

- dataclass `Book(isbn: str, title: str, author: str)`.
- class `Library` with: `add_book(book)` (raise `ValueError` on duplicate ISBN), `checkout(isbn, member)` (raise `KeyError` if unknown ISBN, `ValueError` if already checked out), `return_book(isbn)`, `available()` → list of titles sorted alphabetically, `loans_of(member)` → list of ISBNs.''',
starter=r'''from dataclasses import dataclass

@dataclass
class Book:
    isbn: str
    title: str
    author: str

class Library:
    def __init__(self):
        pass
''',
tests=r'''lib = Library()
lib.add_book(Book("1", "Dune", "Herbert"))
lib.add_book(Book("2", "Emma", "Austen"))
lib.add_book(Book("3", "Beloved", "Morrison"))
check(raises(ValueError, lib.add_book, Book("1", "X", "Y")), "duplicate ISBN must raise ValueError")
lib.checkout("1", "ann")
check(raises(ValueError, lib.checkout, "1", "bo"), "double checkout must raise ValueError")
check(raises(KeyError, lib.checkout, "99", "bo"), "unknown ISBN must raise KeyError")
check(lib.available() == ["Beloved", "Emma"], "available() is wrong: %r" % (lib.available(),))
lib.checkout("3", "ann")
check(sorted(lib.loans_of("ann")) == ["1", "3"], "loans_of('ann')")
lib.return_book("1")
check(lib.available() == ["Dune", "Emma"] and lib.loans_of("ann") == ["3"], "after return")''',
solution=r'''from dataclasses import dataclass

@dataclass
class Book:
    isbn: str
    title: str
    author: str

class Library:
    def __init__(self):
        self.books = {}
        self.loans = {}

    def add_book(self, book):
        if book.isbn in self.books:
            raise ValueError(f"duplicate ISBN {book.isbn}")
        self.books[book.isbn] = book

    def checkout(self, isbn, member):
        if isbn not in self.books:
            raise KeyError(isbn)
        if isbn in self.loans:
            raise ValueError("already checked out")
        self.loans[isbn] = member

    def return_book(self, isbn):
        self.loans.pop(isbn, None)

    def available(self):
        return sorted(b.title for i, b in self.books.items() if i not in self.loans)

    def loans_of(self, member):
        return [i for i, m in self.loans.items() if m == member]''',
hint="Keep books: isbn -> Book and loans: isbn -> member."),
dict(title="LRU cache", level=3,
task=r'''Implement `LRUCache(capacity)` with `get(key)` (return value or `None`, and mark as recently used) and `put(key, value)` (evict the **least recently used** key when over capacity). Both O(1): use `collections.OrderedDict`.''',
starter=r'''from collections import OrderedDict

class LRUCache:
    pass''',
tests=r'''c = LRUCache(2)
c.put("a", 1); c.put("b", 2)
check(c.get("a") == 1, "get a")
c.put("c", 3)          # evicts b (a was used recently)
check(c.get("b") is None and c.get("c") == 3 and c.get("a") == 1, "eviction order is wrong")
c.put("a", 10)
check(c.get("a") == 10, "update existing key")''',
solution=r'''from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.data = OrderedDict()

    def get(self, key):
        if key not in self.data:
            return None
        self.data.move_to_end(key)
        return self.data[key]

    def put(self, key, value):
        self.data[key] = value
        self.data.move_to_end(key)
        if len(self.data) > self.capacity:
            self.data.popitem(last=False)''',
hint="move_to_end() and popitem(last=False)"),
dict(title="Expression calculator", level=3,
task=r'''Write `evaluate(expr)` for strings with non-negative integers, `+ - * /`, parentheses and spaces, respecting precedence. Don't use `eval`. Example: `"2 * (3 + 4) - 10 / 5"` → `12.0`.''',
starter=r'''def evaluate(expr):
    pass''',
tests=r'''check(approx(evaluate("2 * (3 + 4) - 10 / 5"), 12.0), "2 * (3 + 4) - 10 / 5")
check(approx(evaluate("1 + 2 * 3"), 7) and approx(evaluate("(1 + 2) * 3"), 9), "precedence")
check(approx(evaluate("100"), 100) and approx(evaluate("8 - 3 - 2"), 3), "left associativity")
check("eval(" not in SOURCE, "do not use eval")''',
solution=r'''def evaluate(expr):
    tokens = []
    i = 0
    while i < len(expr):
        ch = expr[i]
        if ch.isdigit():
            j = i
            while j < len(expr) and expr[j].isdigit():
                j += 1
            tokens.append(int(expr[i:j]))
            i = j
            continue
        if ch in "+-*/()":
            tokens.append(ch)
        i += 1
    pos = 0

    def peek():
        return tokens[pos] if pos < len(tokens) else None

    def take():
        nonlocal pos
        pos += 1
        return tokens[pos - 1]

    def expression():
        value = term()
        while peek() in ("+", "-"):
            value = value + term() if take() == "+" else value - term()
        return value

    def term():
        value = factor()
        while peek() in ("*", "/"):
            value = value * factor() if take() == "*" else value / factor()
        return value

    def factor():
        tok = take()
        if tok == "(":
            value = expression()
            take()
            return value
        return tok

    return expression()''',
hint="Tokenize, then a recursive-descent parser: expression -> term -> factor."),
dict(title="Inventory report from CSV", level=3,
task=r'''Write `report(csv_text)` taking CSV text with header `sku,name,qty,price`. Return a dict with: `"total_value"` (sum qty*price, rounded to 2), `"low_stock"` (sorted list of names with qty < 5), `"errors"` (list of 1-based data-row numbers whose qty/price can't be parsed; skip those rows).''',
starter=r'''import csv
import io

def report(csv_text):
    pass''',
tests=r'''data = "sku,name,qty,price\nA1,Pen,10,1.5\nB2,Ink,2,7\nC3,Pad,x,3\nD4,Clip,4,0.25\n"
r = report(data)
check(r["total_value"] == 30.0, "total_value should be 30.0, got %r" % (r.get("total_value"),))
check(r["low_stock"] == ["Clip", "Ink"], "low_stock is wrong")
check(r["errors"] == [3], "errors should be [3]")''',
solution=r'''import csv
import io

def report(csv_text):
    total = 0.0
    low = []
    errors = []
    for n, row in enumerate(csv.DictReader(io.StringIO(csv_text)), start=1):
        try:
            qty = int(row["qty"])
            price = float(row["price"])
        except ValueError:
            errors.append(n)
            continue
        total += qty * price
        if qty < 5:
            low.append(row["name"])
    return {"total_value": round(total, 2), "low_stock": sorted(low), "errors": errors}''',
hint="csv.DictReader(io.StringIO(text)), enumerate from 1."),
dict(title="To-do manager with JSON", level=3,
task=r'''Build `TodoList` with `add(title) -> int` (returns a new id starting from 1), `complete(id)` (raise `KeyError` if unknown), `pending()` → list of titles not done (in id order), `to_json()` → JSON string and `@classmethod from_json(text)` that restores an equal list (ids continue correctly after loading).''',
starter=r'''import json

class TodoList:
    pass''',
tests=r'''t = TodoList()
a = t.add("study DSA"); b = t.add("gym"); c = t.add("cook")
check((a, b, c) == (1, 2, 3), "ids should be 1, 2, 3")
t.complete(2)
check(t.pending() == ["study DSA", "cook"], "pending is wrong")
check(raises(KeyError, t.complete, 99), "unknown id must raise KeyError")
t2 = TodoList.from_json(t.to_json())
check(t2.pending() == ["study DSA", "cook"], "restored pending is wrong")
check(t2.add("read") == 4, "ids must continue after loading")''',
solution=r'''import json

class TodoList:
    def __init__(self):
        self.items = {}
        self.next_id = 1

    def add(self, title):
        item_id = self.next_id
        self.items[item_id] = {"title": title, "done": False}
        self.next_id += 1
        return item_id

    def complete(self, item_id):
        if item_id not in self.items:
            raise KeyError(item_id)
        self.items[item_id]["done"] = True

    def pending(self):
        return [i["title"] for _, i in sorted(self.items.items()) if not i["done"]]

    def to_json(self):
        return json.dumps({"next_id": self.next_id, "items": self.items})

    @classmethod
    def from_json(cls, text):
        data = json.loads(text)
        todo = cls()
        todo.next_id = data["next_id"]
        todo.items = {int(k): v for k, v in data["items"].items()}
        return todo''',
hint="JSON object keys are always strings: convert back with int()."),
dict(title="Bank with transaction log", level=3,
task=r'''Build `Bank` with `open(owner) -> account_no` (starting at 1000), `deposit(no, amount)`, `withdraw(no, amount)`, `transfer(src, dst, amount)` and `balance(no)`. Invalid amounts (≤0) → `ValueError`, unknown account → `KeyError`, insufficient funds → custom `InsufficientFunds(Exception)`. A failed transfer must change nothing. `history(no)` returns a list of tuples like `("deposit", 50)`, `("withdraw", 20)`, `("transfer_out", 10)`, `("transfer_in", 10)`.''',
starter=r'''class InsufficientFunds(Exception):
    pass

class Bank:
    pass''',
tests=r'''b = Bank()
x = b.open("ann"); y = b.open("bo")
check((x, y) == (1000, 1001), "account numbers should start at 1000")
b.deposit(x, 100); b.withdraw(x, 30); b.transfer(x, y, 50)
check(b.balance(x) == 20 and b.balance(y) == 50, "balances")
check(raises(InsufficientFunds, b.transfer, x, y, 999), "insufficient funds")
check(b.balance(x) == 20 and b.balance(y) == 50, "failed transfer must change nothing")
check(raises(ValueError, b.deposit, x, 0) and raises(KeyError, b.balance, 5), "validation")
check(b.history(x) == [("deposit", 100), ("withdraw", 30), ("transfer_out", 50)], "history of x")
check(b.history(y) == [("transfer_in", 50)], "history of y")''',
solution=r'''class InsufficientFunds(Exception):
    pass

class Bank:
    def __init__(self):
        self._balances = {}
        self._history = {}
        self._next = 1000

    def open(self, owner):
        no = self._next
        self._next += 1
        self._balances[no] = 0
        self._history[no] = []
        return no

    def _check(self, no, amount=None):
        if no not in self._balances:
            raise KeyError(no)
        if amount is not None and amount <= 0:
            raise ValueError("amount must be positive")

    def balance(self, no):
        self._check(no)
        return self._balances[no]

    def deposit(self, no, amount):
        self._check(no, amount)
        self._balances[no] += amount
        self._history[no].append(("deposit", amount))

    def withdraw(self, no, amount):
        self._check(no, amount)
        if amount > self._balances[no]:
            raise InsufficientFunds(no)
        self._balances[no] -= amount
        self._history[no].append(("withdraw", amount))

    def transfer(self, src, dst, amount):
        self._check(src, amount)
        self._check(dst)
        if amount > self._balances[src]:
            raise InsufficientFunds(src)
        self._balances[src] -= amount
        self._balances[dst] += amount
        self._history[src].append(("transfer_out", amount))
        self._history[dst].append(("transfer_in", amount))

    def history(self, no):
        self._check(no)
        return list(self._history[no])''',
hint="Validate everything before changing any balance."),
dict(title="Matrix class", level=3,
task=r'''Build `Matrix(rows)` (list of lists) with `shape` property `(r, c)`, `+` (same shape, else `ValueError`), `@` matrix multiplication via `__matmul__` (else `ValueError`), `transpose()`, `==`, and `__repr__`.''',
starter=r'''class Matrix:
    pass''',
tests=r'''A = Matrix([[1, 2], [3, 4]]); B = Matrix([[5, 6], [7, 8]])
check(A.shape == (2, 2), "shape")
check(A + B == Matrix([[6, 8], [10, 12]]), "addition")
check(A @ B == Matrix([[19, 22], [43, 50]]), "multiplication")
check(Matrix([[1, 2, 3]]).transpose() == Matrix([[1], [2], [3]]), "transpose")
check(raises(ValueError, lambda: A + Matrix([[1, 2, 3]])), "shape mismatch on +")
check(raises(ValueError, lambda: A @ Matrix([[1, 2, 3]] * 3)), "shape mismatch on @")''',
solution=r'''class Matrix:
    def __init__(self, rows):
        self.rows = [list(r) for r in rows]

    @property
    def shape(self):
        return len(self.rows), len(self.rows[0]) if self.rows else 0

    def __add__(self, other):
        if self.shape != other.shape:
            raise ValueError("shape mismatch")
        return Matrix([[a + b for a, b in zip(r1, r2)] for r1, r2 in zip(self.rows, other.rows)])

    def __matmul__(self, other):
        if self.shape[1] != other.shape[0]:
            raise ValueError("shape mismatch")
        cols = list(zip(*other.rows))
        return Matrix([[sum(a * b for a, b in zip(row, col)) for col in cols] for row in self.rows])

    def transpose(self):
        return Matrix([list(c) for c in zip(*self.rows)])

    def __eq__(self, other):
        return isinstance(other, Matrix) and self.rows == other.rows

    def __repr__(self):
        return f"Matrix({self.rows})"''',
hint="zip(*rows) gives columns."),
dict(title="Event scheduler", level=3,
task=r'''Write `Scheduler` with `book(name, start, end)` using `"HH:MM"` strings. Reject (raise `ValueError`) if `end <= start` or the slot overlaps an existing booking (touching ends is fine). `free_slots(day_start, day_end)` returns a list of `("HH:MM", "HH:MM")` gaps in order.''',
starter=r'''class Scheduler:
    pass''',
tests=r'''s = Scheduler()
s.book("standup", "09:00", "09:15")
s.book("lecture", "10:00", "12:00")
check(raises(ValueError, s.book, "x", "11:30", "12:30"), "overlap must raise")
check(raises(ValueError, s.book, "x", "13:00", "12:00"), "end before start must raise")
s.book("lunch", "12:00", "12:30")
check(s.free_slots("08:00", "16:00") == [("08:00", "09:00"), ("09:15", "10:00"), ("12:30", "16:00")], "free slots: %r" % (s.free_slots("08:00", "16:00"),))''',
solution=r'''def to_min(t):
    h, m = map(int, t.split(":"))
    return h * 60 + m

def to_str(m):
    return f"{m // 60:02d}:{m % 60:02d}"

class Scheduler:
    def __init__(self):
        self.bookings = []

    def book(self, name, start, end):
        s, e = to_min(start), to_min(end)
        if e <= s:
            raise ValueError("end must be after start")
        for _, bs, be in self.bookings:
            if s < be and bs < e:
                raise ValueError(f"overlaps with existing booking")
        self.bookings.append((name, s, e))
        self.bookings.sort(key=lambda b: b[1])

    def free_slots(self, day_start, day_end):
        cur, end = to_min(day_start), to_min(day_end)
        slots = []
        for _, s, e in self.bookings:
            if s > cur:
                slots.append((to_str(cur), to_str(min(s, end))))
            cur = max(cur, e)
        if cur < end:
            slots.append((to_str(cur), to_str(end)))
        return slots''',
hint="Convert times to minutes. Two intervals overlap when s1 < e2 and s2 < e1."),
]))
