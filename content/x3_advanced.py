"""Extra exercises for the Advanced modules."""


def X(title, level, sig, task, tests, solution, hint, starter=None, stdin=""):
    return dict(title=title, level=level, task=task, starter=starter if starter is not None else sig + ":\n    pass",
                tests=tests, solution=solution, hint=hint, stdin=stdin)


C = "class {}:\n    pass"

EXTRA = {
"oop-basics": [
X("Dog class", 1, "", r'''Create `Dog(name, age)` with a method `bark()` returning `"<name> says woof"` and `human_years()` returning `age * 7`.''',
r'''d = Dog("Rex", 3)
check(d.bark() == "Rex says woof" and d.human_years() == 21, "Dog is wrong")''',
r'''class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        return f"{self.name} says woof"

    def human_years(self):
        return self.age * 7''', "Store name and age on self.", starter=C.format("Dog")),
X("Light switch", 1, "", r'''Create `Lamp` with attribute `on` (starts `False`), and methods `toggle()` and `status()` returning `"on"`/`"off"`.''',
r'''l = Lamp()
check(l.status() == "off", "starts off")
l.toggle()
check(l.on is True and l.status() == "on", "toggle turns it on")
l.toggle()
check(l.status() == "off", "toggle again turns it off")''',
r'''class Lamp:
    def __init__(self):
        self.on = False

    def toggle(self):
        self.on = not self.on

    def status(self):
        return "on" if self.on else "off"''', "self.on = not self.on", starter=C.format("Lamp")),
X("Temperature converter", 1, "", r'''Create `Celsius(degrees)` with methods `to_fahrenheit()` and `to_kelvin()`.''',
r'''c = Celsius(100)
check(approx(c.to_fahrenheit(), 212) and approx(c.to_kelvin(), 373.15), "conversions are wrong")''',
r'''class Celsius:
    def __init__(self, degrees):
        self.degrees = degrees

    def to_fahrenheit(self):
        return self.degrees * 9 / 5 + 32

    def to_kelvin(self):
        return self.degrees + 273.15''', "F = C·9/5 + 32, K = C + 273.15", starter=C.format("Celsius")),
X("String representation", 1, "", r'''Create `Book(title, author)` whose `__str__` returns `"<title> by <author>"`.''',
r'''check(str(Book("Dune", "Herbert")) == "Dune by Herbert", "__str__ is wrong")''',
r'''class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        return f"{self.title} by {self.author}"''', "def __str__(self):", starter=C.format("Book")),
X("Inventory item", 2, "", r'''Create `Item(name, price, qty=0)` with `restock(n)`, `sell(n)` (raise `ValueError` if not enough stock) and a `value` property (`price * qty`).''',
r'''i = Item("pen", 1.5)
i.restock(10); i.sell(4)
check(i.qty == 6 and approx(i.value, 9.0), "restock/sell/value")
check(raises(ValueError, i.sell, 100), "overselling must raise ValueError")''',
r'''class Item:
    def __init__(self, name, price, qty=0):
        self.name = name
        self.price = price
        self.qty = qty

    def restock(self, n):
        self.qty += n

    def sell(self, n):
        if n > self.qty:
            raise ValueError("not enough stock")
        self.qty -= n

    @property
    def value(self):
        return self.price * self.qty''', "@property for value", starter=C.format("Item")),
X("Class counter of instances", 2, "", r'''Create `Ticket` where each new ticket gets an increasing `number` starting at 1, using a class attribute.''',
r'''start = Ticket.next_number if hasattr(Ticket, "next_number") else None
a, b = Ticket(), Ticket()
check(b.number == a.number + 1, "numbers must increase by 1")
check(Ticket().number == b.number + 1, "third ticket")''',
r'''class Ticket:
    next_number = 1

    def __init__(self):
        self.number = Ticket.next_number
        Ticket.next_number += 1''', "Read and increment a class attribute.", starter=C.format("Ticket")),
X("From dict constructor", 2, "", r'''Create `User(name, email)` with a `@classmethod from_dict(cls, d)` and a method `to_dict()`.''',
r'''u = User.from_dict({"name": "Ann", "email": "a@x.fi"})
check(isinstance(u, User) and u.name == "Ann" and u.to_dict() == {"name": "Ann", "email": "a@x.fi"}, "User is wrong")''',
r'''class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    @classmethod
    def from_dict(cls, d):
        return cls(d["name"], d["email"])

    def to_dict(self):
        return {"name": self.name, "email": self.email}''', "return cls(d[\"name\"], d[\"email\"])", starter=C.format("User")),
X("Read-only id", 2, "", r'''Create `Account(account_id)` where `account_id` is a read-only property backed by `_account_id`.''',
r'''a = Account("FI-123")
check(a.account_id == "FI-123", "property value")
def change():
    a.account_id = "x"
check(raises(AttributeError, change), "account_id must be read-only")''',
r'''class Account:
    def __init__(self, account_id):
        self._account_id = account_id

    @property
    def account_id(self):
        return self._account_id''', "A property without a setter.", starter=C.format("Account")),
X("Queue of customers", 2, "", r'''Create `Line` with `join(name)`, `serve()` (returns and removes the first name, or `None`), and `size()`.''',
r'''l = Line(); l.join("a"); l.join("b")
check(l.size() == 2 and l.serve() == "a" and l.serve() == "b" and l.serve() is None, "Line is wrong")''',
r'''class Line:
    def __init__(self):
        self.people = []

    def join(self, name):
        self.people.append(name)

    def serve(self):
        return self.people.pop(0) if self.people else None

    def size(self):
        return len(self.people)''', "pop(0) removes the first item.", starter=C.format("Line")),
X("Grade book", 3, "", r'''Create `GradeBook` with `add(student, grade)`, `average(student)` (None if no grades), and `best()` returning the student with the highest average.''',
r'''g = GradeBook()
for s, v in [("ann", 5), ("ann", 3), ("bo", 5), ("bo", 5)]:
    g.add(s, v)
check(g.average("ann") == 4 and g.average("cy") is None and g.best() == "bo", "GradeBook is wrong")''',
r'''class GradeBook:
    def __init__(self):
        self.grades = {}

    def add(self, student, grade):
        self.grades.setdefault(student, []).append(grade)

    def average(self, student):
        g = self.grades.get(student)
        return sum(g) / len(g) if g else None

    def best(self):
        return max(self.grades, key=self.average)''', "Store student -> list of grades.", starter=C.format("GradeBook")),
],
"oop-advanced": [
X("Override a method", 1, "", r'''`Shape` has `name()` returning `"shape"`. Create `Square(Shape)` overriding `name()` to return `"square"`.''',
r'''check(Square().name() == "square" and Shape().name() == "shape" and isinstance(Square(), Shape), "Square is wrong")''',
r'''class Shape:
    def name(self):
        return "shape"

class Square(Shape):
    def name(self):
        return "square"''', "class Square(Shape):", starter='''class Shape:
    def name(self):
        return "shape"
'''),
X("Extend with super", 2, "", r'''`Vehicle(wheels)` describes itself as `"<wheels> wheels"`. Create `Bike(Vehicle)` with `Bike()` having 2 wheels and `describe()` returning `"Bike: 2 wheels"` by calling the parent's `describe()`.''',
r'''check(Bike().describe() == "Bike: 2 wheels", "Bike.describe is wrong")
check("super()" in SOURCE, "Use super()")''',
r'''class Vehicle:
    def __init__(self, wheels):
        self.wheels = wheels

    def describe(self):
        return f"{self.wheels} wheels"

class Bike(Vehicle):
    def __init__(self):
        super().__init__(2)

    def describe(self):
        return "Bike: " + super().describe()''', "super().__init__(2) and super().describe()", starter='''class Vehicle:
    def __init__(self, wheels):
        self.wheels = wheels

    def describe(self):
        return f"{self.wheels} wheels"
'''),
X("Comparable by area", 2, "", r'''Create `Rect(w, h)` that compares by area with `__lt__` and `__eq__`, so `sorted` works on rectangles.''',
r'''rs = sorted([Rect(3, 3), Rect(1, 2), Rect(2, 2)])
check([r.w * r.h for r in rs] == [2, 4, 9], "sorting by area is wrong")
check(Rect(2, 3) == Rect(3, 2), "equal areas are equal")''',
r'''class Rect:
    def __init__(self, w, h):
        self.w, self.h = w, h

    def area(self):
        return self.w * self.h

    def __lt__(self, other):
        return self.area() < other.area()

    def __eq__(self, other):
        return isinstance(other, Rect) and self.area() == other.area()''', "__lt__ is enough for sorted().", starter=C.format("Rect")),
X("Hashable point", 2, "", r'''Create `Point(x, y)` with `__eq__` and `__hash__` so equal points collapse in a set.''',
r'''check(len({Point(1, 2), Point(1, 2), Point(2, 1)}) == 2, "equal points must hash equally")''',
r'''class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __eq__(self, other):
        return isinstance(other, Point) and (self.x, self.y) == (other.x, other.y)

    def __hash__(self):
        return hash((self.x, self.y))''', "hash((self.x, self.y))", starter=C.format("Point")),
X("Fraction addition", 3, "", r'''Create `Frac(num, den)` stored in lowest terms, with `+` returning a new `Frac`, `==`, and `__str__` like `"3/4"`.''',
r'''check(str(Frac(2, 4)) == "1/2", "lowest terms")
check(Frac(1, 2) + Frac(1, 4) == Frac(3, 4) and str(Frac(1, 3) + Frac(1, 6)) == "1/2", "addition")''',
r'''from math import gcd

class Frac:
    def __init__(self, num, den):
        g = gcd(num, den)
        self.num, self.den = num // g, den // g

    def __add__(self, other):
        return Frac(self.num * other.den + other.num * self.den, self.den * other.den)

    def __eq__(self, other):
        return (self.num, self.den) == (other.num, other.den)

    def __str__(self):
        return f"{self.num}/{self.den}"''', "Divide both by gcd in __init__.", starter="from math import gcd\n\nclass Frac:\n    pass"),
X("Dataclass with method", 1, "", r'''Create a dataclass `Product(name: str, price: float, qty: int = 1)` with a method `total()`.''',
r'''check(Product("pen", 2.0, 3).total() == 6.0 and Product("x", 5.0).qty == 1, "Product is wrong")''',
r'''from dataclasses import dataclass

@dataclass
class Product:
    name: str
    price: float
    qty: int = 1

    def total(self):
        return self.price * self.qty''', "@dataclass then a normal method.", starter="from dataclasses import dataclass\n"),
X("Dataclass validation", 2, "", r'''Create a dataclass `Temperature(celsius: float)` that raises `ValueError` in `__post_init__` if below -273.15.''',
r'''check(Temperature(20).celsius == 20, "valid value")
check(raises(ValueError, Temperature, -300), "too cold must raise")''',
r'''from dataclasses import dataclass

@dataclass
class Temperature:
    celsius: float

    def __post_init__(self):
        if self.celsius < -273.15:
            raise ValueError("below absolute zero")''', "__post_init__ runs after the generated __init__.", starter="from dataclasses import dataclass\n"),
X("Abstract payment", 2, "", r'''Create abstract `Payment` with abstract `pay(amount)`; `Card` returns `"card:<amount>"`, `Cash` returns `"cash:<amount>"`. Write `checkout(method, amount)`.''',
r'''check(checkout(Card(), 10) == "card:10" and checkout(Cash(), 5) == "cash:5", "checkout is wrong")
check(raises(TypeError, Payment), "Payment must be abstract")''',
r'''from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        ...

class Card(Payment):
    def pay(self, amount):
        return f"card:{amount}"

class Cash(Payment):
    def pay(self, amount):
        return f"cash:{amount}"

def checkout(method, amount):
    return method.pay(amount)''', "class Payment(ABC) with @abstractmethod", starter="from abc import ABC, abstractmethod\n"),
X("Container with indexing", 2, "", r'''Create `Deck(cards)` supporting `len()`, indexing `deck[i]` and slicing `deck[1:3]` (return a list).''',
r'''d = Deck(["A", "K", "Q", "J"])
check(len(d) == 4 and d[0] == "A" and d[1:3] == ["K", "Q"] and d[-1] == "J", "Deck is wrong")''',
r'''class Deck:
    def __init__(self, cards):
        self._cards = list(cards)

    def __len__(self):
        return len(self._cards)

    def __getitem__(self, i):
        return self._cards[i]''', "Delegate __getitem__ to the list: slices work automatically.", starter=C.format("Deck")),
X("Multiple inheritance mixin", 3, "", r'''Create `JsonMixin` with `to_json()` returning `json.dumps(vars(self), sort_keys=True)`, and `Person(JsonMixin)` with `name` and `age`.''',
r'''check(Person("Ann", 30).to_json() == '{"age": 30, "name": "Ann"}', "to_json is wrong")
check(issubclass(Person, JsonMixin), "Person must use the mixin")''',
r'''import json

class JsonMixin:
    def to_json(self):
        return json.dumps(vars(self), sort_keys=True)

class Person(JsonMixin):
    def __init__(self, name, age):
        self.name = name
        self.age = age''', "vars(self) is the instance's attribute dict.", starter="import json\n"),
],
"iterators-generators": [
X("Squares generator", 1, "def squares(n)", r'''Write a generator `squares(n)` yielding `0², 1², ..., (n-1)²`.''',
r'''import types as _t
check(isinstance(squares(3), _t.GeneratorType) and list(squares(4)) == [0, 1, 4, 9], "squares is wrong")''',
r'''def squares(n):
    for i in range(n):
        yield i * i''', "yield inside a for loop"),
X("Repeat each", 1, "def repeat_each(items, k)", r'''Write a generator `repeat_each(items, k)` yielding every item `k` times.''',
r'''check(list(repeat_each("ab", 2)) == ["a", "a", "b", "b"], "repeat_each is wrong")''',
r'''def repeat_each(items, k):
    for item in items:
        for _ in range(k):
            yield item''', "Nested loop with yield."),
X("Running average", 2, "def running_avg(nums)", r'''Write a generator `running_avg(nums)` yielding the average so far after each number.''',
r'''check(list(running_avg([2, 4, 6])) == [2, 3, 4], "running_avg is wrong")''',
r'''def running_avg(nums):
    total = 0
    for i, n in enumerate(nums, start=1):
        total += n
        yield total / i''', "Keep a running total and count."),
X("Cycle limited", 2, "def cycle_n(items, n)", r'''Write a generator `cycle_n(items, n)` yielding `n` items by cycling through `items` repeatedly.''',
r'''check(list(cycle_n([1, 2, 3], 7)) == [1, 2, 3, 1, 2, 3, 1] and list(cycle_n([], 3)) == [], "cycle_n is wrong")''',
r'''def cycle_n(items, n):
    if not items:
        return
    for i in range(n):
        yield items[i % len(items)]''', "Use i % len(items)."),
X("Read in chunks", 2, "def chunked_text(text, size)", r'''Write a generator `chunked_text(text, size)` yielding pieces of the string of length `size` (the last may be shorter).''',
r'''check(list(chunked_text("abcdefg", 3)) == ["abc", "def", "g"], "chunked_text is wrong")''',
r'''def chunked_text(text, size):
    for i in range(0, len(text), size):
        yield text[i:i + size]''', "range(0, len(text), size)"),
X("Filter generator", 1, "def evens_only(nums)", r'''Write a generator `evens_only(nums)` that yields only even numbers from any iterable.''',
r'''check(list(evens_only(range(7))) == [0, 2, 4, 6], "evens_only is wrong")''',
r'''def evens_only(nums):
    for n in nums:
        if n % 2 == 0:
            yield n''', "if n % 2 == 0: yield n"),
X("Iterator class with state", 2, "", r'''Create an iterator class `Countdown(start)` with `__iter__` returning `self` and `__next__` going down to 1 then raising `StopIteration`.''',
r'''check(list(Countdown(3)) == [3, 2, 1] and list(Countdown(0)) == [], "Countdown is wrong")
check(hasattr(Countdown(1), "__next__"), "implement __next__")''',
r'''class Countdown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        self.current -= 1
        return self.current + 1''', "Raise StopIteration when done.", starter=C.format("Countdown")),
X("Zip longest", 2, "def zip_fill(a, b, fill=None)", r'''Write `zip_fill(a, b, fill=None)` returning pairs until the longer list ends, filling with `fill`, using `itertools.zip_longest`.''',
r'''check(zip_fill([1, 2, 3], ["a"]) == [(1, "a"), (2, None), (3, None)], "zip_fill is wrong")''',
r'''import itertools

def zip_fill(a, b, fill=None):
    return list(itertools.zip_longest(a, b, fillvalue=fill))''', "fillvalue=fill", starter="import itertools\n\ndef zip_fill(a, b, fill=None):\n    pass"),
X("Lazy pipeline", 3, "def long_lines(lines, n)", r'''Write a generator `long_lines(lines, n)` yielding stripped lines longer than `n`, skipping comment lines starting with `#`. It must be lazy: it must work on an infinite iterator.''',
r'''import itertools as _i
check(list(long_lines(["# c", "hello world ", "hi", " python  "], 4)) == ["hello world", "python"], "long_lines is wrong")
inf = (str(i) * 6 for i in _i.count())
check(next(iter(long_lines(inf, 3))) == "000000", "must work lazily on infinite input")''',
r'''def long_lines(lines, n):
    for line in lines:
        s = line.strip()
        if s.startswith("#"):
            continue
        if len(s) > n:
            yield s''', "Never call list() on the input."),
X("Tree leaves", 3, "def leaves(tree)", r'''A tree is a nested list. Write a generator `leaves(tree)` yielding all non-list values in order using `yield from`.''',
r'''check(list(leaves([1, [2, [3, 4]], [], 5])) == [1, 2, 3, 4, 5], "leaves is wrong")
check("yield from" in SOURCE, "use yield from")''',
r'''def leaves(tree):
    for item in tree:
        if isinstance(item, list):
            yield from leaves(item)
        else:
            yield item''', "Recurse with yield from."),
],
"decorators-closures": [
X("Greeting factory", 1, "def make_greeter(greeting)", r'''Write `make_greeter(greeting)` returning a function `f(name)` → `"<greeting>, <name>!"`.''',
r'''hi = make_greeter("Hi")
check(hi("Ann") == "Hi, Ann!" and make_greeter("Moi")("Bo") == "Moi, Bo!", "make_greeter is wrong")''',
r'''def make_greeter(greeting):
    def greet(name):
        return f"{greeting}, {name}!"
    return greet''', "Return an inner function."),
X("Counter closure", 2, "def make_counter(start=0)", r'''Write `make_counter(start=0)` returning a function that returns the next number each call, starting at `start + 1`.''',
r'''c = make_counter(10)
check([c(), c(), c()] == [11, 12, 13] and make_counter()() == 1, "make_counter is wrong")''',
r'''def make_counter(start=0):
    n = start
    def nxt():
        nonlocal n
        n += 1
        return n
    return nxt''', "nonlocal n"),
X("Uppercase decorator", 1, "def shout(func)", r'''Write a decorator `shout(func)` that uppercases the string returned by `func`, using `functools.wraps`.''',
r'''@shout
def greet(name):
    """Say hi."""
    return f"hi {name}"
check(greet("ann") == "HI ANN" and greet.__name__ == "greet" and greet.__doc__ == "Say hi.", "shout is wrong")''',
r'''import functools

def shout(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs).upper()
    return wrapper''', "@functools.wraps(func)", starter="import functools\n\ndef shout(func):\n    pass"),
X("Timing log decorator", 2, "def timed(func)", r'''Write a decorator `timed(func)` that stores how long the last call took (seconds, a float) in `wrapper.last_time` and returns the result unchanged.''',
r'''@timed
def work(n):
    return sum(range(n))
check(work(1000) == 499500 and isinstance(work.last_time, float) and work.last_time >= 0, "timed is wrong")''',
r'''import functools
import time

def timed(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        wrapper.last_time = time.perf_counter() - start
        return result
    wrapper.last_time = 0.0
    return wrapper''', "time.perf_counter() before and after.", starter="import functools\nimport time\n\ndef timed(func):\n    pass"),
X("Require login", 2, "def require_login(func)", r'''Write a decorator `require_login(func)` for functions whose first argument is a `user` dict: raise `PermissionError` unless `user.get("logged_in")` is true.''',
r'''@require_login
def profile(user):
    return user["name"]
check(profile({"name": "Ann", "logged_in": True}) == "Ann", "logged-in user")
check(raises(PermissionError, profile, {"name": "Bo"}), "anonymous user must be refused")''',
r'''import functools

def require_login(func):
    @functools.wraps(func)
    def wrapper(user, *args, **kwargs):
        if not user.get("logged_in"):
            raise PermissionError("login required")
        return func(user, *args, **kwargs)
    return wrapper''', "Check before calling func.", starter="import functools\n\ndef require_login(func):\n    pass"),
X("Decorator with argument", 2, "def prefix(text)", r'''Write `prefix(text)`, a decorator factory that adds `text` in front of the returned string.''',
r'''@prefix(">> ")
def msg():
    return "ready"
check(msg() == ">> ready" and msg.__name__ == "msg", "prefix is wrong")''',
r'''import functools

def prefix(text):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            return text + func(*args, **kwargs)
        return wrapper
    return decorator''', "Three nested functions.", starter="import functools\n\ndef prefix(text):\n    pass"),
X("Cached with lru_cache", 1, "def ways(n)", r'''Write `ways(n)`: the number of ways to climb `n` stairs taking 1 or 2 steps, decorated with `functools.lru_cache` so `ways(80)` is fast.''',
r'''check(ways(1) == 1 and ways(2) == 2 and ways(5) == 8 and ways(80) == 37889062373143906, "ways is wrong")''',
r'''from functools import lru_cache

@lru_cache(maxsize=None)
def ways(n):
    if n <= 2:
        return n
    return ways(n - 1) + ways(n - 2)''', "ways(n) = ways(n-1) + ways(n-2)", starter="from functools import lru_cache\n\ndef ways(n):\n    pass"),
X("Stack of decorators", 2, "", r'''Given `bold` and `italic` decorators, decorate `title()` so it returns `"<b><i>Hi</i></b>"`.''',
r'''check(title() == "<b><i>Hi</i></b>", "decorator order is wrong: %r" % (title(),))''',
r'''def bold(f):
    return lambda: "<b>" + f() + "</b>"

def italic(f):
    return lambda: "<i>" + f() + "</i>"

@bold
@italic
def title():
    return "Hi"''', "The decorator closest to def is applied first.", starter='''def bold(f):
    return lambda: "<b>" + f() + "</b>"

def italic(f):
    return lambda: "<i>" + f() + "</i>"

def title():
    return "Hi"'''),
X("Context manager timer", 2, "", r'''Write `@contextmanager` function `collect(log)` that appends `"start"` to `log` before the block and `"end"` after it, even if the block raises.''',
r'''log = []
with collect(log):
    log.append("work")
check(log == ["start", "work", "end"], "normal run")
log2 = []
def bad():
    with collect(log2):
        raise ValueError
check(raises(ValueError, bad) and log2 == ["start", "end"], "end must be logged even on error")''',
r'''from contextlib import contextmanager

@contextmanager
def collect(log):
    log.append("start")
    try:
        yield
    finally:
        log.append("end")''', "try / yield / finally", starter="from contextlib import contextmanager\n"),
X("Rate counter closure", 3, "def make_limiter(max_calls)", r'''Write `make_limiter(max_calls)` returning a decorator that lets the decorated function run at most `max_calls` times; later calls return `None`.''',
r'''@make_limiter(2)
def hello():
    return "hi"
check([hello(), hello(), hello()] == ["hi", "hi", None], "limiter is wrong")''',
r'''import functools

def make_limiter(max_calls):
    def decorator(func):
        calls = 0
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            nonlocal calls
            if calls >= max_calls:
                return None
            calls += 1
            return func(*args, **kwargs)
        return wrapper
    return decorator''', "Keep a call count with nonlocal.", starter="import functools\n\ndef make_limiter(max_calls):\n    pass"),
],
"modern-python": [
X("Typed function", 1, "def area(w, h)", r'''Add type hints so `area` takes two floats and returns a float.''',
r'''a = area.__annotations__
check(a.get("w") is float and a.get("h") is float and a.get("return") is float and area(2.0, 3.0) == 6.0, "add float hints to w, h and the return")''',
r'''def area(w: float, h: float) -> float:
    return w * h''', "def area(w: float, h: float) -> float:", starter="def area(w, h):\n    return w * h"),
X("Dict type hint", 1, "def count_words(text)", r'''Write `count_words(text: str) -> dict[str, int]` counting words.''',
r'''check(count_words("a b a") == {"a": 2, "b": 1}, "count_words is wrong")
check(count_words.__annotations__.get("return") == dict[str, int], "return hint should be dict[str, int]")''',
r'''def count_words(text: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for w in text.split():
        counts[w] = counts.get(w, 0) + 1
    return counts''', "-> dict[str, int]"),
X("Enum values", 1, "", r'''Create `Color(Enum)` with `RED = "#ff0000"`, `GREEN = "#00ff00"`, `BLUE = "#0000ff"`, and write `hex_of(name)` returning the value for a member name like `"GREEN"`.''',
r'''check(hex_of("GREEN") == "#00ff00" and Color.RED.value == "#ff0000", "Color/hex_of is wrong")''',
r'''from enum import Enum

class Color(Enum):
    RED = "#ff0000"
    GREEN = "#00ff00"
    BLUE = "#0000ff"

def hex_of(name):
    return Color[name].value''', "Color[name] looks a member up by name.", starter="from enum import Enum\n"),
X("Enum iteration", 1, "", r'''Create `Weekday(Enum)` with MON..FRI using `auto()`, and `names()` returning the list of member names.''',
r'''check(names() == ["MON", "TUE", "WED", "THU", "FRI"] and Weekday.MON.value == 1, "Weekday/names is wrong")''',
r'''from enum import Enum, auto

class Weekday(Enum):
    MON = auto()
    TUE = auto()
    WED = auto()
    THU = auto()
    FRI = auto()

def names():
    return [d.name for d in Weekday]''', "Iterate over the Enum class.", starter="from enum import Enum, auto\n"),
X("Optional parameter", 2, "def greet(name=None)", r'''Write `greet(name: str | None = None) -> str` returning `"Hello, stranger"` when no name is given, else `"Hello, <name>"`.''',
r'''check(greet() == "Hello, stranger" and greet("Ann") == "Hello, Ann", "greet is wrong")
check(greet.__annotations__.get("name") == (str | None), "hint name as str | None")''',
r'''def greet(name: str | None = None) -> str:
    return f"Hello, {name}" if name is not None else "Hello, stranger"''', "name: str | None = None"),
X("Walrus while loop", 2, "def read_until_blank(lines)", r'''Write `read_until_blank(lines)` that takes values from an iterator until an empty string, using `while (line := next(it, "")):`.''',
r'''check(read_until_blank(["a", "b", "", "c"]) == ["a", "b"] and read_until_blank([]) == [], "read_until_blank is wrong")
check(":=" in SOURCE, "use the walrus operator")''',
r'''def read_until_blank(lines):
    it = iter(lines)
    out = []
    while (line := next(it, "")):
        out.append(line)
    return out''', "next(it, \"\") returns \"\" when the iterator is exhausted."),
X("Match on class", 2, "def area(shape)", r'''Given the dataclasses `Circle(r)` and `Rect(w, h)`, write `area(shape)` using class patterns like `case Circle(r=r):`. Round circle area to 2 decimals.''',
r'''check(area(Circle(1)) == 3.14 and area(Rect(2, 3)) == 6, "area is wrong")
check("case Circle(" in SOURCE, "use class patterns")''',
r'''import math
from dataclasses import dataclass

@dataclass
class Circle:
    r: float

@dataclass
class Rect:
    w: float
    h: float

def area(shape):
    match shape:
        case Circle(r=r):
            return round(math.pi * r ** 2, 2)
        case Rect(w=w, h=h):
            return w * h''', "case Circle(r=r):", starter='''import math
from dataclasses import dataclass

@dataclass
class Circle:
    r: float

@dataclass
class Rect:
    w: float
    h: float

def area(shape):
    pass'''),
X("TypedDict", 2, "", r'''Define `class Movie(TypedDict)` with `title: str` and `year: int`, and `describe(m: Movie) -> str` returning `"Dune (2021)"`.''',
r'''check(describe({"title": "Dune", "year": 2021}) == "Dune (2021)", "describe is wrong")
check("TypedDict" in SOURCE and Movie.__annotations__ == {"title": str, "year": int}, "define the TypedDict")''',
r'''from typing import TypedDict

class Movie(TypedDict):
    title: str
    year: int

def describe(m: Movie) -> str:
    return f"{m['title']} ({m['year']})"''', "class Movie(TypedDict):", starter="from typing import TypedDict\n"),
X("Generic stack", 3, "", r'''Create a generic `Stack[T]` class using `Generic[T]` with `push(item: T)`, `pop() -> T` and `__len__`.''',
r'''s = Stack[int]()
s.push(1); s.push(2)
check(len(s) == 2 and s.pop() == 2 and s.pop() == 1, "Stack is wrong")
check("Generic[T]" in SOURCE, "use Generic[T]")''',
r'''from typing import Generic, TypeVar

T = TypeVar("T")

class Stack(Generic[T]):
    def __init__(self) -> None:
        self._items: list[T] = []

    def push(self, item: T) -> None:
        self._items.append(item)

    def pop(self) -> T:
        return self._items.pop()

    def __len__(self) -> int:
        return len(self._items)''', "class Stack(Generic[T]):", starter="from typing import Generic, TypeVar\n\nT = TypeVar(\"T\")\n"),
X("Literal choices", 2, "def align(text, how)", r'''Write `align(text: str, how: Literal["left", "right"]) -> str` padding to 10 characters on the chosen side; raise `ValueError` for other values.''',
r'''check(align("hi", "left") == "hi        " and align("hi", "right") == "        hi", "align is wrong")
check(raises(ValueError, align, "hi", "middle"), "invalid choice must raise")''',
r'''from typing import Literal

def align(text: str, how: Literal["left", "right"]) -> str:
    if how == "left":
        return text.ljust(10)
    if how == "right":
        return text.rjust(10)
    raise ValueError(how)''', "ljust / rjust", starter="from typing import Literal\n\ndef align(text, how):\n    pass"),
X("Structural match on lists", 3, "def summarize(items)", r'''Write `summarize(items)` with `match`: `[]` → `"empty"`, `[x]` → `"one: x"`, `[x, y]` → `"two: x, y"`, longer → `"first x, then N more"`.''',
r'''check(summarize([]) == "empty" and summarize([1]) == "one: 1" and summarize([1, 2]) == "two: 1, 2" and summarize([1, 2, 3, 4]) == "first 1, then 3 more", "summarize is wrong")''',
r'''def summarize(items):
    match items:
        case []:
            return "empty"
        case [x]:
            return f"one: {x}"
        case [x, y]:
            return f"two: {x}, {y}"
        case [x, *rest]:
            return f"first {x}, then {len(rest)} more"''', "case [x, *rest]:"),
],
}
