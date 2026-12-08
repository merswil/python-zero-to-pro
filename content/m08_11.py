MODULES = []

MODULES.append(dict(
id="lists-tuples", title="Lists & Tuples", level="Intermediate",
blurb="Mutable lists, list methods, sorting, copying, tuples and unpacking.",
lessons=[
dict(title="Lists", body=r'''
A **list** is an ordered, **mutable** (changeable) collection written with square brackets. It can hold any types, even mixed.

```run
nums = [5, 2, 9]
nums.append(4)          # add to the end
nums.insert(0, 1)       # insert at index 0
nums.extend([7, 8])     # add many
print(nums, len(nums))
nums[1] = 50            # lists are mutable
last = nums.pop()       # remove and return the last item
nums.remove(9)          # remove first occurrence of a value
print(nums, last)
print(nums[1:3], 50 in nums, nums.index(50))
del nums[0]
print(nums)
```

Indexing and slicing work exactly like strings. Assigning to a slice replaces part of the list: `nums[0:2] = [0, 0]`.
'''),
dict(title="Sorting and useful built-ins", body=r'''
```run
scores = [72, 95, 58, 88]
print(sorted(scores))                  # returns a NEW sorted list
print(sorted(scores, reverse=True))
scores.sort()                          # sorts IN PLACE, returns None
print(scores)
print(sum(scores), min(scores), max(scores))
words = ["kiwi", "Banana", "apple"]
print(sorted(words))                   # uppercase sorts before lowercase
print(sorted(words, key=str.lower))    # key= : sort by a computed value
print(sorted(words, key=len))
```

> def: The `key` argument is a function applied to each item; items are sorted by its result. Python's sort is **stable**: equal items keep their original order.
'''),
dict(title="References and copying", body=r'''
A variable holds a **reference** (a pointer) to an object. Two names can refer to the *same* list, so changing it through one name is visible through the other. This is called **aliasing**.

```run
a = [1, 2, 3]
b = a            # same list!
b.append(4)
print(a)         # [1, 2, 3, 4]
c = a.copy()     # or a[:] or list(a): a new (shallow) copy
c.append(5)
print(a, c)

grid = [[0] * 3 for _ in range(3)]   # correct 2D list
bad = [[0] * 3] * 3                  # 3 references to ONE inner list
bad[0][0] = 9
print(bad)
```

> warn: A **shallow copy** copies the outer list only; inner lists are still shared. Use `copy.deepcopy()` for nested structures.
'''),
dict(title="Tuples and unpacking", body=r'''
A **tuple** is like a list but **immutable**. Use tuples for fixed groups of values (a point, an RGB colour, a database row). Tuples can be dictionary keys; lists cannot.

```run
point = (3, 4)
x, y = point                      # unpacking
print(x, y)
first, *rest = [1, 2, 3, 4]       # star unpacking collects the rest
print(first, rest)
single = (5,)                     # a one-item tuple needs a comma
print(type(single), type((5)))

def min_max(values):
    return min(values), max(values)   # returning a tuple
lo, hi = min_max([4, 8, 1])
print(lo, hi)
```
'''),
],
exercises=[
dict(title="Second largest", level=2,
task=r'''Write `second_largest(nums)` returning the second largest **distinct** value.''',
starter=r'''def second_largest(nums):
    pass''',
tests=r'''check(second_largest([3, 9, 4, 9, 1]) == 4, "expected 4")
check(second_largest([1, 2]) == 1, "expected 1")''',
solution=r'''def second_largest(nums):
    return sorted(set(nums))[-2]''',
hint="Remove duplicates with set(), then sort."),
dict(title="Remove duplicates, keep order", level=2,
task=r'''Write `unique(items)` returning a new list without duplicates, keeping first-seen order.''',
starter=r'''def unique(items):
    pass''',
tests=r'''check(unique([3, 1, 3, 2, 1]) == [3, 1, 2], "expected [3, 1, 2]")
check(unique([]) == [], "empty")''',
solution=r'''def unique(items):
    seen = []
    for x in items:
        if x not in seen:
            seen.append(x)
    return seen''',
hint="Append only items not already seen."),
dict(title="Rotate", level=2,
task=r'''Write `rotate(items, k)` returning the list rotated right by `k`. `rotate([1,2,3,4,5], 2)` → `[4,5,1,2,3]`. Handle `k` larger than the length.''',
starter=r'''def rotate(items, k):
    pass''',
tests=r'''check(rotate([1, 2, 3, 4, 5], 2) == [4, 5, 1, 2, 3], "rotate by 2")
check(rotate([1, 2, 3], 4) == [3, 1, 2], "k larger than length")
check(rotate([], 3) == [], "empty list")''',
solution=r'''def rotate(items, k):
    if not items:
        return []
    k %= len(items)
    return items[-k:] + items[:-k]''',
hint="k %= len(items), then two slices."),
dict(title="Running total", level=1,
task=r'''Write `running_total(nums)` returning cumulative sums: `[1, 2, 3]` → `[1, 3, 6]`.''',
starter=r'''def running_total(nums):
    pass''',
tests=r'''check(running_total([1, 2, 3]) == [1, 3, 6], "expected [1, 3, 6]")
check(running_total([]) == [], "empty")''',
solution=r'''def running_total(nums):
    result = []
    total = 0
    for n in nums:
        total += n
        result.append(total)
    return result''',
hint="Keep a running total and append it."),
dict(title="Chunks", level=2,
task=r'''Write `chunks(items, size)` splitting a list into sub-lists of `size` (the last may be shorter).''',
starter=r'''def chunks(items, size):
    pass''',
tests=r'''check(chunks([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]], "chunks by 2")
check(chunks([], 3) == [], "empty")''',
solution=r'''def chunks(items, size):
    return [items[i:i + size] for i in range(0, len(items), size)]''',
hint="range(0, len(items), size) and slices."),
dict(title="Sort by length then alphabet", level=2,
task=r'''Write `sort_words(words)` returning words sorted by length, ties broken alphabetically.''',
starter=r'''def sort_words(words):
    pass''',
tests=r'''check(sort_words(["pear", "fig", "apple", "kiwi"]) == ["fig", "kiwi", "pear", "apple"], "wrong order")''',
solution=r'''def sort_words(words):
    return sorted(words, key=lambda w: (len(w), w))''',
hint="A key can return a tuple: (len(w), w)."),
dict(title="Don't mutate the input", level=2,
task=r'''`add_item` currently changes the caller's list. Fix it so it returns a **new** list with the item added and leaves the original unchanged.''',
starter=r'''def add_item(items, item):
    items.append(item)
    return items''',
tests=r'''orig = [1, 2]
res = add_item(orig, 3)
check(res == [1, 2, 3], "result should be [1, 2, 3]")
check(orig == [1, 2], "the original list must not change")''',
solution=r'''def add_item(items, item):
    return items + [item]''',
hint="items + [item] creates a new list."),
dict(title="Flatten", level=2,
task=r'''Write `flatten(nested)` that flattens one level: `[[1, 2], [3], []]` → `[1, 2, 3]`.''',
starter=r'''def flatten(nested):
    pass''',
tests=r'''check(flatten([[1, 2], [3], []]) == [1, 2, 3], "expected [1, 2, 3]")''',
solution=r'''def flatten(nested):
    result = []
    for inner in nested:
        result.extend(inner)
    return result''',
hint="extend() each inner list."),
dict(title="Unpack the record", level=1,
task=r'''Use star unpacking to set `name` to the first item, `last` to the last item and `middle` to a list of everything in between.''',
starter=r'''record = ["Ada", 36, "London", "mathematician"]
''',
tests=r'''check(name == "Ada" and last == "mathematician" and middle == [36, "London"], "unpacking is wrong")
check("*middle" in SOURCE, "Use *middle")''',
solution=r'''record = ["Ada", 36, "London", "mathematician"]
name, *middle, last = record''',
hint="name, *middle, last = record"),
dict(title="Matrix transpose", level=3,
task=r'''Write `transpose(m)` for a rectangular list of lists. `[[1,2,3],[4,5,6]]` → `[[1,4],[2,5],[3,6]]`.''',
starter=r'''def transpose(m):
    pass''',
tests=r'''check(transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]], "transpose is wrong")
check(transpose([[1]]) == [[1]], "1x1")''',
solution=r'''def transpose(m):
    return [list(col) for col in zip(*m)]''',
hint="zip(*m) pairs up columns."),
dict(title="Merge sorted lists", level=3,
task=r'''Write `merge(a, b)` merging two sorted lists into one sorted list in linear time (don't call `sorted`).''',
starter=r'''def merge(a, b):
    pass''',
tests=r'''check(merge([1, 4, 9], [2, 3, 10, 11]) == [1, 2, 3, 4, 9, 10, 11], "merge is wrong")
check(merge([], [1]) == [1] and merge([1], []) == [1], "empty inputs")
check("sorted(" not in SOURCE and ".sort(" not in SOURCE, "Do not sort")''',
solution=r'''def merge(a, b):
    i = j = 0
    out = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            out.append(a[i])
            i += 1
        else:
            out.append(b[j])
            j += 1
    out.extend(a[i:])
    out.extend(b[j:])
    return out''',
hint="Two indexes, always take the smaller head."),
]))

MODULES.append(dict(
id="dicts-sets", title="Dictionaries & Sets", level="Intermediate",
blurb="Key-value mappings, iteration, get/setdefault, counting, sets and set algebra.",
lessons=[
dict(title="Dictionaries", body=r'''
A **dictionary** (`dict`) maps **keys** to **values**. Lookup by key is very fast (average O(1), meaning constant time regardless of size) because dicts are **hash tables**. Keys must be **hashable** (immutable types: str, int, tuple...).

```run
student = {"name": "Mokete", "uni": "UEF", "credits": 120}
print(student["name"])
student["credits"] += 5          # update
student["city"] = "Vantaa"       # add
del student["uni"]               # remove
print(student)
print("city" in student, len(student))
print(student.get("email"))              # None instead of KeyError
print(student.get("email", "n/a"))       # with a default
```

> warn: `d["missing"]` raises `KeyError`. Use `.get()` when a key may be absent.
'''),
dict(title="Iterating and common patterns", body=r'''
```run
stock = {"apples": 10, "pears": 0, "kiwis": 25}
for fruit in stock:                    # keys
    print(fruit, end=" ")
print()
for fruit, qty in stock.items():       # key-value pairs
    print(f"{fruit}: {qty}")
print(list(stock.keys()), list(stock.values()))

text = "the cat and the hat and the bat"
counts = {}
for w in text.split():
    counts[w] = counts.get(w, 0) + 1    # the counting pattern
print(counts)
top = max(counts, key=counts.get)
print("most common:", top)
merged = {"a": 1} | {"b": 2}           # merge (Python 3.9+)
print(merged)
```

Since Python 3.7, dicts keep **insertion order**.
'''),
dict(title="Sets", body=r'''
A **set** is an unordered collection of **unique** items, with fast membership tests.

```run
a = {1, 2, 3, 4}
b = {3, 4, 5}
print(a | b)    # union: in either
print(a & b)    # intersection: in both
print(a - b)    # difference: in a but not b
print(a ^ b)    # symmetric difference: in exactly one
tags = set()
tags.add("python"); tags.add("python"); tags.add("java")
print(tags, len(tags))
print(set("mississippi"))
empty = set()   # {} is an empty DICT, not a set!
```
'''),
dict(title="Nested data", body=r'''
Real data (JSON from web APIs) is usually dicts and lists nested inside each other.

```run
course = {
    "name": "Python",
    "modules": [
        {"title": "Basics", "exercises": 10},
        {"title": "Loops", "exercises": 12},
    ],
}
total = sum(m["exercises"] for m in course["modules"])
print(total)
for m in course["modules"]:
    print(f'{m["title"]:<8}{m["exercises"]:>3}')
```
'''),
],
exercises=[
dict(title="Word frequency", level=1,
task=r'''Write `word_freq(text)` returning a dict of lowercase word → count.''',
starter=r'''def word_freq(text):
    pass''',
tests=r'''check(word_freq("a b A c b a") == {"a": 3, "b": 2, "c": 1}, "counts are wrong")
check(word_freq("") == {}, "empty text -> {}")''',
solution=r'''def word_freq(text):
    counts = {}
    for w in text.lower().split():
        counts[w] = counts.get(w, 0) + 1
    return counts''',
hint="counts[w] = counts.get(w, 0) + 1"),
dict(title="Invert a dict", level=1,
task=r'''Write `invert(d)` swapping keys and values (assume values are unique).''',
starter=r'''def invert(d):
    pass''',
tests=r'''check(invert({"a": 1, "b": 2}) == {1: "a", 2: "b"}, "invert is wrong")''',
solution=r'''def invert(d):
    return {v: k for k, v in d.items()}''',
hint="Loop over d.items()."),
dict(title="Group by first letter", level=2,
task=r'''Write `group_by_letter(words)` returning a dict letter → list of words starting with it (in original order).''',
starter=r'''def group_by_letter(words):
    pass''',
tests=r'''check(group_by_letter(["apple", "bob", "avocado", "cat"]) == {"a": ["apple", "avocado"], "b": ["bob"], "c": ["cat"]}, "grouping is wrong")''',
solution=r'''def group_by_letter(words):
    groups = {}
    for w in words:
        groups.setdefault(w[0], []).append(w)
    return groups''',
hint="dict.setdefault(key, []) returns the list for that key, creating it if needed."),
dict(title="Common elements", level=1,
task=r'''Write `common(a, b)` returning a **sorted list** of values that appear in both lists.''',
starter=r'''def common(a, b):
    pass''',
tests=r'''check(common([1, 2, 3, 3], [3, 2, 9]) == [2, 3], "expected [2, 3]")''',
solution=r'''def common(a, b):
    return sorted(set(a) & set(b))''',
hint="Set intersection."),
dict(title="Anagrams", level=2,
task=r'''Write `are_anagrams(a, b)` ignoring case and spaces.''',
starter=r'''def are_anagrams(a, b):
    pass''',
tests=r'''check(are_anagrams("Listen", "Silent") is True, "Listen/Silent")
check(are_anagrams("Dormitory", "dirty room") is True, "Dormitory/dirty room")
check(are_anagrams("abc", "abd") is False, "abc/abd")''',
solution=r'''def are_anagrams(a, b):
    clean = lambda s: sorted(s.replace(" ", "").lower())
    return clean(a) == clean(b)''',
hint="Compare sorted characters."),
dict(title="Safe lookup", level=1,
task=r'''Write `price_of(menu, item)` returning the price or `0.0` if the item is not on the menu, without try/except.''',
starter=r'''def price_of(menu, item):
    pass''',
tests=r'''m = {"tea": 2.5}
check(price_of(m, "tea") == 2.5 and price_of(m, "cake") == 0.0, "price_of is wrong")''',
solution=r'''def price_of(menu, item):
    return menu.get(item, 0.0)''',
hint=".get(key, default)"),
dict(title="Two-sum", level=3,
task=r'''Write `two_sum(nums, target)` returning the indexes `(i, j)` with `i < j` of two numbers adding to `target`, in O(n) using a dict. Return `None` if none.''',
starter=r'''def two_sum(nums, target):
    pass''',
tests=r'''check(two_sum([2, 7, 11, 15], 9) == (0, 1), "expected (0, 1)")
check(two_sum([3, 2, 4], 6) == (1, 2), "expected (1, 2)")
check(two_sum([1, 2], 10) is None, "expected None")''',
solution=r'''def two_sum(nums, target):
    seen = {}
    for j, n in enumerate(nums):
        if target - n in seen:
            return seen[target - n], j
        seen[n] = j
    return None''',
hint="Store value -> index as you go; look up target - n."),
dict(title="Unique visitors", level=1,
task=r'''Write `unique_count(visits)` returning how many different names are in the list.''',
starter=r'''def unique_count(visits):
    pass''',
tests=r'''check(unique_count(["ann", "bob", "ann", "cy", "bob"]) == 3, "expected 3")''',
solution=r'''def unique_count(visits):
    return len(set(visits))''',
hint="len(set(...))"),
dict(title="Inventory update", level=2,
task=r'''Write `restock(stock, delivery)` returning a **new** dict where quantities from `delivery` are added to `stock` (new items included). Do not modify `stock`.''',
starter=r'''def restock(stock, delivery):
    pass''',
tests=r'''s = {"apple": 3, "pear": 1}
r = restock(s, {"apple": 2, "kiwi": 5})
check(r == {"apple": 5, "pear": 1, "kiwi": 5}, "restock result is wrong")
check(s == {"apple": 3, "pear": 1}, "the original stock must not change")''',
solution=r'''def restock(stock, delivery):
    result = dict(stock)
    for item, qty in delivery.items():
        result[item] = result.get(item, 0) + qty
    return result''',
hint="Copy with dict(stock) first."),
dict(title="Nested average", level=2,
task=r'''`students` is a list of dicts with `"name"` and `"grades"` (a list). Write `averages(students)` returning a dict name → average grade rounded to 1 decimal.''',
starter=r'''def averages(students):
    pass''',
tests=r'''data = [{"name": "Ann", "grades": [4, 5, 5]}, {"name": "Bo", "grades": [3, 2]}]
check(averages(data) == {"Ann": 4.7, "Bo": 2.5}, "averages are wrong")''',
solution=r'''def averages(students):
    return {s["name"]: round(sum(s["grades"]) / len(s["grades"]), 1) for s in students}''',
hint="sum(grades) / len(grades)"),
dict(title="First repeated character", level=2,
task=r'''Write `first_repeat(s)` returning the first character that appears a second time, or `None`. Use a set.''',
starter=r'''def first_repeat(s):
    pass''',
tests=r'''check(first_repeat("abcbad") == "b", "expected 'b'")
check(first_repeat("abc") is None, "expected None")''',
solution=r'''def first_repeat(s):
    seen = set()
    for ch in s:
        if ch in seen:
            return ch
        seen.add(ch)
    return None''',
hint="Check membership before adding."),
]))

MODULES.append(dict(
id="functions", title="Functions", level="Intermediate",
blurb="def, return, parameters, defaults, *args/**kwargs, scope, docstrings, type hints, recursion.",
lessons=[
dict(title="Defining functions", body=r'''
A **function** is a named, reusable block of code. You **define** it with `def`, list its **parameters** (input names) in parentheses, and send a result back with `return`. When you call it, the values you pass are the **arguments**.

```run
def area(width, height):
    """Return the area of a rectangle."""   # docstring
    return width * height

print(area(3, 4))
result = area(height=2, width=10)   # keyword arguments: any order
print(result)

def greet(name):
    print("Hi", name)       # no return statement...
print(greet("Ada"))         # ...so the function returns None
```

> def: A **docstring** is a string right after `def` that documents the function. Tools and `help()` read it.

> pro: A function should do **one thing**, have a verb name (`calculate_total`, `send_email`), and be short enough to read at a glance.
'''),
dict(title="Default, *args and **kwargs", body=r'''
```run
def power(base, exp=2):            # default value
    return base ** exp
print(power(5), power(2, 10))

def total(*numbers):               # any number of positional args -> tuple
    return sum(numbers)
print(total(1, 2, 3, 4))

def profile(name, **info):         # any keyword args -> dict
    print(name, info)
profile("Ada", born=1815, field="maths")

def connect(host, *, port=5432, ssl=True):   # after *, keyword-only
    return f"{host}:{port} ssl={ssl}"
print(connect("db.local", port=6543))

nums = [3, 4]
print(power(*nums))                # unpack a list into arguments
```

> warn: Never use a mutable default like `def f(items=[])`: the same list is shared between calls. Use `items=None` and create the list inside.
'''),
dict(title="Scope", body=r'''
**Scope** is where a name is visible. Names assigned inside a function are **local** to it. Python looks names up in the order **LEGB**: Local, Enclosing function, Global (module level), Built-in.

```run
counter = 0               # global

def increment():
    global counter        # needed to ASSIGN to a global
    counter += 1

def show():
    message = "local"     # disappears after the call
    print(message, counter)

increment(); increment()
show()
```

> pro: Avoid `global`. Pass values in as arguments and return results: such **pure functions** (same input → same output, no side effects) are easy to test.
'''),
dict(title="Type hints", body=r'''
**Type hints** annotate the expected types of parameters and return values. Python does not enforce them at run time, but editors and tools like **mypy** (a static type checker) use them to catch bugs before running.

```run
def average(values: list[float]) -> float:
    return sum(values) / len(values)

def find_user(user_id: int) -> str | None:   # str or None
    users = {1: "ada", 2: "linus"}
    return users.get(user_id)

print(average([1.0, 2.0, 4.5]), find_user(3))
print(average.__annotations__)
```
'''),
dict(title="Recursion", body=r'''
A **recursive** function calls itself on a smaller version of the problem. It needs a **base case** (a case answered directly) to stop.

```run
def factorial(n: int) -> int:
    if n <= 1:            # base case
        return 1
    return n * factorial(n - 1)

def fib(n: int) -> int:
    return n if n < 2 else fib(n - 1) + fib(n - 2)

print(factorial(10), [fib(i) for i in range(10)])
```

> warn: Python limits recursion depth (about 1000 calls) and has no tail-call optimisation. For deep problems use loops.
'''),
],
exercises=[
dict(title="Rectangle perimeter", level=1,
task=r'''Write `perimeter(w, h)` with a docstring.''',
starter=r'''def perimeter(w, h):
    pass''',
tests=r'''check(perimeter(3, 4) == 14, "perimeter(3, 4) should be 14")
check(bool(perimeter.__doc__), "Add a docstring")''',
solution=r'''def perimeter(w, h):
    """Return the perimeter of a w x h rectangle."""
    return 2 * (w + h)''',
hint="A docstring is a string on the first line of the body."),
dict(title="Default greeting", level=1,
task=r'''Write `greet(name, greeting="Hello")` returning e.g. `"Hello, Ada!"`.''',
starter=r'''def greet(name, greeting="Hello"):
    pass''',
tests=r'''check(greet("Ada") == "Hello, Ada!", "default greeting")
check(greet("Ada", "Moi") == "Moi, Ada!", "custom greeting")''',
solution=r'''def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"''',
hint="f\"{greeting}, {name}!\""),
dict(title="Average of any count", level=1,
task=r'''Write `avg(*nums)` returning the average, or `0` when called with no arguments.''',
starter=r'''def avg(*nums):
    pass''',
tests=r'''check(avg(1, 2, 3) == 2, "avg(1, 2, 3)")
check(avg() == 0, "avg() should be 0")''',
solution=r'''def avg(*nums):
    return sum(nums) / len(nums) if nums else 0''',
hint="nums is a tuple."),
dict(title="Fix the mutable default", level=2,
task=r'''This function has the mutable-default bug. Fix it so every call without `items` starts with a fresh list.''',
starter=r'''def add_tag(tag, items=[]):
    items.append(tag)
    return items''',
tests=r'''check(add_tag("a") == ["a"], "first call")
check(add_tag("b") == ["b"], "second call should not remember 'a'")
check(add_tag("c", ["x"]) == ["x", "c"], "explicit list")''',
solution=r'''def add_tag(tag, items=None):
    if items is None:
        items = []
    items.append(tag)
    return items''',
hint="Use None as the default."),
dict(title="Build a URL", level=2,
task=r'''Write `build_url(host, *, path="/", secure=True)` (keyword-only options) returning e.g. `"https://uef.fi/"`; when `secure=False` use `http`.''',
starter=r'''def build_url(host, path="/", secure=True):
    pass''',
tests=r'''check(build_url("uef.fi") == "https://uef.fi/", "default url")
check(build_url("a.com", path="/x", secure=False) == "http://a.com/x", "custom url")
check(raises(TypeError, build_url, "a.com", "/x"), "path must be keyword-only")''',
solution=r'''def build_url(host, *, path="/", secure=True):
    scheme = "https" if secure else "http"
    return f"{scheme}://{host}{path}"''',
hint="Put a bare * after host."),
dict(title="Describe kwargs", level=2,
task=r'''Write `describe(**props)` returning `"key=value"` pairs sorted by key, joined with `", "`.''',
starter=r'''def describe(**props):
    pass''',
tests=r'''check(describe(b=2, a=1) == "a=1, b=2", "expected 'a=1, b=2'")
check(describe() == "", "no props -> ''")''',
solution=r'''def describe(**props):
    return ", ".join(f"{k}={v}" for k, v in sorted(props.items()))''',
hint="props is a dict."),
dict(title="Typed function", level=1,
task=r'''Write `clamp(value: float, low: float, high: float) -> float` that limits `value` into the range. Include the type hints.''',
starter=r'''def clamp(value, low, high):
    pass''',
tests=r'''check(clamp(5, 0, 10) == 5 and clamp(-1, 0, 10) == 0 and clamp(99, 0, 10) == 10, "clamp is wrong")
check("return" in clamp.__annotations__ and len(clamp.__annotations__) == 4, "Add type hints to all parameters and the return")''',
solution=r'''def clamp(value: float, low: float, high: float) -> float:
    return max(low, min(value, high))''',
hint="max(low, min(value, high))"),
dict(title="Recursive sum", level=2,
task=r'''Write `rsum(nums)` recursively (no loops, no `sum`).''',
starter=r'''def rsum(nums):
    pass''',
tests=r'''check(rsum([1, 2, 3, 4]) == 10 and rsum([]) == 0, "rsum is wrong")
check("for " not in SOURCE and "sum(" not in SOURCE.replace("rsum(", ""), "No loops or sum()")''',
solution=r'''def rsum(nums):
    if not nums:
        return 0
    return nums[0] + rsum(nums[1:])''',
hint="first + rsum(rest)"),
dict(title="Power set size via recursion", level=3,
task=r'''Write `subsets(items)` returning a list of all subsets (as lists) of `items`, recursively. Order: subsets without the first element come before those with it.''',
starter=r'''def subsets(items):
    pass''',
tests=r'''r = subsets([1, 2])
check(sorted(map(sorted, r)) == [[], [1], [1, 2], [2]], "subsets([1, 2]) is wrong")
check(len(subsets([1, 2, 3, 4])) == 16, "4 items -> 16 subsets")''',
solution=r'''def subsets(items):
    if not items:
        return [[]]
    rest = subsets(items[1:])
    return rest + [[items[0]] + s for s in rest]''',
hint="subsets(rest) + each of those with the first item added."),
dict(title="Flatten deeply", level=3,
task=r'''Write `deep_flatten(x)` that flattens arbitrarily nested lists: `[1, [2, [3, [4]]], 5]` → `[1, 2, 3, 4, 5]`.''',
starter=r'''def deep_flatten(x):
    pass''',
tests=r'''check(deep_flatten([1, [2, [3, [4]]], 5]) == [1, 2, 3, 4, 5], "deep_flatten is wrong")
check(deep_flatten([]) == [], "empty")''',
solution=r'''def deep_flatten(x):
    out = []
    for item in x:
        if isinstance(item, list):
            out.extend(deep_flatten(item))
        else:
            out.append(item)
    return out''',
hint="isinstance(item, list) → recurse."),
dict(title="Binary search (recursive)", level=3,
task=r'''Write `bsearch(items, target, lo=0, hi=None)` returning the index of `target` in a sorted list, or `-1`.''',
starter=r'''def bsearch(items, target, lo=0, hi=None):
    pass''',
tests=r'''data = [1, 3, 5, 7, 9, 11]
check(all(bsearch(data, v) == i for i, v in enumerate(data)), "found indexes are wrong")
check(bsearch(data, 4) == -1 and bsearch([], 1) == -1, "missing value -> -1")''',
solution=r'''def bsearch(items, target, lo=0, hi=None):
    if hi is None:
        hi = len(items) - 1
    if lo > hi:
        return -1
    mid = (lo + hi) // 2
    if items[mid] == target:
        return mid
    if items[mid] < target:
        return bsearch(items, target, mid + 1, hi)
    return bsearch(items, target, lo, mid - 1)''',
hint="Compare with the middle element and recurse on one half."),
]))

MODULES.append(dict(
id="comprehensions", title="Comprehensions & Functional Tools", level="Intermediate",
blurb="List/dict/set comprehensions, generator expressions, lambda, map, filter, sorted keys, any/all.",
lessons=[
dict(title="List comprehensions", body=r'''
A **comprehension** builds a collection from an iterable in one readable expression: `[expression for item in iterable if condition]`.

```run
squares = [n * n for n in range(10)]
evens = [n for n in range(20) if n % 2 == 0]
words = ["Python", "is", "Fun"]
lower = [w.lower() for w in words]
labels = ["even" if n % 2 == 0 else "odd" for n in range(5)]
pairs = [(x, y) for x in range(3) for y in range(2)]   # nested
print(squares, evens, lower, labels, pairs, sep="\n")
```

> pro: Use a comprehension when it fits on one or two lines and is easy to read. If you need several conditions or side effects, write a normal loop.
'''),
dict(title="Dict, set and generator expressions", body=r'''
```run
names = ["ann", "bob", "cy"]
lengths = {n: len(n) for n in names}            # dict comprehension
initials = {n[0] for n in names + ["abe"]}      # set comprehension
print(lengths, initials)

total = sum(n * n for n in range(1_000_000))    # generator expression
print(total)
```

> def: A **generator expression** (round brackets) produces items **lazily**, one at a time, instead of building a whole list in memory. Ideal for feeding `sum`, `max`, `any`, `all`.
'''),
dict(title="lambda, map, filter", body=r'''
A **lambda** is a small anonymous (nameless) function written in one expression: `lambda args: expression`. `map(f, items)` applies `f` to each item; `filter(f, items)` keeps items where `f` is truthy.

```run
double = lambda x: x * 2
print(double(5))
print(list(map(str.upper, ["a", "b"])))
print(list(filter(lambda n: n > 0, [-2, 3, 0, 5])))
people = [("Ada", 36), ("Linus", 28), ("Grace", 85)]
print(sorted(people, key=lambda p: p[1]))
print(max(people, key=lambda p: p[1]))
print(any(age > 80 for _, age in people), all(age > 18 for _, age in people))
from functools import reduce
print(reduce(lambda a, b: a * b, [1, 2, 3, 4]))
```

> pro: Comprehensions are usually preferred over `map`/`filter` with lambdas in Python because they read more naturally.
'''),
],
exercises=[
dict(title="Squares", level=1,
task=r'''Set `squares` to the squares of 1..10 using a list comprehension.''',
starter=r'''squares = ''',
tests=r'''check(squares == [n * n for n in range(1, 11)], "squares is wrong")
check("for" in SOURCE and "[" in SOURCE, "Use a list comprehension")''',
solution=r'''squares = [n * n for n in range(1, 11)]''',
hint="[n * n for n in range(1, 11)]"),
dict(title="Filter long words", level=1,
task=r'''Write `long_words(words, n)` returning words longer than `n`, using a comprehension.''',
starter=r'''def long_words(words, n):
    pass''',
tests=r'''check(long_words(["a", "abcd", "abc", "abcdef"], 3) == ["abcd", "abcdef"], "long_words is wrong")''',
solution=r'''def long_words(words, n):
    return [w for w in words if len(w) > n]''',
hint="[w for w in words if len(w) > n]"),
dict(title="Celsius table", level=1,
task=r'''Write `c_to_f_table(temps)` returning a dict celsius → fahrenheit (`c*9/5+32`) using a dict comprehension.''',
starter=r'''def c_to_f_table(temps):
    pass''',
tests=r'''check(c_to_f_table([0, 100]) == {0: 32.0, 100: 212.0}, "table is wrong")''',
solution=r'''def c_to_f_table(temps):
    return {c: c * 9 / 5 + 32 for c in temps}''',
hint="{c: ... for c in temps}"),
dict(title="Vowel set", level=1,
task=r'''Write `vowels_in(text)` returning the **set** of vowels present (lowercase).''',
starter=r'''def vowels_in(text):
    pass''',
tests=r'''check(vowels_in("Programming") == {"o", "a", "i"}, "expected {o, a, i}")''',
solution=r'''def vowels_in(text):
    return {ch for ch in text.lower() if ch in "aeiou"}''',
hint="A set comprehension uses {}."),
dict(title="Sum of squares of odds", level=1,
task=r'''Write `odd_square_sum(n)` = sum of squares of odd numbers below `n`, using a generator expression inside `sum()`.''',
starter=r'''def odd_square_sum(n):
    pass''',
tests=r'''check(odd_square_sum(6) == 1 + 9 + 25, "odd_square_sum(6) should be 35")''',
solution=r'''def odd_square_sum(n):
    return sum(k * k for k in range(1, n, 2))''',
hint="sum(k * k for k in range(1, n, 2))"),
dict(title="Sort records", level=2,
task=r'''Write `by_salary(employees)` returning the list of dicts sorted by `"salary"` descending, then `"name"` ascending.''',
starter=r'''def by_salary(employees):
    pass''',
tests=r'''data = [{"name": "Bo", "salary": 3000}, {"name": "Al", "salary": 4000}, {"name": "Cy", "salary": 3000}]
check([e["name"] for e in by_salary(data)] == ["Al", "Bo", "Cy"], "wrong order")''',
solution=r'''def by_salary(employees):
    return sorted(employees, key=lambda e: (-e["salary"], e["name"]))''',
hint="key=lambda e: (-e[\"salary\"], e[\"name\"])"),
dict(title="All valid", level=1,
task=r'''Write `all_valid(emails)` returning `True` if every email contains `"@"`, using `all()`.''',
starter=r'''def all_valid(emails):
    pass''',
tests=r'''check(all_valid(["a@x.fi", "b@y.com"]) is True, "valid list")
check(all_valid(["a@x.fi", "nope"]) is False, "invalid list")
check(all_valid([]) is True, "empty list -> True")''',
solution=r'''def all_valid(emails):
    return all("@" in e for e in emails)''',
hint="all(... for e in emails)"),
dict(title="Matrix with comprehension", level=2,
task=r'''Write `identity(n)` returning an n×n identity matrix (1 on the diagonal, 0 elsewhere) as nested comprehensions.''',
starter=r'''def identity(n):
    pass''',
tests=r'''check(identity(3) == [[1, 0, 0], [0, 1, 0], [0, 0, 1]], "identity(3) is wrong")''',
solution=r'''def identity(n):
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]''',
hint="[[... for j in range(n)] for i in range(n)]"),
dict(title="Word lengths with map", level=1,
task=r'''Write `lengths(words)` returning a list of lengths using `map`.''',
starter=r'''def lengths(words):
    pass''',
tests=r'''check(lengths(["hi", "there"]) == [2, 5], "lengths is wrong")
check("map(" in SOURCE, "Use map()")''',
solution=r'''def lengths(words):
    return list(map(len, words))''',
hint="list(map(len, words))"),
dict(title="Product with reduce", level=2,
task=r'''Write `product(nums)` using `functools.reduce`. Empty list → 1.''',
starter=r'''from functools import reduce

def product(nums):
    pass''',
tests=r'''check(product([2, 3, 4]) == 24 and product([]) == 1, "product is wrong")''',
solution=r'''from functools import reduce

def product(nums):
    return reduce(lambda a, b: a * b, nums, 1)''',
hint="reduce(func, items, initial)"),
dict(title="Pythagorean triples", level=3,
task=r'''Write `triples(n)` returning all `(a, b, c)` with `a < b < c <= n` and `a² + b² = c²`, using one comprehension.''',
starter=r'''def triples(n):
    pass''',
tests=r'''check(triples(15) == [(3, 4, 5), (5, 12, 13), (6, 8, 10), (9, 12, 15)], "triples(15) is wrong: %r" % (triples(15),))''',
solution=r'''def triples(n):
    return [(a, b, c) for a in range(1, n + 1) for b in range(a + 1, n + 1)
            for c in range(b + 1, n + 1) if a * a + b * b == c * c]''',
hint="Three nested for clauses and an if."),
]))
