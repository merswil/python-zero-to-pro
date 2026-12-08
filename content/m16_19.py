MODULES = []

MODULES.append(dict(
id="oop-advanced", title="Inheritance, Dunders & Dataclasses", level="Advanced",
blurb="Inheritance, super(), polymorphism, magic methods, dataclasses, abstract base classes, composition.",
lessons=[
dict(title="Inheritance and super()", body=r'''
**Inheritance** lets a new class (the **subclass** or child) reuse and extend an existing class (the **base class** or parent). `super()` calls the parent's version of a method.

```run
class Animal:
    def __init__(self, name: str):
        self.name = name

    def speak(self) -> str:
        return "..."

    def introduce(self) -> str:
        return f"I am {self.name} and I say {self.speak()}"

class Dog(Animal):
    def __init__(self, name: str, breed: str):
        super().__init__(name)       # let the parent set name
        self.breed = breed

    def speak(self) -> str:          # override
        return "Woof"

class Cat(Animal):
    def speak(self) -> str:
        return "Meow"

for pet in [Dog("Rex", "husky"), Cat("Tom"), Animal("?")]:
    print(pet.introduce())           # polymorphism
print(isinstance(Dog("a", "b"), Animal), issubclass(Cat, Animal))
```

> def: **Polymorphism** ("many shapes"): the same method call (`speak()`) behaves differently depending on the object's actual class.
'''),
dict(title="Magic (dunder) methods", body=r'''
**Dunder methods** ("double underscore", e.g. `__len__`) let your objects work with Python's built-in syntax: `+`, `==`, `len()`, `print()`, `for`, `in`, indexing...

```run
class Vector:
    def __init__(self, x: float, y: float):
        self.x, self.y = x, y

    def __repr__(self) -> str:                 # for developers/debugging
        return f"Vector({self.x}, {self.y})"

    def __add__(self, other: "Vector") -> "Vector":
        return Vector(self.x + other.x, self.y + other.y)

    def __mul__(self, k: float) -> "Vector":
        return Vector(self.x * k, self.y * k)

    def __eq__(self, other: object) -> bool:
        return isinstance(other, Vector) and (self.x, self.y) == (other.x, other.y)

    def __abs__(self) -> float:
        return (self.x ** 2 + self.y ** 2) ** 0.5

v = Vector(3, 4)
print(v + Vector(1, 1), v * 2, abs(v), v == Vector(3, 4))
```

| Method | Enables |
| `__str__` / `__repr__` | `print(obj)` / debug display |
| `__eq__`, `__lt__` | `==`, `<` (sorting) |
| `__len__` | `len(obj)` |
| `__getitem__` | `obj[i]` |
| `__contains__` | `x in obj` |
| `__iter__` | `for x in obj` |
| `__call__` | `obj()` |
'''),
dict(title="Dataclasses", body=r'''
`@dataclass` automatically writes `__init__`, `__repr__` and `__eq__` for classes that mainly hold data. It is the modern standard for such classes.

```run
from dataclasses import dataclass, field

@dataclass
class Product:
    name: str
    price: float
    tags: list[str] = field(default_factory=list)   # safe mutable default

    @property
    def with_vat(self) -> float:
        return round(self.price * 1.255, 2)

@dataclass(frozen=True, order=True)       # immutable + comparable
class Version:
    major: int
    minor: int

p = Product("Keyboard", 49.9)
p.tags.append("hardware")
print(p, p.with_vat)
print(sorted([Version(1, 10), Version(1, 2)]))
```
'''),
dict(title="Abstract base classes and composition", body=r'''
An **abstract base class** (ABC) defines methods that subclasses **must** implement. You cannot create an instance of it directly.

```run
from abc import ABC, abstractmethod
import math

class Shape(ABC):
    @abstractmethod
    def area(self) -> float: ...

    def describe(self) -> str:
        return f"{type(self).__name__} with area {self.area():.2f}"

class Circle(Shape):
    def __init__(self, r: float): self.r = r
    def area(self) -> float: return math.pi * self.r ** 2

class Square(Shape):
    def __init__(self, s: float): self.s = s
    def area(self) -> float: return self.s ** 2

for s in (Circle(1), Square(3)):
    print(s.describe())
try:
    Shape()
except TypeError as e:
    print(e)
```

> pro: "Prefer **composition** over inheritance": instead of inheriting from a class, hold an instance of it as an attribute (a `Car` *has an* `Engine`, it is not an `Engine`). Use inheritance only for true "is-a" relationships.
'''),
],
exercises=[
dict(title="Employee hierarchy", level=1,
task=r'''Create `Employee(name, salary)` with `annual()` returning `salary * 12`, and `Manager(Employee)` adding a `bonus` parameter where `annual()` adds the bonus. Use `super()`.''',
starter=r'''class Employee:
    pass

class Manager(Employee):
    pass''',
tests=r'''e = Employee("Ann", 3000)
m = Manager("Bo", 4000, 5000)
check(e.annual() == 36000, "Employee.annual")
check(m.annual() == 53000 and m.name == "Bo", "Manager.annual should be 53000")
check(isinstance(m, Employee), "Manager must inherit Employee")
check("super()" in SOURCE, "Use super()")''',
solution=r'''class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def annual(self):
        return self.salary * 12

class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus

    def annual(self):
        return super().annual() + self.bonus''',
hint="super().annual() + self.bonus"),
dict(title="Shapes polymorphism", level=2,
task=r'''Create an abstract `Shape` with abstract `area()`, and subclasses `Rect(w, h)` and `Triangle(base, height)`. Write `total_area(shapes)`.''',
starter=r'''from abc import ABC, abstractmethod
''',
tests=r'''check(total_area([Rect(2, 3), Triangle(4, 5)]) == 16, "total area should be 16")
check(raises(TypeError, Shape), "Shape must be abstract")''',
solution=r'''from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        ...

class Rect(Shape):
    def __init__(self, w, h):
        self.w, self.h = w, h

    def area(self):
        return self.w * self.h

class Triangle(Shape):
    def __init__(self, base, height):
        self.base, self.height = base, height

    def area(self):
        return self.base * self.height / 2

def total_area(shapes):
    return sum(s.area() for s in shapes)''',
hint="class Shape(ABC) with @abstractmethod."),
dict(title="Money with dunders", level=2,
task=r'''Create `Money(cents)` supporting `+` (returns Money), `==`, `<` and `__str__` returning e.g. `"12.05 €"`.''',
starter=r'''class Money:
    pass''',
tests=r'''a, b = Money(1000), Money(205)
check(isinstance(a + b, Money) and (a + b).cents == 1205, "addition")
check(str(a + b) == "12.05 €", "str should be '12.05 €'")
check(Money(5) == Money(5) and Money(1) < Money(2), "== and <")
check(sorted([Money(3), Money(1)])[0].cents == 1, "sorting uses <")''',
solution=r'''class Money:
    def __init__(self, cents):
        self.cents = cents

    def __add__(self, other):
        return Money(self.cents + other.cents)

    def __eq__(self, other):
        return isinstance(other, Money) and self.cents == other.cents

    def __lt__(self, other):
        return self.cents < other.cents

    def __str__(self):
        return f"{self.cents // 100}.{self.cents % 100:02d} €"''',
hint="__add__, __eq__, __lt__, __str__"),
dict(title="Container dunders", level=2,
task=r'''Create `Playlist(name)` with `add(song)`, and support `len(p)`, `p[i]`, `song in p` and iteration.''',
starter=r'''class Playlist:
    pass''',
tests=r'''p = Playlist("Chill")
for s in ["a", "b", "c"]:
    p.add(s)
check(len(p) == 3 and p[1] == "b" and "c" in p and "z" not in p, "len / [] / in")
check(list(p) == ["a", "b", "c"], "iteration")''',
solution=r'''class Playlist:
    def __init__(self, name):
        self.name = name
        self._songs = []

    def add(self, song):
        self._songs.append(song)

    def __len__(self):
        return len(self._songs)

    def __getitem__(self, i):
        return self._songs[i]

    def __contains__(self, song):
        return song in self._songs

    def __iter__(self):
        return iter(self._songs)''',
hint="__len__, __getitem__, __contains__, __iter__"),
dict(title="Dataclass", level=1,
task=r'''Create a dataclass `Book` with `title: str`, `author: str`, `pages: int = 0`.''',
starter=r'''from dataclasses import dataclass
''',
tests=r'''b = Book("Dune", "Herbert", 412)
check(b == Book("Dune", "Herbert", 412), "dataclass equality")
check(Book("x", "y").pages == 0, "default pages")
check("Book(title='Dune'" in repr(b), "auto repr")''',
solution=r'''from dataclasses import dataclass

@dataclass
class Book:
    title: str
    author: str
    pages: int = 0''',
hint="@dataclass and annotated fields"),
dict(title="Frozen, ordered dataclass", level=2,
task=r'''Create a frozen, ordered dataclass `Card(rank: int, suit: str)`. Sorting must order by rank first.''',
starter=r'''from dataclasses import dataclass
''',
tests=r'''cards = [Card(10, "h"), Card(2, "s"), Card(5, "d")]
check([c.rank for c in sorted(cards)] == [2, 5, 10], "sorting by rank")
def mutate():
    cards[0].rank = 3
check(raises(Exception, mutate), "Card must be frozen")
check(len({Card(1, "a"), Card(1, "a")}) == 1, "frozen dataclasses are hashable")''',
solution=r'''from dataclasses import dataclass

@dataclass(frozen=True, order=True)
class Card:
    rank: int
    suit: str''',
hint="@dataclass(frozen=True, order=True)"),
dict(title="Dataclass with default list", level=2,
task=r'''Create a dataclass `Team(name: str, members: list[str])` where `members` defaults to a new empty list each time, plus a method `add(member)`.''',
starter=r'''from dataclasses import dataclass, field
''',
tests=r'''a, b = Team("A"), Team("B")
a.add("Ann")
check(a.members == ["Ann"] and b.members == [], "each team needs its own list")''',
solution=r'''from dataclasses import dataclass, field

@dataclass
class Team:
    name: str
    members: list[str] = field(default_factory=list)

    def add(self, member):
        self.members.append(member)''',
hint="field(default_factory=list)"),
dict(title="Composition", level=2,
task=r'''Create `Engine(hp)` with `start()` returning `"vroom"`, and `Car(model, hp)` that **has** an `engine` attribute (composition, not inheritance) and `drive()` returning `"<model>: vroom"`.''',
starter=r'''class Engine:
    pass

class Car:
    pass''',
tests=r'''c = Car("Saab", 150)
check(isinstance(c.engine, Engine) and c.engine.hp == 150, "Car must have an Engine")
check(c.drive() == "Saab: vroom", "drive()")
check(not issubclass(Car, Engine), "Use composition, not inheritance")''',
solution=r'''class Engine:
    def __init__(self, hp):
        self.hp = hp

    def start(self):
        return "vroom"

class Car:
    def __init__(self, model, hp):
        self.model = model
        self.engine = Engine(hp)

    def drive(self):
        return f"{self.model}: {self.engine.start()}"''',
hint="self.engine = Engine(hp)"),
dict(title="Callable object", level=2,
task=r'''Create `Multiplier(k)` whose instances can be called: `Multiplier(3)(5)` → `15`.''',
starter=r'''class Multiplier:
    pass''',
tests=r'''check(Multiplier(3)(5) == 15 and callable(Multiplier(2)), "__call__")''',
solution=r'''class Multiplier:
    def __init__(self, k):
        self.k = k

    def __call__(self, x):
        return self.k * x''',
hint="def __call__(self, x):"),
dict(title="Custom repr", level=1,
task=r'''Give `Point` a `__repr__` returning `Point(x=1, y=2)` and a `__str__` returning `(1, 2)`.''',
starter=r'''class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y''',
tests=r'''p = Point(1, 2)
check(repr(p) == "Point(x=1, y=2)" and str(p) == "(1, 2)", "repr/str are wrong")''',
solution=r'''class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Point(x={self.x}, y={self.y})"

    def __str__(self):
        return f"({self.x}, {self.y})"''',
hint="Two separate dunder methods."),
]))

MODULES.append(dict(
id="iterators-generators", title="Iterators & Generators", level="Advanced",
blurb="The iterator protocol, yield, lazy pipelines, generator expressions and itertools tricks.",
lessons=[
dict(title="The iterator protocol", body=r'''
An **iterable** is anything with an `__iter__` method that returns an **iterator**. An iterator has `__next__`, which returns the next item or raises `StopIteration` when finished. `for` loops use this protocol behind the scenes.

```run
nums = [10, 20]
it = iter(nums)          # calls nums.__iter__()
print(next(it), next(it))
try:
    next(it)
except StopIteration:
    print("exhausted")

class Countdown:
    def __init__(self, start: int):
        self.current = start
    def __iter__(self):
        return self
    def __next__(self) -> int:
        if self.current <= 0:
            raise StopIteration
        self.current -= 1
        return self.current + 1

print(list(Countdown(5)))
```
'''),
dict(title="Generators and yield", body=r'''
A **generator function** contains `yield`. Calling it returns a generator (an iterator) without running the body. Each `next()` runs until the next `yield`, hands out the value, and **pauses**, keeping all local variables.

```run
def countdown(n: int):
    while n > 0:
        yield n
        n -= 1

def fibonacci():                 # infinite, but lazy: only computes on demand
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

print(list(countdown(5)))
gen = fibonacci()
print([next(gen) for _ in range(10)])

import itertools
print(list(itertools.islice(fibonacci(), 15, 20)))
```

> def: **Lazy evaluation** means values are produced only when requested. Generators can process data bigger than memory, such as a huge log file, one item at a time.
'''),
dict(title="Generator pipelines and yield from", body=r'''
Generators chain together into **pipelines**, like Unix pipes. `yield from` delegates to another iterable.

```run
log = """INFO start
ERROR disk full
INFO retry
ERROR timeout""".splitlines()

def errors(lines):
    for line in lines:
        if line.startswith("ERROR"):
            yield line

def messages(lines):
    for line in lines:
        yield line.split(" ", 1)[1]

print(list(messages(errors(log))))

def flatten(nested):
    for item in nested:
        if isinstance(item, list):
            yield from flatten(item)
        else:
            yield item

print(list(flatten([1, [2, [3, 4]], 5])))
```
'''),
],
exercises=[
dict(title="Even generator", level=1,
task=r'''Write a generator `evens(limit)` yielding even numbers from 0 up to but not including `limit`.''',
starter=r'''def evens(limit):
    pass''',
tests=r'''import types as _t
check(isinstance(evens(5), _t.GeneratorType), "evens must be a generator (use yield)")
check(list(evens(10)) == [0, 2, 4, 6, 8], "evens(10) is wrong")''',
solution=r'''def evens(limit):
    n = 0
    while n < limit:
        yield n
        n += 2''',
hint="yield n inside a loop."),
dict(title="Infinite counter", level=1,
task=r'''Write `count_from(start, step=1)`, an infinite generator.''',
starter=r'''def count_from(start, step=1):
    pass''',
tests=r'''import itertools as _i
check(list(_i.islice(count_from(5, 3), 4)) == [5, 8, 11, 14], "count_from(5, 3) is wrong")''',
solution=r'''def count_from(start, step=1):
    n = start
    while True:
        yield n
        n += step''',
hint="while True: yield n"),
dict(title="Take n", level=2,
task=r'''Write `take(n, iterable)` returning a list of the first `n` items, working with infinite iterables.''',
starter=r'''def take(n, iterable):
    pass''',
tests=r'''import itertools as _i
check(take(3, _i.count()) == [0, 1, 2], "infinite iterable")
check(take(5, [1, 2]) == [1, 2], "short iterable")''',
solution=r'''def take(n, iterable):
    result = []
    for item in iterable:
        if len(result) == n:
            break
        result.append(item)
    return result''',
hint="Break once you have n items (or use itertools.islice)."),
dict(title="Iterator class", level=2,
task=r'''Write a class `Squares(n)` that is iterable and produces `0, 1, 4, ...` up to `(n-1)²`. Iterating twice must work.''',
starter=r'''class Squares:
    pass''',
tests=r'''s = Squares(4)
check(list(s) == [0, 1, 4, 9], "first iteration")
check(list(s) == [0, 1, 4, 9], "second iteration must also work")''',
solution=r'''class Squares:
    def __init__(self, n):
        self.n = n

    def __iter__(self):
        for i in range(self.n):
            yield i * i''',
hint="Make __iter__ a generator method so each loop gets a fresh iterator."),
dict(title="Chunked reader", level=2,
task=r'''Write a generator `batches(items, size)` yielding lists of up to `size` items.''',
starter=r'''def batches(items, size):
    pass''',
tests=r'''check(list(batches(range(7), 3)) == [[0, 1, 2], [3, 4, 5], [6]], "batches is wrong")''',
solution=r'''def batches(items, size):
    batch = []
    for item in items:
        batch.append(item)
        if len(batch) == size:
            yield batch
            batch = []
    if batch:
        yield batch''',
hint="Yield when the batch is full, and the leftover at the end."),
dict(title="Pipeline", level=2,
task=r'''Write generators `parse(lines)` (yields ints, skipping lines that aren't numbers) and `positive(nums)` (yields only > 0). Then `pipeline_sum(lines)` = sum of positive parsed numbers.''',
starter=r'''def parse(lines):
    pass

def positive(nums):
    pass

def pipeline_sum(lines):
    pass''',
tests=r'''check(pipeline_sum(["4", "x", "-2", "6", ""]) == 10, "pipeline_sum should be 10")''',
solution=r'''def parse(lines):
    for line in lines:
        try:
            yield int(line)
        except ValueError:
            continue

def positive(nums):
    for n in nums:
        if n > 0:
            yield n

def pipeline_sum(lines):
    return sum(positive(parse(lines)))''',
hint="sum(positive(parse(lines)))"),
dict(title="yield from", level=2,
task=r'''Write `walk(tree)` where a tree is a dict `{"value": x, "children": [...]}`; yield all values depth-first (parent before children) using `yield from`.''',
starter=r'''def walk(tree):
    pass''',
tests=r'''t = {"value": 1, "children": [{"value": 2, "children": [{"value": 3, "children": []}]}, {"value": 4, "children": []}]}
check(list(walk(t)) == [1, 2, 3, 4], "walk order is wrong")
check("yield from" in SOURCE, "Use yield from")''',
solution=r'''def walk(tree):
    yield tree["value"]
    for child in tree["children"]:
        yield from walk(child)''',
hint="yield the value, then yield from each child."),
dict(title="Primes forever", level=3,
task=r'''Write an infinite generator `primes()`.''',
starter=r'''def primes():
    pass''',
tests=r'''import itertools as _i
check(list(_i.islice(primes(), 10)) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29], "first 10 primes")''',
solution=r'''def primes():
    found = []
    n = 2
    while True:
        if all(n % p for p in found if p * p <= n):
            found.append(n)
            yield n
        n += 1''',
hint="Keep a list of found primes and test new candidates against them."),
dict(title="Pairwise", level=2,
task=r'''Write a generator `pairwise(items)` yielding consecutive pairs: `[1,2,3]` → `(1,2), (2,3)`.''',
starter=r'''def pairwise(items):
    pass''',
tests=r'''check(list(pairwise([1, 2, 3, 4])) == [(1, 2), (2, 3), (3, 4)], "pairwise is wrong")
check(list(pairwise([1])) == [], "single item -> nothing")''',
solution=r'''def pairwise(items):
    it = iter(items)
    try:
        prev = next(it)
    except StopIteration:
        return
    for cur in it:
        yield prev, cur
        prev = cur''',
hint="Remember the previous item."),
dict(title="Generator expression memory", level=1,
task=r'''Set `total` to the sum of squares of 0..999,999 using a **generator expression** (no list).''',
starter=r'''total = ''',
tests=r'''check(total == sum(i * i for i in range(1_000_000)), "total is wrong")
check("[" not in SOURCE, "Do not build a list")''',
solution=r'''total = sum(i * i for i in range(1_000_000))''',
hint="sum(i * i for i in range(...))"),
]))

MODULES.append(dict(
id="decorators-closures", title="Closures & Decorators", level="Advanced",
blurb="First-class functions, closures, nonlocal, decorators with arguments, functools.wraps, lru_cache, context managers.",
lessons=[
dict(title="Functions are objects; closures", body=r'''
In Python functions are **first-class objects**: you can store them in variables, pass them as arguments, and return them from other functions.

A **closure** is an inner function that remembers variables from the enclosing function, even after that function has finished.

```run
def make_multiplier(k: int):
    def multiply(x: int) -> int:
        return x * k              # k is remembered
    return multiply

double, triple = make_multiplier(2), make_multiplier(3)
print(double(5), triple(5))

def make_counter():
    count = 0
    def increment() -> int:
        nonlocal count            # allow assignment to the enclosing variable
        count += 1
        return count
    return increment

c = make_counter()
print(c(), c(), c())
```
'''),
dict(title="Decorators", body=r'''
A **decorator** is a function that takes a function and returns a new function that adds behaviour (logging, timing, caching, access checks) around it. `@decorator` above a `def` is shorthand for `func = decorator(func)`.

```run
import functools, time

def timer(func):
    @functools.wraps(func)            # keep the original name and docstring
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        print(f"{func.__name__} took {time.perf_counter() - start:.4f}s")
        return result
    return wrapper

@timer
def slow_sum(n: int) -> int:
    """Sum 0..n-1."""
    return sum(range(n))

print(slow_sum(1_000_000))
print(slow_sum.__name__, slow_sum.__doc__)
```

> pro: Always use `@functools.wraps(func)` in decorators. Without it, the wrapped function loses its name and docstring, which breaks debugging and documentation tools.
'''),
dict(title="Decorators with arguments, and built-in ones", body=r'''
A decorator **with arguments** is a function that returns a decorator (three levels of functions).

```run
import functools

def repeat(times: int):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            return [func(*args, **kwargs) for _ in range(times)]
        return wrapper
    return decorator

@repeat(3)
def hello(name):
    return f"hi {name}"

print(hello("Ada"))

@functools.lru_cache(maxsize=None)      # memoization: cache results
def fib(n: int) -> int:
    return n if n < 2 else fib(n - 1) + fib(n - 2)

print(fib(100), fib.cache_info())
```

> def: **Memoization** stores the results of expensive function calls and returns the cached result when the same inputs occur again.
'''),
dict(title="Writing context managers", body=r'''
Any object with `__enter__` and `__exit__` works with `with`. The easiest way to write one is `contextlib.contextmanager` around a generator: code before `yield` is the setup, code after is the cleanup.

```run
from contextlib import contextmanager
import time

@contextmanager
def timed(label: str):
    start = time.perf_counter()
    try:
        yield
    finally:
        print(f"{label}: {time.perf_counter() - start:.4f}s")

with timed("building list"):
    data = [i ** 2 for i in range(200_000)]
```
'''),
],
exercises=[
dict(title="Adder factory", level=1,
task=r'''Write `make_adder(n)` returning a function that adds `n` to its argument.''',
starter=r'''def make_adder(n):
    pass''',
tests=r'''add5 = make_adder(5)
check(add5(10) == 15 and make_adder(-1)(1) == 0, "make_adder is wrong")''',
solution=r'''def make_adder(n):
    def add(x):
        return x + n
    return add''',
hint="Return an inner function."),
dict(title="Accumulator", level=2,
task=r'''Write `make_accumulator()` returning a function that adds its argument to a running total and returns the total. Use `nonlocal`.''',
starter=r'''def make_accumulator():
    pass''',
tests=r'''acc = make_accumulator()
check([acc(10), acc(5), acc(-3)] == [10, 15, 12], "running totals are wrong")
check(make_accumulator()(1) == 1, "each accumulator is independent")''',
solution=r'''def make_accumulator():
    total = 0
    def add(x):
        nonlocal total
        total += x
        return total
    return add''',
hint="nonlocal total"),
dict(title="Apply twice", level=1,
task=r'''Write `twice(f, x)` returning `f(f(x))`.''',
starter=r'''def twice(f, x):
    pass''',
tests=r'''check(twice(lambda v: v * 3, 2) == 18 and twice(str.upper, "a") == "A", "twice is wrong")''',
solution=r'''def twice(f, x):
    return f(f(x))''',
hint="f(f(x))"),
dict(title="Logging decorator", level=2,
task=r'''Write a decorator `log_calls` that appends `"name(args)"` strings to the global list `CALLS` each call, e.g. `"add(2, 3)"`, and uses `functools.wraps`.''',
starter=r'''import functools

CALLS = []

def log_calls(func):
    pass

@log_calls
def add(a, b):
    return a + b''',
tests=r'''CALLS.clear()
check(add(2, 3) == 5, "the decorated function must still return its result")
check(CALLS == ["add(2, 3)"], "CALLS should be ['add(2, 3)'], got %r" % (CALLS,))
check(add.__name__ == "add", "use functools.wraps")''',
solution=r'''import functools

CALLS = []

def log_calls(func):
    @functools.wraps(func)
    def wrapper(*args):
        CALLS.append(f"{func.__name__}({', '.join(map(repr, args))})")
        return func(*args)
    return wrapper

@log_calls
def add(a, b):
    return a + b''',
hint="Inside wrapper: CALLS.append(...); return func(*args)"),
dict(title="Count calls", level=2,
task=r'''Write a decorator `counted` that adds a `calls` attribute to the wrapper, counting how many times it was called.''',
starter=r'''import functools

def counted(func):
    pass''',
tests=r'''@counted
def hi():
    return "hi"
hi(); hi(); hi()
check(hi.calls == 3 and hi() == "hi", "calls should be 3")''',
solution=r'''import functools

def counted(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)
    wrapper.calls = 0
    return wrapper''',
hint="Functions can have attributes: wrapper.calls = 0"),
dict(title="Validate positive", level=2,
task=r'''Write a decorator `positive_args` that raises `ValueError` if any positional argument is a negative number.''',
starter=r'''import functools

def positive_args(func):
    pass''',
tests=r'''@positive_args
def area(w, h):
    return w * h
check(area(2, 3) == 6, "valid call")
check(raises(ValueError, area, -2, 3), "negative argument must raise ValueError")''',
solution=r'''import functools

def positive_args(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        if any(a < 0 for a in args):
            raise ValueError("arguments must be non-negative")
        return func(*args, **kwargs)
    return wrapper''',
hint="Check args before calling func."),
dict(title="Decorator with argument", level=3,
task=r'''Write `retry(times)` decorator: call the function up to `times` times until it doesn't raise; re-raise the last error.''',
starter=r'''import functools

def retry(times):
    pass''',
tests=r'''state = {"n": 0}
@retry(3)
def flaky():
    state["n"] += 1
    if state["n"] < 3:
        raise IOError("fail")
    return "ok"
check(flaky() == "ok" and state["n"] == 3, "should succeed on the 3rd try")
@retry(2)
def bad():
    raise KeyError("x")
check(raises(KeyError, bad), "should re-raise after 2 tries")''',
solution=r'''import functools

def retry(times):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last = None
            for _ in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last = e
            raise last
        return wrapper
    return decorator''',
hint="Three levels: retry -> decorator -> wrapper."),
dict(title="Memoize by hand", level=3,
task=r'''Write a `memoize` decorator using a dict cache keyed by the positional args (don't use `lru_cache`).''',
starter=r'''import functools

def memoize(func):
    pass''',
tests=r'''calls = []
@memoize
def sq(x):
    calls.append(x)
    return x * x
sq(4); sq(4); sq(5)
check(calls == [4, 5], "each argument should be computed only once")
@memoize
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)
check(fib(80) == 23416728348467685, "fib(80) should be fast with memoization")
check("lru_cache" not in SOURCE and "cache(" not in SOURCE, "Write the cache yourself")''',
solution=r'''import functools

def memoize(func):
    store = {}
    @functools.wraps(func)
    def wrapper(*args):
        if args not in store:
            store[args] = func(*args)
        return store[args]
    return wrapper''',
hint="if args not in store: store[args] = func(*args)"),
dict(title="Context manager", level=2,
task=r'''Write `@contextmanager` function `tag(name)` that prints `<name>` before the block and `</name>` after it.''',
starter=r'''from contextlib import contextmanager
''',
tests=r'''def demo():
    with tag("b"):
        print("bold")
_, out = capture(demo)
check(out.splitlines() == ["<b>", "bold", "</b>"], "output should be <b>, bold, </b>")''',
solution=r'''from contextlib import contextmanager

@contextmanager
def tag(name):
    print(f"<{name}>")
    yield
    print(f"</{name}>")''',
hint="print, yield, print"),
dict(title="Class-based context manager", level=3,
task=r'''Write class `Suppress(*exc_types)` usable as `with Suppress(KeyError): ...` that swallows those exception types (return `True` from `__exit__` for them).''',
starter=r'''class Suppress:
    pass''',
tests=r'''with Suppress(KeyError):
    {}["x"]
ok = True
def other():
    with Suppress(KeyError):
        raise ValueError("no")
check(raises(ValueError, other), "other exceptions must pass through")''',
solution=r'''class Suppress:
    def __init__(self, *exc_types):
        self.exc_types = exc_types

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        return exc_type is not None and issubclass(exc_type, self.exc_types)''',
hint="__exit__(self, exc_type, exc, tb) returns True to swallow."),
]))

MODULES.append(dict(
id="modern-python", title="Typing, Enums & Modern Python", level="Advanced",
blurb="typing in depth, Optional/Union, generics, Protocol, TypedDict, Enum, walrus operator and advanced match.",
lessons=[
dict(title="Type hints in depth", body=r'''
```run
from typing import Callable, Iterable, TypeVar, Any

def apply_all(funcs: list[Callable[[int], int]], value: int) -> list[int]:
    return [f(value) for f in funcs]

T = TypeVar("T")                   # a type variable: "some type T"

def first(items: Iterable[T]) -> T | None:   # generic function
    for item in items:
        return item
    return None

Matrix = list[list[float]]          # a type alias

def identity(n: int) -> Matrix:
    return [[float(i == j) for j in range(n)] for i in range(n)]

print(apply_all([abs, lambda x: x * 2], -3), first("abc"), identity(2))
```

> def: A **generic** function or class works with many types while keeping the relationship between them: `first(list[str])` returns `str | None`.

> pro: In professional code bases, type hints are checked in CI (continuous integration: automatic checks on every commit) by **mypy** or **pyright**.
'''),
dict(title="Protocol and TypedDict", body=r'''
A **Protocol** describes what methods an object must have (**structural typing**, also called *duck typing*: "if it walks like a duck..."). No inheritance needed.

```run
from typing import Protocol, TypedDict

class Drawable(Protocol):
    def draw(self) -> str: ...

class Button:
    def draw(self) -> str:
        return "[ OK ]"

class Label:
    def draw(self) -> str:
        return "Hello"

def render(items: list[Drawable]) -> str:
    return " | ".join(i.draw() for i in items)

print(render([Button(), Label()]))

class UserDict(TypedDict):          # a dict with known keys and value types
    name: str
    age: int

u: UserDict = {"name": "Ada", "age": 36}
print(u["name"])
```
'''),
dict(title="Enum", body=r'''
An **Enum** (enumeration) is a fixed set of named constants. It is safer than plain strings because typos are caught immediately.

```run
from enum import Enum, auto

class Status(Enum):
    PENDING = auto()
    PAID = auto()
    SHIPPED = auto()

class Color(Enum):
    RED = "#ff0000"
    GREEN = "#00ff00"

s = Status.PAID
print(s, s.name, s.value, s is Status.PAID)
print(Color("#00ff00"), [c.name for c in Color])

def next_status(s: Status) -> Status:
    match s:
        case Status.PENDING:
            return Status.PAID
        case Status.PAID:
            return Status.SHIPPED
        case _:
            return s
print(next_status(Status.PENDING))
```
'''),
dict(title="Walrus operator and advanced match", body=r'''
The **walrus operator** `:=` assigns a value inside an expression (Python 3.8+).

```run
data = [3, 8, 1, 12, 7]
if (n := len(data)) > 3:
    print(f"long list ({n} items)")
big = [y for x in data if (y := x * 10) > 50]
print(big)

def handle(event: dict) -> str:
    match event:
        case {"type": "click", "pos": (x, y)}:
            return f"click at {x},{y}"
        case {"type": "key", "key": str(k)} if len(k) == 1:
            return f"key {k}"
        case {"type": "scroll", **rest}:
            return f"scroll {rest}"
        case _:
            return "unknown"

for e in [{"type": "click", "pos": (3, 4)}, {"type": "key", "key": "a"}, {"type": "scroll", "dy": -3}, {}]:
    print(handle(e))
```
'''),
],
exercises=[
dict(title="Annotate it", level=1,
task=r'''Add full type hints: `mean(values)` takes a list of floats and returns a float.''',
starter=r'''def mean(values):
    return sum(values) / len(values)''',
tests=r'''a = mean.__annotations__
check(a.get("values") == list[float] and a.get("return") is float, "annotate values: list[float] and return float")
check(mean([1.0, 3.0]) == 2.0, "mean still works")''',
solution=r'''def mean(values: list[float]) -> float:
    return sum(values) / len(values)''',
hint="def mean(values: list[float]) -> float:"),
dict(title="Optional return", level=1,
task=r'''Write `find_index(items: list[str], target: str) -> int | None` returning the index or `None`.''',
starter=r'''def find_index(items, target):
    pass''',
tests=r'''check(find_index(["a", "b"], "b") == 1 and find_index(["a"], "z") is None, "find_index is wrong")
check(find_index.__annotations__.get("return") == (int | None), "return type should be int | None")''',
solution=r'''def find_index(items: list[str], target: str) -> int | None:
    try:
        return items.index(target)
    except ValueError:
        return None''',
hint="int | None"),
dict(title="Traffic light enum", level=1,
task=r'''Create `Light(Enum)` with `RED`, `YELLOW`, `GREEN`, and `next_light(light)` cycling RED → GREEN → YELLOW → RED.''',
starter=r'''from enum import Enum
''',
tests=r'''check(next_light(Light.RED) is Light.GREEN and next_light(Light.GREEN) is Light.YELLOW and next_light(Light.YELLOW) is Light.RED, "cycle is wrong")''',
solution=r'''from enum import Enum

class Light(Enum):
    RED = 1
    YELLOW = 2
    GREEN = 3

def next_light(light):
    order = {Light.RED: Light.GREEN, Light.GREEN: Light.YELLOW, Light.YELLOW: Light.RED}
    return order[light]''',
hint="A dict mapping each light to the next."),
dict(title="Enum from value", level=2,
task=r'''Create `Role(Enum)` with `ADMIN = "admin"`, `USER = "user"`. Write `parse_role(text)` that returns the enum member (case-insensitive) or raises `ValueError`.''',
starter=r'''from enum import Enum
''',
tests=r'''check(parse_role("ADMIN") is Role.ADMIN and parse_role("user") is Role.USER, "parse_role is wrong")
check(raises(ValueError, parse_role, "root"), "unknown role must raise ValueError")''',
solution=r'''from enum import Enum

class Role(Enum):
    ADMIN = "admin"
    USER = "user"

def parse_role(text):
    return Role(text.lower())''',
hint="Role(\"admin\") looks up by value and raises ValueError if missing."),
dict(title="Generic first", level=2,
task=r'''Write a generic `last(items: list[T]) -> T | None` using a `TypeVar`.''',
starter=r'''from typing import TypeVar
''',
tests=r'''check(last([1, 2, 3]) == 3 and last([]) is None, "last is wrong")
check("TypeVar" in SOURCE, "Use a TypeVar")''',
solution=r'''from typing import TypeVar

T = TypeVar("T")

def last(items: list[T]) -> T | None:
    return items[-1] if items else None''',
hint="T = TypeVar(\"T\")"),
dict(title="Protocol", level=2,
task=r'''Define `class HasArea(Protocol)` with `area() -> float`. Write `largest(shapes: list[HasArea])` returning the shape with the biggest area. Two given classes do not inherit anything.''',
starter=r'''from typing import Protocol

class Sq:
    def __init__(self, s): self.s = s
    def area(self): return self.s ** 2

class Rc:
    def __init__(self, w, h): self.w, self.h = w, h
    def area(self): return self.w * self.h
''',
tests=r'''shapes = [Sq(3), Rc(2, 5), Sq(1)]
check(largest(shapes) is shapes[1], "largest should return the 2x5 rectangle")
check("class HasArea(Protocol)" in SOURCE, "Define the HasArea protocol")''',
solution=r'''from typing import Protocol

class Sq:
    def __init__(self, s): self.s = s
    def area(self): return self.s ** 2

class Rc:
    def __init__(self, w, h): self.w, self.h = w, h
    def area(self): return self.w * self.h

class HasArea(Protocol):
    def area(self) -> float: ...

def largest(shapes: list[HasArea]) -> HasArea:
    return max(shapes, key=lambda s: s.area())''',
hint="max(shapes, key=lambda s: s.area())"),
dict(title="Walrus filter", level=2,
task=r'''Write `long_cleaned(words)` returning stripped words whose stripped length is more than 3, using `:=` to avoid stripping twice.''',
starter=r'''def long_cleaned(words):
    pass''',
tests=r'''check(long_cleaned(["  hello ", "hi", " python"]) == ["hello", "python"], "long_cleaned is wrong")
check(":=" in SOURCE, "Use the walrus operator")''',
solution=r'''def long_cleaned(words):
    return [w for word in words if len(w := word.strip()) > 3]''',
hint="[w for word in words if len(w := word.strip()) > 3]"),
dict(title="Command parser with match", level=3,
task=r'''Write `run(cmd)` where `cmd` is a string. Use `match cmd.split():` to support `"go <dir>"` → `"going <dir>"`, `"take <item>"` → `"taking <item>"`, `"drop <a> <b> ..."` → `"dropping N items"`, `"quit"` → `"bye"`, otherwise `"unknown"`.''',
starter=r'''def run(cmd):
    pass''',
tests=r'''check(run("go north") == "going north", "go")
check(run("take lamp") == "taking lamp", "take")
check(run("drop a b c") == "dropping 3 items", "drop")
check(run("quit") == "bye" and run("dance now please") == "unknown" and run("") == "unknown", "quit/unknown")''',
solution=r'''def run(cmd):
    match cmd.split():
        case ["go", direction]:
            return f"going {direction}"
        case ["take", item]:
            return f"taking {item}"
        case ["drop", *items] if items:
            return f"dropping {len(items)} items"
        case ["quit"]:
            return "bye"
        case _:
            return "unknown"''',
hint="Sequence patterns like [\"drop\", *items]."),
dict(title="Match on dicts", level=3,
task=r'''Write `describe(shape)` for dicts: `{"kind": "circle", "r": r}` → area rounded to 2 decimals, `{"kind": "rect", "w": w, "h": h}` → `w*h`, anything else → `None`. Use mapping patterns.''',
starter=r'''import math

def describe(shape):
    pass''',
tests=r'''check(describe({"kind": "circle", "r": 1}) == 3.14, "circle")
check(describe({"kind": "rect", "w": 2, "h": 5}) == 10, "rect")
check(describe({"kind": "blob"}) is None, "unknown")
check("case {" in SOURCE, "Use mapping patterns")''',
solution=r'''import math

def describe(shape):
    match shape:
        case {"kind": "circle", "r": r}:
            return round(math.pi * r ** 2, 2)
        case {"kind": "rect", "w": w, "h": h}:
            return w * h
        case _:
            return None''',
hint="case {\"kind\": \"circle\", \"r\": r}:"),
]))
