"""Extra exercises for the Beginner modules. X(...) builds a function exercise whose starter is `sig: pass`."""


def X(title, level, sig, task, tests, solution, hint, starter=None, stdin=""):
    return dict(title=title, level=level, task=task, starter=starter if starter is not None else sig + ":\n    pass",
                tests=tests, solution=solution, hint=hint, stdin=stdin)


EXTRA = {
"getting-started": [
X("Two arguments", 1, "", r'''Print `Python 3` using **one** `print()` call with two arguments: the text `"Python"` and the number `3`.''',
r'''check(OUTPUT.strip() == "Python 3", "Expected: Python 3")
check(SOURCE.count("print(") == 1, "Use one print() call")''',
r'''print("Python", 3)''', "print() puts a space between arguments.", starter=""),
X("Blank line between", 1, "", r'''Print `Top`, then an empty line, then `Bottom` (three lines in total).''',
r'''check(OUTPUT == "Top\n\nBottom\n", "Expected Top, a blank line, then Bottom")''',
r'''print("Top")
print()
print("Bottom")''', "print() with no arguments prints an empty line.", starter=""),
X("Escape the quote", 1, "", r'''Print exactly: `She said "hi"` (with the double quotes).''',
r'''check(OUTPUT.strip() == 'She said "hi"', 'Expected: She said "hi"')''',
r'''print('She said "hi"')''', "Use single quotes around the text, or write \\\" inside double quotes.", starter=""),
X("Tab separated", 1, "", r'''Print `name`, `age` and `city` on one line separated by tab characters, using `sep="\t"`.''',
r'''check(OUTPUT == "name\tage\tcity\n", "Expected name, age, city separated by tabs")''',
r'''print("name", "age", "city", sep="\t")''', "sep=\"\\t\"", starter=""),
X("Arithmetic order", 1, "", r'''Print the value of `(8 + 2) * 5` and on the next line `8 + 2 * 5`.''',
r'''check(LINES == ["50", "18"], "Expected 50 then 18")''',
r'''print((8 + 2) * 5)
print(8 + 2 * 5)''', "Parentheses run first; * runs before +.", starter=""),
X("Fix the indentation", 1, "", r'''This code fails with an `IndentationError`. Fix it so it prints `ok`.''',
r'''check(OUTPUT.strip() == "ok", "Expected: ok")''',
r'''print("ok")''', "Top-level statements must start at the very beginning of the line.", starter='''    print("ok")'''),
X("Fix the TypeError", 2, "", r'''This code fails because it adds text to a number. Fix it so it prints `Age: 30`, keeping `age = 30` as a number.''',
r'''check(OUTPUT.strip() == "Age: 30", "Expected: Age: 30")
check("age = 30" in SOURCE, "Keep age = 30")''',
r'''age = 30
print("Age:", age)''', "Pass the number as a separate argument to print().", starter='''age = 30
print("Age: " + age)'''),
X("Repeat a string", 1, "", r'''Print a line of 20 `=` characters using `*` (string repetition), not by typing them all.''',
r'''check(OUTPUT.strip() == "=" * 20, "Expected 20 = characters")
check("*" in SOURCE, "Use string repetition with *")''',
r'''print("=" * 20)''', "\"=\" * 20", starter=""),
X("Zen line", 1, "", r'''The Zen of Python says "Readability counts." Print that sentence exactly, then on the next line print `PEP 8`.''',
r'''check(LINES == ["Readability counts.", "PEP 8"], "Expected the two lines")''',
r'''print("Readability counts.")
print("PEP 8")''', "Two print() calls.", starter=""),
X("Multi-line string", 2, "", r'''Print the three lines `a`, `b`, `c` using **one** `print()` with a triple-quoted string.''',
r'''check(LINES == ["a", "b", "c"], "Expected a, b, c on three lines")
check(SOURCE.count("print(") == 1, "Use a single print()")''',
r'''print("""a
b
c""")''', "Triple quotes \"\"\"...\"\"\" can span several lines.", starter=""),
],
"variables-types": [
X("Rectangle variables", 1, "", r'''Create `width = 7` and `height = 3`, then `area` as their product, and print `area`.''',
r'''check(area == 21, "area should be 21")
check(OUTPUT.strip() == "21", "Print 21")''',
r'''width = 7
height = 3
area = width * height
print(area)''', "area = width * height", starter=""),
X("Increment", 1, "", r'''Start with `score = 10`. Increase it by 5 using `+=`, then double it using `*=`. It should end as `30`.''',
r'''check(score == 30, "score should be 30")
check("+=" in SOURCE and "*=" in SOURCE, "Use += and *=")''',
r'''score = 10
score += 5
score *= 2''', "score += 5 then score *= 2", starter="score = 10\n"),
X("Float to text", 1, "def describe(price)", r'''Write `describe(price)` returning `"Price: "` joined with `str(price)`. `describe(9.5)` → `"Price: 9.5"`.''',
r'''check(describe(9.5) == "Price: 9.5", "describe(9.5)")
check(describe(3) == "Price: 3", "describe(3)")''',
r'''def describe(price):
    return "Price: " + str(price)''', "str() converts numbers to text."),
X("Is it a string?", 1, "def is_text(value)", r'''Write `is_text(value)` returning `True` if `value` is a `str`, using `isinstance`.''',
r'''check(is_text("a") is True and is_text(5) is False and is_text(None) is False, "is_text is wrong")''',
r'''def is_text(value):
    return isinstance(value, str)''', "isinstance(value, str)"),
X("Parse a float", 1, "def to_number(text)", r'''Write `to_number(text)` that converts text like `"3.75"` into a float.''',
r'''check(to_number("3.75") == 3.75 and to_number("10") == 10.0, "to_number is wrong")''',
r'''def to_number(text):
    return float(text)''', "float(text)"),
X("Boolean from text", 2, "def yes(text)", r'''Write `yes(text)` returning `True` when `text` (any case, surrounding spaces ignored) is `"yes"` or `"y"`, else `False`.''',
r'''check(yes(" YES ") is True and yes("y") is True and yes("no") is False and yes("") is False, "yes is wrong")''',
r'''def yes(text):
    return text.strip().lower() in ("yes", "y")''', "Normalise with strip().lower(), then test membership."),
X("Default when None", 1, "def or_default(value, default)", r'''Write `or_default(value, default)` returning `default` when `value is None`, otherwise `value` (so `0` and `""` are kept).''',
r'''check(or_default(None, 5) == 5 and or_default(0, 5) == 0 and or_default("", "x") == "", "or_default is wrong")''',
r'''def or_default(value, default):
    return default if value is None else value''', "Test `is None`, not truthiness."),
X("Type names", 1, "def type_name(value)", r'''Write `type_name(value)` returning the name of the value's type as a string: `type_name(3)` → `"int"`.''',
r'''check([type_name(v) for v in (3, 2.0, "a", True, None)] == ["int", "float", "str", "bool", "NoneType"], "type_name is wrong")''',
r'''def type_name(value):
    return type(value).__name__''', "type(value).__name__"),
X("Multiple assignment", 1, "", r'''In **one line**, assign `x = 1`, `y = 2`, `z = 3` using tuple unpacking.''',
r'''check((x, y, z) == (1, 2, 3), "x, y, z should be 1, 2, 3")
check(SOURCE.strip().count("\n") == 0, "Use a single line")''',
r'''x, y, z = 1, 2, 3''', "x, y, z = 1, 2, 3", starter=""),
X("Rotate three", 2, "", r'''Rotate the values so `a` gets `b`'s value, `b` gets `c`'s and `c` gets `a`'s, in one line.''',
r'''check((a, b, c) == (2, 3, 1), "a, b, c should be 2, 3, 1")''',
r'''a, b, c = 1, 2, 3
a, b, c = b, c, a''', "a, b, c = b, c, a", starter="a, b, c = 1, 2, 3\n"),
],
"numbers-operators": [
X("Average of three", 1, "def average3(a, b, c)", r'''Write `average3(a, b, c)` returning the average.''',
r'''check(average3(1, 2, 3) == 2 and average3(1, 2, 4) == 7 / 3, "average3 is wrong")''',
r'''def average3(a, b, c):
    return (a + b + c) / 3''', "Parentheses before dividing."),
X("Absolute difference", 1, "def distance(a, b)", r'''Write `distance(a, b)` returning how far apart two numbers are (always non-negative).''',
r'''check(distance(3, 10) == 7 and distance(10, 3) == 7 and distance(-2, 2) == 4, "distance is wrong")''',
r'''def distance(a, b):
    return abs(a - b)''', "abs()"),
X("Round money", 1, "def cents(x)", r'''Write `cents(x)` rounding a price to 2 decimals.''',
r'''check(cents(2.675) == round(2.675, 2) and cents(3.14159) == 3.14, "cents is wrong")''',
r'''def cents(x):
    return round(x, 2)''', "round(x, 2)"),
X("Hours and minutes", 1, "def hm(minutes)", r'''Write `hm(minutes)` returning a string like `"2h 05m"` for 125 minutes.''',
r'''check(hm(125) == "2h 05m" and hm(59) == "0h 59m" and hm(600) == "10h 00m", "hm is wrong")''',
r'''def hm(minutes):
    return f"{minutes // 60}h {minutes % 60:02d}m"''', "// and % with :02d"),
X("Divisible", 1, "def divisible(n, d)", r'''Write `divisible(n, d)` returning `True` when `n` is divisible by `d`.''',
r'''check(divisible(10, 5) is True and divisible(10, 3) is False, "divisible is wrong")''',
r'''def divisible(n, d):
    return n % d == 0''', "n % d == 0"),
X("Power of two", 2, "def is_power_of_two(n)", r'''Write `is_power_of_two(n)` for positive ints using a loop that keeps halving while even.''',
r'''check([is_power_of_two(n) for n in (1, 2, 8, 64, 6, 12, 1023)] == [True, True, True, True, False, False, False], "is_power_of_two is wrong")''',
r'''def is_power_of_two(n):
    while n % 2 == 0:
        n //= 2
    return n == 1''', "Divide by 2 while even; you must end at 1."),
X("Ceiling division", 2, "def boxes_needed(items, per_box)", r'''Write `boxes_needed(items, per_box)` returning how many boxes are needed (round up) without importing `math`.''',
r'''check(boxes_needed(10, 3) == 4 and boxes_needed(9, 3) == 3 and boxes_needed(0, 3) == 0, "boxes_needed is wrong")
check("math" not in SOURCE, "Do not use math")''',
r'''def boxes_needed(items, per_box):
    return -(-items // per_box)''', "-(-a // b) rounds up, or use (a + b - 1) // b."),
X("Sphere volume", 1, "def sphere_volume(r)", r'''Write `sphere_volume(r)` = 4/3·π·r³ using `math.pi`.''',
r'''import math as _m
check(approx(sphere_volume(1), 4 / 3 * _m.pi) and approx(sphere_volume(3), 36 * _m.pi), "sphere_volume is wrong")''',
r'''import math

def sphere_volume(r):
    return 4 / 3 * math.pi * r ** 3''', "math.pi * r ** 3", starter="import math\n\ndef sphere_volume(r):\n    pass"),
X("Simple interest", 1, "def interest(principal, rate, years)", r'''Write `interest(principal, rate, years)` = principal × rate × years (rate as a decimal, e.g. 0.05).''',
r'''check(approx(interest(1000, 0.05, 3), 150), "interest(1000, 0.05, 3) should be 150")''',
r'''def interest(principal, rate, years):
    return principal * rate * years''', "Multiply the three."),
X("Reverse a number", 3, "def reverse_number(n)", r'''Write `reverse_number(n)` for a non-negative int using only arithmetic: `1234` → `4321`, `120` → `21`.''',
r'''check(reverse_number(1234) == 4321 and reverse_number(120) == 21 and reverse_number(7) == 7 and reverse_number(0) == 0, "reverse_number is wrong")
check("str(" not in SOURCE and "[::-1]" not in SOURCE, "Use arithmetic only")''',
r'''def reverse_number(n):
    result = 0
    while n > 0:
        result = result * 10 + n % 10
        n //= 10
    return result''', "result = result * 10 + n % 10"),
],
"strings": [
X("Shout", 1, "def shout(s)", r'''Write `shout(s)` returning `s` in uppercase with `"!"` added.''',
r'''check(shout("hi") == "HI!", "shout('hi') should be 'HI!'")''',
r'''def shout(s):
    return s.upper() + "!"''', "s.upper() + \"!\""),
X("Middle character", 2, "def middle(s)", r'''Write `middle(s)` returning the middle character for odd lengths and the middle two for even lengths.''',
r'''check(middle("abc") == "b" and middle("abcd") == "bc" and middle("a") == "a", "middle is wrong")''',
r'''def middle(s):
    m = len(s) // 2
    return s[m] if len(s) % 2 else s[m - 1:m + 1]''', "Use len(s) // 2 and slicing."),
X("Count a character", 1, "def count_char(s, ch)", r'''Write `count_char(s, ch)` returning how many times `ch` appears (case-insensitive).''',
r'''check(count_char("Banana", "a") == 3 and count_char("Banana", "B") == 1, "count_char is wrong")''',
r'''def count_char(s, ch):
    return s.lower().count(ch.lower())''', ".lower().count()"),
X("Remove vowels", 2, "def no_vowels(s)", r'''Write `no_vowels(s)` removing a, e, i, o, u (both cases).''',
r'''check(no_vowels("Programming Is Fun") == "Prgrmmng s Fn", "no_vowels is wrong")''',
r'''def no_vowels(s):
    return "".join(ch for ch in s if ch.lower() not in "aeiou")''', "Join the characters that are not vowels."),
X("Starts with capital", 1, "def is_capitalized(word)", r'''Write `is_capitalized(word)` returning `True` if the first character is uppercase. Empty string → `False`.''',
r'''check(is_capitalized("Hello") is True and is_capitalized("hello") is False and is_capitalized("") is False, "is_capitalized is wrong")''',
r'''def is_capitalized(word):
    return word[:1].isupper()''', "word[:1] is safe on empty strings."),
X("Snake to camel", 3, "def to_camel(name)", r'''Write `to_camel(name)` converting `snake_case` to `camelCase`: `"total_price_eur"` → `"totalPriceEur"`.''',
r'''check(to_camel("total_price_eur") == "totalPriceEur" and to_camel("name") == "name", "to_camel is wrong")''',
r'''def to_camel(name):
    first, *rest = name.split("_")
    return first + "".join(w.capitalize() for w in rest)''', "split(\"_\"), keep the first word, capitalize the rest."),
X("Longest word", 2, "def longest_word(text)", r'''Write `longest_word(text)` returning the longest word (the first one if tied).''',
r'''check(longest_word("the quick brown fox") == "quick" and longest_word("a bb cc") == "bb", "longest_word is wrong")''',
r'''def longest_word(text):
    return max(text.split(), key=len)''', "max(..., key=len)"),
X("Pad a number", 1, "def pad(n, width)", r'''Write `pad(n, width)` returning `n` as text padded with leading zeros using `str.zfill`.''',
r'''check(pad(7, 3) == "007" and pad(1234, 2) == "1234", "pad is wrong")''',
r'''def pad(n, width):
    return str(n).zfill(width)''', "str(n).zfill(width)"),
X("Run-length encoding", 3, "def rle(s)", r'''Write `rle(s)` compressing runs: `"aaabccdddd"` → `"a3b1c2d4"`.''',
r'''check(rle("aaabccdddd") == "a3b1c2d4" and rle("") == "" and rle("x") == "x1", "rle is wrong")''',
r'''def rle(s):
    if not s:
        return ""
    out = []
    current, count = s[0], 0
    for ch in s:
        if ch == current:
            count += 1
        else:
            out.append(current + str(count))
            current, count = ch, 1
    out.append(current + str(count))
    return "".join(out)''', "Track the current character and how many times you have seen it."),
X("Valid identifier", 2, "def valid_name(s)", r'''Write `valid_name(s)` returning `True` if `s` is a valid Python identifier **and** not a keyword. Use `str.isidentifier` and the `keyword` module.''',
r'''check(valid_name("total") is True and valid_name("2x") is False and valid_name("for") is False and valid_name("my_var") is True, "valid_name is wrong")''',
r'''import keyword

def valid_name(s):
    return s.isidentifier() and not keyword.iskeyword(s)''', "keyword.iskeyword(s)", starter="import keyword\n\ndef valid_name(s):\n    pass"),
],
"io-formatting": [
X("Echo twice", 1, "", r'''Read one line with `input()` and print it twice on one line separated by a space. Input box: `hey`.''',
r'''check(run_with("hey").strip() == "hey hey" and run_with("ok").strip() == "ok ok", "Expected the input twice")''',
r'''text = input()
print(text, text)''', "print(text, text)", starter="", stdin="hey"),
X("Rectangle from input", 1, "", r'''Read width and height (ints, one per line) and print `Area: <area>`.''',
r'''check(run_with("3\n4").strip() == "Area: 12" and run_with("10\n2").strip() == "Area: 20", "Expected Area: <w*h>")''',
r'''w = int(input())
h = int(input())
print(f"Area: {w * h}")''', "Convert both with int().", starter="", stdin="3\n4"),
X("Price tag", 1, "def tag(name, price)", r'''Write `tag(name, price)` returning `"<name>: €<price with 2 decimals>"`, e.g. `"Tea: €2.50"`.''',
r'''check(tag("Tea", 2.5) == "Tea: €2.50" and tag("Cake", 4) == "Cake: €4.00", "tag is wrong")''',
r'''def tag(name, price):
    return f"{name}: €{price:.2f}"''', "f\"{price:.2f}\""),
X("Right align", 1, "def right(text, width)", r'''Write `right(text, width)` right-aligning `text` in `width` characters with an f-string.''',
r'''check(right("ab", 5) == "   ab" and right("abcdef", 3) == "abcdef", "right is wrong")''',
r'''def right(text, width):
    return f"{text:>{width}}"''', "Nested braces: f\"{text:>{width}}\""),
X("Scientific notation", 2, "def sci(x)", r'''Write `sci(x)` formatting a number in scientific notation with 2 decimals: `sci(123456)` → `"1.23e+05"`.''',
r'''check(sci(123456) == "1.23e+05" and sci(0.00042) == "4.20e-04", "sci is wrong")''',
r'''def sci(x):
    return f"{x:.2e}"''', "The e format spec."),
X("Signed numbers", 2, "def signed(n)", r'''Write `signed(n)` always showing the sign: `signed(5)` → `"+5"`, `signed(-3)` → `"-3"`, `signed(0)` → `"+0"`.''',
r'''check([signed(n) for n in (5, -3, 0)] == ["+5", "-3", "+0"], "signed is wrong")''',
r'''def signed(n):
    return f"{n:+d}"''', "The + flag: {n:+d}"),
X("Table row", 2, "def row(cells, width)", r'''Write `row(cells, width)` returning cells joined with `" | "`, each left-aligned in `width` characters.''',
r'''check(row(["a", "bb"], 3) == "a   | bb ", "row is wrong: %r" % (row(["a", "bb"], 3),))''',
r'''def row(cells, width):
    return " | ".join(f"{c:<{width}}" for c in cells)''', "Format each cell, then join."),
X("Sum of inputs", 2, "", r'''The first input line is a count `n`; the next `n` lines are integers. Print their sum.''',
r'''check(run_with("3\n4\n5\n6").strip() == "15" and run_with("1\n-2").strip() == "-2" and run_with("0").strip() == "0", "Expected the sum")''',
r'''n = int(input())
total = 0
for _ in range(n):
    total += int(input())
print(total)''', "Loop n times, each time reading one number.", starter="", stdin="3\n4\n5\n6"),
X("Percent bar", 3, "def bar(pct)", r'''Write `bar(pct)` for 0–100 returning a 10-character bar of `#` and `.` followed by the percentage: `bar(42)` → `"####...... 42%"` (round down to tens).''',
r'''check(bar(42) == "####...... 42%" and bar(100) == "########## 100%" and bar(0) == ".......... 0%", "bar is wrong")''',
r'''def bar(pct):
    filled = pct // 10
    return "#" * filled + "." * (10 - filled) + f" {pct}%"''', "pct // 10 hash marks, the rest dots."),
X("Debug f-string", 1, "def debug(x)", r'''Write `debug(x)` returning the f-string debug form for a variable called `x`: `debug(5)` → `"x=5"`.''',
r'''check(debug(5) == "x=5" and debug("a") == "x='a'", "debug is wrong")''',
r'''def debug(x):
    return f"{x=}"''', "f\"{x=}\""),
],
"conditions": [
X("Bigger of two", 1, "def bigger(a, b)", r'''Write `bigger(a, b)` with an `if` statement (no `max`).''',
r'''check(bigger(3, 7) == 7 and bigger(9, 2) == 9 and bigger(4, 4) == 4, "bigger is wrong")
check("max(" not in SOURCE, "Do not use max()")''',
r'''def bigger(a, b):
    if a >= b:
        return a
    return b''', "if a >= b: return a"),
X("Vowel or consonant", 1, "def letter_kind(ch)", r'''Write `letter_kind(ch)` returning `"vowel"`, `"consonant"`, or `"other"` for non-letters.''',
r'''check([letter_kind(c) for c in "aBz1"] == ["vowel", "consonant", "consonant", "other"], "letter_kind is wrong")''',
r'''def letter_kind(ch):
    if not ch.isalpha():
        return "other"
    return "vowel" if ch.lower() in "aeiou" else "consonant"''', "Check isalpha() first."),
X("Season", 2, "def season(month)", r'''Write `season(month)` for 1–12: Dec–Feb `"winter"`, Mar–May `"spring"`, Jun–Aug `"summer"`, Sep–Nov `"autumn"`.''',
r'''exp = ["winter", "winter", "spring", "spring", "spring", "summer", "summer", "summer", "autumn", "autumn", "autumn", "winter"]
check([season(m) for m in range(1, 13)] == exp, "season is wrong")''',
r'''def season(month):
    if month in (12, 1, 2):
        return "winter"
    if month <= 5:
        return "spring"
    if month <= 8:
        return "summer"
    return "autumn"''', "Handle winter first because it wraps around the year."),
X("Shipping cost", 2, "def shipping(total)", r'''Write `shipping(total)`: free (0) for orders of 50 or more, 4.90 for orders of 20 or more, otherwise 7.90.''',
r'''check(shipping(60) == 0 and shipping(50) == 0 and shipping(20) == 4.90 and shipping(19.99) == 7.90, "shipping is wrong")''',
r'''def shipping(total):
    if total >= 50:
        return 0
    if total >= 20:
        return 4.90
    return 7.90''', "Check the largest threshold first."),
X("Password strength", 3, "def strength(pw)", r'''Write `strength(pw)` returning `"weak"`, `"medium"` or `"strong"`. Count how many rules hold: length ≥ 8, has a digit, has an uppercase letter, has a lowercase letter. 0–2 → weak, 3 → medium, 4 → strong.''',
r'''check(strength("abc") == "weak" and strength("abcdefgh1") == "medium" and strength("Abcdefg1") == "strong" and strength("ABCDEFGH") == "weak", "strength is wrong")''',
r'''def strength(pw):
    rules = [len(pw) >= 8, any(c.isdigit() for c in pw), any(c.isupper() for c in pw), any(c.islower() for c in pw)]
    score = sum(rules)
    if score == 4:
        return "strong"
    if score == 3:
        return "medium"
    return "weak"''', "sum() of a list of booleans counts the True values."),
X("Same sign", 1, "def same_sign(a, b)", r'''Write `same_sign(a, b)` returning `True` if both are positive or both negative (0 counts as neither).''',
r'''check(same_sign(2, 5) is True and same_sign(-1, -9) is True and same_sign(-1, 3) is False and same_sign(0, 3) is False, "same_sign is wrong")''',
r'''def same_sign(a, b):
    return (a > 0 and b > 0) or (a < 0 and b < 0)''', "Combine with and / or."),
X("HTTP family with match", 2, "def family(code)", r'''Write `family(code)` using `match` with guards: 1xx `"info"`, 2xx `"success"`, 3xx `"redirect"`, 4xx `"client error"`, 5xx `"server error"`, else `"unknown"`.''',
r'''check([family(c) for c in (101, 204, 302, 418, 503, 99)] == ["info", "success", "redirect", "client error", "server error", "unknown"], "family is wrong")
check("match" in SOURCE, "Use match-case")''',
r'''def family(code):
    match code // 100:
        case 1:
            return "info"
        case 2:
            return "success"
        case 3:
            return "redirect"
        case 4:
            return "client error"
        case 5:
            return "server error"
        case _:
            return "unknown"''', "match code // 100:"),
X("Clamp with conditions", 1, "def limit(x, lo, hi)", r'''Write `limit(x, lo, hi)` using `if`/`elif`/`else` (no `min`/`max`).''',
r'''check(limit(5, 0, 10) == 5 and limit(-3, 0, 10) == 0 and limit(30, 0, 10) == 10, "limit is wrong")
check("min(" not in SOURCE and "max(" not in SOURCE, "No min/max")''',
r'''def limit(x, lo, hi):
    if x < lo:
        return lo
    elif x > hi:
        return hi
    else:
        return x''', "Three branches."),
X("Rock paper scissors", 3, "def winner(a, b)", r'''Write `winner(a, b)` for `"rock"`, `"paper"`, `"scissors"`: return `"a"`, `"b"` or `"draw"`.''',
r'''check(winner("rock", "scissors") == "a" and winner("rock", "paper") == "b" and winner("paper", "paper") == "draw" and winner("scissors", "paper") == "a", "winner is wrong")''',
r'''def winner(a, b):
    beats = {"rock": "scissors", "paper": "rock", "scissors": "paper"}
    if a == b:
        return "draw"
    return "a" if beats[a] == b else "b"''', "A dict of what each choice beats keeps it short."),
X("Empty check", 1, "def describe_list(items)", r'''Write `describe_list(items)` returning `"empty"`, `"one item"` or `"<n> items"` using truthiness and `len`.''',
r'''check(describe_list([]) == "empty" and describe_list([1]) == "one item" and describe_list([1, 2, 3]) == "3 items", "describe_list is wrong")''',
r'''def describe_list(items):
    if not items:
        return "empty"
    if len(items) == 1:
        return "one item"
    return f"{len(items)} items"''', "if not items:"),
],
"loops": [
X("Sum of a list", 1, "def total(nums)", r'''Write `total(nums)` with a `for` loop (no `sum()`).''',
r'''check(total([1, 2, 3]) == 6 and total([]) == 0, "total is wrong")
check("sum(" not in SOURCE, "Do not use sum()")''',
r'''def total(nums):
    result = 0
    for n in nums:
        result += n
    return result''', "Accumulate in a variable."),
X("Count evens", 1, "def count_evens(nums)", r'''Write `count_evens(nums)` returning how many numbers are even.''',
r'''check(count_evens([1, 2, 4, 7, 10]) == 3 and count_evens([]) == 0, "count_evens is wrong")''',
r'''def count_evens(nums):
    count = 0
    for n in nums:
        if n % 2 == 0:
            count += 1
    return count''', "if n % 2 == 0: count += 1"),
X("Smallest without min", 2, "def smallest(nums)", r'''Write `smallest(nums)` for a non-empty list without `min()`.''',
r'''check(smallest([5, 3, 9, -1, 4]) == -1 and smallest([7]) == 7, "smallest is wrong")
check("min(" not in SOURCE, "Do not use min()")''',
r'''def smallest(nums):
    best = nums[0]
    for n in nums[1:]:
        if n < best:
            best = n
    return best''', "Start with the first item."),
X("Powers of two", 1, "def powers(n)", r'''Write `powers(n)` returning a list `[1, 2, 4, ...]` with the first `n` powers of two.''',
r'''check(powers(5) == [1, 2, 4, 8, 16] and powers(0) == [], "powers is wrong")''',
r'''def powers(n):
    return [2 ** i for i in range(n)]''', "2 ** i for i in range(n)"),
X("Digits list", 1, "def digits(n)", r'''Write `digits(n)` returning the digits of a non-negative int as a list of ints: `907` → `[9, 0, 7]`.''',
r'''check(digits(907) == [9, 0, 7] and digits(0) == [0], "digits is wrong")''',
r'''def digits(n):
    return [int(ch) for ch in str(n)]''', "Loop over str(n)."),
X("GCD by Euclid", 2, "def gcd(a, b)", r'''Write `gcd(a, b)` with a `while` loop using Euclid's algorithm (no `math`).''',
r'''check(gcd(48, 18) == 6 and gcd(7, 5) == 1 and gcd(10, 0) == 10, "gcd is wrong")
check("math" not in SOURCE, "Do not use math")''',
r'''def gcd(a, b):
    while b:
        a, b = b, a % b
    return a''', "while b: a, b = b, a % b"),
X("Fibonacci list", 2, "def fib_list(n)", r'''Write `fib_list(n)` returning the first `n` Fibonacci numbers starting `0, 1`.''',
r'''check(fib_list(7) == [0, 1, 1, 2, 3, 5, 8] and fib_list(1) == [0] and fib_list(0) == [], "fib_list is wrong")''',
r'''def fib_list(n):
    result = []
    a, b = 0, 1
    for _ in range(n):
        result.append(a)
        a, b = b, a + b
    return result''', "a, b = b, a + b"),
X("Find with else", 2, "def find_first_multiple(nums, k)", r'''Write `find_first_multiple(nums, k)` returning the first number divisible by `k`, using a `for ... else` that returns `None` when none is found.''',
r'''check(find_first_multiple([5, 7, 9, 12], 3) == 9 and find_first_multiple([1, 2], 5) is None, "find_first_multiple is wrong")
check("else" in SOURCE, "Use for ... else")''',
r'''def find_first_multiple(nums, k):
    for n in nums:
        if n % k == 0:
            break
    else:
        return None
    return n''', "break when found; the else runs only if nothing was found."),
X("Square of stars", 1, "def square(n)", r'''Write `square(n)` returning a list of `n` strings, each `n` stars long.''',
r'''check(square(3) == ["***", "***", "***"] and square(0) == [], "square is wrong")''',
r'''def square(n):
    return ["*" * n for _ in range(n)]''', "\"*\" * n, n times."),
X("Prime factors", 3, "def prime_factors(n)", r'''Write `prime_factors(n)` returning the prime factors of `n ≥ 2` in ascending order with repeats: `60` → `[2, 2, 3, 5]`.''',
r'''check(prime_factors(60) == [2, 2, 3, 5] and prime_factors(13) == [13] and prime_factors(1024) == [2] * 10, "prime_factors is wrong")''',
r'''def prime_factors(n):
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors''', "Divide out each d while it divides n; what remains above 1 is prime."),
],
}
