"""Extra exercises for the Professional modules."""


def X(title, level, sig, task, tests, solution, hint, starter=None, stdin=""):
    return dict(title=title, level=level, task=task, starter=starter if starter is not None else sig + ":\n    pass",
                tests=tests, solution=solution, hint=hint, stdin=stdin)


RUN_TESTS = r'''import unittest as _u, io as _io
def _run(cls):
    return _u.TextTestRunner(stream=_io.StringIO(), verbosity=0).run(_u.defaultTestLoader.loadTestsFromTestCase(cls))
'''

EXTRA = {
"professional": [
X("Test a slug function", 2, "", r'''Write `TestSlug(unittest.TestCase)` with at least **two** tests for `slug(title)` (lowercase, spaces → hyphens). Your tests must pass for the correct function and fail for a broken one.''',
RUN_TESTS + r'''r = _run(TestSlug)
check(r.testsRun >= 2 and r.wasSuccessful(), "need at least 2 passing tests")
_g = TestSlug.__dict__
import sys as _s
_mod = _s.modules[TestSlug.__module__] if TestSlug.__module__ in _s.modules else None
_glob = [v for v in _g.values() if callable(v)][0].__globals__
_orig = _glob["slug"]
_glob["slug"] = lambda t: t.lower()
bad = _run(TestSlug)
_glob["slug"] = _orig
check(not bad.wasSuccessful(), "your tests should fail when spaces are not replaced")''',
r'''import unittest

def slug(title):
    return title.lower().replace(" ", "-")

class TestSlug(unittest.TestCase):
    def test_lowercase(self):
        self.assertEqual(slug("Hello"), "hello")

    def test_spaces(self):
        self.assertEqual(slug("Hello World"), "hello-world")''', "self.assertEqual(slug(\"Hello World\"), \"hello-world\")",
starter='''import unittest

def slug(title):
    return title.lower().replace(" ", "-")

class TestSlug(unittest.TestCase):
    pass'''),
X("assertTrue and assertIn", 1, "", r'''Write `TestList(unittest.TestCase)` with one test using `assertIn` (check `3` is in `[1, 2, 3]`) and one using `assertTrue` (check `bool([1])`).''',
RUN_TESTS + r'''r = _run(TestList)
check(r.testsRun >= 2 and r.wasSuccessful(), "need 2 passing tests")
check("assertIn" in SOURCE and "assertTrue" in SOURCE, "use assertIn and assertTrue")''',
r'''import unittest

class TestList(unittest.TestCase):
    def test_in(self):
        self.assertIn(3, [1, 2, 3])

    def test_true(self):
        self.assertTrue(bool([1]))''', "self.assertIn(member, container)", starter="import unittest\n\nclass TestList(unittest.TestCase):\n    pass"),
X("setUp fixture", 2, "", r'''Write `TestCart(unittest.TestCase)` with a `setUp` that creates `self.cart = []` and two tests that each append one item and check the length is 1 (proving each test gets a fresh cart).''',
RUN_TESTS + r'''r = _run(TestCart)
check(r.testsRun >= 2 and r.wasSuccessful(), "need 2 passing tests")
check("def setUp" in SOURCE, "use setUp")''',
r'''import unittest

class TestCart(unittest.TestCase):
    def setUp(self):
        self.cart = []

    def test_add_one(self):
        self.cart.append("tea")
        self.assertEqual(len(self.cart), 1)

    def test_add_another(self):
        self.cart.append("cake")
        self.assertEqual(len(self.cart), 1)''', "setUp runs before every test method.", starter="import unittest\n\nclass TestCart(unittest.TestCase):\n    pass"),
X("Doctest examples", 1, "def add(a, b)", r'''Give `add(a, b)` a docstring with two `>>>` examples that pass under doctest.''',
r'''import doctest as _d
tests_found = _d.DocTestFinder().find(add, "add", globs={"add": add})
runner = _d.DocTestRunner(verbose=False)
for t in tests_found:
    runner.run(t, out=lambda s: None)
check(sum(len(t.examples) for t in tests_found) >= 2 and runner.failures == 0 and add(2, 3) == 5, "need 2 passing doctest examples")''',
r'''def add(a, b):
    """Add two numbers.

    >>> add(2, 3)
    5
    >>> add(-1, 1)
    0
    """
    return a + b''', ">>> add(2, 3)\\n5", starter="def add(a, b):\n    return a + b"),
X("Fix off-by-one", 1, "def last_index(items)", r'''`last_index` crashes on the last element. Fix the off-by-one bug so it returns the index of the last item, or `-1` for an empty list.''',
r'''check(last_index([5, 6, 7]) == 2 and last_index([]) == -1, "last_index is wrong")''',
r'''def last_index(items):
    return len(items) - 1''', "Indexes go from 0 to len - 1.", starter="def last_index(items):\n    return len(items)"),
X("Fix integer division bug", 1, "def average(nums)", r'''`average` gives wrong results because it uses floor division. Fix it.''',
r'''check(average([1, 2]) == 1.5 and average([4]) == 4, "average is wrong")''',
r'''def average(nums):
    return sum(nums) / len(nums)''', "/ instead of //", starter="def average(nums):\n    return sum(nums) // len(nums)"),
X("Logger levels", 2, "def configure(level_name)", r'''Write `configure(level_name)` returning a logger named `"svc"` whose level is set from a name like `"DEBUG"` or `"WARNING"` using `getattr(logging, level_name)`.''',
r'''import logging as _l
check(configure("DEBUG").level == _l.DEBUG and configure("WARNING").level == _l.WARNING and configure("WARNING").name == "svc", "configure is wrong")''',
r'''import logging

def configure(level_name):
    log = logging.getLogger("svc")
    log.setLevel(getattr(logging, level_name))
    return log''', "logging.getLogger(\"svc\").setLevel(...)", starter="import logging\n\ndef configure(level_name):\n    pass"),
X("Guard clauses", 2, "def discount(price, percent)", r'''Refactor `discount` to use **guard clauses** (early `raise`/`return`) instead of nested `if`s. Same behaviour: invalid price or percent raise `ValueError`; otherwise return the discounted price rounded to 2 decimals.''',
r'''check(discount(100, 15) == 85.0 and discount(19.99, 0) == 19.99, "results")
check(raises(ValueError, discount, -1, 10) and raises(ValueError, discount, 10, 120), "validation")
check(SOURCE.count("else") == 0, "use guard clauses: no else needed")''',
r'''def discount(price, percent):
    if price < 0:
        raise ValueError("price must be non-negative")
    if not 0 <= percent <= 100:
        raise ValueError("percent must be 0-100")
    return round(price * (1 - percent / 100), 2)''', "Raise early, then handle the normal case without else.",
starter='''def discount(price, percent):
    if price >= 0:
        if 0 <= percent <= 100:
            return round(price * (1 - percent / 100), 2)
        else:
            raise ValueError("percent must be 0-100")
    else:
        raise ValueError("price must be non-negative")'''),
X("Pure function", 2, "def add_tax(prices, rate)", r'''This function mutates its input. Rewrite it as a **pure function** returning a new list and leaving `prices` unchanged.''',
r'''p = [10.0, 20.0]
check(add_tax(p, 0.1) == [11.0, 22.0] and p == [10.0, 20.0], "return a new list and keep the input")''',
r'''def add_tax(prices, rate):
    return [round(p * (1 + rate), 2) for p in prices]''', "Build and return a new list.",
starter='''def add_tax(prices, rate):
    for i in range(len(prices)):
        prices[i] = round(prices[i] * (1 + rate), 2)
    return prices'''),
X("Parse CLI arguments", 3, "def parse_args(argv)", r'''Write `parse_args(argv)` using `argparse` for a tool with a required `name`, optional `--times` (int, default 1) and a `--shout` flag. Return the parsed namespace.''',
r'''a = parse_args(["Ann", "--times", "3", "--shout"])
check(a.name == "Ann" and a.times == 3 and a.shout is True, "parsed values are wrong")
b = parse_args(["Bo"])
check(b.times == 1 and b.shout is False, "defaults are wrong")''',
r'''import argparse

def parse_args(argv):
    parser = argparse.ArgumentParser(description="Greet someone.")
    parser.add_argument("name")
    parser.add_argument("--times", type=int, default=1)
    parser.add_argument("--shout", action="store_true")
    return parser.parse_args(argv)''', "action=\"store_true\" makes a flag.", starter="import argparse\n\ndef parse_args(argv):\n    pass"),
X("Environment config", 2, "def get_port(env)", r'''Write `get_port(env)` reading `"PORT"` from a dict like `os.environ`, defaulting to `8000`, raising `ValueError` if it is not a number.''',
r'''check(get_port({}) == 8000 and get_port({"PORT": "5000"}) == 5000, "get_port is wrong")
check(raises(ValueError, get_port, {"PORT": "abc"}), "non-numbers must raise")''',
r'''def get_port(env):
    return int(env.get("PORT", 8000))''', "int(env.get(\"PORT\", 8000))"),
X("Parametrized checks", 2, "def is_valid_email(s)", r'''Write `is_valid_email(s)`: exactly one `@`, non-empty local part, and a domain containing a dot that doesn't start or end with a dot.''',
r'''cases = {"a@b.fi": True, "ann.lee@uef.fi": True, "@b.fi": False, "a@b": False, "a@@b.fi": False, "a@.fi": False, "a@b.": False}
for s, exp in cases.items():
    check(is_valid_email(s) == exp, "is_valid_email(%r) should be %s" % (s, exp))''',
r'''def is_valid_email(s):
    if s.count("@") != 1:
        return False
    local, domain = s.split("@")
    return bool(local) and "." in domain and not domain.startswith(".") and not domain.endswith(".")''', "Split on @ and check each part."),
],
"algorithms": [
X("Selection sort", 2, "def selection_sort(items)", r'''Implement `selection_sort(items)` returning a new sorted list (no `sorted`/`.sort`).''',
r'''import random as _r
d = [_r.randint(0, 50) for _ in range(40)]
check(selection_sort(d) == sorted(d) and selection_sort([]) == [], "selection_sort is wrong")
check("sorted(" not in SOURCE and ".sort(" not in SOURCE, "implement it yourself")''',
r'''def selection_sort(items):
    a = list(items)
    for i in range(len(a)):
        m = i
        for j in range(i + 1, len(a)):
            if a[j] < a[m]:
                m = j
        a[i], a[m] = a[m], a[i]
    return a''', "Find the minimum of the rest, swap it to position i."),
X("Insertion sort", 2, "def insertion_sort(items)", r'''Implement `insertion_sort(items)` returning a new sorted list.''',
r'''import random as _r
d = [_r.randint(-20, 20) for _ in range(40)]
check(insertion_sort(d) == sorted(d), "insertion_sort is wrong")
check("sorted(" not in SOURCE and ".sort(" not in SOURCE, "implement it yourself")''',
r'''def insertion_sort(items):
    a = list(items)
    for i in range(1, len(a)):
        key, j = a[i], i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a''', "Shift larger items right, then insert."),
X("Quick sort", 3, "def quick_sort(items)", r'''Implement `quick_sort(items)` recursively using the first element as the pivot.''',
r'''import random as _r
d = [_r.randint(0, 99) for _ in range(100)]
check(quick_sort(d) == sorted(d) and quick_sort([]) == [], "quick_sort is wrong")
check("sorted(" not in SOURCE and ".sort(" not in SOURCE, "implement it yourself")''',
r'''def quick_sort(items):
    if len(items) <= 1:
        return list(items)
    pivot, rest = items[0], items[1:]
    return quick_sort([x for x in rest if x < pivot]) + [pivot] + quick_sort([x for x in rest if x >= pivot])''', "Partition into smaller and not-smaller."),
X("bisect insert", 1, "def insert_sorted(items, x)", r'''Write `insert_sorted(items, x)` inserting `x` into the sorted list in place using `bisect.insort`, and returning the list.''',
r'''check(insert_sorted([1, 3, 5], 4) == [1, 3, 4, 5] and insert_sorted([], 1) == [1], "insert_sorted is wrong")''',
r'''import bisect

def insert_sorted(items, x):
    bisect.insort(items, x)
    return items''', "bisect.insort(items, x)", starter="import bisect\n\ndef insert_sorted(items, x):\n    pass"),
X("Count in range", 2, "def count_between(sorted_nums, lo, hi)", r'''Write `count_between(sorted_nums, lo, hi)` counting values with `lo ≤ v ≤ hi` in O(log n) using `bisect`.''',
r'''d = [1, 2, 2, 3, 5, 8, 8, 9]
check(count_between(d, 2, 8) == 6 and count_between(d, 10, 20) == 0, "count_between is wrong")
check("bisect" in SOURCE, "use bisect")''',
r'''import bisect

def count_between(sorted_nums, lo, hi):
    return bisect.bisect_right(sorted_nums, hi) - bisect.bisect_left(sorted_nums, lo)''', "bisect_right(hi) - bisect_left(lo)", starter="import bisect\n\ndef count_between(sorted_nums, lo, hi):\n    pass"),
X("Merge k sorted lists", 3, "def merge_k(lists)", r'''Write `merge_k(lists)` merging several sorted lists into one sorted list using `heapq.merge`.''',
r'''check(merge_k([[1, 4], [2, 3, 9], [], [0]]) == [0, 1, 2, 3, 4, 9], "merge_k is wrong")''',
r'''import heapq

def merge_k(lists):
    return list(heapq.merge(*lists))''', "heapq.merge(*lists) is lazy and O(n log k).", starter="import heapq\n\ndef merge_k(lists):\n    pass"),
X("DFS reachable", 2, "def reachable(graph, start)", r'''Write `reachable(graph, start)` returning the set of nodes reachable from `start` (including it) using depth-first search with a stack.''',
r'''g = {"A": ["B"], "B": ["C"], "C": [], "D": ["A"]}
check(reachable(g, "A") == {"A", "B", "C"} and reachable(g, "D") == {"A", "B", "C", "D"}, "reachable is wrong")''',
r'''def reachable(graph, start):
    seen = set()
    stack = [start]
    while stack:
        node = stack.pop()
        if node in seen:
            continue
        seen.add(node)
        stack.extend(graph.get(node, []))
    return seen''', "Pop from a list, push unseen neighbours."),
X("Has cycle", 3, "def has_cycle(graph)", r'''Write `has_cycle(graph)` for a directed graph (adjacency dict) returning `True` if any cycle exists.''',
r'''check(has_cycle({"a": ["b"], "b": ["c"], "c": ["a"]}) is True, "a->b->c->a is a cycle")
check(has_cycle({"a": ["b", "c"], "b": ["c"], "c": []}) is False, "a DAG has no cycle")
check(has_cycle({"x": ["x"]}) is True, "self loop")''',
r'''def has_cycle(graph):
    state = {}

    def visit(node):
        state[node] = "active"
        for nxt in graph.get(node, []):
            if state.get(nxt) == "active":
                return True
            if nxt not in state and visit(nxt):
                return True
        state[node] = "done"
        return False

    return any(visit(n) for n in list(graph) if n not in state)''', "A node still 'active' on the current path means a back edge."),
X("Dijkstra", 3, "def shortest(graph, start, goal)", r'''Write `shortest(graph, start, goal)` returning the minimum total weight from `start` to `goal`, where `graph[u]` is a list of `(v, weight)`. Return `None` if unreachable. Use `heapq`.''',
r'''g = {"A": [("B", 4), ("C", 1)], "C": [("B", 2), ("D", 7)], "B": [("D", 1)], "D": []}
check(shortest(g, "A", "D") == 4 and shortest(g, "A", "A") == 0 and shortest(g, "D", "A") is None, "shortest is wrong")''',
r'''import heapq

def shortest(graph, start, goal):
    best = {start: 0}
    heap = [(0, start)]
    while heap:
        d, node = heapq.heappop(heap)
        if node == goal:
            return d
        if d > best.get(node, float("inf")):
            continue
        for nxt, w in graph.get(node, []):
            nd = d + w
            if nd < best.get(nxt, float("inf")):
                best[nxt] = nd
                heapq.heappush(heap, (nd, nxt))
    return None''', "Always expand the closest unexplored node first.", starter="import heapq\n\ndef shortest(graph, start, goal):\n    pass"),
X("Longest common prefix", 2, "def common_prefix(words)", r'''Write `common_prefix(words)` returning the longest prefix shared by all words.''',
r'''check(common_prefix(["flower", "flow", "flight"]) == "fl" and common_prefix(["a", "b"]) == "" and common_prefix([]) == "", "common_prefix is wrong")''',
r'''def common_prefix(words):
    if not words:
        return ""
    prefix = words[0]
    for w in words[1:]:
        while not w.startswith(prefix):
            prefix = prefix[:-1]
    return prefix''', "Shorten the candidate until every word starts with it."),
],
"capstone": [
X("Contact book", 3, "", r'''Build `ContactBook` with `add(name, phone)` (raise `ValueError` on duplicate names, case-insensitive), `find(prefix)` returning sorted names starting with `prefix` (case-insensitive), `remove(name)` (raise `KeyError` if missing) and `__len__`.''',
r'''b = ContactBook()
b.add("Ann", "040 1"); b.add("andy", "040 2"); b.add("Bo", "040 3")
check(len(b) == 3 and b.find("an") == ["andy", "Ann"], "find('an') should be ['andy', 'Ann'] (case-insensitive order)")
check(raises(ValueError, b.add, "ANN", "x"), "duplicate names must raise")
b.remove("bo")
check(len(b) == 2 and raises(KeyError, b.remove, "zed"), "remove is wrong")''',
r'''class ContactBook:
    def __init__(self):
        self._contacts = {}

    def add(self, name, phone):
        key = name.lower()
        if key in self._contacts:
            raise ValueError(f"{name} already exists")
        self._contacts[key] = (name, phone)

    def find(self, prefix):
        p = prefix.lower()
        return sorted((n for k, (n, _) in self._contacts.items() if k.startswith(p)), key=str.lower)

    def remove(self, name):
        if name.lower() not in self._contacts:
            raise KeyError(name)
        del self._contacts[name.lower()]

    def __len__(self):
        return len(self._contacts)''', "Store by lowercase key, keep the original name for display.", starter="class ContactBook:\n    pass"),
X("Text statistics", 3, "def text_stats(text)", r'''Write `text_stats(text)` returning a dict with `"words"`, `"sentences"` (count of `.`, `!`, `?`), `"avg_word_len"` (rounded to 1 decimal, letters only) and `"top"` (the most common lowercase word, ignoring punctuation).''',
r'''r = text_stats("The cat sat. The cat ran! Did the dog run?")
check(r["words"] == 10 and r["sentences"] == 3 and r["top"] == "the" and r["avg_word_len"] == 3.0, "text_stats is wrong: %r" % (r,))''',
r'''import re
from collections import Counter

def text_stats(text):
    words = re.findall(r"[a-zA-Z']+", text)
    lower = [w.lower() for w in words]
    return {
        "words": len(words),
        "sentences": sum(text.count(c) for c in ".!?"),
        "avg_word_len": round(sum(len(w) for w in words) / len(words), 1) if words else 0,
        "top": Counter(lower).most_common(1)[0][0] if words else None,
    }''', "re.findall(r\"[a-zA-Z']+\", text) extracts words without punctuation.", starter="import re\nfrom collections import Counter\n\ndef text_stats(text):\n    pass"),
X("Undo stack editor", 3, "", r'''Build `Editor` with `type(text)` (append), `delete(n)` (remove the last `n` characters), `undo()` (revert the last type/delete; no-op if nothing to undo) and a `text` property.''',
r'''e = Editor()
e.type("hello"); e.type(" world"); e.delete(6)
check(e.text == "hello", "after delete")
e.undo()
check(e.text == "hello world", "undo delete")
e.undo(); e.undo(); e.undo()
check(e.text == "", "undo everything, extra undo is a no-op")''',
r'''class Editor:
    def __init__(self):
        self._text = ""
        self._history = []

    @property
    def text(self):
        return self._text

    def type(self, s):
        self._history.append(self._text)
        self._text += s

    def delete(self, n):
        self._history.append(self._text)
        self._text = self._text[:-n] if n else self._text

    def undo(self):
        if self._history:
            self._text = self._history.pop()''', "Push the previous text before each change.", starter="class Editor:\n    pass"),
X("Tic-tac-toe winner", 3, "def winner(board)", r'''`board` is a list of 3 strings like `"XOX"` using `X`, `O` and `.`. Write `winner(board)` returning `"X"`, `"O"`, `"draw"` (full, no winner) or `"playing"`.''',
r'''check(winner(["XXX", "OO.", "..."]) == "X", "row win")
check(winner(["XO.", "XO.", ".O."]) == "O", "column win")
check(winner(["X.O", ".XO", "..X"]) == "X", "diagonal win")
check(winner(["XOX", "XOO", "OXX"]) == "draw" and winner(["X..", "...", "..."]) == "playing", "draw / playing")''',
r'''def winner(board):
    lines = list(board)
    lines += ["".join(row[c] for row in board) for c in range(3)]
    lines += ["".join(board[i][i] for i in range(3)), "".join(board[i][2 - i] for i in range(3))]
    for p in "XO":
        if p * 3 in lines:
            return p
    return "draw" if all("." not in row for row in board) else "playing"''', "Collect rows, columns and both diagonals as strings."),
X("Budget tracker", 3, "", r'''Build `Budget(limit)` with `spend(category, amount)` (raise `ValueError` for amounts ≤ 0), `total()`, `by_category()` (dict sorted by amount, largest first) and `remaining()` (never below 0).''',
r'''b = Budget(500)
b.spend("food", 120); b.spend("rent", 300); b.spend("food", 30)
check(b.total() == 450 and b.remaining() == 50, "total/remaining")
check(list(b.by_category().items()) == [("rent", 300), ("food", 150)], "by_category order")
b.spend("fun", 100)
check(b.remaining() == 0 and raises(ValueError, b.spend, "x", 0), "remaining floors at 0; invalid amounts raise")''',
r'''class Budget:
    def __init__(self, limit):
        self.limit = limit
        self._spent = {}

    def spend(self, category, amount):
        if amount <= 0:
            raise ValueError("amount must be positive")
        self._spent[category] = self._spent.get(category, 0) + amount

    def total(self):
        return sum(self._spent.values())

    def by_category(self):
        return dict(sorted(self._spent.items(), key=lambda kv: kv[1], reverse=True))

    def remaining(self):
        return max(0, self.limit - self.total())''', "dict(sorted(items, key=..., reverse=True)) keeps that order.", starter="class Budget:\n    pass"),
X("Mini key-value store", 3, "", r'''Build `KVStore` with `set(key, value)`, `get(key, default=None)`, `delete(key)`, and transactions: `begin()`, `commit()` and `rollback()` (undo every change since the matching `begin()`; raise `RuntimeError` if there is no open transaction).''',
r'''s = KVStore()
s.set("a", 1); s.begin(); s.set("a", 2); s.set("b", 3)
check(s.get("a") == 2, "inside transaction")
s.rollback()
check(s.get("a") == 1 and s.get("b") is None, "rollback restores")
s.begin(); s.delete("a"); s.commit()
check(s.get("a", "gone") == "gone", "commit keeps changes")
check(raises(RuntimeError, s.rollback), "rollback without begin must raise")''',
r'''class KVStore:
    def __init__(self):
        self._data = {}
        self._snapshots = []

    def set(self, key, value):
        self._data[key] = value

    def get(self, key, default=None):
        return self._data.get(key, default)

    def delete(self, key):
        self._data.pop(key, None)

    def begin(self):
        self._snapshots.append(dict(self._data))

    def commit(self):
        if not self._snapshots:
            raise RuntimeError("no transaction")
        self._snapshots.pop()

    def rollback(self):
        if not self._snapshots:
            raise RuntimeError("no transaction")
        self._data = self._snapshots.pop()''', "begin() saves a copy of the data; rollback() restores it.", starter="class KVStore:\n    pass"),
X("Library late fees", 3, "def late_fee(due, returned)", r'''Write `late_fee(due, returned)` (ISO date strings): no fee if on time; €0.50 per late day for the first 7 days, €1.00 per day after that, capped at €20. Return a float.''',
r'''check(late_fee("2026-12-01", "2026-12-01") == 0 and late_fee("2026-12-01", "2026-12-04") == 1.5, "first week")
check(late_fee("2026-12-01", "2026-12-11") == 6.5, "10 days late = 7*0.5 + 3*1")
check(late_fee("2026-01-01", "2026-03-01") == 20, "cap at 20")''',
r'''from datetime import date

def late_fee(due, returned):
    days = (date.fromisoformat(returned) - date.fromisoformat(due)).days
    if days <= 0:
        return 0.0
    fee = min(days, 7) * 0.5 + max(0, days - 7) * 1.0
    return min(fee, 20.0)''', "Split the late days into the first 7 and the rest.", starter="from datetime import date\n\ndef late_fee(due, returned):\n    pass"),
X("Word ladder step", 3, "def ladder(start, goal, words)", r'''Write `ladder(start, goal, words)` returning the minimum number of single-letter changes to turn `start` into `goal`, where every intermediate word must be in `words`. Return `-1` if impossible. (Breadth-first search.)''',
r'''w = {"hot", "dot", "dog", "lot", "log", "cog"}
check(ladder("hit", "cog", w) == 4 and ladder("hit", "hit", w) == 0 and ladder("hit", "xyz", w) == -1, "ladder is wrong")''',
r'''from collections import deque

def ladder(start, goal, words):
    if start == goal:
        return 0
    words = set(words) | {goal}
    queue = deque([(start, 0)])
    seen = {start}
    while queue:
        word, d = queue.popleft()
        for i in range(len(word)):
            for ch in "abcdefghijklmnopqrstuvwxyz":
                nxt = word[:i] + ch + word[i + 1:]
                if nxt == goal and goal in words and nxt != word:
                    return d + 1
                if nxt in words and nxt not in seen:
                    seen.add(nxt)
                    queue.append((nxt, d + 1))
    return -1''', "BFS over words that differ by one letter.", starter="from collections import deque\n\ndef ladder(start, goal, words):\n    pass"),
X("CSV to JSON report", 3, "def csv_to_report(csv_text)", r'''Write `csv_to_report(csv_text)` taking CSV with header `team,player,points` and returning a JSON string (sorted keys) mapping each team to `{"total": int, "best": player}`.''',
r'''import json as _j
data = "team,player,points\nA,ann,10\nB,bo,7\nA,al,15\nB,bea,3\n"
check(_j.loads(csv_to_report(data)) == {"A": {"total": 25, "best": "al"}, "B": {"total": 10, "best": "bo"}}, "report is wrong")
check(csv_to_report(data) == _j.dumps(_j.loads(csv_to_report(data)), sort_keys=True), "use sort_keys=True")''',
r'''import csv
import io
import json

def csv_to_report(csv_text):
    teams = {}
    for row in csv.DictReader(io.StringIO(csv_text)):
        pts = int(row["points"])
        t = teams.setdefault(row["team"], {"total": 0, "best": None, "_best_pts": -1})
        t["total"] += pts
        if pts > t["_best_pts"]:
            t["best"], t["_best_pts"] = row["player"], pts
    for t in teams.values():
        del t["_best_pts"]
    return json.dumps(teams, sort_keys=True)''', "Track total and best per team, then json.dumps(..., sort_keys=True).", starter="import csv\nimport io\nimport json\n\ndef csv_to_report(csv_text):\n    pass"),
X("Event bus", 3, "", r'''Build `EventBus` with `on(event, handler)`, `off(event, handler)` and `emit(event, *args)` that calls every handler for that event in subscription order and returns a list of their return values.''',
r'''bus = EventBus()
f = lambda x: x * 2
g = lambda x: x + 1
bus.on("num", f); bus.on("num", g)
check(bus.emit("num", 5) == [10, 6] and bus.emit("none") == [], "emit is wrong")
bus.off("num", f)
check(bus.emit("num", 5) == [6], "off is wrong")''',
r'''class EventBus:
    def __init__(self):
        self._handlers = {}

    def on(self, event, handler):
        self._handlers.setdefault(event, []).append(handler)

    def off(self, event, handler):
        if handler in self._handlers.get(event, []):
            self._handlers[event].remove(handler)

    def emit(self, event, *args):
        return [h(*args) for h in self._handlers.get(event, [])]''', "A dict mapping event name -> list of handlers.", starter="class EventBus:\n    pass"),
X("Matrix spiral", 3, "def spiral(matrix)", r'''Write `spiral(matrix)` returning the elements of a 2D list in clockwise spiral order.''',
r'''check(spiral([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [1, 2, 3, 6, 9, 8, 7, 4, 5], "3x3")
check(spiral([[1, 2, 3, 4], [5, 6, 7, 8]]) == [1, 2, 3, 4, 8, 7, 6, 5] and spiral([]) == [], "2x4 and empty")''',
r'''def spiral(matrix):
    m = [row[:] for row in matrix]
    out = []
    while m:
        out += m.pop(0)
        m = [list(r) for r in zip(*m)][::-1]
    return out''', "Take the first row, rotate the rest counter-clockwise, repeat."),
X("Bank statement parser", 3, "def balance_after(lines, start)", r'''Each line is `"YYYY-MM-DD,deposit|withdraw,amount"`. Write `balance_after(lines, start)` returning the final balance, skipping malformed lines (wrong field count, unknown type or non-number amount) and never letting a withdrawal go below zero (skip it instead).''',
r'''lines = ["2026-01-01,deposit,100", "2026-01-02,withdraw,30", "bad line", "2026-01-03,withdraw,500", "2026-01-04,refund,5", "2026-01-05,deposit,x"]
check(balance_after(lines, 0) == 70, "balance_after should be 70")
check(balance_after([], 12.5) == 12.5, "no lines")''',
r'''def balance_after(lines, start):
    balance = start
    for line in lines:
        parts = line.split(",")
        if len(parts) != 3:
            continue
        _, kind, amount = parts
        try:
            amount = float(amount)
        except ValueError:
            continue
        if kind == "deposit":
            balance += amount
        elif kind == "withdraw" and amount <= balance:
            balance -= amount
    return balance''', "Validate each line before changing the balance."),
],
}
