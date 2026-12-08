"""Extra exercises for the Intermediate modules."""


def X(title, level, sig, task, tests, solution, hint, starter=None, stdin=""):
    return dict(title=title, level=level, task=task, starter=starter if starter is not None else sig + ":\n    pass",
                tests=tests, solution=solution, hint=hint, stdin=stdin)


EXTRA = {
"lists-tuples": [
X("Last n items", 1, "def last_n(items, n)", r'''Write `last_n(items, n)` returning the last `n` items with a slice (all items if `n` is larger).''',
r'''check(last_n([1, 2, 3, 4], 2) == [3, 4] and last_n([1], 5) == [1] and last_n([1, 2], 0) == [], "last_n is wrong")''',
r'''def last_n(items, n):
    return items[len(items) - n:] if n else []''', "Careful: items[-0:] returns everything."),
X("Remove all", 1, "def remove_all(items, value)", r'''Write `remove_all(items, value)` returning a new list without any occurrence of `value`.''',
r'''check(remove_all([1, 2, 1, 3, 1], 1) == [2, 3] and remove_all([], 1) == [], "remove_all is wrong")''',
r'''def remove_all(items, value):
    return [x for x in items if x != value]''', "Keep everything that is not value."),
X("Pairs to two lists", 2, "def unzip(pairs)", r'''Write `unzip(pairs)` turning `[(1, "a"), (2, "b")]` into `([1, 2], ["a", "b"])`.''',
r'''check(unzip([(1, "a"), (2, "b")]) == ([1, 2], ["a", "b"]) and unzip([]) == ([], []), "unzip is wrong")''',
r'''def unzip(pairs):
    return [a for a, _ in pairs], [b for _, b in pairs]''', "Two comprehensions, or zip(*pairs)."),
X("Sorted copy", 1, "def sorted_desc(items)", r'''Write `sorted_desc(items)` returning a new list sorted from largest to smallest, leaving the input unchanged.''',
r'''data = [3, 1, 2]
check(sorted_desc(data) == [3, 2, 1] and data == [3, 1, 2], "return a new descending list, keep the input")''',
r'''def sorted_desc(items):
    return sorted(items, reverse=True)''', "sorted(..., reverse=True)"),
X("Index of max", 2, "def argmax(nums)", r'''Write `argmax(nums)` returning the index of the largest value (first one if tied).''',
r'''check(argmax([3, 9, 2, 9]) == 1 and argmax([5]) == 0, "argmax is wrong")''',
r'''def argmax(nums):
    return nums.index(max(nums))''', "nums.index(max(nums))"),
X("Interleave", 2, "def interleave(a, b)", r'''Write `interleave(a, b)` alternating items: `[1, 2, 3]`, `["a", "b"]` → `[1, "a", 2, "b", 3]`.''',
r'''check(interleave([1, 2, 3], ["a", "b"]) == [1, "a", 2, "b", 3] and interleave([], [1]) == [1], "interleave is wrong")''',
r'''def interleave(a, b):
    out = []
    for i in range(max(len(a), len(b))):
        if i < len(a):
            out.append(a[i])
        if i < len(b):
            out.append(b[i])
    return out''', "Loop up to the longer length."),
X("Is sorted", 1, "def is_sorted(nums)", r'''Write `is_sorted(nums)` returning `True` if the list is in non-decreasing order.''',
r'''check(is_sorted([1, 2, 2, 5]) is True and is_sorted([3, 1]) is False and is_sorted([]) is True, "is_sorted is wrong")''',
r'''def is_sorted(nums):
    return all(nums[i] <= nums[i + 1] for i in range(len(nums) - 1))''', "Compare each neighbour pair."),
X("Tuple record", 1, "def describe(person)", r'''`person` is a tuple `(name, age, city)`. Write `describe(person)` using tuple unpacking, returning `"Ann (30) from Kuopio"`.''',
r'''check(describe(("Ann", 30, "Kuopio")) == "Ann (30) from Kuopio", "describe is wrong")''',
r'''def describe(person):
    name, age, city = person
    return f"{name} ({age}) from {city}"''', "name, age, city = person"),
X("Grid neighbours", 3, "def neighbours(grid, r, c)", r'''Write `neighbours(grid, r, c)` returning the sum of the up/down/left/right neighbours of cell `(r, c)` in a 2D list, ignoring positions outside the grid.''',
r'''g = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
check(neighbours(g, 1, 1) == 20 and neighbours(g, 0, 0) == 6 and neighbours(g, 2, 2) == 14, "neighbours is wrong")''',
r'''def neighbours(grid, r, c):
    total = 0
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        rr, cc = r + dr, c + dc
        if 0 <= rr < len(grid) and 0 <= cc < len(grid[0]):
            total += grid[rr][cc]
    return total''', "Loop over the four direction offsets and check bounds."),
X("Deep copy", 2, "def clone_grid(grid)", r'''Write `clone_grid(grid)` returning a copy of a 2D list whose inner lists are also new (changing the copy must not change the original).''',
r'''g = [[1, 2], [3, 4]]
c = clone_grid(g)
c[0][0] = 99
check(g[0][0] == 1 and c == [[99, 2], [3, 4]], "inner lists must be copied too")''',
r'''def clone_grid(grid):
    return [row[:] for row in grid]''', "Copy each row: [row[:] for row in grid] (or copy.deepcopy)."),
],
"dicts-sets": [
X("Lookup table", 1, "def grade_points(grade)", r'''Write `grade_points(grade)` using a dict: `"A"`→4, `"B"`→3, `"C"`→2, `"D"`→1, anything else → 0.''',
r'''check([grade_points(g) for g in "ABCDF"] == [4, 3, 2, 1, 0], "grade_points is wrong")''',
r'''def grade_points(grade):
    return {"A": 4, "B": 3, "C": 2, "D": 1}.get(grade, 0)''', "dict.get with a default."),
X("Count by length", 1, "def length_counts(words)", r'''Write `length_counts(words)` returning a dict length → how many words have that length.''',
r'''check(length_counts(["a", "bb", "cc", "d"]) == {1: 2, 2: 2} and length_counts([]) == {}, "length_counts is wrong")''',
r'''def length_counts(words):
    counts = {}
    for w in words:
        counts[len(w)] = counts.get(len(w), 0) + 1
    return counts''', "The counting pattern with .get()."),
X("Only in first", 1, "def only_first(a, b)", r'''Write `only_first(a, b)` returning a sorted list of values in `a` but not in `b`.''',
r'''check(only_first([1, 2, 3, 3], [2, 4]) == [1, 3], "only_first is wrong")''',
r'''def only_first(a, b):
    return sorted(set(a) - set(b))''', "Set difference."),
X("Merge with sum", 2, "def merge_sum(d1, d2)", r'''Write `merge_sum(d1, d2)` returning a new dict where shared keys have their values added.''',
r'''check(merge_sum({"a": 1, "b": 2}, {"b": 3, "c": 4}) == {"a": 1, "b": 5, "c": 4}, "merge_sum is wrong")''',
r'''def merge_sum(d1, d2):
    out = dict(d1)
    for k, v in d2.items():
        out[k] = out.get(k, 0) + v
    return out''', "Copy d1, then add d2's values."),
X("Sort dict by value", 2, "def by_value(d)", r'''Write `by_value(d)` returning the keys sorted by their value, largest first.''',
r'''check(by_value({"a": 1, "b": 5, "c": 3}) == ["b", "c", "a"], "by_value is wrong")''',
r'''def by_value(d):
    return sorted(d, key=d.get, reverse=True)''', "sorted(d, key=d.get, reverse=True)"),
X("Filter a dict", 1, "def expensive(prices, limit)", r'''Write `expensive(prices, limit)` returning a dict of only the items costing more than `limit`.''',
r'''check(expensive({"tea": 2, "cake": 5, "pie": 7}, 4) == {"cake": 5, "pie": 7}, "expensive is wrong")''',
r'''def expensive(prices, limit):
    return {k: v for k, v in prices.items() if v > limit}''', "A dict comprehension with if."),
X("Unique letters", 1, "def all_unique(word)", r'''Write `all_unique(word)` returning `True` if no letter repeats (case-insensitive).''',
r'''check(all_unique("Python") is True and all_unique("Hello") is False and all_unique("Aa") is False, "all_unique is wrong")''',
r'''def all_unique(word):
    w = word.lower()
    return len(set(w)) == len(w)''', "Compare the set size with the length."),
X("Nested get", 2, "def get_path(d, path)", r'''Write `get_path(d, path)` following a list of keys through nested dicts; return `None` if any key is missing.''',
r'''data = {"user": {"address": {"city": "Joensuu"}}}
check(get_path(data, ["user", "address", "city"]) == "Joensuu" and get_path(data, ["user", "phone"]) is None and get_path(data, []) == data, "get_path is wrong")''',
r'''def get_path(d, path):
    current = d
    for key in path:
        if not isinstance(current, dict) or key not in current:
            return None
        current = current[key]
    return current''', "Walk one level per key."),
X("Group anagrams", 3, "def group_anagrams(words)", r'''Write `group_anagrams(words)` returning a list of groups (lists) of words that are anagrams, groups in first-seen order.''',
r'''check(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]) == [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]], "group_anagrams is wrong")''',
r'''def group_anagrams(words):
    groups = {}
    for w in words:
        groups.setdefault("".join(sorted(w)), []).append(w)
    return list(groups.values())''', "Key each word by its sorted letters."),
X("Symmetric difference", 1, "def in_exactly_one(a, b)", r'''Write `in_exactly_one(a, b)` returning a sorted list of values in exactly one of the two lists.''',
r'''check(in_exactly_one([1, 2, 3], [2, 3, 4]) == [1, 4], "in_exactly_one is wrong")''',
r'''def in_exactly_one(a, b):
    return sorted(set(a) ^ set(b))''', "The ^ operator."),
],
"functions": [
X("Keyword arguments", 1, "def full_name(first, last, title=\"\")", r'''Write `full_name(first, last, title="")` returning `"Dr Ada Lovelace"` when a title is given and `"Ada Lovelace"` otherwise.''',
r'''check(full_name("Ada", "Lovelace") == "Ada Lovelace" and full_name("Ada", "Lovelace", title="Dr") == "Dr Ada Lovelace", "full_name is wrong")''',
r'''def full_name(first, last, title=""):
    name = f"{first} {last}"
    return f"{title} {name}" if title else name''', "Add the title only when it is not empty."),
X("Return several values", 1, "def stats(nums)", r'''Write `stats(nums)` returning a tuple `(minimum, maximum, average)`.''',
r'''check(stats([2, 4, 9]) == (2, 9, 5), "stats is wrong")''',
r'''def stats(nums):
    return min(nums), max(nums), sum(nums) / len(nums)''', "return a, b, c"),
X("Apply to all", 2, "def apply_all(func, items)", r'''Write `apply_all(func, items)` returning `[func(x) for each x]`.''',
r'''check(apply_all(abs, [-1, 2, -3]) == [1, 2, 3] and apply_all(str.upper, ["a"]) == ["A"], "apply_all is wrong")''',
r'''def apply_all(func, items):
    return [func(x) for x in items]''', "Functions can be passed like any value."),
X("Count calls with default list", 2, "def make_log()", r'''Write `make_log()` returning a fresh empty list every time it is called (show you avoid shared state).''',
r'''a = make_log(); a.append(1)
check(make_log() == [] and a is not make_log(), "make_log must return a new list each time")''',
r'''def make_log():
    return []''', "Create the list inside the function."),
X("Join with options", 2, "def join_words(*words, sep=\" \")", r'''Write `join_words(*words, sep=" ")` joining any number of words with `sep`.''',
r'''check(join_words("a", "b", "c") == "a b c" and join_words("x", "y", sep="-") == "x-y" and join_words() == "", "join_words is wrong")''',
r'''def join_words(*words, sep=" "):
    return sep.join(words)''', "words is a tuple."),
X("Recursive power", 2, "def power(base, exp)", r'''Write `power(base, exp)` recursively for `exp ≥ 0` (no `**`).''',
r'''check(power(2, 10) == 1024 and power(5, 0) == 1 and power(3, 3) == 27, "power is wrong")
check("**" not in SOURCE, "Do not use **")''',
r'''def power(base, exp):
    if exp == 0:
        return 1
    return base * power(base, exp - 1)''', "Base case exp == 0."),
X("Recursive palindrome", 2, "def is_pal(s)", r'''Write `is_pal(s)` recursively: compare the first and last characters, then recurse on the middle.''',
r'''check(is_pal("racecar") is True and is_pal("ab") is False and is_pal("") is True, "is_pal is wrong")
check("[::-1]" not in SOURCE, "Use recursion, not slicing with -1")''',
r'''def is_pal(s):
    if len(s) < 2:
        return True
    return s[0] == s[-1] and is_pal(s[1:-1])''', "s[1:-1] is the middle."),
X("Count down recursively", 1, "def countdown(n)", r'''Write `countdown(n)` returning a list from `n` down to 1, recursively.''',
r'''check(countdown(4) == [4, 3, 2, 1] and countdown(0) == [], "countdown is wrong")''',
r'''def countdown(n):
    if n <= 0:
        return []
    return [n] + countdown(n - 1)''', "[n] + countdown(n - 1)"),
X("Hanoi moves", 3, "def hanoi(n, a=\"A\", b=\"B\", c=\"C\")", r'''Write `hanoi(n, a="A", b="B", c="C")` returning the list of moves `(from, to)` that solves the Tower of Hanoi moving `n` discs from peg `a` to peg `c`.''',
r'''check(hanoi(1) == [("A", "C")] and hanoi(2) == [("A", "B"), ("A", "C"), ("B", "C")] and len(hanoi(5)) == 31, "hanoi is wrong")''',
r'''def hanoi(n, a="A", b="B", c="C"):
    if n == 0:
        return []
    return hanoi(n - 1, a, c, b) + [(a, c)] + hanoi(n - 1, b, a, c)''', "Move n-1 to the spare peg, move the biggest, move n-1 back on top."),
X("Docstring and hints", 1, "def kmh(ms)", r'''Write `kmh(ms: float) -> float` converting metres per second to km/h (× 3.6), with a docstring and type hints.''',
r'''check(approx(kmh(10), 36.0), "kmh(10) should be 36.0")
check(bool(kmh.__doc__) and kmh.__annotations__.get("return") is float, "add a docstring and type hints")''',
r'''def kmh(ms: float) -> float:
    """Convert metres per second to kilometres per hour."""
    return ms * 3.6''', "def kmh(ms: float) -> float:"),
],
"comprehensions": [
X("Uppercase names", 1, "def upper_all(names)", r'''Write `upper_all(names)` with a list comprehension.''',
r'''check(upper_all(["ann", "bo"]) == ["ANN", "BO"], "upper_all is wrong")''',
r'''def upper_all(names):
    return [n.upper() for n in names]''', "[n.upper() for n in names]"),
X("Negatives to zero", 1, "def clip_negatives(nums)", r'''Write `clip_negatives(nums)` replacing negatives with 0 using a conditional expression inside a comprehension.''',
r'''check(clip_negatives([3, -1, 0, -5, 2]) == [3, 0, 0, 0, 2], "clip_negatives is wrong")''',
r'''def clip_negatives(nums):
    return [n if n > 0 else 0 for n in nums]''', "[n if n > 0 else 0 for n in nums]"),
X("Word to length dict", 1, "def lengths(words)", r'''Write `lengths(words)` returning `{word: len(word)}` with a dict comprehension.''',
r'''check(lengths(["hi", "you"]) == {"hi": 2, "you": 3}, "lengths is wrong")''',
r'''def lengths(words):
    return {w: len(w) for w in words}''', "{w: len(w) for w in words}"),
X("Flatten with comprehension", 2, "def flat(rows)", r'''Write `flat(rows)` flattening a list of lists with a nested comprehension.''',
r'''check(flat([[1, 2], [3], []]) == [1, 2, 3], "flat is wrong")''',
r'''def flat(rows):
    return [x for row in rows for x in row]''', "[x for row in rows for x in row]"),
X("Multiplication table", 2, "def table(n)", r'''Write `table(n)` returning an n×n list where cell `[i][j]` is `(i+1)*(j+1)`.''',
r'''check(table(3) == [[1, 2, 3], [2, 4, 6], [3, 6, 9]], "table is wrong")''',
r'''def table(n):
    return [[(i + 1) * (j + 1) for j in range(n)] for i in range(n)]''', "Nested comprehension."),
X("Max by key", 1, "def oldest(people)", r'''`people` is a list of `(name, age)`. Write `oldest(people)` returning the name of the oldest using `max` with `key`.''',
r'''check(oldest([("Ann", 30), ("Bo", 45), ("Cy", 22)]) == "Bo", "oldest is wrong")''',
r'''def oldest(people):
    return max(people, key=lambda p: p[1])[0]''', "max(people, key=lambda p: p[1])"),
X("Any long word", 1, "def has_long(words, n)", r'''Write `has_long(words, n)` using `any()` and a generator expression.''',
r'''check(has_long(["a", "abcdef"], 5) is True and has_long(["ab"], 5) is False, "has_long is wrong")''',
r'''def has_long(words, n):
    return any(len(w) > n for w in words)''', "any(len(w) > n for w in words)"),
X("Sorted by two keys", 2, "def rank(students)", r'''`students` is a list of `(name, score)`. Write `rank(students)` returning names sorted by score (high first), ties alphabetically.''',
r'''check(rank([("Bo", 80), ("Al", 90), ("Cy", 80)]) == ["Al", "Bo", "Cy"], "rank is wrong")''',
r'''def rank(students):
    return [n for n, s in sorted(students, key=lambda t: (-t[1], t[0]))]''', "key=lambda t: (-t[1], t[0])"),
X("Zip to dict", 1, "def to_dict(keys, values)", r'''Write `to_dict(keys, values)` building a dict with `zip`.''',
r'''check(to_dict(["a", "b"], [1, 2]) == {"a": 1, "b": 2}, "to_dict is wrong")''',
r'''def to_dict(keys, values):
    return dict(zip(keys, values))''', "dict(zip(keys, values))"),
X("Map and filter chain", 2, "def even_squares(nums)", r'''Write `even_squares(nums)` returning squares of even numbers using `map` and `filter` (no comprehension).''',
r'''check(even_squares([1, 2, 3, 4]) == [4, 16], "even_squares is wrong")
check("map(" in SOURCE and "filter(" in SOURCE, "Use map and filter")''',
r'''def even_squares(nums):
    return list(map(lambda n: n * n, filter(lambda n: n % 2 == 0, nums)))''', "filter first, then map."),
],
"exceptions": [
X("Safe index", 1, "def safe_get(items, i)", r'''Write `safe_get(items, i)` returning `items[i]` or `None` on `IndexError`.''',
r'''check(safe_get([1, 2], 1) == 2 and safe_get([1, 2], 5) is None, "safe_get is wrong")''',
r'''def safe_get(items, i):
    try:
        return items[i]
    except IndexError:
        return None''', "except IndexError"),
X("Positive int parser", 2, "def parse_positive(text)", r'''Write `parse_positive(text)` returning the int, raising `ValueError("not a number")` for non-numbers and `ValueError("must be positive")` for values ≤ 0.''',
r'''check(parse_positive("5") == 5, "valid input")
try:
    parse_positive("x"); check(False, "should raise for 'x'")
except ValueError as e:
    check("number" in str(e), "message should mention number")
try:
    parse_positive("-2"); check(False, "should raise for -2")
except ValueError as e:
    check("positive" in str(e), "message should mention positive")''',
r'''def parse_positive(text):
    try:
        n = int(text)
    except ValueError:
        raise ValueError("not a number") from None
    if n <= 0:
        raise ValueError("must be positive")
    return n''', "Convert inside try, validate after."),
X("Type check", 1, "def double(x)", r'''Write `double(x)` that raises `TypeError` unless `x` is an int or float, otherwise returns `x * 2`.''',
r'''check(double(4) == 8 and double(1.5) == 3.0, "valid values")
check(raises(TypeError, double, "4"), "strings must raise TypeError")''',
r'''def double(x):
    if not isinstance(x, (int, float)):
        raise TypeError("x must be a number")
    return x * 2''', "isinstance(x, (int, float))"),
X("Exception name", 1, "def error_name(func)", r'''Write `error_name(func)` that calls `func()` and returns the name of the exception it raises, or `"none"`.''',
r'''check(error_name(lambda: 1 / 0) == "ZeroDivisionError" and error_name(lambda: [][1]) == "IndexError" and error_name(lambda: 5) == "none", "error_name is wrong")''',
r'''def error_name(func):
    try:
        func()
    except Exception as e:
        return type(e).__name__
    return "none"''', "type(e).__name__"),
X("Validation error with field", 2, "", r'''Create `ValidationError(Exception)` that takes `field` and `message` and stores them as attributes, with `str(err)` returning `"<field>: <message>"`.''',
r'''e = ValidationError("email", "missing @")
check(e.field == "email" and e.message == "missing @" and str(e) == "email: missing @", "ValidationError is wrong")
check(isinstance(e, Exception), "must subclass Exception")''',
r'''class ValidationError(Exception):
    def __init__(self, field, message):
        super().__init__(f"{field}: {message}")
        self.field = field
        self.message = message''', "Call super().__init__ with the full text.", starter="class ValidationError(Exception):\n    pass"),
X("Cleanup order", 2, "def steps(fail)", r'''Write `steps(fail)` returning a list of strings logged during a `try/except/else/finally`: always `"try"`, then `"except"` if `fail` is true (raise a `ValueError` to get there) or `"else"` otherwise, then `"finally"`.''',
r'''check(steps(False) == ["try", "else", "finally"] and steps(True) == ["try", "except", "finally"], "steps is wrong")''',
r'''def steps(fail):
    log = []
    try:
        log.append("try")
        if fail:
            raise ValueError
    except ValueError:
        log.append("except")
    else:
        log.append("else")
    finally:
        log.append("finally")
    return log''', "Use all four clauses."),
X("Sum valid entries", 1, "def sum_valid(items)", r'''Write `sum_valid(items)` adding up the items that can be turned into ints and skipping the rest.''',
r'''check(sum_valid(["1", "x", "3", None, 4]) == 8, "sum_valid is wrong")''',
r'''def sum_valid(items):
    total = 0
    for item in items:
        try:
            total += int(item)
        except (TypeError, ValueError):
            pass
    return total''', "int(None) raises TypeError, int(\"x\") raises ValueError."),
X("Assert precondition", 1, "def mean(values)", r'''Write `mean(values)` that uses `assert values, "empty list"` before computing the average.''',
r'''check(mean([2, 4]) == 3, "mean([2, 4])")
check(raises(AssertionError, mean, []), "empty list must fail the assert")''',
r'''def mean(values):
    assert values, "empty list"
    return sum(values) / len(values)''', "assert values, \"empty list\""),
X("Re-raise", 2, "def load_number(text, log)", r'''Write `load_number(text, log)` that returns `int(text)`; on `ValueError` it appends `"bad: <text>"` to `log` and then **re-raises** the same error with a bare `raise`.''',
r'''log = []
check(load_number("7", log) == 7 and log == [], "valid input")
check(raises(ValueError, load_number, "x", log) and log == ["bad: x"], "must log then re-raise")''',
r'''def load_number(text, log):
    try:
        return int(text)
    except ValueError:
        log.append(f"bad: {text}")
        raise''', "A bare raise inside except re-raises."),
X("Error hierarchy", 2, "", r'''Create `AppError(Exception)` and two subclasses `NotFound(AppError)` and `Forbidden(AppError)`. Write `handle(exc)` that raises `exc` and returns `"app"` if an `AppError` was caught.''',
r'''check(issubclass(NotFound, AppError) and issubclass(Forbidden, AppError), "hierarchy")
check(handle(NotFound()) == "app" and handle(Forbidden()) == "app", "handle should catch AppError subclasses")
check(raises(KeyError, handle, KeyError()), "other errors pass through")''',
r'''class AppError(Exception):
    pass

class NotFound(AppError):
    pass

class Forbidden(AppError):
    pass

def handle(exc):
    try:
        raise exc
    except AppError:
        return "app"''', "except AppError catches its subclasses too.", starter=""),
],
"stdlib": [
X("Square root list", 1, "def roots(nums)", r'''Write `roots(nums)` returning square roots rounded to 2 decimals using `math.sqrt`.''',
r'''check(roots([4, 2, 9]) == [2.0, 1.41, 3.0], "roots is wrong")''',
r'''import math

def roots(nums):
    return [round(math.sqrt(n), 2) for n in nums]''', "round(math.sqrt(n), 2)", starter="import math\n\ndef roots(nums):\n    pass"),
X("Counter top words", 1, "def top(words, n)", r'''Write `top(words, n)` returning the `n` most common words (just the words) using `Counter`.''',
r'''check(top(["a", "b", "a", "c", "b", "a"], 2) == ["a", "b"], "top is wrong")''',
r'''from collections import Counter

def top(words, n):
    return [w for w, _ in Counter(words).most_common(n)]''', "Counter(words).most_common(n)", starter="from collections import Counter\n\ndef top(words, n):\n    pass"),
X("Queue with deque", 2, "", r'''Create class `Queue` backed by `collections.deque` with `enqueue(x)`, `dequeue()` (return `None` when empty) and `__len__`.''',
r'''q = Queue(); q.enqueue(1); q.enqueue(2)
check(len(q) == 2 and q.dequeue() == 1 and q.dequeue() == 2 and q.dequeue() is None, "Queue is wrong")
check("deque" in SOURCE, "Use deque")''',
r'''from collections import deque

class Queue:
    def __init__(self):
        self._d = deque()

    def enqueue(self, x):
        self._d.append(x)

    def dequeue(self):
        return self._d.popleft() if self._d else None

    def __len__(self):
        return len(self._d)''', "append and popleft", starter="from collections import deque\n\nclass Queue:\n    pass"),
X("Permutations count", 1, "def arrangements(items)", r'''Write `arrangements(items)` returning all orderings as a list of tuples using `itertools.permutations`.''',
r'''check(arrangements([1, 2, 3]) == [(1, 2, 3), (1, 3, 2), (2, 1, 3), (2, 3, 1), (3, 1, 2), (3, 2, 1)], "arrangements is wrong")''',
r'''import itertools

def arrangements(items):
    return list(itertools.permutations(items))''', "list(itertools.permutations(items))", starter="import itertools\n\ndef arrangements(items):\n    pass"),
X("Add days", 1, "def add_days(iso, n)", r'''Write `add_days(iso, n)` returning the ISO date string `n` days after `iso`.''',
r'''check(add_days("2026-12-30", 3) == "2027-01-02" and add_days("2024-02-28", 1) == "2024-02-29", "add_days is wrong")''',
r'''from datetime import date, timedelta

def add_days(iso, n):
    return (date.fromisoformat(iso) + timedelta(days=n)).isoformat()''', "timedelta(days=n)", starter="from datetime import date, timedelta\n\ndef add_days(iso, n):\n    pass"),
X("Age from birthday", 2, "def age_on(birth, today)", r'''Write `age_on(birth, today)` (ISO strings) returning the age in full years.''',
r'''check(age_on("2000-05-10", "2026-05-09") == 25 and age_on("2000-05-10", "2026-05-10") == 26, "age_on is wrong")''',
r'''from datetime import date

def age_on(birth, today):
    b, t = date.fromisoformat(birth), date.fromisoformat(today)
    return t.year - b.year - ((t.month, t.day) < (b.month, b.day))''', "Subtract one if the birthday hasn't happened yet this year.", starter="from datetime import date\n\ndef age_on(birth, today):\n    pass"),
X("Chain iterables", 1, "def all_items(*lists)", r'''Write `all_items(*lists)` returning one list with every item, using `itertools.chain`.''',
r'''check(all_items([1], [2, 3], []) == [1, 2, 3], "all_items is wrong")''',
r'''import itertools

def all_items(*lists):
    return list(itertools.chain(*lists))''', "itertools.chain(*lists)", starter="import itertools\n\ndef all_items(*lists):\n    pass"),
X("Group consecutive", 2, "def runs(items)", r'''Write `runs(items)` returning `(value, count)` pairs for consecutive runs using `itertools.groupby`: `"aabccc"` → `[("a", 2), ("b", 1), ("c", 3)]`.''',
r'''check(runs("aabccc") == [("a", 2), ("b", 1), ("c", 3)] and runs([]) == [], "runs is wrong")''',
r'''import itertools

def runs(items):
    return [(k, len(list(g))) for k, g in itertools.groupby(items)]''', "groupby yields (key, group) pairs.", starter="import itertools\n\ndef runs(items):\n    pass"),
X("Regex digits", 2, "def find_numbers(text)", r'''Write `find_numbers(text)` returning all whole numbers in the text as ints using `re.findall`.''',
r'''check(find_numbers("I have 2 cats and 13 fish, 0 dogs") == [2, 13, 0], "find_numbers is wrong")''',
r'''import re

def find_numbers(text):
    return [int(n) for n in re.findall(r"\d+", text)]''', "The pattern \\d+ matches one or more digits.", starter="import re\n\ndef find_numbers(text):\n    pass"),
X("Weighted pick", 2, "def pick(options, seed)", r'''Write `pick(options, seed)` returning one item chosen with `random.Random(seed).choice(options)`, so the same seed always gives the same item.''',
r'''opts = ["a", "b", "c", "d"]
check(pick(opts, 1) == pick(opts, 1) and pick(opts, 1) in opts, "pick must be reproducible")''',
r'''import random

def pick(options, seed):
    return random.Random(seed).choice(options)''', "random.Random(seed)", starter="import random\n\ndef pick(options, seed):\n    pass"),
],
"files": [
X("Write numbers", 1, "def save_numbers(path, nums)", r'''Write `save_numbers(path, nums)` writing one number per line.''',
r'''import os as _o
if _o.path.exists("n1.txt"):
    _o.remove("n1.txt")
save_numbers("n1.txt", [3, 1, 2])
check(open("n1.txt", encoding="utf-8").read() == "3\n1\n2\n", "file content is wrong")''',
r'''def save_numbers(path, nums):
    with open(path, "w", encoding="utf-8") as f:
        for n in nums:
            f.write(f"{n}\n")''', "with open(path, \"w\", encoding=\"utf-8\") as f:"),
X("Read numbers", 1, "def load_numbers(path)", r'''Write `load_numbers(path)` reading one int per line into a list (ignore blank lines).''',
r'''with open("n2.txt", "w", encoding="utf-8") as f:
    f.write("4\n\n5\n6\n")
check(load_numbers("n2.txt") == [4, 5, 6], "load_numbers is wrong")''',
r'''def load_numbers(path):
    with open(path, encoding="utf-8") as f:
        return [int(line) for line in f if line.strip()]''', "Skip lines where line.strip() is empty."),
X("Count words in file", 1, "def file_word_count(path)", r'''Write `file_word_count(path)` returning the number of words in a text file.''',
r'''with open("n3.txt", "w", encoding="utf-8") as f:
    f.write("one two\nthree  four five\n")
check(file_word_count("n3.txt") == 5, "expected 5")''',
r'''def file_word_count(path):
    with open(path, encoding="utf-8") as f:
        return len(f.read().split())''', "len(text.split())"),
X("Copy a file", 1, "def copy_text(src, dst)", r'''Write `copy_text(src, dst)` copying a text file's content.''',
r'''with open("n4.txt", "w", encoding="utf-8") as f:
    f.write("héllo\nworld")
import os as _o
if _o.path.exists("n4b.txt"):
    _o.remove("n4b.txt")
copy_text("n4.txt", "n4b.txt")
check(open("n4b.txt", encoding="utf-8").read() == "héllo\nworld", "copy is wrong")''',
r'''def copy_text(src, dst):
    with open(src, encoding="utf-8") as fin, open(dst, "w", encoding="utf-8") as fout:
        fout.write(fin.read())''', "One with statement can open two files."),
X("JSON settings update", 2, "def set_setting(path, key, value)", r'''Write `set_setting(path, key, value)` that loads a JSON object from `path` (or starts with `{}` if the file doesn't exist), sets the key and saves it.''',
r'''import os as _o, json as _j
if _o.path.exists("cfg.json"):
    _o.remove("cfg.json")
set_setting("cfg.json", "theme", "dark"); set_setting("cfg.json", "size", 14)
check(_j.load(open("cfg.json", encoding="utf-8")) == {"theme": "dark", "size": 14}, "settings file is wrong")''',
r'''import json

def set_setting(path, key, value):
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        data = {}
    data[key] = value
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f)''', "Load or start empty, update, dump.", starter="import json\n\ndef set_setting(path, key, value):\n    pass"),
X("JSON keys are strings", 2, "def int_keys(text)", r'''JSON object keys are always strings. Write `int_keys(text)` that parses JSON like `'{"1": "a", "2": "b"}'` and returns a dict with int keys.''',
r'''check(int_keys('{"1": "a", "2": "b"}') == {1: "a", 2: "b"}, "int_keys is wrong")''',
r'''import json

def int_keys(text):
    return {int(k): v for k, v in json.loads(text).items()}''', "Convert keys in a dict comprehension.", starter="import json\n\ndef int_keys(text):\n    pass"),
X("CSV column", 2, "def column(path, name)", r'''Write `column(path, name)` returning a list of the values in the named column of a CSV file with a header.''',
r'''with open("c1.csv", "w", encoding="utf-8", newline="") as f:
    f.write("name,city\nAnn,Kuopio\nBo,Oulu\n")
check(column("c1.csv", "city") == ["Kuopio", "Oulu"], "column is wrong")''',
r'''import csv

def column(path, name):
    with open(path, encoding="utf-8", newline="") as f:
        return [row[name] for row in csv.DictReader(f)]''', "csv.DictReader", starter="import csv\n\ndef column(path, name):\n    pass"),
X("Grep", 2, "def grep(path, word)", r'''Write `grep(path, word)` returning `(line_number, line)` pairs (1-based, without newline) for lines containing `word`.''',
r'''with open("g1.txt", "w", encoding="utf-8") as f:
    f.write("alpha\nbeta gamma\nalphabet\n")
check(grep("g1.txt", "alpha") == [(1, "alpha"), (3, "alphabet")], "grep is wrong")''',
r'''def grep(path, word):
    with open(path, encoding="utf-8") as f:
        return [(n, line.rstrip("\n")) for n, line in enumerate(f, start=1) if word in line]''', "enumerate(f, start=1)"),
X("Pathlib extension", 1, "def change_ext(path, ext)", r'''Write `change_ext(path, ext)` returning the path string with a new extension using `Path.with_suffix`.''',
r'''check(change_ext("data/report.txt", ".md") == "data/report.md", "change_ext is wrong")''',
r'''from pathlib import Path

def change_ext(path, ext):
    return str(Path(path).with_suffix(ext))''', "Path(path).with_suffix(ext)", starter="from pathlib import Path\n\ndef change_ext(path, ext):\n    pass"),
X("Folder size", 3, "def total_size(folder)", r'''Write `total_size(folder)` returning the total number of bytes of all files in `folder` and its subfolders, using `Path.rglob` and `stat().st_size`.''',
r'''from pathlib import Path as _P
d = _P("sz"); (d / "sub").mkdir(parents=True, exist_ok=True)
(d / "a.txt").write_bytes(b"12345"); (d / "sub" / "b.txt").write_bytes(b"123")
check(total_size("sz") == 8, "total_size should be 8")''',
r'''from pathlib import Path

def total_size(folder):
    return sum(p.stat().st_size for p in Path(folder).rglob("*") if p.is_file())''', "Only count files, not folders.", starter="from pathlib import Path\n\ndef total_size(folder):\n    pass"),
],
}
