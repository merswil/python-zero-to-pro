# Module exams: multiple choice. If `code` is given and out=True, the build runs the code
# and verifies that its printed output equals the correct option.
def Q(q, opts, a, why, code="", out=False):
    return dict(q=q, o=opts, a=a, why=why, code=code, out=out)

P = "What does this code print?"

QUIZ = {
"getting-started": [
Q("What program reads and executes Python code line by line?", ["The compiler", "The interpreter", "The linker", "The browser"], 1, "Python source is run by the interpreter (CPython is the standard one)."),
Q(P, ["a b", "a-b", "ab", "a,b"], 1, "sep= sets the separator between arguments.", 'print("a", "b", sep="-")', True),
Q("Which naming style does PEP 8 recommend for variables and functions?", ["camelCase", "PascalCase", "snake_case", "UPPER_CASE"], 2, "snake_case for variables/functions, PascalCase for classes, UPPER_CASE for constants."),
Q("When reading a traceback, which line should you read first?", ["The first line", "The last line", "The middle line", "None, re-run instead"], 1, "The last line names the exception type and message."),
Q(P, ["xy", "x\ny", "x y", "x"], 0, "end=\"\" stops print() from adding a newline.", 'print("x", end="")\nprint("y")', True),
Q("What error does `Print(\"hi\")` raise?", ["SyntaxError", "TypeError", "NameError", "ValueError"], 2, "Python is case-sensitive; the name Print does not exist."),
],
"variables-types": [
Q(P, ["<class 'int'>", "<class 'float'>", "<class 'str'>", "<class 'bool'>"], 1, "Any number written with a decimal point is a float.", 'print(type(3.0))', True),
Q(P, ["3", "4", "3.99", "Error"], 0, "int() truncates toward zero.", 'print(int(3.99))', True),
Q("Which of these values is truthy?", ["0", "\"\"", "[]", "\"0\""], 3, "A non-empty string is truthy, even the string \"0\"."),
Q(P, ["5 3", "3 5", "3 3", "5 5"], 1, "Tuple unpacking swaps the two values in one step.", 'a, b = 5, 3\na, b = b, a\nprint(a, b)', True),
Q("How should you check whether `x` is None?", ["x == None", "x is None", "x = None", "None(x)"], 1, "None is a single object; compare identity with `is`."),
Q(P, ["0.3", "0.30000000000000004", "0.33", "Error"], 1, "Floats are binary approximations.", 'print(0.1 + 0.2)', True),
],
"numbers-operators": [
Q(P, ["3.5", "3", "4", "1"], 1, "// is floor division.", 'print(7 // 2)', True),
Q(P, ["-3", "-4", "3", "-3.5"], 1, "Floor division rounds DOWN, toward negative infinity.", 'print(-7 // 2)', True),
Q(P, ["2", "1", "0", "3"], 0, "% gives the remainder: 17 = 3·5 + 2.", 'print(17 % 5)', True),
Q(P, ["20", "14", "24", "10"], 1, "* binds tighter than +.", 'print(2 + 3 * 4)', True),
Q(P, ["True", "False", "Error", "None"], 0, "Chained comparison: 0 <= 5 and 5 < 10.", 'x = 5\nprint(0 <= x < 10)', True),
Q("What is the safe way to compare two floats?", ["a == b", "a is b", "math.isclose(a, b)", "round(a) == round(b)"], 2, "math.isclose allows for tiny representation errors."),
],
"strings": [
Q(P, ["Pyt", "yth", "ytho", "Pyth"], 1, "Slice [1:4] takes indexes 1, 2, 3.", 's = "Python"\nprint(s[1:4])', True),
Q(P, ["n", "P", "o", "Error"], 0, "Index -1 is the last character.", 'print("Python"[-1])', True),
Q("What happens with `s = \"abc\"; s[0] = \"z\"`?", ["s becomes \"zbc\"", "TypeError", "s becomes \"z\"", "Nothing"], 1, "Strings are immutable."),
Q(P, ["a-b-c", "abc", "['a', 'b', 'c']", "-a-b-c"], 0, "join puts the separator between items.", 'print("-".join(["a", "b", "c"]))', True),
Q(P, ["2", "3", "1", "0"], 1, "count() counts non-overlapping occurrences.", 'print("banana".count("a"))', True),
Q(P, ["olleh", "hello", "h", "o"], 0, "Step -1 reverses.", 'print("hello"[::-1])', True),
],
"io-formatting": [
Q("What type does `input()` return?", ["int", "str", "float", "It depends on what is typed"], 1, "input() always returns a string."),
Q(P, ["3.14", "3.1416", "3.1", "3"], 0, ":.2f means 2 decimals.", 'print(f"{3.14159:.2f}")', True),
Q(P, ["1,234,567", "1234567", "1.234.567", "1 234 567"], 0, "The , spec adds thousands separators.", 'print(f"{1234567:,}")', True),
Q(P, ["00042", "42000", "   42", "42"], 0, "05d zero-pads to width 5.", 'print(f"{42:05d}")', True),
Q(P, ["x = 7", "7", "x", "{x}"], 0, "The = specifier prints the expression and its value.", 'x = 7\nprint(f"{x = }")', True),
Q(P, ["25.0%", "0.25%", "25%", "0.25"], 0, ".1% multiplies by 100 and shows 1 decimal.", 'print(f"{0.25:.1%}")', True),
],
"conditions": [
Q(P, ["A", "B", "C", "A B"], 1, "Only the first true branch runs.", 'x = 15\nif x > 20:\n    print("A")\nelif x > 10:\n    print("B")\nelse:\n    print("C")', True),
Q(P, ["odd", "even", "True", "Error"], 0, "Conditional expression: A if cond else B.", 'n = 3\nprint("even" if n % 2 == 0 else "odd")', True),
Q("Which is the idiomatic way to test that a list is non-empty?", ["if len(items) > 0:", "if items != []:", "if items:", "if items == True:"], 2, "Empty collections are falsy."),
Q(P, ["one", "two", "other", "Error"], 1, "| combines patterns.", 'match 2:\n    case 1:\n        print("one")\n    case 2 | 3:\n        print("two")\n    case _:\n        print("other")', True),
Q("What does `_` mean in a match-case?", ["Skip this case", "Match anything", "Match None", "Syntax error"], 1, "The wildcard pattern matches any value."),
Q(P, ["default", "None", "''", "Error"], 0, "or returns the first truthy operand.", 'print(None or "default")', True),
],
"loops": [
Q(P, ["[0, 1, 2]", "[1, 2, 3]", "[0, 1, 2, 3]", "[1, 2]"], 0, "range(3) is 0, 1, 2; the stop value is excluded.", 'print(list(range(3)))', True),
Q(P, ["[10, 7, 4, 1]", "[10, 7, 4]", "[10, 7, 4, 1, -2]", "[]"], 0, "Counts down by 3 while > 0.", 'print(list(range(10, 0, -3)))', True),
Q(P, ["1 3", "1 2 3", "1", "1 3 5"], 0, "continue skips evens; break stops at 5.", 'for i in range(1, 10):\n    if i % 2 == 0:\n        continue\n    if i == 5:\n        break\n    print(i, end=" ")', True),
Q("When does a loop's `else` block run?", ["Always", "Only after break", "Only if the loop finished without break", "Never"], 2, "else runs when no break happened."),
Q(P, ["0 a 1 b", "a 0 b 1", "1 a 2 b", "a b"], 0, "enumerate gives (index, item).", 'for i, c in enumerate("ab"):\n    print(i, c, end=" ")', True),
Q(P, ["6", "3", "4", "5"], 0, "Nested loop runs 2 × 3 times.", 'count = 0\nfor i in range(2):\n    for j in range(3):\n        count += 1\nprint(count)', True),
],
"lists-tuples": [
Q(P, ["[1, 2, 3, 4]", "[1, 2, 3]", "None", "Error"], 0, "b is an alias of the same list.", 'a = [1, 2, 3]\nb = a\nb.append(4)\nprint(a)', True),
Q(P, ["None", "[1, 2, 3]", "[3, 2, 1]", "Error"], 0, "list.sort() sorts in place and returns None.", 'x = [3, 1, 2]\nprint(x.sort())', True),
Q("How do you create a one-item tuple?", ["(5)", "(5,)", "tuple 5", "[5]"], 1, "The comma makes the tuple, not the parentheses."),
Q(P, ["1 [2, 3, 4]", "1 2", "[1] [2, 3, 4]", "Error"], 0, "*rest collects the remaining items into a list.", 'first, *rest = [1, 2, 3, 4]\nprint(first, rest)', True),
Q(P, ["[[9, 0], [9, 0]]", "[[9, 0], [0, 0]]", "[[0, 0], [0, 0]]", "Error"], 0, "[[0]*2]*2 repeats a reference to one inner list.", 'g = [[0] * 2] * 2\ng[0][0] = 9\nprint(g)', True),
Q(P, ["['kiwi', 'apple', 'banana']", "['apple', 'banana', 'kiwi']", "['banana', 'apple', 'kiwi']", "Error"], 0, "key=len sorts by length; sort is stable.", 'print(sorted(["apple", "kiwi", "banana"], key=len))', True),
],
"dicts-sets": [
Q(P, ["None", "KeyError", "0", "''"], 0, ".get returns None for a missing key.", 'd = {"a": 1}\nprint(d.get("b"))', True),
Q(P, ["{1, 2, 3}", "{2, 3}", "{1}", "{1, 2, 3, 4}"], 1, "& is intersection.", 'print({1, 2, 3} & {2, 3, 4})', True),
Q("What does `{}` create?", ["An empty set", "An empty dict", "An empty tuple", "A syntax error"], 1, "Use set() for an empty set."),
Q("Which can be a dictionary key?", ["[1, 2]", "{1: 2}", "(1, 2)", "{1, 2}"], 2, "Keys must be hashable (immutable); tuples of immutables are."),
Q(P, ["3", "4", "5", "2"], 1, "Sets keep only unique items: m, i, s, p.", 'print(len(set("mississippi")))', True),
Q(P, ["{'a': 1, 'b': 3}", "{'a': 1, 'b': 2}", "{'b': 3}", "Error"], 0, "The right-hand dict wins on duplicate keys.", 'print({"a": 1, "b": 2} | {"b": 3})', True),
],
"functions": [
Q(P, ["None", "5", "Error", "''"], 0, "A function without return returns None.", 'def f():\n    x = 5\nprint(f())', True),
Q(P, ["[1] [1, 1]", "[1, 1] [1, 1]", "[1] [1]", "Error"], 1, "The default list is created once and shared: both calls return the SAME list, which holds two items by the time print() runs.", 'def add(x, items=[]):\n    items.append(x)\n    return items\nprint(add(1), add(1))', True),
Q("What does `*args` collect?", ["Keyword arguments into a dict", "Extra positional arguments into a tuple", "All arguments into a list", "Nothing, it's a pointer"], 1, "**kwargs collects keyword arguments."),
Q("What order does Python use to look up names?", ["GLEB", "LEGB", "BEGL", "Random"], 1, "Local, Enclosing, Global, Built-in."),
Q(P, ["10", "20", "Error", "None"], 0, "Assigning inside a function makes a new local name; the global is unchanged.", 'x = 10\ndef f():\n    x = 20\nf()\nprint(x)', True),
Q("Every recursive function needs…", ["a global variable", "a base case", "a loop", "type hints"], 1, "The base case stops the recursion."),
],
"comprehensions": [
Q(P, ["[0, 4, 16]", "[0, 1, 4, 9, 16]", "[4, 16]", "[0, 2, 4]"], 0, "Filter evens in range(5), then square.", 'print([n * n for n in range(5) if n % 2 == 0])', True),
Q(P, ["{'a': 1, 'bb': 2}", "{1: 'a', 2: 'bb'}", "['a', 'bb']", "Error"], 0, "A dict comprehension builds key: value pairs.", 'print({w: len(w) for w in ["a", "bb"]})', True),
Q("What is the main advantage of a generator expression over a list comprehension?", ["It's always faster", "It produces items lazily, using little memory", "It can be indexed", "It sorts automatically"], 1, "Items are produced one at a time."),
Q(P, ["True False", "False True", "True True", "False False"], 0, "any: at least one; all: every.", 'nums = [1, -2, 3]\nprint(any(n < 0 for n in nums), all(n < 0 for n in nums))', True),
Q(P, ["[3, 5]", "[-2, 0]", "[3, 0, 5]", "[]"], 0, "filter keeps items where the function is truthy.", 'print(list(filter(lambda n: n > 0, [-2, 3, 0, 5])))', True),
Q(P, ["24", "10", "0", "Error"], 0, "reduce multiplies cumulatively: 1·2·3·4.", 'from functools import reduce\nprint(reduce(lambda a, b: a * b, [1, 2, 3, 4]))', True),
],
"exceptions": [
Q(P, ["a c d", "a b d", "a d", "a b c d"], 0, "except runs on error; else is skipped; finally always runs.", 'try:\n    print("a", end=" ")\n    1 / 0\nexcept ZeroDivisionError:\n    print("c", end=" ")\nelse:\n    print("b", end=" ")\nfinally:\n    print("d")', True),
Q("Why should you avoid a bare `except:`?", ["It's slower", "It hides unrelated bugs, even typos", "It's a syntax error", "It only catches KeyError"], 1, "Catch the most specific exception possible."),
Q("How do you create your own exception type?", ["def MyError(): ...", "class MyError(Exception): ...", "raise MyError", "exception MyError"], 1, "Subclass Exception."),
Q("What does `raise B from e` do?", ["Ignores e", "Chains B to the original exception e", "Raises both", "Converts e to B silently"], 1, "e is stored in B.__cause__ for debugging."),
Q("What does EAFP stand for?", ["Errors Are Fatal Problems", "Easier to Ask Forgiveness than Permission", "Every Action First Planned", "Exceptions After Function Parsing"], 1, "Try the operation, handle failure."),
Q(P, ["ValueError", "TypeError", "KeyError", "nothing"], 0, "int() of non-numeric text raises ValueError.", 'try:\n    int("abc")\nexcept Exception as e:\n    print(type(e).__name__)', True),
],
"stdlib": [
Q(P, ["[('s', 4), ('i', 4)]", "[('i', 4), ('s', 4)]", "[('m', 1)]", "[('p', 2)]"], 1, "Ties keep first-seen order: i appears before s.", 'from collections import Counter\nprint(Counter("mississippi").most_common(2))', True),
Q("Which structure gives O(1) appends and pops at BOTH ends?", ["list", "tuple", "collections.deque", "set"], 2, "list.pop(0) is O(n)."),
Q("What is the value of `__name__` when a file is run directly?", ["The file name", "\"__main__\"", "None", "\"main\""], 1, "Imported modules get their module name instead."),
Q(P, ["3", "6", "9", "1"], 1, "combinations of 4 items taken 2 at a time: 4·3/2.", 'import itertools\nprint(len(list(itertools.combinations([1, 2, 3, 4], 2))))', True),
Q("Which module should you use for passwords and tokens?", ["random", "secrets", "math", "hashlib only"], 1, "secrets uses cryptographically secure randomness."),
Q(P, ["2027-01-07", "2027-01-08", "2026-12-38", "2027-01-06"], 0, "December has 31 days.", 'from datetime import date, timedelta\nprint(date(2026, 12, 8) + timedelta(days=30))', True),
],
"files": [
Q("What does the `with` statement guarantee for files?", ["Faster reading", "The file is closed, even on errors", "The file exists", "UTF-8 encoding"], 1, "It's a context manager."),
Q("Which mode adds to the end of an existing file?", ["\"r\"", "\"w\"", "\"a\"", "\"x\""], 2, "\"w\" overwrites, \"x\" fails if it exists."),
Q(P, ["{\"a\": 1}", "{'a': 1}", "a=1", "Error"], 0, "json.dumps produces JSON text with double quotes.", 'import json\nprint(json.dumps({"a": 1}))', True),
Q("JSON object keys are always…", ["ints", "strings", "any hashable type", "tuples"], 1, "So int keys come back as strings after loading."),
Q(P, ["hello.txt", "hello", ".txt", "data"], 1, "stem is the name without the suffix.", 'from pathlib import Path\nprint(Path("data/hello.txt").stem)', True),
Q("Why pass `newline=\"\"` when opening CSV files?", ["Speed", "So the csv module controls line endings correctly", "To skip the header", "It's required by UTF-8"], 1, "Prevents blank lines on Windows."),
],
"oop-basics": [
Q("What is `self`?", ["The class", "The instance the method was called on", "A keyword", "The module"], 1, "Python passes it automatically."),
Q(P, ["2", "1", "0", "Error"], 0, "A class attribute is shared by all instances.", 'class C:\n    n = 0\n    def __init__(self):\n        C.n += 1\nC(); C()\nprint(C.n)', True),
Q("What does `@classmethod` receive as its first argument?", ["The instance", "The class", "Nothing", "The module"], 1, "Usually named cls; common for alternative constructors."),
Q("What does a leading underscore like `_balance` mean?", ["Private, enforced", "Internal by convention", "A constant", "A class attribute"], 1, "Python doesn't enforce privacy."),
Q(P, ["68.0", "20", "Error", "None"], 0, "A property is accessed like an attribute.", 'class T:\n    def __init__(self, c):\n        self.c = c\n    @property\n    def f(self):\n        return self.c * 9 / 5 + 32\nprint(T(20).f)', True),
Q("Which method runs when you write `Account(\"Ann\")`?", ["__new__ only", "__init__", "__call__", "__str__"], 1, "__init__ initialises the new instance."),
],
"oop-advanced": [
Q(P, ["Woof", "...", "Error", "None"], 0, "Subclass methods override the parent.", 'class A:\n    def speak(self): return "..."\nclass D(A):\n    def speak(self): return "Woof"\nprint(D().speak())', True),
Q("Which dunder method makes `len(obj)` work?", ["__size__", "__len__", "__count__", "__length__"], 1, ""),
Q("What does `@dataclass` generate automatically?", ["__init__, __repr__, __eq__", "Only __init__", "Database tables", "Getters and setters"], 0, "order=True also adds comparison methods."),
Q("What happens on `Shape()` if Shape is an ABC with an abstract method?", ["Works normally", "TypeError", "Returns None", "AttributeError"], 1, "Abstract classes can't be instantiated."),
Q("\"Prefer composition over inheritance\" means…", ["Never use classes", "Hold objects as attributes instead of inheriting", "Use more subclasses", "Use only functions"], 1, "A Car has an Engine."),
Q(P, ["True", "False", "Error", "None"], 0, "Dataclasses compare field by field.", 'from dataclasses import dataclass\n@dataclass\nclass P:\n    x: int\nprint(P(1) == P(1))', True),
],
"iterators-generators": [
Q("What does `yield` do?", ["Ends the function", "Produces a value and pauses the function", "Raises an error", "Returns a list"], 1, "Execution resumes on the next next()."),
Q(P, ["[3, 2, 1]", "[1, 2, 3]", "3", "Error"], 0, "", 'def cd(n):\n    while n > 0:\n        yield n\n        n -= 1\nprint(list(cd(3)))', True),
Q("What exception signals that an iterator is finished?", ["StopIteration", "EndOfIteration", "IndexError", "None"], 0, ""),
Q(P, ["[1, 2] []", "[1, 2] [1, 2]", "[] []", "Error"], 0, "A generator can only be consumed once.", 'g = (x for x in [1, 2])\nprint(list(g), list(g))', True),
Q("What does `yield from it` do?", ["Yields the iterator object", "Yields every item from it", "Returns it", "Skips it"], 1, "Delegation to a sub-iterator."),
Q(P, ["[0, 1, 1, 2, 3]", "[1, 1, 2, 3, 5]", "[0, 1, 2, 3, 4]", "Error"], 0, "islice takes the first 5 from an infinite generator.", 'import itertools\ndef fib():\n    a, b = 0, 1\n    while True:\n        yield a\n        a, b = b, a + b\nprint(list(itertools.islice(fib(), 5)))', True),
],
"decorators-closures": [
Q(P, ["15", "5", "10", "Error"], 0, "The closure remembers k=3.", 'def mul(k):\n    def f(x):\n        return x * k\n    return f\nprint(mul(3)(5))', True),
Q("What keyword lets an inner function assign to a variable of the enclosing function?", ["global", "nonlocal", "outer", "static"], 1, ""),
Q("`@deco` above `def f` is shorthand for…", ["f = deco", "f = deco(f)", "deco = f(deco)", "f(deco)"], 1, ""),
Q("Why use `functools.wraps` in a decorator?", ["Speed", "Keep the original function's name and docstring", "Required syntax", "To cache results"], 1, ""),
Q(P, ["1 2 3", "1 1 1", "0 1 2", "Error"], 0, "nonlocal keeps the count between calls.", 'def counter():\n    n = 0\n    def inc():\n        nonlocal n\n        n += 1\n        return n\n    return inc\nc = counter()\nprint(c(), c(), c())', True),
Q("What is memoization?", ["Writing memos", "Caching function results for repeated inputs", "Garbage collection", "Type checking"], 1, "functools.lru_cache does it for you."),
],
"modern-python": [
Q("Are type hints enforced at run time?", ["Yes, always", "No, tools like mypy check them", "Only in classes", "Only for int"], 1, ""),
Q(P, ["Status.PAID PAID", "PAID Status.PAID", "2 PAID", "Error"], 0, "str(member) is Class.NAME; .name is the name.", 'from enum import Enum\nclass Status(Enum):\n    NEW = 1\n    PAID = 2\nprint(Status.PAID, Status.PAID.name)', True),
Q("A Protocol describes…", ["A network format", "Which methods an object must have (structural typing)", "A base class you must inherit", "A test"], 1, ""),
Q(P, ["3", "True", "[1, 2, 3]", "Error"], 0, "The walrus operator assigns inside an expression.", 'data = [1, 2, 3]\nif (n := len(data)) > 2:\n    print(n)', True),
Q("What does `int | None` mean in a hint?", ["Bitwise or", "Either an int or None", "int is optional to import", "An error"], 1, "Equivalent to Optional[int]."),
Q(P, ["going north", "unknown", "north", "Error"], 0, "Sequence pattern with a capture.", 'match "go north".split():\n    case ["go", d]:\n        print("going", d)\n    case _:\n        print("unknown")', True),
],
"professional": [
Q("What is a regression?", ["A statistics method", "Something that used to work breaking after a change", "A slow test", "A refactor"], 1, ""),
Q("Which file names does pytest collect by default?", ["*_spec.py", "test_*.py", "tests.txt", "main.py"], 1, ""),
Q("Why prefer logging over print for diagnostics?", ["Prints are slow", "Levels, timestamps, routing and switching off without code changes", "Logging is required by Python", "No difference"], 1, ""),
Q("What is a virtual environment?", ["A VM", "An isolated folder with its own Python packages", "A cloud server", "A Docker image"], 1, ""),
Q("Why not validate user input with `assert`?", ["It's slow", "Asserts can be disabled with python -O", "It raises TypeError", "It's not Pythonic syntax"], 1, ""),
Q("In TDD you first…", ["Write the code", "Write a failing test", "Deploy", "Refactor"], 1, "Red → green → refactor."),
],
"algorithms": [
Q("Time complexity of `x in some_set` on average?", ["O(1)", "O(log n)", "O(n)", "O(n²)"], 0, "Sets are hash tables."),
Q("Binary search requires the data to be…", ["Unique", "Sorted", "Numbers", "In a dict"], 1, ""),
Q("Python's built-in sorted() runs in…", ["O(n)", "O(n log n)", "O(n²)", "O(1)"], 1, "Timsort."),
Q(P, ["(1, 'b')", "(3, 'c')", "(2, 'a')", "Error"], 0, "heapq is a min-heap.", 'import heapq\nh = []\nfor t in [(2, "a"), (1, "b"), (3, "c")]:\n    heapq.heappush(h, t)\nprint(heapq.heappop(h))', True),
Q("Which search finds shortest paths in an unweighted graph?", ["DFS", "BFS", "Binary search", "Bubble sort"], 1, ""),
Q("Two nested loops over the same n items are typically…", ["O(n)", "O(log n)", "O(n²)", "O(2ⁿ)"], 2, ""),
],
"capstone": [
Q("What should you do FIRST when starting a project?", ["Write code", "Clarify requirements and edge cases", "Pick a font", "Deploy"], 1, ""),
Q("In an LRU cache, which item is evicted?", ["The newest", "The least recently used", "A random one", "The largest"], 1, ""),
Q("A failed bank transfer should…", ["Change only the source account", "Change nothing at all", "Log and continue", "Retry forever"], 1, "Validate everything before mutating state."),
Q("Why keep a public interface stable?", ["Tests and callers depend on it", "It's faster", "Python requires it", "No reason"], 0, ""),
Q("What does refactoring mean?", ["Adding features", "Improving code structure without changing behaviour", "Rewriting in another language", "Deleting tests"], 1, ""),
Q("Two intervals [s1, e1) and [s2, e2) overlap when…", ["s1 < e2 and s2 < e1", "s1 == s2", "e1 > e2", "s1 < s2"], 0, ""),
],
}

# Coding tasks used only in the level exams and the final exam (unseen practice).
def T(title, level, task, starter, tests, solution):
    return dict(title=title, level=level, task=task, starter=starter, tests=tests, solution=solution, hint="")

EXAM_TASKS = {
"Beginner": [
T("Count positives", 1, r'''Write `count_positive(nums)` returning how many numbers are greater than 0.''',
r'''def count_positive(nums):
    pass''',
r'''check(count_positive([1, -2, 3, 0]) == 2 and count_positive([]) == 0, "count_positive is wrong")''',
r'''def count_positive(nums):
    return sum(1 for n in nums if n > 0)'''),
T("Shout", 1, r'''Write `shout(s)` returning `s` in uppercase with `"!"` added, after stripping spaces. `" hi "` → `"HI!"`.''',
r'''def shout(s):
    pass''',
r'''check(shout(" hi ") == "HI!" and shout("ok") == "OK!", "shout is wrong")''',
r'''def shout(s):
    return s.strip().upper() + "!"'''),
T("Number classifier", 2, r'''Write `classify(n)` returning `"fizz"` if divisible by 3, `"buzz"` if by 5, `"fizzbuzz"` if both, otherwise `str(n)`.''',
r'''def classify(n):
    pass''',
r'''check([classify(i) for i in (3, 5, 15, 7)] == ["fizz", "buzz", "fizzbuzz", "7"], "classify is wrong")''',
r'''def classify(n):
    if n % 15 == 0:
        return "fizzbuzz"
    if n % 3 == 0:
        return "fizz"
    if n % 5 == 0:
        return "buzz"
    return str(n)'''),
T("Sum of digits string", 2, r'''Write `digit_total(text)` that adds up every digit character in a string. `"a1b22c"` → `5`.''',
r'''def digit_total(text):
    pass''',
r'''check(digit_total("a1b22c") == 5 and digit_total("none") == 0, "digit_total is wrong")''',
r'''def digit_total(text):
    return sum(int(c) for c in text if c.isdigit())'''),
T("Times table string", 2, r'''Write `table(n)` returning a list of strings `"n x i = r"` for i in 1..5.''',
r'''def table(n):
    pass''',
r'''check(table(3) == ["3 x 1 = 3", "3 x 2 = 6", "3 x 3 = 9", "3 x 4 = 12", "3 x 5 = 15"], "table is wrong")''',
r'''def table(n):
    return [f"{n} x {i} = {n * i}" for i in range(1, 6)]'''),
],
"Intermediate": [
T("Letter histogram", 2, r'''Write `histogram(text)` returning a dict letter → count for alphabetic characters only, lowercase.''',
r'''def histogram(text):
    pass''',
r'''check(histogram("Aab!b") == {"a": 2, "b": 2}, "histogram is wrong")''',
r'''def histogram(text):
    counts = {}
    for ch in text.lower():
        if ch.isalpha():
            counts[ch] = counts.get(ch, 0) + 1
    return counts'''),
T("Safe average", 2, r'''Write `safe_average(values)` that ignores items that can't be converted to float and returns the average of the rest, or `None` if nothing is valid.''',
r'''def safe_average(values):
    pass''',
r'''check(safe_average(["1", "x", 3, "5.0"]) == 3.0, "expected 3.0")
check(safe_average(["a", None]) is None, "expected None")''',
r'''def safe_average(values):
    nums = []
    for v in values:
        try:
            nums.append(float(v))
        except (TypeError, ValueError):
            pass
    return sum(nums) / len(nums) if nums else None'''),
T("Group scores", 2, r'''`rows` is a list of `(name, score)` tuples. Write `best_scores(rows)` returning a dict name → highest score.''',
r'''def best_scores(rows):
    pass''',
r'''check(best_scores([("a", 3), ("b", 5), ("a", 9), ("b", 1)]) == {"a": 9, "b": 5}, "best_scores is wrong")''',
r'''def best_scores(rows):
    best = {}
    for name, score in rows:
        if name not in best or score > best[name]:
            best[name] = score
    return best'''),
T("Compose", 3, r'''Write `compose(*funcs)` returning a function that applies the functions right to left: `compose(f, g)(x) == f(g(x))`. With no functions, return the identity.''',
r'''def compose(*funcs):
    pass''',
r'''inc = lambda x: x + 1
dbl = lambda x: x * 2
check(compose(inc, dbl)(5) == 11 and compose(dbl, inc)(5) == 12, "compose order is wrong")
check(compose()(7) == 7, "empty compose is identity")''',
r'''def compose(*funcs):
    def run(x):
        for f in reversed(funcs):
            x = f(x)
        return x
    return run'''),
T("JSON round trip", 2, r'''Write `to_json_sorted(d)` returning JSON text with sorted keys and no spaces after separators (`separators=(",", ":")`).''',
r'''import json

def to_json_sorted(d):
    pass''',
r'''check(to_json_sorted({"b": 1, "a": [1, 2]}) == '{"a":[1,2],"b":1}', "output is wrong")''',
r'''import json

def to_json_sorted(d):
    return json.dumps(d, sort_keys=True, separators=(",", ":"))'''),
],
"Advanced": [
T("Temperature log class", 2, r'''Create `TempLog` with `add(t)`, properties `high`, `low`, `average` (None when empty) and `__len__`.''',
r'''class TempLog:
    pass''',
r'''t = TempLog()
check(t.high is None and len(t) == 0, "empty log")
for v in (3, -2, 5):
    t.add(v)
check(t.high == 5 and t.low == -2 and t.average == 2 and len(t) == 3, "stats are wrong")''',
r'''class TempLog:
    def __init__(self):
        self._temps = []

    def add(self, t):
        self._temps.append(t)

    @property
    def high(self):
        return max(self._temps) if self._temps else None

    @property
    def low(self):
        return min(self._temps) if self._temps else None

    @property
    def average(self):
        return sum(self._temps) / len(self._temps) if self._temps else None

    def __len__(self):
        return len(self._temps)'''),
T("Window generator", 2, r'''Write a generator `windows(items, n)` yielding tuples of `n` consecutive items.''',
r'''def windows(items, n):
    pass''',
r'''check(list(windows([1, 2, 3, 4], 2)) == [(1, 2), (2, 3), (3, 4)], "windows is wrong")
check(list(windows([1], 2)) == [], "too short -> nothing")''',
r'''def windows(items, n):
    items = list(items)
    for i in range(len(items) - n + 1):
        yield tuple(items[i:i + n])'''),
T("Timing-free cache decorator", 3, r'''Write decorator `once` so the function body runs only on the first call; later calls return the first result.''',
r'''import functools

def once(func):
    pass''',
r'''calls = []
@once
def setup():
    calls.append(1)
    return "ready"
check(setup() == "ready" and setup() == "ready" and calls == [1], "body must run once")''',
r'''import functools

def once(func):
    result = []
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        if not result:
            result.append(func(*args, **kwargs))
        return result[0]
    return wrapper'''),
T("Vector dataclass", 3, r'''Create a frozen dataclass `Vec(x: float, y: float)` supporting `+`, `-`, multiplication by a number with `*`, and `abs()` (length).''',
r'''from dataclasses import dataclass
''',
r'''a, b = Vec(1, 2), Vec(3, 4)
check(a + b == Vec(4, 6) and b - a == Vec(2, 2) and a * 3 == Vec(3, 6), "operators are wrong")
check(abs(b) == 5, "abs is wrong")''',
r'''from dataclasses import dataclass

@dataclass(frozen=True)
class Vec:
    x: float
    y: float

    def __add__(self, o):
        return Vec(self.x + o.x, self.y + o.y)

    def __sub__(self, o):
        return Vec(self.x - o.x, self.y - o.y)

    def __mul__(self, k):
        return Vec(self.x * k, self.y * k)

    def __abs__(self):
        return (self.x ** 2 + self.y ** 2) ** 0.5'''),
],
"Professional": [
T("Rate limiter", 3, r'''Create `RateLimiter(limit, window)` with `allow(t)` where `t` is a timestamp in seconds: return `True` if fewer than `limit` calls were allowed in the last `window` seconds (calls at time ≤ t - window no longer count), else `False`.''',
r'''from collections import deque

class RateLimiter:
    pass''',
r'''r = RateLimiter(2, 10)
check([r.allow(t) for t in (0, 1, 2, 10, 11, 12)] == [True, True, False, True, True, False], "allow sequence is wrong")''',
r'''from collections import deque

class RateLimiter:
    def __init__(self, limit, window):
        self.limit = limit
        self.window = window
        self.calls = deque()

    def allow(self, t):
        while self.calls and self.calls[0] <= t - self.window:
            self.calls.popleft()
        if len(self.calls) < self.limit:
            self.calls.append(t)
            return True
        return False'''),
T("Kth smallest", 2, r'''Write `kth_smallest(nums, k)` (1-based) in O(n log k) or better using `heapq`.''',
r'''import heapq

def kth_smallest(nums, k):
    pass''',
r'''check(kth_smallest([7, 2, 9, 4, 1], 2) == 2 and kth_smallest([5], 1) == 5, "kth_smallest is wrong")
check("heapq" in SOURCE, "use heapq")''',
r'''import heapq

def kth_smallest(nums, k):
    return heapq.nsmallest(k, nums)[-1]'''),
T("Topological order", 3, r'''Write `build_order(deps)` where `deps` maps task → list of tasks it depends on. Return a list where every task comes after its dependencies (ties: alphabetical). Raise `ValueError` on a cycle.''',
r'''def build_order(deps):
    pass''',
r'''order = build_order({"app": ["lib", "utils"], "lib": ["utils"], "utils": []})
check(order == ["utils", "lib", "app"], "order is wrong: %r" % (order,))
check(raises(ValueError, build_order, {"a": ["b"], "b": ["a"]}), "cycle must raise ValueError")''',
r'''def build_order(deps):
    nodes = set(deps)
    for ds in deps.values():
        nodes.update(ds)
    remaining = {n: set(deps.get(n, [])) for n in nodes}
    order = []
    while remaining:
        ready = sorted(n for n, d in remaining.items() if not d)
        if not ready:
            raise ValueError("cycle detected")
        n = ready[0]
        order.append(n)
        del remaining[n]
        for d in remaining.values():
            d.discard(n)
    return order'''),
T("Word index", 2, r'''Write `line_index(text)` returning a dict lowercase word → sorted list of distinct 1-based line numbers where it appears.''',
r'''def line_index(text):
    pass''',
r'''check(line_index("a b\nB c\na a") == {"a": [1, 3], "b": [1, 2], "c": [2]}, "line_index is wrong")''',
r'''def line_index(text):
    index = {}
    for n, line in enumerate(text.splitlines(), start=1):
        for w in set(line.lower().split()):
            index.setdefault(w, []).append(n)
    return {w: sorted(v) for w, v in index.items()}'''),
],
}


# ---------------------------------------------------------------- Projects level
QUIZ.update({
"build-calculator": [
Q("Why should a library function like `divide` **raise** an error instead of printing one?", ["Printing is slower", "So the calling code decides how to handle the problem", "Python forbids print in functions", "Raising makes the result more precise"], 1, "Raising lets each caller choose: show a message, retry, or stop."),
Q(P, ["8", "6", "add", "Error"], 0, "The dict stores the function; OPS['+'] is add, then (5, 3) calls it.", 'def add(a, b):\n    return a + b\nOPS = {"+": add}\nprint(OPS["+"](5, 3))', True),
Q("What is a dispatch table?", ["A database table", "A dict that maps keys to functions", "A list of errors", "A sorting algorithm"], 1, "It replaces long if/elif chains."),
Q(P, ["(12.0, '*', 3.0)", "[12, '*', 3]", "12 * 3", "36"], 0, "Unpack the three parts, convert numbers with float().", 'a, op, b = "12 * 3".split()\nprint((float(a), op, float(b)))', True),
Q(P, ["5", "5.0", "True", "Error"], 0, "is_integer() is True for 5.0, so int() drops the .0.", 'x = 5.0\nprint(str(int(x)) if x.is_integer() else str(x))', True),
Q("Where should `input()` and `print()` live in a well-designed program?", ["In every function", "At the edges, e.g. in main()", "Only in library functions", "In the dispatch table"], 1, "Keep calculation functions pure; do input and output in one place."),
],
"build-text-toolkit": [
Q(P, ["hello", "Hello!", "hello!", "(hello)"], 0, "strip removes those characters from both ends; lower() lowercases.", 'print("(Hello!)".strip(".,!?()").lower())', True),
Q(P, ["['Hi', ' Bye', ' Ok', '']", "['Hi', 'Bye', 'Ok']", "3", "['Hi. Bye! Ok?']"], 0, "re.split keeps the pieces between separators, including the empty end.", 'import re\nprint(re.split(r"[.!?]+", "Hi. Bye! Ok?"))', True),
Q(P, ["hello-world", "hello--world-", "hello world", "-hello-world-"], 0, "Runs of non-alphanumerics become one dash, then strip removes the edge dashes.", 'import re\nprint(re.sub(r"[^a-z0-9]+", "-", "Hello, World!".lower()).strip("-"))', True),
Q("What does `\\b` mean in a regular expression?", ["A backspace", "A word boundary", "Any letter", "The beginning of the text"], 1, "It matches between a word character and a non-word character."),
Q("Why write regex patterns as raw strings like `r\"\\d+\"`?", ["They run faster", "Backslashes reach the regex engine unchanged", "They are case-insensitive", "Required by Python 3"], 1, ""),
Q(P, ["[('b', 2), ('a', 1)]", "[('a', 1), ('b', 2)]", "{'b': 2, 'a': 1}", "Error"], 0, "Sort by count descending (the minus), then by word.", 'counts = {"a": 1, "b": 2}\nprint(sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])))', True),
],
"build-bank": [
Q("What is an *invariant* in a class?", ["A constant variable", "A rule that must always be true, e.g. balance ≥ 0", "A method that never changes", "A private attribute"], 1, ""),
Q("What makes a transfer *atomic*?", ["It runs very fast", "It either fully happens or changes nothing", "It uses threads", "It logs every step"], 1, "Validate and look up everything before changing any balance."),
Q(P, ["70", "100", "Error", "None"], 0, "The withdrawal succeeds, so 30 is subtracted.", 'class A:\n    def __init__(self):\n        self.balance = 100\n    def withdraw(self, x):\n        if x > self.balance:\n            raise ValueError("low")\n        self.balance -= x\na = A()\na.withdraw(30)\nprint(a.balance)', True),
Q("Why create a custom exception like `InsufficientFunds`?", ["To avoid using try", "So callers can catch exactly that problem", "Python requires one per class", "To print nicer errors automatically"], 1, ""),
Q(P, ["[('deposit', 5)]", "[['deposit', 5]]", "('deposit', 5)", "Error"], 0, "JSON turns tuples into lists; tuple(h) converts each back.", 'import json\nh = json.loads(json.dumps([("deposit", 5)]))\nprint([tuple(x) for x in h])', True),
Q("A `@classmethod` like `Bank.from_json(text)` is typically used as…", ["A destructor", "An alternative constructor", "A private helper", "A property"], 1, ""),
],
"modules-imports": [
Q("What does `import mathlib` do the second time it runs in the same program?", ["Runs mathlib.py again", "Reuses the already-loaded module object", "Raises ImportError", "Creates a copy of the module"], 1, "Modules are cached in sys.modules."),
Q("What is the value of `__name__` inside an imported module `tools.py`?", ["\"__main__\"", "\"tools\"", "\"tools.py\"", "None"], 1, ""),
Q("What makes a folder a regular package?", ["A main.py file", "An __init__.py file", "A setup.py file", "Its name starting with pkg_"], 1, ""),
Q("Inside package `shapes`, what does `from .circle import area` mean?", ["Import from the module circle in this same package", "Import from the current working directory", "A syntax error", "Import every circle on the system"], 0, "The dot is a relative import."),
Q("What does `__all__` control?", ["Which names `from module import *` brings in", "Which functions are fast", "The import order", "Private attributes in classes"], 0, ""),
Q("Module A imports B and B imports A at the top. What is the usual fix?", ["Rename both files", "Move the shared code into a third module both can import", "Use import * everywhere", "Add more __init__.py files"], 1, ""),
],
"build-gradebook": [
Q("In a layered multi-file app, which module should import nothing of ours?", ["main.py", "report.py", "models.py", "storage.py"], 2, "Dependencies point down towards the data model."),
Q("Why put the public API in a package's `__init__.py`?", ["It runs faster", "Callers import from one place, so internal files can change freely", "Python requires it", "To hide the package from tests"], 1, ""),
Q(P, ["Ann 4.5", "Ann 4", "Error", "Ann [5, 4]"], 0, "The property computes the average of [5, 4].", 'from dataclasses import dataclass, field\n@dataclass\nclass S:\n    name: str\n    grades: list = field(default_factory=list)\n    @property\n    def average(self):\n        return sum(self.grades) / len(self.grades)\ns = S("Ann", [5, 4])\nprint(s.name, s.average)', True),
Q("Why use `field(default_factory=list)` in a dataclass?", ["To make grades private", "So each instance gets its own new list", "To sort the list", "It is faster than []"], 1, "A plain [] default would be shared by every instance."),
Q(P, ["None", "Error", "[]", "0"], 0, "max() with default= returns the default for an empty sequence.", 'print(max([], key=len, default=None))', True),
Q("Why should `handle(command, students)` **return** text instead of printing it?", ["Printing is not allowed", "It can be tested without capturing output and reused elsewhere", "Return is faster", "So input() works"], 1, ""),
],
})

EXAM_TASKS["Projects"] = [
T("Unit converter library", 2, r'''Write a mini library: `c_to_f(c)`, `f_to_c(f)` (both rounded to 1 decimal) and `convert(value, unit)` where `unit` is `"C"` (convert to °F) or `"F"` (convert to °C), raising `ValueError` for other units.''',
r'''def c_to_f(c):
    pass


def f_to_c(f):
    pass


def convert(value, unit):
    pass''',
r'''check(c_to_f(100) == 212.0 and f_to_c(32) == 0.0 and f_to_c(100) == 37.8, "conversions")
check(convert(0, "C") == 32.0 and convert(212, "F") == 100.0, "convert")
check(raises(ValueError, convert, 1, "K"), "unknown unit raises ValueError")''',
r'''def c_to_f(c):
    return round(c * 9 / 5 + 32, 1)


def f_to_c(f):
    return round((f - 32) * 5 / 9, 1)


def convert(value, unit):
    if unit == "C":
        return c_to_f(value)
    if unit == "F":
        return f_to_c(value)
    raise ValueError(f"unknown unit: {unit}")'''),
dict(title="Inventory modules", level=3, task=r'''Write `inventory.py` with `add_item(stock, name, qty)` (returns a **new** dict with the quantity added) and `low_stock(stock, limit=5)` (sorted names below the limit). In `main.py`, import the module as `inv`, add 3 pens to `{"pen": 1, "ink": 9}` and print `inv.low_stock(...)`.''',
starter={"main.py": "# import inventory as inv\n", "inventory.py": "def add_item(stock, name, qty):\n    pass\n\n\ndef low_stock(stock, limit=5):\n    pass\n"},
tests=r'''import inventory
s = {"pen": 1}
check(inventory.add_item(s, "pen", 3) == {"pen": 4} and s == {"pen": 1}, "add_item returns a new dict")
check(inventory.low_stock({"a": 1, "b": 9, "c": 2}) == ["a", "c"], "low_stock")
check("import inventory as inv" in FILES["main.py"] and OUTPUT.strip() == "['pen']", "main imports as inv and prints ['pen']")''',
solution={"main.py": 'import inventory as inv\n\nstock = inv.add_item({"pen": 1, "ink": 9}, "pen", 3)\nprint(inv.low_stock(stock))\n',
          "inventory.py": "def add_item(stock, name, qty):\n    new = dict(stock)\n    new[name] = new.get(name, 0) + qty\n    return new\n\n\ndef low_stock(stock, limit=5):\n    return sorted(n for n, q in stock.items() if q < limit)\n"}, hint=""),
dict(title="Shapes package", level=3, task=r'''Create package `geo` with `geo/area.py` (`rect(w, h)`, `circle(r)` rounded to 2 decimals) and `geo/__init__.py` re-exporting both with a relative import. `main.py` does `import geo` and prints `geo.rect(2, 5)` and `geo.circle(1)`.''',
starter={"main.py": "import geo\n\nprint(geo.rect(2, 5))\nprint(geo.circle(1))\n"},
tests=r'''import geo
check(geo.rect(2, 5) == 10 and geo.circle(1) == 3.14, "functions")
check("from ." in FILES.get("geo/__init__.py", ""), "re-export with a relative import")
check(LINES == ["10", "3.14"], "main output")''',
solution={"main.py": "import geo\n\nprint(geo.rect(2, 5))\nprint(geo.circle(1))\n", "geo/__init__.py": "from .area import circle, rect\n",
          "geo/area.py": "import math\n\n\ndef rect(w, h):\n    return w * h\n\n\ndef circle(r):\n    return round(math.pi * r ** 2, 2)\n"}, hint=""),
]
