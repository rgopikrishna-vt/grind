# Python Basics for Beginners — From Zero to the Concepts Refresher

This is the on-ramp. It assumes **no prior Python knowledge** — if you've never written a line of code, start here. Each section builds only on what came before it, in order. Don't skip ahead; nearly every later section leans on something from an earlier one.

**How this fits together — your three-stop journey:**
1. **This file** — learn Python itself, from scratch, in order.
2. **[Python Concepts Refresher.md](Python%20Concepts%20Refresher.md)** — the same concepts you'll meet here, but shown inside real interview solutions, with frequency counts from the actual problem set.
3. **[NeetCode 250 Solutions.md](NeetCode%20250%20Solutions.md)** — the 250 problems themselves, your actual goal.

Every major topic in this file ends with a note pointing to where it reappears in the Concepts Refresher, so you always know how what you just learned will get used.

**How to use it:** type every example yourself in a real Python interpreter — don't just read it. Install Python (python.org) or use an online one (replit.com, or just run `python3` in a terminal if you're on Mac/Linux) and follow along live. Predict the output before you run each snippet; being wrong and finding out why is how this actually sticks.

---

## Table of Contents

1. [What Is Python, and How Do You Run It](#1-what-is-python-and-how-do-you-run-it)
2. [Your First Program: `print()` and Comments](#2-your-first-program-print-and-comments)
3. [Variables and Basic Types](#3-variables-and-basic-types)
4. [Operators](#4-operators)
5. [Getting Input, and f-strings](#5-getting-input-and-f-strings)
6. [Strings, Part 1: The Basics](#6-strings-part-1-the-basics)
7. [Lists](#7-lists)
8. [Tuples](#8-tuples)
9. [Dictionaries](#9-dictionaries)
10. [Sets](#10-sets)
11. [Conditionals: `if` / `elif` / `else`](#11-conditionals-if--elif--else)
12. [Loops: `while` and `for`](#12-loops-while-and-for)
13. [Functions](#13-functions)
14. [Strings, Part 2: Slicing and More Methods](#14-strings-part-2-slicing-and-more-methods)
15. [`enumerate`, `zip`, and `sorted`](#15-enumerate-zip-and-sorted)
16. [Ternary Expressions and `lambda`](#16-ternary-expressions-and-lambda)
17. [Comprehensions and Generator Expressions](#17-comprehensions-and-generator-expressions)
18. [Scope, Closures, and `nonlocal`](#18-scope-closures-and-nonlocal)
19. [Recursion](#19-recursion)
20. [Classes and Objects](#20-classes-and-objects)
21. [Type Hints](#21-type-hints)
22. [Modules and Imports](#22-modules-and-imports)
23. [The `collections` Module](#23-the-collections-module)
24. [The `heapq` Module](#24-the-heapq-module)
25. [The `bisect` Module](#25-the-bisect-module)
26. [Numbers in Binary and Bit Operators](#26-numbers-in-binary-and-bit-operators)
27. [The `math` Module](#27-the-math-module)
28. [NumPy Basics](#28-numpy-basics)
29. [Time and Space Complexity Cheat Sheet](#29-time-and-space-complexity-cheat-sheet)
30. [Gotchas Every Python Beginner Hits](#30-gotchas-every-python-beginner-hits)
31. [Where To Go From Here](#31-where-to-go-from-here)
32. [The Big Summary Table: Every Operation on Every Data Type](#32-the-big-summary-table-every-operation-on-every-data-type)
33. [Key Points of Every Data Structure](#33-key-points-of-every-data-structure)

---

## 1. What Is Python, and How Do You Run It

A program is just a list of instructions a computer follows, in order, one at a time. Python is a **language** for writing those instructions in a form that's readable by humans and translatable by a computer.

Python code lives in plain text files ending in `.py`. You run one of two ways:

- **A script**: save code in `hello.py`, then run `python3 hello.py` in a terminal. The whole file runs top to bottom.
- **The interactive interpreter (REPL)**: type `python3` in a terminal with no filename, and you get a prompt (`>>>`) where you type one line at a time and see the result immediately. Great for experimenting.

Python doesn't need a separate "compile" step like Java or C++ — you write it, you run it, and Python translates it to something the machine understands as it goes.

---

## 2. Your First Program: `print()` and Comments

`print()` is a **function** — a reusable chunk of behavior with a name, that you "call" by writing its name followed by parentheses. `print()` displays whatever you put inside its parentheses.

```python
print("Hello, world!")
# Hello, world!
```

Anything after a `#` on a line is a **comment** — Python ignores it completely. Comments are notes to humans, not instructions to the computer.

```python
# This whole line is ignored by Python.
print("This line actually runs.")  # so is this part, after the #
```

You can print multiple things at once, separated by commas — `print` automatically puts a space between them:

```python
print("The answer is", 42)
# The answer is 42
```

---

## 3. Variables and Basic Types

A **variable** is a name that points at a value. You create one with `=` (assignment — this is not mathematical equality, it's "store this value under this name"):

```python
age = 27
name = "Alice"
is_hired = False
```

Python figures out the **type** of a value automatically — you never declare it up front (this is called "dynamic typing"). The core built-in types you'll use constantly:

```python
age = 27            # int — a whole number
price = 19.99        # float — a number with a decimal point
name = "Alice"         # str — text, always in quotes (single or double, doesn't matter which)
is_hired = False       # bool — exactly True or False (capitalized, no quotes)
nothing = None          # None — Python's "no value / nothing here" marker
```

Check any value's type with the `type()` function:
```python
print(type(age))       # <class 'int'>
print(type(name))      # <class 'str'>
```

Variable names: start with a letter or underscore, contain letters/digits/underscores, no spaces, and by convention use `snake_case` (lowercase words joined by underscores) — `total_score`, not `TotalScore` or `totalScore`. Names are case-sensitive: `age` and `Age` are two different variables.

You can reassign a variable to a completely different type at any time — Python doesn't stop you:
```python
x = 5
x = "now I'm a string"   # perfectly legal, just confusing if overused
```

### Truthiness

Every value in Python is "truthy" or "falsy" when used where a `True`/`False` is expected (you'll see this matter a lot once we hit `if` statements). The falsy values worth memorizing: `False`, `None`, `0`, `0.0`, `""` (empty string), `[]` (empty list), `{}` (empty dict), `set()` (empty set). Everything else is truthy — including, notably, the string `"False"` (a non-empty string is always truthy, regardless of what it says).

> **Where this goes next:** the `type()` function is step one toward [type hints](#21-type-hints), where you'll start writing down a value's expected type up front instead of checking it after the fact.

---

## 4. Operators

**Arithmetic:**
```python
7 + 3    # 10  addition
7 - 3    # 4   subtraction
7 * 3    # 21  multiplication
7 / 3    # 2.333...  division — ALWAYS returns a float, even if it divides evenly
7 // 3   # 2   floor division — rounds DOWN to the nearest whole number, returns an int
7 % 3    # 1   modulo — the remainder after division
7 ** 3   # 343 exponent — 7 to the power of 3
```

**Comparison** (always produce a `bool`):
```python
5 == 5    # True   — equality (note: TWO equals signs; one = is assignment, not comparison)
5 != 3    # True   — not equal
5 > 3     # True
5 < 3     # False
5 >= 5    # True
```

**Logical** (combine `bool` values):
```python
True and False   # False — both sides must be True
True or False    # True  — at least one side must be True
not True         # False — flips it
```

**Assignment shortcuts** (augmented assignment) — these modify a variable using its own current value:
```python
x = 5
x += 1   # same as x = x + 1  -> x is now 6
x -= 2   # x is now 4
x *= 3   # x is now 12
```

> **Where this goes next:** floor division (`//`) behaves surprisingly with negative numbers — covered properly in [Gotchas](#30-gotchas-every-python-beginner-hits) once you've seen enough Python to appreciate why it matters. The comparison and logical operators here are exactly what drives every `if` statement in [section 11](#11-conditionals-if--elif--else).

---

## 5. Getting Input, and f-strings

`input()` pauses your program, waits for the user to type something and press Enter, and returns what they typed — **always as a string**, even if they typed a number:

```python
name = input("What's your name? ")
print("Hello, " + name)
```

To combine text and variables cleanly, use an **f-string** — put `f` right before the opening quote, and anything inside `{}` gets evaluated and inserted:

```python
name = "Alice"
age = 27
print(f"{name} is {age} years old")
# Alice is 27 years old
print(f"Next year: {age + 1}")   # you can put any expression inside {}, not just a variable
# Next year: 28
```

This is almost always nicer than gluing strings together with `+`, which only works between strings and requires you to manually convert numbers with `str(...)` first.

---

## 6. Strings, Part 1: The Basics

A string is a sequence of characters, written in quotes. Strings are **immutable** — once created, a string can never be changed in place; every operation that looks like it modifies a string actually builds a brand-new one. (This becomes important later — see [Gotchas](#30-gotchas-every-python-beginner-hits).)

```python
s = "hello"
len(s)          # 5 — the number of characters
s[0]            # 'h' — indexing: square brackets + a position, starting at 0
s[4]            # 'o' — the last character of a 5-character string is index 4, not 5
s[-1]           # 'o' — negative indices count from the end: -1 is the last character
s.upper()       # 'HELLO'
s.lower()       # 'hello'
s + " world"    # 'hello world' — concatenation
```

**Indices start at 0, not 1** — this trips up every beginner at least once. `s[0]` is the first character.

Trying to access an index that doesn't exist raises an error:
```python
s[10]   # IndexError: string index out of range
```

> **Where this goes next:** real `[a:b]` slicing (grabbing a *range* of characters at once) needs indexing as a foundation — that's [section 14](#14-strings-part-2-slicing-and-more-methods). This section's basics are also exactly what shows up as "String Idioms" in the Concepts Refresher.

---

## 7. Lists

A list holds an ordered, **mutable** (changeable) collection of values, in square brackets:

```python
nums = [3, 1, 4, 1, 5]
fruits = ["apple", "banana", "cherry"]
mixed = [1, "two", 3.0, True]   # a list can hold different types at once
empty = []
```

Indexing and `len()` work exactly like strings:
```python
fruits[0]     # 'apple'
fruits[-1]    # 'cherry'
len(fruits)   # 3
```

Unlike strings, lists are mutable — you can change an element in place:
```python
fruits[0] = "avocado"
print(fruits)   # ['avocado', 'banana', 'cherry']
```

Common operations:
```python
fruits.append("date")       # adds to the end: ['avocado', 'banana', 'cherry', 'date']
fruits.pop()                 # removes and returns the LAST element: 'date'
fruits.pop(0)                  # removes and returns the element AT index 0: 'avocado'
fruits.insert(1, "fig")          # inserts "fig" at index 1
fruits.remove("banana")           # removes the first "banana" it finds, by VALUE not index
3 in [1, 2, 3]                      # True — membership test, works on any index 0..len-1
sorted([3, 1, 2])                     # [1, 2, 3] — returns a NEW sorted list
[1, 2] + [3, 4]                         # [1, 2, 3, 4] — concatenation, like strings
[0] * 5                                   # [0, 0, 0, 0, 0] — repetition
```

### `lst.sort()` vs `sorted(lst)`: sort in place vs a sorted copy

`.sort()` sorts **this** list in place and returns `None`. `sorted(...)` builds a **new** sorted list and leaves the original untouched.

```python
a = [3, 1, 2]
b = sorted(a)    # b = [1, 2, 3], a is still [3, 1, 2]
a.sort()         # a = [1, 2, 3]; the call itself returns None
a = a.sort()     # BUG: a is now None
```

| | `lst.sort()` | `sorted(lst)` |
|---|---|---|
| What it does | sorts **this** list | builds a **new** sorted list |
| Returns | `None` | the new list |
| Original list | changed | unchanged |
| Works on | ==yellow:lists only ?? `.sort()` is a list method. Tuples, strings, sets, dicts and deques don't have it. NumPy arrays have their own `a.sort()`.== | ==green:anything iterable ?? `sorted()` takes a list, tuple, str, set, dict (its keys), deque or generator, and always gives back a list.== (always returns a list) |
| Time / extra space | `O(n log n)` / `O(n)` | `O(n log n)` / `O(n)` |
| `key=` and `reverse=True` | yes | yes |
| Stable (ties keep their order) | yes | yes |
| Use it when | you own the list and don't need the old order | you need the old order too, the input isn't a list, or you want `return sorted(x)` |

Both take the same options:

```python
words = ["banana", "kiwi", "fig"]
words.sort(key=len)                        # words = ['fig', 'kiwi', 'banana']
sorted(words, reverse=True)                # ['kiwi', 'fig', 'banana']
sorted("cab")                              # ['a', 'b', 'c']  <- a list, not a str
"".join(sorted("cab"))                     # 'abc'
```

More on `sorted` and `key=` in [section 15](#15-enumerate-zip-and-sorted).

### `b = a` vs `b = a.copy()`: a second name vs a real copy

`b = a` copies **nothing**. It gives the same list a second name, so a change made through either name shows up in both. `a.copy()` builds a **new** list holding the same items.

```python
a = [1, 2, 3]
b = a            # same object:  b is a  -> True
b.append(4)
print(a)         # [1, 2, 3, 4]  <- a changed too: there is only one list

a = [1, 2, 3]
c = a.copy()     # new object:   c is a  -> False   (same as a[:] or list(a))
c.append(4)
print(a)         # [1, 2, 3]     <- a is untouched
```

| | `b = a` | `b = a.copy()` |
|---|---|---|
| What you get | the **same** list, a second name | a **new** list, same items |
| Time / extra space | `O(1)` / `O(1)` | `O(n)` / `O(n)` |
| `b.append(4)` changes `a`? | ==pink:yes ?? There is only one list object. `a` and `b` are two labels on it, so any change through `b` is a change to `a`.== | ==green:no ?? `b` is a separate list, so appending to it leaves `a` alone.== |
| `b is a` | `True` | `False` |

**The catch: `.copy()` is shallow.** It copies the outer list, but the items inside are shared. With nested lists, a change to an inner list still shows up in both:

```python
grid = [[0, 0], [0, 0]]
g2 = grid.copy()
g2[0][0] = 9
print(grid)      # [[9, 0], [0, 0]]  <- the inner rows are shared

import copy
g3 = copy.deepcopy(grid)        # copies every level: fully independent
g4 = [row[:] for row in grid]   # same result for a 2-D list, and faster
```

The same rule applies when you pass a list to a function: the function gets **the same list**, not a copy. So `lst.append(x)` inside a function changes the caller's list, with no `return` needed.

### `lst.reverse()` vs `lst[::-1]`: reverse in place vs a reversed copy

Both give the same order, but they are not the same operation:

```python
a = [1, 2, 3]
b = a[::-1]      # b = [3, 2, 1], a is still [1, 2, 3]
a.reverse()      # a = [3, 2, 1]; the call itself returns None
a = a.reverse()  # BUG: a is now None
```

| | `lst.reverse()` | `lst[::-1]` | `reversed(lst)` |
|---|---|---|---|
| What it does | flips **this** list | builds a **new** reversed list | lazy iterator, no copy |
| Returns | `None` | the new list | an iterator |
| Time / extra space | `O(n)` / `O(1)` | `O(n)` / `O(n)` | `O(1)` to start / `O(1)` |
| Use it when | you want the list itself changed | you need a reversed copy, or `return lst[::-1]` | looping backwards: `for x in reversed(lst)` |

Which types have a `.reverse()` method? Only ==yellow:`list` and `deque` ?? Both are mutable sequences, so they can flip themselves in place. `str` and `tuple` are immutable and can't change, so they have no `.reverse()`.==. For `str` and `tuple`, use `s[::-1]`. A `dict` has no method, but `reversed(d)` walks the keys in reverse insertion order (Python 3.8+). A `set` has no order to reverse. A NumPy array uses `a[::-1]`, which is a view with no copy.

### The pattern behind all of these

| | Changes the list in place, returns `None` | Leaves it alone, gives you something new |
|---|---|---|
| Sort | `lst.sort()` | `sorted(lst)`, a new **list** |
| Reverse | `lst.reverse()` | `lst[::-1]`, a new **list**<br>`reversed(lst)`, an **iterator** |
| Copy | (not needed) | `lst.copy()`, `lst[:]`, `list(lst)` |
| Add items | `lst.append(x)`, `lst.extend(xs)`, `lst += xs` | `lst + [x]`, `lst + xs` |

The rule: ==pink:a method that changes the object returns `None` ?? Python does this on purpose, so you can't mistake an in-place change for a copy. If you write `x = lst.sort()` or `x = lst.append(1)`, `x` is `None`, and the mistake shows up quickly.==. So never write `lst = lst.sort()`, `lst = lst.reverse()` or `lst = lst.append(x)`. Call the method on its own line, or use the version that returns something new.

> **Where this goes next:** lists are the backbone of nearly every algorithm you'll write. List comprehensions ([section 17](#17-comprehensions-and-generator-expressions)) are a faster way to *build* a list from a loop.

---

## 8. Tuples

A tuple looks like a list but uses parentheses, and is **immutable** — once created, you can't change, add, or remove elements:

```python
point = (3, 4)
point[0]        # 3 — indexing works just like a list
point[0] = 99   # TypeError: 'tuple' object does not support item assignment
```

Why have both? Because immutability buys you something specific: **tuples can be used as dictionary keys or stored in a set, and lists cannot** (you'll see exactly why once dictionaries are introduced in the next section — it's because dict keys must be "hashable," and only immutable things are). Tuples are also the natural fit for "a fixed-size group of values that belong together," like a coordinate pair.

A one-element tuple needs a trailing comma, or Python just treats it as a regular value in parentheses:
```python
not_a_tuple = (5)     # this is just the int 5
a_tuple = (5,)          # this IS a tuple with one element — the comma is what matters, not the parens
```

**Multiple assignment / unpacking** works with both tuples and lists, and is used constantly:
```python
x, y = 3, 4            # x is 3, y is 4 — this is actually unpacking an implicit tuple (3, 4)
a, b = b, a              # the classic swap — the right side builds a tuple BEFORE any assignment happens
```

### How a tuple itself gets hashed

Indexing into a tuple (`t[0]`) is plain positional lookup — same O(1) contiguous-memory trick as a list, nothing to do with hashing. Separately, though, a tuple **as a whole** is hashable (assuming everything inside it is) — `hash(my_tuple)` combines the hashes of all its elements into one single number, which is what lets a tuple be *used as* a dict key or set element:

```python
hash((1, 2))             # one combined int, derived from hash(1) and hash(2) together
d = {(1, 2): "point A"}    # the tuple (1, 2) is being hashed HERE, to act as a dict key
```

This is exactly why tuples are hashable and lists aren't: a list's contents can change after the fact, which would silently change its hash and break a dict/set's ability to ever find it again. A tuple's contents are frozen, so its hash is guaranteed stable for its whole lifetime — the one hard requirement for anything used as a dict key or set element.

**Catch:** a tuple is only hashable if every element inside it is hashable too. `(1, 2)` hashes fine; `(1, [2, 3])` raises `TypeError: unhashable type: 'list'`, because Python can't compute a stable combined hash when one of the ingredients (a list) could silently change underneath it.

---

## 9. Dictionaries

A dictionary (`dict`) stores **key → value** pairs — think of it as a lookup table. Keys must be unique and must be an immutable type (string, number, or tuple); values can be anything.

```python
ages = {"Alice": 27, "Alex": 30}
ages["Alice"]           # 27 — look up by key, not by position
ages["Sam"] = 22         # adds a new key, or overwrites it if "Sam" already existed
"Alice" in ages            # True — checks if a KEY exists (not a value)
del ages["Alex"]            # removes a key (and its value)
ages.get("Nope")              # None — looking up a missing key with [] raises KeyError, but .get() returns None instead
ages.get("Nope", 0)             # 0 — .get() lets you supply a fallback default as the second argument
```

Looping over a dict:
```python
for key in ages:                    # loops over KEYS by default
    print(key, ages[key])
for key, value in ages.items():       # .items() gives you (key, value) pairs directly — almost always nicer
    print(key, value)
```

Since Python 3.7, dictionaries remember the order keys were inserted — but you should still treat a dict as "a lookup table," not "an ordered list," in how you *use* it.

> **Where this goes next:** `.get()` with a default is the manual version of what `collections.defaultdict` automates for you — see [section 23](#23-the-collections-module). Dict comprehensions (`{k: v for ...}`) are covered in [section 17](#17-comprehensions-and-generator-expressions).

---

## 10. Sets

A set holds **unique, unordered** values — no duplicates allowed, and there's no indexing (no concept of "the first element"):

```python
seen = {1, 2, 3}
seen.add(4)           # {1, 2, 3, 4}
seen.add(2)            # no effect — 2 is already there, sets silently ignore duplicate adds
3 in seen                # True — membership checks on a set are extremely fast
seen.remove(1)             # {2, 3, 4}
```

The empty-set gotcha: `{}` is an empty **dict**, not an empty set — Python reserves `{}` for dicts because dicts came first historically. An empty set needs the constructor: `set()`.

```python
empty_dict = {}
empty_set = set()
```

Sets also support math-style set operations:
```python
{1, 2, 3} | {3, 4, 5}   # {1, 2, 3, 4, 5} — union
{1, 2, 3} & {3, 4, 5}   # {3} — intersection
{1, 2, 3} - {3, 4, 5}   # {1, 2} — difference
```

The most common real use of a set in algorithm code: tracking "have I seen this before?" with O(1) membership checks, instead of scanning a whole list every time.

**How hashing works for a set:** a set is essentially a dict with no values — `hash(element)` decides which internal slot each element lands in, exactly the same mechanism as dict keys (collisions resolved the same way too). Conceptually, `{1, 2, 3}` behaves like `{1: None, 2: None, 3: None}`: the "keys" are just the elements themselves. See [section 8](#8-tuples) for how a tuple gets hashed if you want one as a set element, and the complexity cheat sheet's [dict/set entry](#29-time-and-space-complexity-cheat-sheet) for the full O(1)-average / O(n)-worst-case story.

**Mixed types in one set are fine** — a set doesn't require all elements to be the same type, only that every element is **hashable** (roughly: immutable — numbers, strings, tuples, booleans, `None`):
```python
mixed = {1, "two", 3.0, (4, 5)}   # totally legal
```
Gotcha: `True == 1` and `hash(True) == hash(1)` in Python, so mixing `1` and `True` in the same set collapses them into one element (same for `0`/`False`). And mutable types — lists, dicts, other sets — can't go in a set at all: `{1, [2, 3]}` raises `TypeError: unhashable type: 'list'`.

---

## 11. Conditionals: `if` / `elif` / `else`

```python
age = 20
if age < 13:
    print("child")
elif age < 20:
    print("teenager")
else:
    print("adult")
```

Notes that matter:
- The colon `:` at the end of each line is required.
- **Indentation is not a style choice in Python — it's the syntax.** The indented lines below `if` are the block that runs when the condition is true. Mixing tabs and spaces, or inconsistent indentation, causes an `IndentationError`.
- `elif` is Python's "else if" — you can chain as many as you want. `else` (no condition) catches everything else and is optional.
- Conditions use the comparison/logical operators from [section 4](#4-operators), and rely on truthiness from [section 3](#3-variables-and-basic-types) — `if my_list:` is a common, idiomatic way to check "is this list non-empty," instead of `if len(my_list) > 0:`.

---

## 12. Loops: `while` and `for`

**`while`** repeats as long as a condition stays true:
```python
count = 0
while count < 3:
    print(count)
    count += 1
# prints 0, 1, 2
```
If you forget to update the condition's variable, you get an **infinite loop** — the single most common beginner bug with `while`.

**`for`** iterates over a sequence — a string, list, tuple, dict, or anything else "iterable":
```python
for fruit in ["apple", "banana", "cherry"]:
    print(fruit)

for char in "abc":
    print(char)
```

`range()` generates a sequence of numbers, most often used to loop a fixed number of times or to loop by index:
```python
for i in range(5):          # 0, 1, 2, 3, 4 — stop is EXCLUSIVE
    print(i)
for i in range(2, 5):         # 2, 3, 4 — start, stop
    print(i)
for i in range(10, 0, -2):      # 10, 8, 6, 4, 2 — start, stop, step (counting down)
    print(i)
```

`break` exits a loop immediately; `continue` skips straight to the next iteration:
```python
for n in range(10):
    if n == 5:
        break        # stop the loop entirely once n hits 5
    if n % 2 == 0:
        continue       # skip printing even numbers, but keep looping
    print(n)
```

> **Where this goes next:** `for ... in ...` is the exact syntax reused inside comprehensions ([section 17](#17-comprehensions-and-generator-expressions)) — a comprehension is really just a compact `for` loop that builds a collection.

---

## 13. Functions

A function packages up reusable behavior under a name, with optional **parameters** (inputs) and a **return value** (output):

```python
def greet(name):
    return f"Hello, {name}!"

result = greet("Alice")   # calling the function — "Alice" is the ARGUMENT, bound to the PARAMETER `name`
print(result)              # Hello, Alice!
```

- `def` starts a function definition; the colon and indentation work exactly like `if`/`for`.
- `return` sends a value back to the caller and immediately exits the function. A function with no `return` statement implicitly returns `None`.
- Parameters can have **default values**, making them optional when calling:
```python
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

greet("Alice")               # "Hello, Alice!"
greet("Alice", "Hi")            # "Hi, Alice!"
greet("Alice", greeting="Hey")     # "Hey, Alice!" — naming the argument explicitly, order doesn't matter then
```

**Scope**: a variable created *inside* a function only exists inside that function (it's "local") — it disappears once the function returns, and code outside the function can't see it:
```python
def f():
    x = 5   # local to f
    return x

f()
print(x)   # NameError: x is not defined — x only existed inside f
```

> **Where this goes next:** this simple view of scope gets one wrinkle once functions are nested inside other functions — [section 18](#18-scope-closures-and-nonlocal). Functions calling themselves is [section 19](#19-recursion). `lambda` ([section 16](#16-ternary-expressions-and-lambda)) is a shorthand way to write a tiny one-expression function without `def`.

---

## 14. Strings, Part 2: Slicing and More Methods

Now that you know indexing (section 6) and ranges (section 12), **slicing** extends indexing to grab a whole chunk at once: `s[start:stop:step]`. All three are optional, and `stop` is always exclusive (not included).

```python
s = "hello world"
s[0:5]      # 'hello'  — characters at index 0,1,2,3,4
s[6:]        # 'world'  — from index 6 to the end
s[:5]         # 'hello'  — from the start up to (not including) index 5
s[::-1]        # 'dlrow olleh' — step -1 walks backward: the classic "reverse a string" trick
s[::2]          # 'hlowrd'  — every other character
```
Slicing never errors on an out-of-range index (unlike plain `s[10]`) — `s[100:200]` on a short string just returns `""`.

More string methods you'll use constantly:
```python
"  hi  ".strip()        # 'hi' — removes leading/trailing whitespace
"a,b,c".split(",")        # ['a', 'b', 'c'] — string -> list, on a delimiter
"-".join(["a", "b", "c"])    # 'a-b-c' — list -> string, the REVERSE of split, and the right way to build strings in a loop
"hello".replace("l", "L")      # 'heLLo'
"5".isdigit()                    # True — is this string entirely digits?
"abc123".isalnum()                 # True — is this string entirely letters/digits?
ord("a")                             # 97 — character -> its numeric code
chr(97)                                # 'a' — numeric code -> character, the reverse of ord()
```

### `s.split()` vs `s.split(" ")`

They look the same, but they behave differently as soon as there is extra whitespace.

- `s.split(" ")` cuts at **every single space**. Two spaces in a row leave an empty string `''` between them, and a space at either end leaves an `''` at that end.
- `s.split()` with **no argument** treats any run of whitespace (spaces, tabs, newlines, however many) as one separator and ignores whitespace at the ends. It never gives you empty strings.

```python
s = "  to be  or "
s.split(" ")      # ['', '', 'to', 'be', '', 'or', '']
s.split()         # ['to', 'be', 'or']

"a  b".split(" ")   # ['a', '', 'b']
"a\tb\nc".split()   # ['a', 'b', 'c'] — tabs and newlines count as whitespace too
"".split()          # []
"".split(" ")       # ['']
"a,b,,c".split(",") # ['a', 'b', '', 'c'] — with a separator, empty fields are kept
```

| | `s.split()` | `s.split(" ")` |
|---|---|---|
| Splits on | any run of whitespace | exactly one space each time |
| Double spaces | ==green:treated as one ?? Runs of whitespace collapse, so you only get real words.== | ==pink:give `''` ?? Each space is its own cut, so the gap between two spaces becomes an empty string.== |
| Leading/trailing spaces | ignored | give `''` at the ends |
| Tabs, newlines | split on them | left inside the words |
| Use it for | ==green:getting words ?? This is the one you want for "split a sentence into words".== | data where that exact character divides fields, like `","` in CSV |

**Rule of thumb:** to get words, call `split()` with no argument. Pass a separator only when that exact character divides the fields, and then the empty pieces are real (empty) fields you want to keep.

**Why `"".join(pieces)` beats building a string with `+=` in a loop:** both approaches end up creating a new string — immutability (section 6) is never violated either way. The difference is *how much copying happens along the way* before you get there.

```python
# Slow (quadratic):
result = ""
for word in words:
    result += word
# Fast (linear):
result = "".join(words)
```

With `+=`, every single iteration builds a brand-new string: it copies *everything accumulated so far*, plus the new piece, into a fresh string, then throws the old one away. So word 1 gets copied once, but it gets **re-copied** on every iteration after that — by the time you're done, the first few words have been copied over and over. Summed across `n` iterations, that's roughly `1 + 2 + ... + n` units of copying — `O(n²)`, quadratically slower as the list grows.

`"".join(words)` instead: scans all the pieces once to compute the total final length, allocates **one** buffer of exactly that size, then copies each word into it exactly once. Every character gets copied a single time, total — `O(n)`. One new string comes out either way; `.join()` just reaches it without any repeated re-copying.

---

## 15. `enumerate`, `zip`, and `sorted`

**`enumerate`** gives you both the index and the value while looping — avoids the clunky `for i in range(len(x)): x[i]`:
```python
fruits = ["apple", "banana", "cherry"]
for i, fruit in enumerate(fruits):
    print(i, fruit)
# 0 apple
# 1 banana
# 2 cherry
```

**`zip`** walks two (or more) sequences in parallel, pairing them up — stops as soon as the shortest one runs out:
```python
names = ["Alice", "Alex"]
ages = [27, 30]
for name, age in zip(names, ages):
    print(name, age)
# Alice 27
# Alex 30
```

**`sorted`** returns a new sorted list, leaving the original untouched (unlike `.sort()`, which sorts a list in place):
```python
nums = [3, 1, 2]
sorted(nums)          # [1, 2, 3] — nums itself is unchanged
nums.sort()             # nums is NOW [1, 2, 3] — modified in place, returns None

sorted(nums, reverse=True)   # [3, 2, 1]
```

The real power is the `key=` argument — a function that's applied to each element *before* comparing, letting you sort by anything:
```python
words = ["banana", "kiwi", "fig"]
sorted(words, key=len)             # ['fig', 'kiwi', 'banana'] — sorted by LENGTH, not alphabetically
```
You'll almost always pair `key=` with a `lambda` — that's next.

---

## 16. Ternary Expressions and `lambda`

A **ternary expression** is a compact `if`/`else` that produces a *value* instead of running a block of statements:
```python
age = 15
status = "adult" if age >= 18 else "minor"
# equivalent to:
if age >= 18:
    status = "adult"
else:
    status = "minor"
```
Use it for a simple "pick one of two values" — if the logic gets more complex than that, write a real `if`/`else` block instead.

A **`lambda`** is a tiny, unnamed function limited to a single expression — no `def`, no multiple lines, no statements like assignment or loops inside it:
```python
square = lambda x: x * x
square(5)   # 25

# equivalent full function:
def square(x):
    return x * x
```
Lambdas exist mainly to be handed to something else as an argument on the spot — most commonly, as the `key=` for `sorted()`:
```python
people = [("Alex", 30), ("Alice", 27)]
sorted(people, key=lambda person: person[1])   # sort by age (the 2nd element of each tuple)
# [('Alice', 27), ('Alex', 30)]
```

---

## 17. Comprehensions and Generator Expressions

A **list comprehension** is a compact way to build a new list from a loop, combining a `for` loop and (optionally) an `if` filter into one expression:
```python
squares = [x * x for x in range(5)]
# equivalent to:
squares = []
for x in range(5):
    squares.append(x * x)
# [0, 1, 4, 9, 16]

evens = [x for x in range(10) if x % 2 == 0]
# [0, 2, 4, 6, 8] — the `if` filters which elements make it in
```

The same pattern works for dicts and sets:
```python
squares_dict = {x: x * x for x in range(5)}    # {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}
unique_remainders = {x % 3 for x in range(10)}   # {0, 1, 2}
```

A **generator expression** looks almost identical but uses `()` instead of `[]`, and — critically — doesn't build the whole list in memory. It produces values one at a time, lazily, as something asks for the next one:
```python
total = sum(x * x for x in range(1000000))   # no 1,000,000-element list is ever built in memory
```
Rule of thumb: if you're handing the result straight to something like `sum()`, `max()`, `any()`, or `all()` that only needs to look at each value once, use a generator expression (no brackets). If you need the actual list to use repeatedly afterward, use a list comprehension.

---

## 18. Scope, Closures, and `nonlocal`

Section 13 showed that variables inside a function are local to it. Here's the wrinkle: a function can be defined **inside** another function, and the inner function can "see" the outer function's variables — this is called a **closure**.

```python
def make_counter():
    count = 0
    def increment():
        return count + 1   # reading `count` from the OUTER function — this just works
    return increment

counter = make_counter()
print(counter())   # 1
```

Reading an outer variable from inside a nested function works automatically. But **reassigning** one needs the `nonlocal` keyword — without it, Python assumes you're creating a brand-new *local* variable with the same name, not touching the outer one:
```python
def make_counter():
    count = 0
    def increment():
        nonlocal count     # without this line, `count += 1` below would raise an error
        count += 1          # this is REASSIGNMENT, not just reading
        return count
    return increment

counter = make_counter()
print(counter())   # 1
print(counter())   # 2 — count persisted between calls, remembered by the closure
```

Why this matters for algorithms: it's extremely common to write an outer function (the one with the signature you're required to implement) that defines an inner helper function to do the actual recursive work, while the outer function's variable tracks some running answer the helper updates as it goes.

---

## 19. Recursion

A recursive function calls **itself**. Every recursive function needs two parts:
1. A **base case** — a condition where it stops and returns directly, without recursing.
2. A **recursive case** — where it calls itself with an input that's closer to the base case.

```python
def factorial(n):
    if n <= 1:          # base case: factorial(0) and factorial(1) are both 1
        return 1
    return n * factorial(n - 1)   # recursive case: n! = n * (n-1)!

factorial(5)   # 5 * 4 * 3 * 2 * 1 = 120
```

Trace it by hand once to see how it unwinds:
```
factorial(5)
= 5 * factorial(4)
= 5 * (4 * factorial(3))
= 5 * (4 * (3 * factorial(2)))
= 5 * (4 * (3 * (2 * factorial(1))))
= 5 * (4 * (3 * (2 * 1)))
= 120
```

Miss the base case (or never actually reach it) and you get infinite recursion, which Python stops with a `RecursionError` once you hit its default limit of 1000 nested calls.

A classic second example — Fibonacci — also shows why recursion alone can be slow: each call branches into two more calls, so the same sub-problems get recomputed over and over.
```python
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)
```
(The fix for that repeated work — caching results you've already computed — is "memoization," which you'll meet properly in the Concepts Refresher's dynamic-programming examples.)

---

## 20. Classes and Objects

A **class** is a blueprint for creating objects that bundle data and behavior together. An **object** (or "instance") is one concrete thing built from that blueprint.

```python
class Dog:
    def __init__(self, name, age):   # __init__ runs automatically when you create a new Dog
        self.name = name                # stores `name` onto THIS instance
        self.age = age

    def bark(self):
        return f"{self.name} says woof!"

my_dog = Dog("Rex", 3)   # creates a new Dog object; __init__ runs with name="Rex", age=3
print(my_dog.name)          # Rex
print(my_dog.bark())           # Rex says woof!
```

Breaking that down:
- `__init__` is the **constructor** — a special method Python calls automatically when you create a new object with `ClassName(...)`. Methods surrounded by double underscores like this are called "dunder" (double-underscore) methods; `__init__` is by far the most common one.
- `self` refers to "this particular instance" — it's always the first parameter of a method, and Python passes it automatically. `my_dog.bark()` is really shorthand for `Dog.bark(my_dog)`.
- `self.name = name` stores the value as an **attribute** on the instance, so it's still there later when you access `my_dog.name`.

A second class can create instances of the first and link them together — this is exactly how linked lists and trees are built:
```python
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

first = Node(1)
second = Node(2)
first.next = second       # now `first` points to `second`
print(first.next.value)     # 2
```

---

## 21. Type Hints

A type hint is an annotation that documents what type a variable, parameter, or return value is *expected* to be. Python **never enforces** these at runtime — they're purely for humans and tools to read.

```python
def add(a: int, b: int) -> int:
    return a + b
```
Reading this: `a` and `b` are expected to be `int`s, and the function is expected to return an `int`. Nothing stops you from calling `add("x", "y")` — Python will happily try and either succeed or raise its own error, type hints or not.

Collections need a type *inside* square brackets to say what they contain:
```python
def total(nums: list[int]) -> int:
    return sum(nums)
```
`list[int]` (lowercase `list`) works with no import needed, on Python 3.9+. An older, equivalent style uses a capitalized version from the `typing` module, which **does** need an explicit import:
```python
from typing import List

def total(nums: List[int]) -> int:
    return sum(nums)
```
Using `List[int]` without that import raises `NameError: name 'List' is not defined` — a real, easy-to-make mistake, and exactly the one found and fixed in your Solutions.md file.

---

## 22. Modules and Imports

A module is just a `.py` file full of reusable code someone else (or you) wrote. Python ships with a large standard library of built-in modules you can use without installing anything — you just `import` them:

```python
import math
math.sqrt(16)      # 4.0 — using something from the math module via module.name

from math import sqrt
sqrt(16)             # 4.0 — importing ONE specific name directly, so you can skip the "math." prefix

from math import sqrt as square_root   # import with a different local name, if you want
square_root(16)      # 4.0
```

The next several sections cover specific standard-library modules that come up constantly in algorithm code.

---

## 23. The `collections` Module

Three tools from `collections` solve "I need a specialized list/dict" problems that come up constantly.

**`deque`** — a double-ended queue: adding/removing from *either* end is fast (O(1)), unlike a plain list where removing from the front is slow (O(n)):
```python
from collections import deque
dq = deque([1, 2, 3])
dq.append(4)        # [1, 2, 3, 4] — add to the right
dq.appendleft(0)      # [0, 1, 2, 3, 4] — add to the left
dq.pop()               # removes & returns 4, from the right
dq.popleft()             # removes & returns 0, from the left
```
This makes `deque` the standard choice for a queue (first-in-first-out), which is exactly what breadth-first search needs.

**`defaultdict`** — a dict that auto-creates a value for any missing key, instead of raising `KeyError`:
```python
from collections import defaultdict
counts = defaultdict(int)       # missing key -> starts at int(), which is 0
counts["a"] += 1                  # works even though "a" was never set before
counts["a"] += 1
print(counts)                       # {'a': 2}

groups = defaultdict(list)            # missing key -> starts at list(), which is []
groups["fruit"].append("apple")         # works immediately, no need to check "does this key exist yet"
```

**`Counter`** — built specifically for counting things, in one line:
```python
from collections import Counter
count = Counter(["a", "b", "a", "c", "a"])
print(count)                 # Counter({'a': 3, 'b': 1, 'c': 1})
count.most_common(1)            # [('a', 3)] — the most frequent item(s)
```

---

## 24. The `heapq` Module

A **heap** is a data structure that keeps track of the smallest (or largest) item efficiently, even as you keep adding and removing things. Python's `heapq` module turns a regular list into a **min-heap** — the smallest item is always accessible at index `0`.

```python
import heapq
heap = []
heapq.heappush(heap, 5)
heapq.heappush(heap, 1)
heapq.heappush(heap, 3)
heapq.heappop(heap)       # 1 — always removes and returns the current smallest
heapq.heappop(heap)         # 3
```

There's no built-in max-heap. The standard trick: push the **negative** of each value, so the smallest negative number corresponds to the largest real number — negate again when you pop it back out:
```python
nums = [5, 1, 3]
max_heap = [-n for n in nums]
heapq.heapify(max_heap)    # turns an existing list into a valid heap, in place
biggest = -heapq.heappop(max_heap)   # 5
```

Why bother with a heap instead of just calling `max()`/`min()` on a list every time? Because `max()`/`min()` scan the whole list every single call (slow if you do it repeatedly), while a heap keeps the smallest item instantly accessible and only does a small amount of work to maintain that as things change.

---

## 25. The `bisect` Module

If a list is already sorted, `bisect` finds where a value belongs (or would belong) using binary search — much faster than scanning the whole list.

```python
import bisect
nums = [1, 3, 3, 5, 7]
bisect.bisect_left(nums, 3)     # 1 — the LEFTMOST position where 3 could go
bisect.bisect_right(nums, 3)      # 3 — the RIGHTMOST position where 3 could go (past the existing 3s)
bisect.insort(nums, 4)              # inserts 4 into nums, keeping it sorted: [1, 3, 3, 4, 5, 7]
```
Use this whenever you have a sorted sequence and need to find "where does X fit" without writing your own binary-search loop.

---

## 26. Numbers in Binary and Bit Operators

Every integer is stored, under the hood, as a sequence of bits (1s and 0s). `5` in binary is `101`. Bit operators work directly on those bits:

```python
5 & 3    # AND: 101 & 011 = 001 = 1  — a bit is 1 only if BOTH inputs have a 1 there
5 | 3    # OR:  101 | 011 = 111 = 7  — a bit is 1 if EITHER input has a 1 there
5 ^ 3    # XOR: 101 ^ 011 = 110 = 6  — a bit is 1 if the inputs DIFFER there
~5       # NOT: flips every bit — equals -6 in Python (see note below)
5 << 1   # left shift: 101 -> 1010 = 10 — shifting left multiplies by 2 per shift
5 >> 1   # right shift: 101 -> 10 = 2   — shifting right divides by 2 (rounding down) per shift
```

A useful property of XOR: `x ^ x == 0` (anything XOR'd with itself cancels to zero), and `x ^ 0 == x` (XOR with zero changes nothing). This is the whole trick behind the classic "find the one number that appears once while everything else appears twice" problem — XOR every number together, and every pair cancels out, leaving only the lone number.

```python
nums = [4, 1, 2, 1, 2]
result = 0
for n in nums:
    result ^= n
print(result)   # 4
```

**Note on `~`:** in most other languages, integers have a fixed size (commonly 32 bits), so `~` wraps around in a specific, bounded way. Python integers have no fixed size at all — they grow as large as needed — so `~x` in Python always equals `-x - 1`. If you're solving a problem that explicitly simulates 32-bit integer behavior, you'll see solutions apply a mask like `& 0xFFFFFFFF` to force that wraparound manually, because Python itself won't do it for you.

---

## 27. The `math` Module

A few functions you'll reach for constantly:
```python
import math
math.sqrt(16)       # 4.0
math.ceil(4.3)         # 5 — round UP
math.floor(4.7)          # 4 — round DOWN
math.gcd(12, 18)           # 6 — greatest common divisor
```

And one pattern that isn't from `math` at all but is used just as often — `float('inf')` and `float('-inf')` represent infinity, and are the standard "starting point" when you want to track a running minimum or maximum:
```python
best = float('-inf')
for n in [3, 7, 2, 9, 4]:
    if n > best:
        best = n
print(best)   # 9 — starting at -infinity guarantees the very first real comparison wins
```

---

## 28. NumPy Basics

`numpy` is not part of the standard library — it's a third-party package, but it's installed by default on essentially every coding-interview platform (LeetCode, HackerRank, CoderPad, etc.) alongside the standard `math` module, because numeric/array-heavy interview questions lean on it so often. Import convention — everyone writes it this exact way:

```python
import numpy as np
```

### Why NumPy exists: the problem with Python lists for numeric work

A Python `list` can hold anything, and that flexibility costs memory and speed: each element is a separate Python object (with its own type info, reference count, etc.) sitting behind a pointer, so operating on a list means looping in Python, object by object. A NumPy `array` stores elements of **one single type** packed directly in memory, side by side — like a C array — so NumPy can run operations in fast, compiled C loops instead of the Python interpreter looping element-by-element. This is the whole reason NumPy is fast: less flexibility, in exchange for far less overhead per element.

```python
import numpy as np

arr = np.array([1, 2, 3, 4, 5])
print(arr)            # [1 2 3 4 5]
print(type(arr))       # <class 'numpy.ndarray'> — "n-dimensional array"
print(arr.dtype)         # int64 (or similar) — EVERY element shares this one type
print(arr.shape)          # (5,) — a tuple describing the array's dimensions
```

### Creating arrays

```python
np.array([1, 2, 3])            # from a list
np.array([[1, 2], [3, 4]])       # a 2D array (a "matrix"), from a list of lists
np.zeros(5)                        # array([0., 0., 0., 0., 0.]) — 5 zeros (floats by default)
np.ones((2, 3))                      # a 2x3 array of all 1.0
np.arange(5)                           # array([0, 1, 2, 3, 4]) — like range(), but gives an array
np.arange(2, 10, 2)                      # array([2, 4, 6, 8]) — start, stop (exclusive), step
np.full(5, 7)                              # array([7, 7, 7, 7, 7])
```

### Indexing and slicing — looks like a list, but more powerful

Basic indexing/slicing works exactly like a list (section 7):
```python
arr = np.array([10, 20, 30, 40, 50])
arr[0]        # 10
arr[-1]        # 50
arr[1:3]        # array([20, 30])
```

2D indexing uses one set of brackets with a comma, instead of `list[i][j]`:
```python
grid = np.array([[1, 2, 3], [4, 5, 6]])
grid[0, 1]       # 2 — row 0, column 1
grid[1]            # array([4, 5, 6]) — the whole second row
grid[:, 0]           # array([1, 4]) — every row, column 0 only (the first "column")
```

**Boolean masking** — indexing with a condition instead of a position, extremely common in interview solutions:
```python
arr = np.array([1, 2, 3, 4, 5, 6])
mask = arr > 3            # array([False, False, False, True, True, True])
arr[mask]                   # array([4, 5, 6]) — only the elements where the mask is True
arr[arr % 2 == 0]             # array([2, 4, 6]) — can skip the intermediate variable entirely
```

### Vectorized operations — the actual point of NumPy

A "vectorized" operation applies to every element at once, with no explicit Python loop:
```python
arr = np.array([1, 2, 3, 4])
arr + 10            # array([11, 12, 13, 14]) — adds 10 to every element
arr * 2               # array([2, 4, 6, 8])
arr ** 2                # array([1, 4, 9, 16])

a = np.array([1, 2, 3])
b = np.array([10, 20, 30])
a + b                      # array([11, 22, 33]) — element-wise addition, NOT concatenation like a list's `+`
```
Compare that last line to plain lists: `[1, 2, 3] + [10, 20, 30]` gives `[1, 2, 3, 10, 20, 30]` (concatenation — section 7). NumPy's `+` on arrays means something completely different — element-wise math — which is the single most common point of confusion moving from lists to NumPy.

**Vectorized math is a NumPy-only feature — lists, tuples, and sets don't have it.** Those built-in types never redefine `+`/`*`/etc. to mean "element-wise" — they keep their ordinary meanings (concatenation for list/tuple, repetition for `*`, and for `set`, `+` isn't even defined at all):
```python
[1, 2, 3] + [10, 20, 30]      # [1, 2, 3, 10, 20, 30]  -- concatenation, NOT element-wise add
(1, 2, 3) + (10, 20, 30)        # same story, concatenation
{1, 2, 3} + {10, 20, 30}          # TypeError -- '+' isn't defined for set at all
```
To get real element-wise math on data that starts as a list, you have to convert it to a NumPy array first — `np.array(my_list) + np.array(other_list)`. There's no shortcut that works directly on a plain list/tuple/set.

### Aggregate functions

```python
arr = np.array([3, 1, 4, 1, 5, 9])
arr.sum()        # 23
arr.mean()        # 3.833...
arr.max()          # 9
arr.min()           # 1
arr.std()            # standard deviation
np.sort(arr)           # array([1, 1, 3, 4, 5, 9]) — like sorted(), returns a new array
arr.argmax()             # 5 — the INDEX of the max value, not the value itself
```

On a 2D array, pass `axis=` to aggregate along rows or columns instead of the whole thing:
```python
grid = np.array([[1, 2, 3], [4, 5, 6]])
grid.sum()            # 21 — everything
grid.sum(axis=0)        # array([5, 7, 9]) — sum DOWN each column (collapsing rows)
grid.sum(axis=1)          # array([6, 15]) — sum ACROSS each row (collapsing columns)
```
The `axis=` rule that trips everyone up at first: `axis=0` collapses rows (giving you one result per column), `axis=1` collapses columns (giving you one result per row) — it names the axis being *eliminated*, not the one being kept.

### Reshaping

```python
arr = np.arange(6)          # array([0, 1, 2, 3, 4, 5])
arr.reshape(2, 3)              # array([[0, 1, 2], [3, 4, 5]]) — same 6 elements, viewed as 2 rows x 3 cols
arr.reshape(3, 2)                # array([[0, 1], [2, 3], [4, 5]])
grid.flatten()                     # back to a flat 1D array from any shape
```
`reshape` requires the total element count to match (2x3 = 6 = the original length) — `arr.reshape(2, 4)` on a 6-element array raises an error.

### Converting back to a plain Python list

```python
arr = np.array([1, 2, 3])
arr.tolist()     # [1, 2, 3] — a real Python list, not a NumPy array
```
Interview functions are usually required to `return` a plain `list` (or `int`/`float`), not an `ndarray` — forgetting `.tolist()` at the end is a common, easy mistake when you've done the actual computation in NumPy.

> **When to actually reach for NumPy in an interview:** almost all NeetCode-style problems (arrays, strings, trees, graphs) are solved with plain Python lists/dicts/sets — NumPy rarely helps there, and some interview platforms disable it specifically to force you to demonstrate manual algorithm skills (writing your own loop, your own binary search) rather than delegating to a library. NumPy earns its place when a problem is **explicitly numeric/matrix-shaped** — image/grid processing, matrix multiplication, statistics over a dataset, vectorized math across large arrays — where looping in plain Python would be both slower and more verbose. If a prompt doesn't clearly call for array math, default to the plain-Python structures from sections 7–10; reach for `numpy` when the problem itself is fundamentally about numerical arrays.

---

## 29. Time and Space Complexity Cheat Sheet

"Time complexity" = roughly how the number of operations grows as the input (`n` items) grows. "Space complexity" = roughly how much extra memory an operation or structure needs beyond the input itself. Both are usually expressed in **Big-O notation** — `O(1)` (constant, doesn't grow with `n`), `O(log n)` (grows very slowly), `O(n)` (grows linearly), `O(n log n)`, `O(n²)` (grows quadratically — gets painful fast). This section collects the complexity of everything covered so far in one place, and explains *why* each one is what it is — the "why" is what actually transfers to new problems, not the number itself.

### Strings (section 6, 14)

| Operation | Time | Why |
|---|---|---|
| `s[i]` (index) | O(1) | strings are stored as one contiguous block in memory; an index is just "jump to this offset" |
| `len(s)` | O(1) | Python stores the length as a field on the string object — it doesn't recount characters |
| `s[a:b]` (slice) | O(k), k = slice length | has to copy k characters into a new string |
| `s + other` | O(n), n = combined length | must allocate a new string and copy both into it (strings are immutable — section 6) |
| `x in s` | O(n) | no shortcut — may have to scan the whole string to rule out a match |
| `s.upper()`, `.lower()`, `.strip()`, `.replace()` | O(n) | each builds and returns a whole new string |
| `"sep".join(pieces)` | O(n), n = total characters across all pieces | one pass to size the buffer, one pass to copy — see [section 14](#14-strings-part-2-slicing-and-more-methods) for the full breakdown vs. `+=` |
| `s1 += s2` in a loop, n times | O(n²) total | each `+=` re-copies everything accumulated so far — this is the trap `.join()` avoids |

**Space:** O(n) to store a string of n characters; every "modifying" operation above allocates a brand-new O(n)-ish block rather than reusing the old one.

### Lists (section 7)

| Operation | Time | Why |
|---|---|---|
| `lst[i]` (index/assign) | O(1) | same reason as strings — contiguous memory, direct offset jump |
| `lst.append(x)` | O(1) amortized | Python over-allocates extra capacity so most appends just drop into already-reserved space; occasionally it has to grow the underlying array and copy everything (O(n)), but spread across many appends that averages out to O(1) each — "amortized" means "on average, over many calls" |
| `lst.pop()` (from the end) | O(1) | nothing has to shift |
| `lst.pop(0)` / `lst.insert(0, x)` | O(n) | removing/inserting at the front means every remaining element has to shift one slot over, to keep the list contiguous |
| `lst.remove(value)` | O(n) | has to scan to *find* the value first (O(n)), then shift everything after it (O(n)) |
| `x in lst` | O(n) | linear scan, no shortcuts — this is the single biggest reason to reach for a `set` instead when you'll do this a lot |
| `lst.sort()` / `sorted(lst)` | O(n log n) | Python's sort (Timsort) is comparison-based; no comparison-based sort can beat O(n log n) in the worst case |
| `lst[a:b]` (slice) | O(k) | copies k elements into a new list |
| `len(lst)` | O(1) | stored as a field, like strings |

**Space:** O(n), plus some slack from over-allocation (that's what makes `.append()` amortized O(1)).

### Tuples (section 8)

Same O(1) indexing and O(n) concatenation/slicing as lists — the *access* patterns are identical, since both are contiguous sequences under the hood. The difference is entirely about what you *can't* do:

| Operation | Time | Why |
|---|---|---|
| `t[i]` | O(1) | same as list |
| `t1 + t2` | O(n) | same as list — immutable, so it must build a new tuple |
| `.append()` / `.remove()` / item assignment | — doesn't exist | immutability means there's no in-place mutation API at all |

**Space:** O(n), and slightly *less* overhead per element than a list, because a tuple never over-allocates spare capacity (it can't grow, so there's nothing to reserve room for).

### Dictionaries (section 9) and Sets (section 10)

Both are **hash tables** under the hood — this is the single most important fact for both structures' performance:

| Operation | Time (average) | Time (worst case) | Why |
|---|---|---|---|
| `d[key]` get/set, `d.get()` | O(1) | O(n) | the key's hash value is used to jump almost directly to its storage slot, instead of searching; worst case only happens with pathological hash collisions, which is rare enough to ignore in practice |
| `key in d`, `x in a_set` | O(1) | O(n) | same mechanism — this is *the* reason to use a dict/set instead of a list for "have I seen this?" checks |
| `del d[key]`, `s.remove(x)` | O(1) | O(n) | same |
| `set1 \| set2` (union), `&` (intersection), `-` (difference) | O(len(set1) + len(set2)) | — | has to visit every element of both sets once |
| iterating (`for k in d`, `for x in s`) | O(n) | — | no way to visit n items in less than O(n) |

**Space:** O(n), but with noticeably more per-element overhead than a list — a hash table needs extra empty slots (to keep collisions rare) and stores the hash alongside each entry.

**A key's hash is a property of the key itself, not of the dict/set it's in.** `hash("apple")` returns the exact same number every time, in any dict, any set, or no container at all — hashing is a method on the key object (`__hash__`), and a dict/set merely *calls* it; it never defines or influences the hash itself. So the same key used in two completely different dicts always hashes identically.

What *can* differ between two dicts, even for the same key, is which physical slot it ends up in — because slot = `hash(key) % table_size`, and `table_size` is internal to each dict (it grows as a dict fills up past ~2/3 full). If two dicts happen to have the same current table size, a shared key computes to the same target slot in both — pure arithmetic, same inputs. But whether it actually *settles* there depends on collision history too: if some other key already landed on that slot first, open addressing probes to a different nearby slot instead. Two dicts built from different keys, even with the same final entry count, usually have different collision patterns (and sometimes different table sizes, since resizing tracks peak fill, not just the current count) — so "same key, same hash" doesn't guarantee "same key, same slot" across two different dicts.

### `collections.deque` (section 23)

| Operation | Time | Why |
|---|---|---|
| `append()` / `appendleft()` | O(1) | implemented as a doubly-linked list of fixed-size blocks — both ends are always immediately reachable, nothing shifts |
| `pop()` / `popleft()` | O(1) | same reason — this is the whole point of `deque` over a plain list |
| `dq[i]` (index into the middle) | O(n) | has to walk the chain of blocks to get there — unlike a list, a deque has no single contiguous array to jump into |

**Space:** O(n), with somewhat more per-element overhead than a list (the linked-block structure).

### `defaultdict`, `Counter` (section 23)

Both are dict subclasses — same O(1) average get/set/`in`/delete as a plain dict. `Counter.most_common(k)` is O(n log n) (it sorts), or O(n log k) when k is small, since Python uses a heap internally for that case.

### `heapq` (section 24)

| Operation | Time | Why |
|---|---|---|
| `heappush()` | O(log n) | after inserting, the new element may have to "bubble up" to restore heap order, and a heap's height is log n |
| `heappop()` | O(log n) | removing the root leaves a gap that must be refilled and "bubbled down" — same log n height argument |
| `heap[0]` (peek the smallest) | O(1) | the smallest element is *always* at index 0 by the heap's own invariant — no search needed |
| `heapq.heapify(lst)` | O(n) | surprisingly not O(n log n) — turning an *already-built* list into valid heap order is cheaper than inserting n elements one at a time, because most of the work happens near the bottom of the tree where there's less to bubble |

**Space:** O(n) — a heap is just a regular list underneath; no extra structure.

### `bisect` (section 25)

| Operation | Time | Why |
|---|---|---|
| `bisect_left()` / `bisect_right()` | O(log n) | binary search — halves the search space each step |
| `bisect.insort()` | O(n) | **the search is O(log n), but the actual insertion into a list is O(n)** — same reason as `list.insert()` above: everything after the insertion point has to shift over. Finding the spot fast doesn't make inserting into it fast. |

### Why one structure beats another — the comparisons that actually come up

**List vs. Tuple** — use a tuple when the data shouldn't change (a coordinate pair, a fixed record) or needs to be a dict key / set element (section 8 — only immutable things are hashable). Use a list when you need to grow, shrink, or reassign elements. Performance-wise they're nearly identical for reading; the real difference is the mutability API, not speed.

**List vs. Set, for membership testing** — this is the one that shows up in nearly every interview problem. `x in list` is O(n) (scan everything); `x in set` is O(1) (hash lookup). Any solution that does `if x in collection` inside a loop should almost always use a set (or dict) for `collection`, not a list — that single swap is often the difference between an O(n²) brute-force solution and an O(n) one. The trade-off: a set has no order and no duplicates, so you lose those properties if you need them.

**List vs. `deque`, for queue-like use** — `lst.pop(0)` is O(n) (shifts everything left); `dq.popleft()` is O(1). Any time you're using a list as a queue (adding at one end, removing from the other — the exact shape of breadth-first search), switch to `deque`. The trade-off: a list gives O(1) random indexing (`lst[500]`); a deque's O(n) random indexing means it's a poor choice if you need to jump into the middle often.

**Dict vs. list-of-tuples/list-of-pairs, for lookup** — scanning a `[(key, value), ...]` list for a matching key is O(n) per lookup; a dict is O(1). If you ever write a loop that searches a list of pairs for a matching first element, that's almost always a sign the data should be a dict instead.

**Heap vs. sorted list, for "repeatedly grab the smallest"** — a heap does O(log n) per insert *and* O(log n) per extract-min, so n insertions + n extractions costs O(n log n) total. Keeping a list fully sorted at all times costs O(n) per insert (via `bisect.insort` — the shifting problem above), so the same n insertions + n extractions costs O(n²) total. The heap wins specifically because it only maintains a *partial* order (parent ≤ children) instead of a *total* order (everything fully sorted) — it does less work per operation by promising less about the overall structure. The sorted list only wins if you need the full sorted order itself for something else, not just repeated access to the extremes.

**`+=` loop vs. `.join()`, for building a string from pieces** — covered in full in [section 14](#14-strings-part-2-slicing-and-more-methods): O(n²) vs. O(n), because immutable strings force every `+=` to re-copy everything accumulated so far, while `.join()` sizes and fills one buffer exactly once.

> **The one-sentence version to internalize:** nearly every "why is X faster than Y" answer in this whole table traces back to one of two causes — *contiguous array with shifting* (lists/strings/tuples: O(1) to read, O(n) to insert/delete anywhere but the end) vs. *hashing* (dicts/sets: O(1) almost everywhere, at the cost of order and extra memory). Recognizing which category a data structure falls into tells you its performance profile without memorizing a table.

---

## 30. Gotchas Every Python Beginner Hits

Four specific bugs, each one caused by a real Python behavior rather than bad luck:

**1. `[[0] * 3] * 2` doesn't do what it looks like.** `[x] * n` repeats the same *reference* n times, not n independent copies. For a plain number that's harmless, but `[0] * 3` is itself a list — so you end up with the same inner list referenced twice:
```python
grid = [[0] * 3] * 2
grid[0][0] = 9
print(grid)   # [[9, 0, 0], [9, 0, 0]]  <- changed BOTH rows! They were the same list all along.

# Correct way — build a fresh list on every iteration of the loop:
grid = [[0] * 3 for _ in range(2)]
grid[0][0] = 9
print(grid)   # [[9, 0, 0], [0, 0, 0]]  <- only row 0 changed, as intended
```

**2. Mutable default arguments are a trap.** A default value is created **once**, when the function is defined — not fresh on every call:
```python
def add_item(item, basket=[]):
    basket.append(item)
    return basket

print(add_item("apple"))    # ['apple']
print(add_item("banana"))     # ['apple', 'banana']  <- surprise! Same list as before, not a fresh one.

# Fix: default to None, build the real default INSIDE the function body
def add_item(item, basket=None):
    if basket is None:
        basket = []
    basket.append(item)
    return basket
```

**3. Floor division rounds toward negative infinity, not toward zero.** `7 // 2` is `3` (no surprise), but `-7 // 2` is `-4`, not `-3`. If you want "truncate toward zero" instead (`-3`), you need `int(-7 / 2)`, not `//`.

**4. Assigning a list doesn't copy it.** `b = a` makes `b` point at the *same* list as `a` — they're two names for one object. Modifying one modifies the other, because there's only one list.
```python
a = [1, 2, 3]
b = a           # b is NOT a copy — it's the same list, with a second name
b.append(4)
print(a)         # [1, 2, 3, 4]  <- a changed too!

# To actually copy:
b = a.copy()       # or b = a[:], or b = list(a)
```
This is exactly why recursive/backtracking code that builds up one shared list and appends *copies* of it to a results list (`results.append(current.copy())`) needs that `.copy()` — without it, every entry in `results` would secretly point at the same, constantly-changing list.

---

## 31. Where To Go From Here

If every section above made sense, you have the full prerequisite toolkit for the Concepts Refresher. Go to **[Python Concepts Refresher.md](Python%20Concepts%20Refresher.md)** next — every concept there (sorting with `key=`, closures inside tree recursion, `defaultdict` for graphs, `heapq` for top-k problems, bit tricks, the exact same gotchas revisited) will now be recognizable instead of overwhelming, because you've already met each piece here in isolation, with no algorithm complexity layered on top.

From there, the real target is **[NeetCode 250 Solutions.md](NeetCode%20250%20Solutions.md)** — try writing a solution yourself before reading the given one. Start with the Easy problems in "Arrays & Hashing": that section leans almost entirely on what you just learned in sections 3, 7, 9, 10, and 17 of this file.

---

## 32. The Big Summary Table: Every Operation on Every Data Type

Everything from sections 6–10, 23, 24 and 28 on one page: how to do each everyday operation on each built-in data type (plus `deque`, NumPy arrays and `heapq`), and what it costs. Read the first table across a row to compare types; read the per-type tables below it for **space** cost and the gotchas.

**Mutability:** ✏️ **mutable** types change in place (`append`, `x[i] = v`, `add`). 🔒 **Immutable** types never change: every "change" builds a new object, which is why they can be dict keys and set members.

**Colour key: complexity** (solid round badges)

- `O(1)` constant: the same cost for 10 items or 10 million.
- `O(1)*` amortized constant: almost always `O(1)`, with an occasional `O(n)` resize that averages out.
- `O(log n)` logarithmic: halves the problem each step (binary search, heaps).
- `O(n)` linear: touches every item once. `O(k)` is linear in just the part you touch (a slice of length k, k items added). `O(n+m)` is linear in both inputs.
- `O(n log n)` sorting territory.
- `O(n²)` quadratic: the trap you are usually being tested on.

Every table is split into the same groups of actions: 🧠 about the type, 🆕 create, ➕ add, ➖ remove, 🔍 read and search, ✏️ update and reorder, and 📦 whole collection. To compare all the ways to remove something, jump to the ➖ block.

In the per-type tables, **each row takes the colour of its time complexity**, so you can spot the slow operations from across the room.

**Colour key: highlights** (underlined marker on the text, never a round badge) Click or tap any highlight to see why.

- ==pink:Pink: a gotcha or trap ?? Code that looks right but does something else. These are the bugs interviewers love to probe.== that bites people in interviews.
- ==yellow:Yellow: a must-remember fact. ?? A core fact that most of the other costs follow from. Worth memorising.==
- ==green:Green: the right tool, or the fix for a trap. ?? The idiomatic way to do it, usually the fix for a pink gotcha nearby.==
- ==orange:Orange: this raises an exception. ?? The operation raises an exception instead of returning a value. Know which one, so you can guard it or catch it.==
- ==blue:Blue: version-specific or NumPy-specific behaviour. ?? Behaviour that depends on the Python version, or where NumPy differs from plain Python.==
- ==purple:Purple: an interview favourite pattern. ?? A pattern that comes up again and again in interview problems.==
- ==off:Grey: doesn't exist for this type. ?? The operation isn't available for this type. The cell usually says what to do instead.==

Letters: **n** = items in the container, **k** = items added, removed or touched, **m** = items in the *other* container. Every dict and set `O(1)` is the **average** case: with pathological hash collisions it degrades to `O(n)`, which you can ignore in practice (section 29).

### At a glance: the same operation across every type

Each cell starts with the cost, then lists each way of doing it on its own line. A label such as *literal:* or *from any iterable:* says when to use which. A line starting with *or* is just another way of writing the same thing.

The first row shows what each object actually looks like in memory in CPython, the standard Python. Most of the costs below follow straight from it. Every object starts with the same 16-byte header: a reference count and a pointer to its type. A Python `int` is a full object of its own (28 bytes for small values), so a list of a million ints holds 8 MB of pointers plus about 28 MB of int objects. A NumPy `int64` array holds the same million numbers in 8 MB.

| Operation | `list` | `tuple` | `str` | `dict` | `set` | `deque` | NumPy `ndarray` |
|---|---|---|---|---|---|---|---|
| 🧠 **About the type** | | | | | | | |
| **How CPython stores it** (64-bit) | **Object:** header, `ob_size` (the length), `allocated` (the capacity), pointer to an item array<br>**Item array:** a separate block of 8-byte pointers, one per item. The items live elsewhere as their own objects.<br>==yellow:`len` reads `ob_size`; `lst[i]` is "start + 8 × i" ?? The length is a stored field, so `len()` never counts. The pointers sit side by side, so the address of item i is simple arithmetic: no walking. That's why both are `O(1)`.==<br>Spare slots (about 1/8 extra) make `append` `O(1)*` | **One block:** header, `ob_size` (the length), then the item pointers stored inline<br>No capacity field and no spare slots, because it can never grow<br>==yellow:`len` reads `ob_size`; `t[i]` is "start + 8 × i" ?? Same as a list: the length is a stored field and the item pointers sit side by side, so `len(t)` and `t[i]` are `O(1)` arithmetic.== | **One block:** header, `length`, cached `hash` (−1 until first used), flags, then the characters inline<br>==yellow:Each character takes 1, 2 or 4 bytes, chosen by the widest character in the string (PEP 393). ?? `"abc"` uses 1 byte per character. Add one `é` and it is still 1 byte (Latin-1). Add one emoji and EVERY character takes 4 bytes. Because all characters in one string have the same width, `s[i]` is `O(1)`.== Fixed width makes `s[i]` `O(1)`<br>`len` reads `length`; `hash(s)` is computed once, then cached | **Object:** header, `ma_used` (the count), pointer to a keys table<br>**Keys table:** a sparse **index** array (slots, about 1/3 empty) pointing into a dense **entries** array of (hash, key pointer, value pointer) in insertion order<br>==yellow:the dense entries array is why dicts keep insertion order ?? New items are appended to the end of the entries array. Iterating walks that array front to back, so you get insertion order. The sparse index only stores positions into it, which keeps the memory overhead small. Guaranteed since Python 3.7.==<br>Grows when 2/3 full; a delete leaves a dummy marker | **Object:** header, `used` (the count), `fill`, `mask`, pointer to a table<br>**Table:** one sparse array of (hash, key pointer) slots, no separate entries array<br>==yellow:no dense array, so no order ?? A set stores items directly in hash slots, scattered by their hash. Iteration walks the slots, so the order depends on the hashes and the table size, not on when you added items.==<br>Grows when 3/5 full; small sets use a built-in 8-slot table | **Object:** header, `len`, `maxlen`, pointers to the leftmost and rightmost block plus an index into each<br>**Blocks:** a doubly linked chain, each holding 64 item pointers<br>==yellow:both ends are always one step away, so `O(1)`; the middle needs a walk ?? The deque keeps pointers to its first and last block. Reaching the middle means hopping block by block (64 items each), so `dq[i]` in the middle is `O(n)`.== | **Object:** header, `dtype` (item type and size), `shape`, `strides` (bytes to step in each dimension), flags, `base`, data pointer<br>**Data:** ONE contiguous buffer of raw values, no Python object per item<br>==yellow:a view is a new header pointing into the same buffer with other shape, strides and offset ?? `a[::2]` doesn't copy anything. It makes a new array header with the same data pointer and a stride of 2 items, which is why slicing is `O(1)` and why writes through the view change the original.== |
| **Mutable?** | ✏️ **Mutable** | 🔒 **Immutable** (but a list inside it can still change) | 🔒 **Immutable** | ✏️ **Mutable** (keys must be immutable) | ✏️ **Mutable** (items must be immutable; `frozenset` is the immutable twin) | ✏️ **Mutable** | ✏️ **Mutable** values, fixed size and dtype |
| **Keeps order?** | yes | yes | yes | ==blue:yes, insertion order (3.7+) ?? Since Python 3.7, dicts are guaranteed to iterate in the order keys were first inserted. Updating an existing key keeps its position; deleting and re-adding moves it to the end.== | ==pink:no ?? Sets have no order. `for x in {3, 1, 2}` may print in any order, and the order can change as the set grows. If you need order, sort it or use a dict.== | yes | yes |
| **Index by position?** | yes | yes | yes | ==off:no: `d[0]` means the key 0 ?? Dicts have no positions. `d[0]` looks up the KEY `0` (and raises `KeyError` if there isn't one). To get the first inserted key, use `next(iter(d))`.== | ==off:no ?? Sets have no positions, so there's no `st[0]`. Use `x in st` to test membership, or `next(iter(st))` for some item.== | yes, but only the ends are fast | yes, also 2-D: `a[r, c]` |
| **Duplicates?** | yes | yes | yes | keys: no<br>values: yes | ==yellow:no ?? A set keeps only one copy of each value. `set([1, 1, 2])` is `{1, 2}`, which makes it the go-to tool for removing duplicates.== | yes | yes |
| **Hashable (dict key / set item)?** | ==orange:no ?? Mutable containers can't be hashed: if their contents changed, their hash would change and a dict or set could no longer find them. `hash([1])` raises `TypeError: unhashable type`.== | ==green:yes, if every item is ?? `(1, "a")` is hashable, so it can be a dict key: great for grid coordinates like `seen.add((r, c))`. `(1, [2])` is not, because the list inside it could change.== | yes | ==orange:no ?? Mutable containers can't be hashed: if their contents changed, their hash would change and a dict or set could no longer find them. `hash([1])` raises `TypeError: unhashable type`.== | ==orange:no ?? Mutable containers can't be hashed: if their contents changed, their hash would change and a dict or set could no longer find them. `hash([1])` raises `TypeError: unhashable type`.==<br>(`frozenset`: yes) | ==orange:no ?? Mutable containers can't be hashed: if their contents changed, their hash would change and a dict or set could no longer find them. `hash([1])` raises `TypeError: unhashable type`.== | ==orange:no ?? Mutable containers can't be hashed: if their contents changed, their hash would change and a dict or set could no longer find them. `hash([1])` raises `TypeError: unhashable type`.== |
| **Item types** | anything, mixed | anything, mixed | characters only | keys: hashable only<br>values: anything | hashable only | anything, mixed | ==blue:ONE dtype for all items ?? Every item has the same type and size (for example int64 or float64). That's what lets NumPy store raw values side by side and run maths on them in C.== |
| **Memory per item** | a pointer, plus spare capacity | a pointer, no spare capacity | 1 to 4 bytes per character | ==pink:largest ?? A dict stores a sparse index plus entries of (hash, key, value), and keeps at least a third of its slots empty to stay fast. Expect roughly 3 to 5 times a list's memory for the same number of items.== (a hash table with empty slots) | large (a hash table) | a pointer, in blocks of 64 | ==green:smallest: raw values, 8 bytes per int64 ?? No per-item Python object and no pointer: one million int64 values take 8 MB, versus about 36 MB for a list of ints (8 MB of pointers plus 28 bytes per int object).== |
| 🆕 **Create** | | | | | | | |
| **Empty declaration** | `O(1)`<br>`[]`<br>or `list()` | `O(1)`<br>`()`<br>or `tuple()` | `O(1)`<br>`""`<br>or `str()` | `O(1)`<br>`{}`<br>or `dict()` | `O(1)`<br>`set()`<br>==pink:not `{}`: that is an empty dict! ?? Curly braces with nothing inside make a dict, because dicts came first. `type({})` is `dict`. The only way to write an empty set is `set()`.== | `O(1)`<br>`deque()` | `O(n)`<br>`np.zeros(n)`<br>or `np.array([])`<br>==pink:`np.empty(n)` is garbage, not zeros ?? `np.empty` skips initialising the memory, so it contains whatever bytes were there before. Use it only when you'll overwrite every value; otherwise use `np.zeros`.== |
| **Create with items** | `O(n)`<br>literal: `[1, 2]`<br>from any iterable: `list(it)` | `O(n)`<br>literal: `(1, 2)`<br>from any iterable: `tuple(it)`<br>==pink:one item needs a comma: `(x,)` ?? `(5)` is just the number 5 in brackets. The comma is what makes a tuple: `(5,)` or even `5,`.== | `O(n)`<br>literal: `"ab"`<br>from pieces: `"".join(parts)` | `O(n)`<br>literal: `{"a": 1}`<br>from two lists: `dict(zip(keys, vals))` | `O(n)`<br>literal: `{1, 2}`<br>from any iterable: `set(it)` (drops duplicates) | `O(n)`<br>from any iterable: `deque(it)`<br>capped at k items: `deque(it, maxlen=k)` | `O(n)`<br>from a list: `np.array(lst)`<br>0 to n-1: `np.arange(n)` |
| **Fill with n copies** | `O(n)`<br>`[0] * n`<br>==pink:`[[0] * m] * n` shares ONE inner list ?? `* n` copies the reference, not the list, so every row is the same object: change `grid[0][0]` and every row changes. Use `[[0] * m for _ in range(n)]`.== | `O(n)`<br>`(0,) * n` | `O(n)`<br>`"-" * n` | `O(n)`<br>`dict.fromkeys(keys, 0)`<br>==pink:a mutable default is shared by every key ?? `dict.fromkeys("ab", [])` puts the SAME list under both keys, so appending to one shows up in all. Use `{k: [] for k in keys}` or a `defaultdict(list)`.== | ==off:no duplicates ?? A set can't hold n copies of the same value, so there's nothing to fill.== | `O(n)`<br>`deque([0] * n)` | `O(n)`<br>`np.full(n, 7)`<br>2-D: `np.zeros((r, c))` |
| ➕ **Add** | | | | | | | |
| **Add at the end** | `O(1)*`<br>`lst.append(x)` | ==off:immutable ?? This type can't change after it's created, so there's no in-place way to do this. Build a new object instead; the next line shows how, at `O(n)`.==<br>`O(n)` new tuple: `t + (x,)` | ==off:immutable ?? This type can't change after it's created, so there's no in-place way to do this. Build a new object instead; the next line shows how, at `O(n)`.==<br>`O(n)` new string: `s + c` | `O(1)*`<br>`d[k] = v`<br>(new keys go last in order) | `O(1)*`<br>`st.add(x)` | `O(1)`<br>`dq.append(x)` | `O(n)`<br>`np.append(a, x)`<br>==pink:copies the whole array ?? A NumPy array has a fixed size. `np.append` allocates a new array of n+1 items and copies everything over, every single call. In a loop that's `O(n²)`.== |
| **Add many** | `O(k)`<br>`lst.extend(it)`<br>or `lst += it` | `O(n+k)`<br>new tuple: `t + other` | `O(n+k)`<br>==green:`"".join(parts)` ?? Sizes the result once and copies every piece exactly once: `O(total length)`. The way to build a string from many pieces.== | `O(k)`<br>`d.update(other)`<br>or `d \|= other` | `O(k)`<br>`st.update(it)`<br>or `st \|= other` | `O(k)`<br>`dq.extend(it)` | `O(n+k)`<br>`np.concatenate([a, b])` |
| **Add at the front** | `O(n)`<br>`lst.insert(0, x)`<br>==pink:shifts every item ?? A list is one contiguous array, so inserting at the front moves every existing pointer one slot to the right: `O(n)`. Use a `deque` if you need a fast front.== | `O(n)`<br>new tuple: `(x,) + t` | `O(n)`<br>new string: `c + s` | ==off:no positions ?? This type is organised by hash, not by position, so "at the front" or "at index i" has no meaning. Just add the item.== | ==off:no positions ?? This type is organised by hash, not by position, so "at the front" or "at index i" has no meaning. Just add the item.== | `O(1)`<br>==green:`dq.appendleft(x)` ?? A deque keeps free space at both ends of its blocks, so adding at the front is a true `O(1)`, with nothing to shift.== | `O(n)`<br>`np.insert(a, 0, x)` |
| **Add at index i** | `O(n)`<br>`lst.insert(i, x)` | `O(n)`<br>new tuple: `t[:i] + (x,) + t[i:]` | `O(n)`<br>new string: `s[:i] + c + s[i:]` | ==off:no positions ?? This type is organised by hash, not by position, so "at the front" or "at index i" has no meaning. Just add the item.== | ==off:no positions ?? This type is organised by hash, not by position, so "at the front" or "at index i" has no meaning. Just add the item.== | `O(n)`<br>`dq.insert(i, x)` | `O(n)`<br>`np.insert(a, i, x)` |
| ➖ **Remove** | | | | | | | |
| **Remove from the end** | `O(1)`<br>`lst.pop()` | `O(n)`<br>new tuple: `t[:-1]` | `O(n)`<br>new string: `s[:-1]` | `O(1)`<br>last inserted: `d.popitem()` | `O(1)`<br>`st.pop()`<br>==pink:removes an ARBITRARY item ?? `set.pop()` takes whichever item sits in the first occupied slot. Don't count on it being the smallest, the newest or the last added.== | `O(1)`<br>`dq.pop()` | `O(1)`<br>`a[:-1]`<br>==blue:a view, not a copy ?? `a[:-1]` shares memory with `a`, so it's `O(1)`. Changing the view changes `a`. Call `.copy()` if you need an independent array.== |
| **Remove from the front** | `O(n)`<br>==pink:`lst.pop(0)` shifts every item ?? Removing the first item moves every other pointer one slot left: `O(n)`. Inside a loop that becomes `O(n²)`, the classic slow BFS. Use `deque.popleft()`.== | `O(n)`<br>new tuple: `t[1:]` | `O(n)`<br>new string: `s[1:]` | ==off:no front ?? A plain dict has no "remove first" method. `OrderedDict.popitem(last=False)` does it in `O(1)`. Avoid `del d[next(iter(d))]` in a loop: it slows down as deleted slots pile up at the front.==<br>`O(1)` with `OrderedDict`: `od.popitem(last=False)` | ==off:no order ?? Sets have no order, so there's no front, back or reversed version.== | `O(1)`<br>==green:`dq.popleft()` ?? `O(1)` removal from the front. With `append`, this makes the standard queue for BFS.== | `O(1)`<br>`a[1:]` (a view) |
| **Remove at index i / key k** | `O(n)`<br>`lst.pop(i)`<br>or `del lst[i]` | `O(n)`<br>new tuple: `t[:i] + t[i+1:]` | `O(n)`<br>new string: `s[:i] + s[i+1:]` | `O(1)`<br>by key: `d.pop(k)`<br>or `del d[k]`<br>==orange:`KeyError` if missing ?? Deleting or reading a key that isn't there raises `KeyError`. Use `d.pop(k, None)` or `d.get(k)`, or check `k in d` first.== | ==off:no index ?? Sets have no positions, so there's nothing to remove "at index i". Remove by value with `discard`.== | `O(n)`<br>`del dq[i]` | `O(n)`<br>new array: `np.delete(a, i)` |
| **Remove by value** | `O(n)`<br>`lst.remove(x)`<br>==pink:first match only ?? `[1, 2, 1].remove(1)` gives `[2, 1]`. To remove every match, rebuild: `[x for x in lst if x != 1]`.==<br>==orange:`ValueError` if missing ?? Raised when the value isn't in the sequence. Check `x in lst` first, or wrap it in `try/except ValueError`.== | ==off:immutable ?? This type can't change after it's created, so there's no in-place way to do this. Build a new object instead; the next line shows how, at `O(n)`.== | `O(n)`<br>first match: `s.replace(x, "", 1)` | `O(n)`<br>rebuild: `{k: v for k, v in d.items() if v != x}` | `O(1)`<br>no error: ==green:`st.discard(x)` ?? Removes x if it's there and silently does nothing if it isn't, so you never need an `in` check first.==<br>errors if missing: `st.remove(x)` ==orange:`KeyError` ?? `st.remove(x)` and `d[k]` raise `KeyError` when the item or key isn't there.== | `O(n)`<br>`dq.remove(x)` | `O(n)`<br>new array: `a[a != x]` |
| **Clear** | `O(n)`<br>`lst.clear()` | ==off:immutable ?? This type can't change after it's created, so there's no in-place way to do this. Build a new object instead; the next line shows how, at `O(n)`.== | ==off:immutable ?? This type can't change after it's created, so there's no in-place way to do this. Build a new object instead; the next line shows how, at `O(n)`.== | `O(n)`<br>`d.clear()` | `O(n)`<br>`st.clear()` | `O(n)`<br>`dq.clear()` | `O(n)`<br>zero it: `a[:] = 0` (size is fixed) |
| 🔍 **Read and search** | | | | | | | |
| **Size** | `O(1)`<br>`len(lst)` | `O(1)`<br>`len(t)` | `O(1)`<br>`len(s)` | `O(1)`<br>`len(d)` | `O(1)`<br>`len(st)` | `O(1)`<br>`len(dq)` | `O(1)`<br>total items: `a.size`<br>dimensions: `a.shape`<br>==blue:`len(a)` counts only rows ?? For a 3×4 array, `len(a)` is 3. Use `a.size` (12) for the total number of items, or `a.shape` for `(3, 4)`.== |
| **Read item at index / key** | `O(1)`<br>`lst[i]`<br>last item: `lst[-1]` | `O(1)`<br>`t[i]` | `O(1)`<br>`s[i]` | `O(1)`<br>`d[k]` ==orange:`KeyError` if missing ?? Deleting or reading a key that isn't there raises `KeyError`. Use `d.pop(k, None)` or `d.get(k)`, or check `k in d` first.==<br>safe: ==green:`d.get(k, default)` ?? Returns the value, or the default (`None` if you don't give one) when the key is missing. No exception and no extra lookup.== | ==off:not subscriptable ?? `st[0]` raises `TypeError: 'set' object is not subscriptable`. Sets only answer "is x in me?".== | `O(1)` at the ends: `dq[0]`, `dq[-1]`<br>`O(n)` in the middle: `dq[i]` | `O(1)`<br>`a[i]`<br>2-D: `a[r, c]` |
| **Membership** | `O(n)`<br>`x in lst` | `O(n)`<br>`x in t` | `O(n)`<br>substring: `sub in s` | `O(1)`<br>==green:`k in d` ?? A hash lookup: `O(1)` on average however big the dict is. It checks keys only.== (keys only)<br>==pink:`v in d.values()` is `O(n)` ?? Values aren't hashed, so finding one means scanning them all. If you need fast lookup by value, keep a second dict going the other way.== | `O(1)`<br>==green:`x in st` ?? `O(1)` average membership test. Replacing `x in some_list` with this inside a loop often turns `O(n²)` into `O(n)`.== | `O(n)`<br>`x in dq` | `O(n)`<br>`x in a`<br>or `(a == x).any()` |
| **Find position of x** | `O(n)`<br>`lst.index(x)`<br>==orange:`ValueError` if missing ?? Raised when the value isn't in the sequence. Check `x in lst` first, or wrap it in `try/except ValueError`.== | `O(n)`<br>`t.index(x)` | `O(n)`<br>==green:`s.find(x)` gives -1 if missing ?? No exception to catch. But careful: -1 is truthy, so test `s.find(x) != -1`, or just use `x in s`.==<br>`s.index(x)` raises instead | ==off:the key IS the position ?? You don't search a dict for where something is: you look it up by its key.== | ==off:no positions ?? This type is organised by hash, not by position, so "at the front" or "at index i" has no meaning. Just add the item.== | `O(n)`<br>`dq.index(x)` | `O(n)`<br>all positions: `np.where(a == x)[0]` |
| **Count occurrences** | `O(n)`<br>`lst.count(x)` | `O(n)`<br>`t.count(x)` | `O(n)`<br>`s.count(sub)`<br>==pink:non-overlapping ?? `"aaa".count("aa")` is 1, not 2: after a match, counting continues after it. Overlapping counts need a loop or a regex lookahead.== | ==off:keys are unique ?? Each key appears once, so there's nothing to count. To count things, use `Counter`.==<br>`O(n)` to count anything: `Counter(it)` | ==off:items are unique ?? A set never holds duplicates, so every item's count is 1.== | `O(n)`<br>`dq.count(x)` | `O(n)`<br>`np.count_nonzero(a == x)` |
| **Slice `[i:j]`** | `O(k)`<br>a copy: `lst[i:j]` | `O(k)`<br>`t[i:j]` | `O(k)`<br>`s[i:j]` | ==off:no slicing ?? There are no positions, so there's nothing to slice.== | ==off:no slicing ?? There are no positions, so there's nothing to slice.== | ==off:`dq[i:j]` is a `TypeError` ?? Deques support indexing but not slicing. `itertools.islice(dq, i, j)` walks to i and yields j−i items.==<br>`O(j)`: `islice(dq, i, j)` | `O(1)`<br>==blue:`a[i:j]` is a VIEW ?? Unlike a list slice, a NumPy slice copies nothing. It's a new header over the same memory: `O(1)` time and space.==<br>==pink:writing to it changes `a` ?? `b = a[1:3]; b[0] = 99` also sets `a[1]` to 99. Use `a[1:3].copy()` when you want independent data.== |
| ✏️ **Update and reorder** | | | | | | | |
| **Overwrite an item** | `O(1)`<br>`lst[i] = x` | ==off:immutable ?? This type can't change after it's created, so there's no in-place way to do this. Build a new object instead; the next line shows how, at `O(n)`.==<br>==orange:`TypeError` ?? Strings and tuples are immutable: `s[0] = "x"` raises `TypeError: 'str' object does not support item assignment`.== | ==off:immutable ?? This type can't change after it's created, so there's no in-place way to do this. Build a new object instead; the next line shows how, at `O(n)`.==<br>==orange:`TypeError` ?? Strings and tuples are immutable: `s[0] = "x"` raises `TypeError: 'str' object does not support item assignment`.== | `O(1)`<br>`d[k] = v` | ==off:remove, then add ?? A set item is used for its hash, so it can't be edited in place. `st.remove(old); st.add(new)`.== | `O(1)` at the ends, `O(n)` in the middle<br>`dq[i] = x` | `O(1)`<br>`a[i] = x`<br>==pink:cast to the dtype: 3.9 becomes 3 in an int array ?? The array keeps its dtype. Assigning `3.9` into an int array silently truncates to `3`. Create the array as float if you need decimals.== |
| **Sort** | `O(n log n)`<br>in place: `lst.sort()` ==pink:returns `None` ?? `lst.sort()` sorts in place and returns `None`, so `x = lst.sort()` sets x to `None`. Use `sorted(lst)` to get a new list back.==<br>new list: `sorted(lst)` | `O(n log n)`<br>gives a list: `sorted(t)` | `O(n log n)`<br>`"".join(sorted(s))` | `O(n log n)`<br>keys: `sorted(d)`<br>keys by value: `sorted(d, key=d.get)` | `O(n log n)`<br>gives a list: `sorted(st)` | `O(n log n)`<br>gives a list: `sorted(dq)`<br>==off:no `.sort()` ?? Deques have no sort method. `sorted(dq)` gives a sorted list; wrap it in `deque(...)` if you need a deque again.== | `O(n log n)`<br>new array: `np.sort(a)`<br>in place: `a.sort()` |
| **Reverse** | `O(n)`<br>in place: `lst.reverse()`<br>new list: `lst[::-1]` | `O(n)`<br>`t[::-1]` | `O(n)`<br>`s[::-1]` | `O(1)` to start<br>`reversed(d)` (3.8+) | ==off:no order ?? Sets have no order, so there's no front, back or reversed version.== | `O(n)`<br>`dq.reverse()`<br>`O(k)` rotate: `dq.rotate(k)` | `O(1)`<br>`a[::-1]` (a view) |
| 📦 **Whole collection** | | | | | | | |
| **Iterate** | `O(n)`<br>`for x in lst` | `O(n)`<br>`for x in t` | `O(n)`<br>`for ch in s` | `O(n)`<br>`for k, v in d.items()`<br>==orange:adding/removing keys while looping: `RuntimeError` ?? `RuntimeError: dictionary changed size during iteration`. Loop over a snapshot instead: `for k in list(d):`.== | `O(n)`<br>`for x in st` (any order) | `O(n)`<br>`for x in dq` | `O(n)`<br>`for x in a`<br>==pink:Python loops are slow: vectorise ?? A Python `for` loop over an array handles one boxed value at a time. `a * 2` or `a.sum()` does the same work in C, often 10 to 100 times faster.== |
| **min / max / sum** | `O(n)`<br>`min(lst)`, `max(lst)`, `sum(lst)` | `O(n)`<br>`min(t)` | `O(n)`<br>`max(s)` (by code point) | `O(n)`<br>key with the biggest value: `max(d, key=d.get)` | `O(n)`<br>`min(st)` | `O(n)`<br>`min(dq)` | `O(n)`<br>`a.min()`, `a.sum()`<br>==green:runs in C, far faster than a Python loop ?? NumPy loops over raw values in compiled code, so `a.sum()` beats `sum(a)` and an explicit loop by a wide margin.== |
| **Copy** | `O(n)`<br>`lst.copy()`<br>or `lst[:]`<br>==pink:shallow: inner lists are shared ?? `copy()` copies the outer list only. For `grid2 = grid.copy()`, `grid2[0]` is still the same row object. Use `copy.deepcopy(grid)` or `[row[:] for row in grid]`.== | ==off:not needed (immutable) ?? An immutable object can't change, so sharing it is always safe. `t[:]` even returns the same object.== | ==off:not needed (immutable) ?? An immutable object can't change, so sharing it is always safe. `t[:]` even returns the same object.== | `O(n)`<br>`d.copy()`<br>or `dict(d)` (shallow) | `O(n)`<br>`st.copy()` | `O(n)`<br>`dq.copy()` | `O(n)`<br>`a.copy()`<br>==pink:`a[:]` is a view, NOT a copy ?? For lists, `lst[:]` is the standard copy. For NumPy arrays it's a view, so changes show up in both. Use `a.copy()`.== |
| **Combine two** | `O(n+m)`<br>`a + b` | `O(n+m)`<br>`a + b` | `O(n+m)`<br>`a + b`<br>==pink:`+=` in a loop is `O(n²)` ?? Strings are immutable, so each `+=` builds a new string and copies everything so far. Collect the pieces in a list and `"".join` them once.== | `O(n+m)`<br>`a \| b` (3.9+)<br>or `{**a, **b}`<br>(right side wins) | union `O(n+m)`: `a \| b`<br>intersection `O(min(n,m))`: `a & b`<br>difference `O(n)`: `a - b` | `O(m)`<br>`dq.extend(other)` | `O(n+m)`<br>`np.concatenate([a, b])`<br>==pink:`a + b` ADDS element-wise ?? `np.array([1, 2]) + np.array([3, 4])` is `[4, 6]`, not `[1, 2, 3, 4]`. Use `np.concatenate` to join.== |
| **Equality** | `O(n)`<br>`a == b`, order matters | `O(n)`<br>`a == b` | `O(n)`<br>`a == b` | `O(n)`<br>`a == b`, order ignored | `O(n)`<br>`a == b`, order ignored | `O(n)`<br>`a == b` | `O(n)`<br>same values: `np.array_equal(a, b)`<br>==pink:`a == b` gives an array of bools ?? `np.array([1, 2]) == np.array([1, 3])` is `[True, False]`. Putting that in an `if` raises `ValueError`. Use `np.array_equal(a, b)`.== |

### ✏️ `list` (mutable), operation by operation

| Operation | Code | Time | Space | Notes |
|---|---|---|---|---|
| 🆕 **Create** | | | | |
| Empty | `lst = []`<br>`list()` | `O(1)` | `O(1)` | `[]` is the idiomatic one |
| Build from iterable | `list(range(5))`<br>`[x * 2 for x in it]` | `O(n)` | `O(n)` | comprehension = section 17 |
| Repeat | `[0] * n` | `O(n)` | `O(n)` | ==pink:`[[0] * m] * n` repeats one inner list n times: use `[[0] * m for _ in range(n)]` ?? All n rows are the same list object, so `grid[0][0] = 1` changes every row. The comprehension builds a fresh row each time.== |
| ➕ **Add** | | | | |
| Append | `lst.append(x)` | `O(1)*` | `O(1)*` | spare capacity is reserved, so only an occasional `O(n)` resize |
| Extend | `lst.extend(it)`<br>`lst += it` | `O(k)` | `O(k)` | ==pink:`lst.append([1, 2])` adds ONE item (a list), `extend` adds two ?? `append` always adds exactly one item, even if it's a list. `[0].append([1, 2])` gives `[0, [1, 2]]`; `extend` gives `[0, 1, 2]`.== |
| Insert at index | `lst.insert(i, x)` | `O(n)` | `O(1)` | shifts everything after `i`; an index past the end just appends |
| Concatenate | `a + b` | `O(n+m)` | `O(n+m)` | a new list; `a += b` extends `a` in place |
| ➖ **Remove** | | | | |
| Pop last | `lst.pop()` | `O(1)` | `O(1)` | ==green:`append` + `pop()` make a perfect stack ?? Both work at the end of the list, so both are `O(1)`. Peek with `stack[-1]`, and test for empty with `if stack:`.== ==orange:`IndexError` on empty ?? Popping from an empty list, deque or heap raises `IndexError`. Check `if stack:` (or `if q:`) first.== |
| Pop / delete at index | `lst.pop(i)`<br>`del lst[i]` | `O(n)` | `O(1)` | ==pink:`pop(0)` is the worst case: use a `deque` for queues ?? Removing at the front shifts all n remaining items. `deque.popleft()` does the same job in `O(1)`.== |
| Remove by value | `lst.remove(x)` | `O(n)` | `O(1)` | first match only ==orange:`ValueError` if missing ?? Raised when the value isn't in the sequence. Check `x in lst` first, or wrap it in `try/except ValueError`.== |
| Delete a slice | `del lst[i:j]` | `O(n)` | `O(1)` | |
| Clear | `lst.clear()` | `O(n)` | `O(1)` | |
| 🔍 **Read and search** | | | | |
| Length | `len(lst)` | `O(1)` | `O(1)` | stored on the object, never recounted |
| Read / write by index | `lst[i]`<br>`lst[i] = x`<br>`lst[-1]` | `O(1)` | `O(1)` | ==orange:`IndexError` if out of range ?? Reading or writing past the end raises `IndexError`. Negative indexes count from the end: `lst[-1]` is the last item.== |
| Membership | `x in lst` | `O(n)` | `O(1)` | ==purple:inside a loop this is `O(n²)`: convert to a `set` first ?? `for x in a: if x in b_list:` scans b every time. Build `b_set = set(b)` once (`O(n)`), then each check is `O(1)`.== |
| Find index | `lst.index(x)` | `O(n)` | `O(1)` | ==orange:`ValueError` if missing ?? Raised when the value isn't in the sequence. Check `x in lst` first, or wrap it in `try/except ValueError`.== (no `find` on lists) |
| Count | `lst.count(x)` | `O(n)` | `O(1)` | |
| Slice | `lst[i:j]`<br>`lst[::2]` | `O(k)` | `O(k)` | a copy; ==yellow:slices never raise `IndexError` ?? Out-of-range slice bounds are clipped: `[1, 2][5:9]` is `[]`. Handy at the edges of an array.== |
| ✏️ **Update and reorder** | | | | |
| Replace a slice | `lst[i:j] = other` | `O(n+k)` | `O(k)` | can grow or shrink the list |
| Sort in place | `lst.sort(key=len, reverse=True)` | `O(n log n)` | `O(n)` | ==pink:returns `None`, so `lst = lst.sort()` loses the list ?? In-place methods return `None` to remind you they changed the object. Write `lst.sort()` on its own line, or `lst = sorted(lst)`.==<br>stable (Timsort), needs up to n/2 temporary slots |
| Sorted copy | `sorted(lst)` | `O(n log n)` | `O(n)` | works on any iterable, always returns a list |
| Reverse | `lst.reverse()`<br>`lst[::-1]` | `O(n)` | `O(1)`<br>`O(n)` | in place vs. new list; `reversed(lst)` is a lazy iterator |
| 📦 **Whole collection** | | | | |
| Iterate | `for x in lst`<br>`for i, x in enumerate(lst)` | `O(n)` | `O(1)` | |
| min / max / sum | `min(lst)`<br>`max(lst, key=f)`<br>`sum(lst)` | `O(n)` | `O(1)` | ==orange:`min([])` raises `ValueError` ?? `min` and `max` have nothing to return for an empty sequence, so they raise `ValueError: min() arg is an empty sequence`.==<br>==green:`min(lst, default=0)` ?? `default=` is returned when the iterable is empty, so no `if lst:` guard is needed.== |
| Copy | `lst.copy()`<br>`lst[:]`<br>`list(lst)` | `O(n)` | `O(n)` | ==pink:`b = lst` copies nothing (section 30) ?? Assignment just gives the same list a second name. `b.append(1)` changes `lst` too. Use `lst.copy()`.==<br>`copy.deepcopy` for nested |
| Equality | `a == b` | `O(n)` | `O(1)` | item by item, in order |

### 🔒 `tuple` (immutable), operation by operation

| Operation | Code | Time | Space | Notes |
|---|---|---|---|---|
| 🆕 **Create** | | | | |
| Empty | `t = ()`<br>`tuple()` | `O(1)` | `O(1)` | |
| One item | `t = (x,)`<br>`t = x,` | `O(1)` | `O(1)` | ==pink:`(x)` is just `x` in brackets: the comma makes the tuple ?? Brackets only group. `(5)` is the int 5, `(5,)` is a 1-tuple, and `()` is the empty tuple.== |
| Pack / unpack | `t = 1, 2`<br>`a, b = t`<br>`first, *rest = t` | `O(n)` | `O(n)` | ==purple:`a, b = b, a` swaps without a temp ?? The right side builds a tuple `(b, a)` first, then unpacks it into a and b. Also used in Fibonacci: `a, b = b, a + b`.== |
| ➕ **Add** | | | | |
| "Add" an item | `t + (x,)` | `O(n)` | `O(n)` | builds a whole new tuple: the only way to "add" |
| 🔍 **Read and search** | | | | |
| Length | `len(t)` | `O(1)` | `O(1)` | |
| Index | `t[i]` | `O(1)` | `O(1)` | ==orange:`IndexError` if out of range ?? Reading or writing past the end raises `IndexError`. Negative indexes count from the end: `lst[-1]` is the last item.== |
| Membership | `x in t` | `O(n)` | `O(1)` | |
| Find / count | `t.index(x)`<br>`t.count(x)` | `O(n)` | `O(1)` | the only two methods a tuple has |
| Slice | `t[i:j]` | `O(k)` | `O(k)` | |
| ✏️ **Update and reorder** | | | | |
| Change an item | `t[0] = x`<br>`t.append(x)` | ==off:not allowed ?? This type doesn't support the operation. The notes say which error you get and what to do instead.== | | ==orange:`TypeError` / `AttributeError` ?? `t[0] = x` raises `TypeError` (no item assignment). `t.append(x)` raises `AttributeError` (tuples have no `append`).== |
| A list inside a tuple | `t = ([1], 2)`<br>`t[0].append(3)` | `O(1)*` | `O(1)*` | ==pink:works! The tuple can't change, the list inside it can ?? The tuple holds a reference to the list, and that reference never changes. The list it points to is still mutable. Such a tuple is also unhashable.== |
| Sort | `sorted(t)`<br>`tuple(sorted(t))` | `O(n log n)` | `O(n)` | `sorted` returns a list |
| 📦 **Whole collection** | | | | |
| Iterate | `for x in t` | `O(n)` | `O(1)` | |
| Hash | `hash(t)`<br>`{(r, c): v}` | `O(n)` | `O(1)` | ==yellow:hashable only if every item is: `(1, [2])` raises `TypeError` ?? A tuple's hash combines its items' hashes. If one item is a list (unhashable), the tuple can't be hashed either, so it can't be a dict key.== |
| Compare | `(1, 5) < (2, 0)` | `O(n)` | `O(1)` | ==purple:item by item, left to right: sort by several keys with `key=lambda p: (p.age, p.name)` ?? Tuples compare their first items; only on a tie do they look at the second. So a tuple key sorts by age, then by name for equal ages. Negate a number for descending: `(-p.score, p.name)`.== |

### 🔒 `str` (immutable), operation by operation

| Operation | Code | Time | Space | Notes |
|---|---|---|---|---|
| 🆕 **Create** | | | | |
| Empty | `s = ""`<br>`str()` | `O(1)` | `O(1)` | |
| Join | `"".join(parts)`<br>`", ".join(map(str, nums))` | `O(n)` | `O(n)` | ==green:the fix for `+=` ?? `"".join` measures all the pieces, allocates once and copies each character once: `O(n)` instead of `O(n²)`.== ==orange:every part must already be a `str` ?? `",".join([1, 2])` raises `TypeError: expected str instance, int found`. Convert first: `",".join(map(str, nums))`.== |
| Repeat | `"ab" * k` | `O(k)` | `O(k)` | k = length of the result |
| Number ↔ string | `int("42")`<br>`str(42)`<br>`f"{x:.2f}"` | `O(n)` | `O(n)` | n = number of digits ==orange:`int("4.2")` raises `ValueError` ?? `int()` parses whole-number text only. Use `int(float("4.2"))` to truncate, or `float("4.2")` to keep the decimal.== |
| ➕ **Add** | | | | |
| Concatenate | `a + b` | `O(n+m)` | `O(n+m)` | ==yellow:strings are immutable: every change builds a new string ?? `upper()`, `replace()`, `+` and so on never touch the original. They return a new string, which costs `O(n)` time and memory.== |
| Build in a loop with `+=` | `for w in words: s += w` | `O(n²)` | `O(n)` | ==pink:re-copies everything each time (section 14) ?? Each `+=` copies the whole string built so far into a new one: 1 + 2 + ... + n copies, which is `O(n²)`. CPython sometimes optimises this, but you can't rely on it.== |
| 🔍 **Read and search** | | | | |
| Length | `len(s)` | `O(1)` | `O(1)` | |
| Index | `s[i]` | `O(1)` | `O(1)` | gives a 1-character string; Python has no separate char type |
| Slice | `s[i:j]`<br>`s[::-1]` | `O(k)` | `O(k)` | `s[::-1]` reverses |
| Substring test | `sub in s` | `O(n)` | `O(1)` | roughly `O(n + m)` for an m-long `sub` in modern CPython |
| Find | `s.find(sub)`<br>`s.rfind(sub)`<br>`s.index(sub)` | `O(n)` | `O(1)` | ==green:`find` returns -1 ?? `"abc".find("z")` is -1, so there's no exception to catch. Remember that -1 is a valid index elsewhere, so don't use it as one by accident.==<br>==orange:`index` raises `ValueError` ?? `"abc".index("z")` raises `ValueError: substring not found`. Use it when a missing value is a real error.== |
| Count | `s.count(sub)` | `O(n)` | `O(1)` | ==pink:non-overlapping: `"aaa".count("aa")` is 1 ?? After a match, the search resumes after it, so overlapping occurrences aren't counted.== |
| Prefix / suffix | `s.startswith(p)`<br>`s.endswith(("a", "b"))` | `O(k)` | `O(1)` | k = prefix length; accepts a tuple of options |
| Character tests | `s.isdigit()`<br>`s.isalpha()`<br>`s.isalnum()` | `O(n)` | `O(1)` | ==pink:all are `False` for the empty string ?? `"".isdigit()` is `False`, so an empty input won't pass a digits check. Also, `isdigit()` is `False` for `"-5"` and `"3.2"`.== |
| ✏️ **Update and reorder** | | | | |
| Replace | `s = s.replace(a, b)` | `O(n)` | `O(n)` | ==pink:`s.replace(a, b)` on its own changes nothing: assign the result ?? Strings are immutable, so `replace` returns a new string. Write `s = s.replace(a, b)`. The same goes for `strip`, `lower` and `upper`.== |
| Strip / case | `s.strip()`<br>`s.lower()`<br>`s.upper()` | `O(n)` | `O(n)` | each returns a new string |
| Change one character | `s[:i] + c + s[i+1:]` | `O(n)` | `O(n)` | ==orange:`s[i] = c` raises `TypeError` ?? `'str' object does not support item assignment`. Use slicing to build a new string, or turn it into a list, edit it and join.==<br>many edits: `list(s)`, edit, `"".join` |
| Sort characters | `"".join(sorted(s))` | `O(n log n)` | `O(n)` | ==purple:anagram check: `sorted(a) == sorted(b)` or `Counter(a) == Counter(b)` ?? Sorting is `O(n log n)`; counting is `O(n)`. Both treat "listen" and "silent" as equal.== |
| 📦 **Whole collection** | | | | |
| Split | `s.split()`<br>`s.split(",")` | `O(n)` | `O(n)` | ==pink:`split()` drops empty pieces, `split(" ")` keeps them ?? `"a  b".split()` is `["a", "b"]`, but `"a  b".split(" ")` is `["a", "", "b"]`. With no argument, `split()` also trims the ends.== |
| Compare | `a == b`<br>`a < b` | `O(n)` | `O(1)` | lexicographic, by code point ==pink:`"Z" < "a"`: uppercase sorts first ?? Strings compare by code point, and every uppercase letter (65–90) comes before every lowercase one (97–122). For case-insensitive order use `sorted(words, key=str.lower)`.== |
| Char ↔ code | `ord("a")`<br>`chr(97)` | `O(1)` | `O(1)` | ==purple:`ord(c) - ord("a")` maps a–z to 0–25 ?? Turns a letter into an array index, as in `counts = [0] * 26; counts[ord(c) - ord("a")] += 1`. `chr(i + ord("a"))` goes back.== |
| Hash | `hash(s)` | `O(n)` | `O(1)` | computed once, then cached on the string |

### ✏️ `dict` (mutable), operation by operation

| Operation | Code | Time | Space | Notes |
|---|---|---|---|---|
| 🆕 **Create** | | | | |
| Empty | `d = {}`<br>`dict()` | `O(1)` | `O(1)` | |
| Build | `dict(zip(keys, vals))`<br>`{k: v for k, v in pairs}` | `O(n)` | `O(n)` | |
| Invert | `{v: k for k, v in d.items()}` | `O(n)` | `O(n)` | duplicate values collapse to one key |
| ➕ **Add** | | | | |
| Insert / update | `d[k] = v` | `O(1)*` | `O(1)*` | the table grows when about 2/3 full |
| Insert if missing | `d.setdefault(k, []).append(x)` | `O(1)*` | `O(1)*` | returns the existing value if `k` is already there |
| Count with get | `d[x] = d.get(x, 0) + 1` | `O(1)*` | `O(1)*` | ==purple:the classic frequency count ?? `d.get(x, 0)` returns 0 the first time x appears, so one line handles new and seen keys. `Counter(items)` does the whole loop for you.== |
| Merge | `d.update(other)`<br>`d \|= other` | `O(m)` | `O(m)` | right side wins on clashes |
| Merge into new | `a \| b` (3.9+)<br>`{**a, **b}` | `O(n+m)` | `O(n+m)` | |
| Unhashable key | `d[[1, 2]] = 0` | ==off:not allowed ?? This type doesn't support the operation. The notes say which error you get and what to do instead.== | | ==orange:`TypeError`: use a tuple `d[(1, 2)]` ?? Lists are unhashable, so they can't be keys. Convert them: `d[tuple(lst)]`. This is common for memoising on a path or a grid cell.== |
| ➖ **Remove** | | | | |
| Delete | `del d[k]`<br>`d.pop(k)`<br>`d.pop(k, None)` | `O(1)` | `O(1)` | ==green:`pop(k, None)` never raises ?? With a default, `pop` returns it when the key is missing instead of raising `KeyError`. It's handy for "remove if present".== |
| Pop last inserted | `d.popitem()` | `O(1)` | `O(1)` | LIFO order (3.7+) ==orange:`KeyError` on empty ?? `d.popitem()` and `st.pop()` have nothing to return from an empty container, so they raise `KeyError`.== |
| Clear | `d.clear()` | `O(n)` | `O(1)` | |
| 🔍 **Read and search** | | | | |
| Read | `d[k]` | `O(1)` | `O(1)` | ==orange:`KeyError` if missing ?? Deleting or reading a key that isn't there raises `KeyError`. Use `d.pop(k, None)` or `d.get(k)`, or check `k in d` first.== |
| Safe read | `d.get(k)`<br>`d.get(k, 0)` | `O(1)` | `O(1)` | ==green:returns `None` (or your default) instead of raising ?? `d.get("x")` is `None` for a missing key, and `d.get("x", 0)` is 0. Note that it doesn't insert the key.== |
| Membership | `k in d` | `O(1)` | `O(1)` | ==yellow:checks KEYS only ?? `"a" in {"a": 1}` is True, but `1 in {"a": 1}` is False. Use `in d.values()` for values, which is `O(n)`.== |
| Search values | `v in d.values()` | `O(n)` | `O(1)` | ==pink:a linear scan: keep a second dict if you need it often ?? Values aren't indexed. If you look up by value a lot, also maintain a reverse dict `value → key` so each lookup is `O(1)`.== |
| Length | `len(d)` | `O(1)` | `O(1)` | |
| Key with max value | `max(d, key=d.get)` | `O(n)` | `O(1)` | ==orange:`ValueError` on an empty dict ?? `max(d, key=d.get)` has no keys to compare. Guard with `if d:`, or pass `default=None`.== |
| ✏️ **Update and reorder** | | | | |
| Sort by key / value | `sorted(d)`<br>`sorted(d.items(), key=lambda kv: kv[1])` | `O(n log n)` | `O(n)` | returns a list; rebuild with `dict(...)` if needed |
| 📦 **Whole collection** | | | | |
| Iterate | `for k in d`<br>`for k, v in d.items()`<br>`d.values()` | `O(n)` | `O(1)` | ==orange:adding or removing keys while looping raises `RuntimeError`: loop over `list(d)` ?? `list(d)` snapshots the keys, so you can delete safely inside the loop. Changing values of existing keys is fine without the snapshot.== |
| Views | `d.keys()`<br>`d.values()`<br>`d.items()` | `O(1)` | `O(1)` | live views, not copies; `list(d)` takes a snapshot in `O(n)` |
| Copy | `d.copy()`<br>`dict(d)` | `O(n)` | `O(n)` | shallow |
| Equality | `a == b` | `O(n)` | `O(1)` | ==blue:insertion order is ignored for `==` ?? `{"a": 1, "b": 2} == {"b": 2, "a": 1}` is True, even though they iterate in different orders. (`OrderedDict` does compare order.)== |
| ⭐ **Special tools** | | | | |
| Counter | `c = Counter(it)`<br>`c[x]` | `O(n)` | `O(k)` | k = distinct items ==green:missing keys read as 0 ?? `Counter("aab")["z"]` is 0 and doesn't raise, so you can do `c[x] += 1` without initialising. Unlike defaultdict, reading doesn't add the key.== |
| Top k | `c.most_common(k)` | `O(n log k)` | `O(k)` | `O(n log n)` with no k |
| defaultdict | `g = defaultdict(list)`<br>`g[k].append(x)` | `O(1)*` | `O(1)*` | ==purple:grouping, adjacency lists ?? `graph = defaultdict(list)`, then `for u, v in edges: graph[u].append(v)`. For grouping anagrams: `groups["".join(sorted(w))].append(w)`.== ==pink:even READING `g[k]` creates the key ?? `if g[k]:` on a defaultdict inserts `k` with an empty value, so the dict grows and `len(g)` changes. Use `k in g` or `g.get(k)` to just look.== |

### ✏️ `set` (mutable), operation by operation

| Operation | Code | Time | Space | Notes |
|---|---|---|---|---|
| 🆕 **Create** | | | | |
| Empty | `st = set()` | `O(1)` | `O(1)` | ==pink:`{}` makes a dict, not a set ?? Empty braces are a dict literal. `set()` is the only way to write an empty set; `{1, 2}` with items is a set.== |
| Build | `set(it)`<br>`{x % 3 for x in nums}` | `O(n)` | `O(n)` | duplicates disappear |
| Dedupe a list | `list(set(lst))`<br>`list(dict.fromkeys(lst))` | `O(n)` | `O(n)` | ==green:`dict.fromkeys` keeps the original order, `set` doesn't ?? `list(dict.fromkeys([3, 1, 3, 2]))` is `[3, 1, 2]`: duplicates go and first-seen order stays. `list(set(...))` can come back in any order.== |
| Set of sets | `{frozenset(a), frozenset(b)}` | `O(n)` | `O(n)` | `frozenset` is the immutable, hashable set |
| ➕ **Add** | | | | |
| Add | `st.add(x)` | `O(1)*` | `O(1)*` | adding an existing item does nothing |
| Unhashable item | `st.add([1, 2])` | ==off:not allowed ?? This type doesn't support the operation. The notes say which error you get and what to do instead.== | | ==orange:`TypeError`: add a tuple instead ?? Set items must be hashable. `st.add((r, c))` works; `st.add([r, c])` raises `TypeError: unhashable type: 'list'`.== |
| ➖ **Remove** | | | | |
| Remove | `st.remove(x)` | `O(1)` | `O(1)` | ==orange:`KeyError` if missing ?? Deleting or reading a key that isn't there raises `KeyError`. Use `d.pop(k, None)` or `d.get(k)`, or check `k in d` first.== |
| Remove if present | `st.discard(x)` | `O(1)` | `O(1)` | ==green:never raises ?? `discard` is the forgiving version of `remove`: no error if the item is missing.== |
| Pop | `st.pop()` | `O(1)` | `O(1)` | ==pink:an arbitrary item ?? You get whatever item is first in the hash table, not the smallest or newest. Use `min(st)` plus `remove` if you need a specific one.== ==orange:`KeyError` on empty ?? `d.popitem()` and `st.pop()` have nothing to return from an empty container, so they raise `KeyError`.== |
| 🔍 **Read and search** | | | | |
| Membership | `x in st` | `O(1)` | `O(1)` | ==purple:the "have I seen this?" check behind two-sum, duplicates, cycles ?? Keep a `seen` set as you loop. Each `x in seen` and `seen.add(x)` is `O(1)`, so the whole scan is `O(n)`.== |
| Length | `len(st)` | `O(1)` | `O(1)` | |
| Index | `st[0]` | ==off:not allowed ?? This type doesn't support the operation. The notes say which error you get and what to do instead.== | | ==orange:`TypeError`: sets have no positions ?? `st[0]` raises `TypeError: 'set' object is not subscriptable`. Convert with `list(st)` or `sorted(st)` if you need positions.== |
| 📦 **Whole collection** | | | | |
| Union | `a \| b`<br>`a.union(it)` | `O(n+m)` | `O(n+m)` | |
| Intersection | `a & b` | `O(min(n,m))` | `O(min(n,m))` | loops over the smaller set |
| Difference | `a - b` | `O(n)` | `O(n)` | items in `a` that are not in `b` |
| Symmetric difference | `a ^ b` | `O(n+m)` | `O(n+m)` | in exactly one of the two |
| In-place versions | `a \|= b`<br>`a &= b`<br>`a -= b`<br>`a.update(it)` | `O(m)` | `O(m)` | m = size of the right-hand side; `&=` costs about the same as `&` |
| Subset / disjoint | `a <= b`<br>`a.isdisjoint(b)` | `O(n)` | `O(1)` | `a < b` is a strict subset |
| Iterate | `for x in st` | `O(n)` | `O(1)` | ==pink:order is arbitrary: never rely on it ?? Small int sets often look sorted by coincidence (their hash is the number itself), but strings and larger sets aren't, and the order can change between runs.== |
| Sort | `sorted(st)` | `O(n log n)` | `O(n)` | gives a list |
| Copy / clear | `st.copy()`<br>`st.clear()` | `O(n)` | `O(n)`<br>`O(1)` | |
| 1 and True | `{1, True, 1.0}` | `O(1)` | `O(1)` | ==pink:is `{1}`: `1 == True == 1.0` and they hash the same ?? Sets (and dict keys) treat equal values as the same item, and `True` equals `1`. So `{1, True, 1.0}` keeps only the first one: `{1}`.== |

### ✏️ `collections.deque` (mutable), operation by operation

| Operation | Code | Time | Space | Notes |
|---|---|---|---|---|
| 🆕 **Create** | | | | |
| Create | `from collections import deque`<br>`dq = deque()` | `O(1)` | `O(1)` | |
| From iterable | `deque([1, 2, 3])` | `O(n)` | `O(n)` | |
| Bounded | `deque(maxlen=k)` | `O(1)` | `O(k)` | ==pink:appending to a full deque silently drops an item from the OTHER end ?? `dq = deque([1, 2, 3], maxlen=3); dq.append(4)` gives `[2, 3, 4]`. No error, so it's easy to lose data by accident.== ==purple:"last k items" windows ?? `deque(maxlen=k)` is a ready-made sliding window, for example the last 5 readings for a moving average.== |
| ➕ **Add** | | | | |
| Append either end | `dq.append(x)`<br>`dq.appendleft(x)` | `O(1)` | `O(1)` | ==yellow:true `O(1)` at both ends, not amortized ?? A list append is `O(1)` only on average, because it occasionally resizes. A deque just starts a new 64-slot block, so every end operation is constant time.== |
| Extend | `dq.extend(it)`<br>`dq.extendleft(it)` | `O(k)` | `O(k)` | ==pink:`extendleft([1, 2, 3])` puts them in as 3, 2, 1 ?? It does `appendleft` once per item, so each new item lands in front of the previous one. `deque([0]).extendleft([1, 2, 3])` gives `[3, 2, 1, 0]`.== |
| ➖ **Remove** | | | | |
| Pop either end | `dq.pop()`<br>`dq.popleft()` | `O(1)` | `O(1)` | ==green:`append` + `popleft` is THE queue (BFS) ?? `q = deque([start])`, then `while q: node = q.popleft()` and `q.append(neighbour)`. Both ends are `O(1)`.== ==orange:`IndexError` on empty ?? Popping from an empty list, deque or heap raises `IndexError`. Check `if stack:` (or `if q:`) first.== |
| Insert / delete in middle | `dq.insert(i, x)`<br>`del dq[i]`<br>`dq.remove(x)` | `O(n)` | `O(1)` | |
| 🔍 **Read and search** | | | | |
| Peek ends | `dq[0]`<br>`dq[-1]` | `O(1)` | `O(1)` | |
| Index the middle | `dq[i]`<br>`dq[i] = x` | `O(n)` | `O(1)` | walks the blocks from the nearer end |
| Membership | `x in dq` | `O(n)` | `O(1)` | |
| Length | `len(dq)` | `O(1)` | `O(1)` | |
| Slice | `dq[1:3]` | ==off:not allowed ?? This type doesn't support the operation. The notes say which error you get and what to do instead.== | | ==orange:`TypeError` ?? Strings and tuples are immutable: `s[0] = "x"` raises `TypeError: 'str' object does not support item assignment`.==<br>use `list(itertools.islice(dq, 1, 3))` |
| ✏️ **Update and reorder** | | | | |
| Rotate | `dq.rotate(k)`<br>`dq.rotate(-k)` | `O(k)` | `O(1)` | right by k / left by k |
| Sort / reverse | `sorted(dq)`<br>`dq.reverse()` | `O(n log n)` | `O(n)` | no `.sort()` method |
| 📦 **Whole collection** | | | | |
| Iterate | `for x in dq` | `O(n)` | `O(1)` | ==orange:changing it while looping raises `RuntimeError` ?? `RuntimeError: deque mutated during iteration`. Loop with `while dq:` and `popleft()` instead of `for x in dq` when you change it.== |
| Monotonic queue | pop from the back while smaller, `popleft` when out of window | `O(n)` | `O(k)` | ==purple:sliding window maximum, every item in and out once ?? Keep indexes in decreasing order of value. Pop smaller ones from the back before appending, pop the front when it leaves the window, and the front is always the max. Total `O(n)`.== |

### ✏️ NumPy `ndarray` (mutable), operation by operation

| Operation | Code | Time | Space | Notes |
|---|---|---|---|---|
| 🆕 **Create** | | | | |
| From a list | `a = np.array([1, 2, 3])` | `O(n)` | `O(n)` | ==blue:one dtype: `[1, 2.5]` becomes all floats, add a string and everything becomes strings ?? NumPy picks one type that fits everything. `np.array([1, "a"])` turns 1 into `"1"`, so maths no longer works. Check with `a.dtype`.== |
| Zeros / ones / fill | `np.zeros(n)`<br>`np.ones((r, c))`<br>`np.full(n, 7)` | `O(n)` | `O(n)` | ==pink:`np.zeros(n)` is FLOATS (0.0); pass `dtype=int` for ints ?? The default dtype is float64, so indexing with values from it fails (`IndexError: arrays used as indices must be of integer type`). Use `np.zeros(n, dtype=int)`.== |
| Uninitialised | `np.empty(n)` | `O(1)` | `O(n)` | ==pink:whatever bytes were in memory, not zeros ?? `np.empty` skips initialisation for speed. The values are leftovers, which may look like zeros by luck. Fill every slot before reading it.== |
| Ranges | `np.arange(0, 10, 2)`<br>`np.linspace(0, 1, 5)` | `O(n)` | `O(n)` | `arange` excludes the end, `linspace` includes it |
| ➕ **Add** | | | | |
| Append | `np.append(a, x)` | `O(n)` | `O(n)` | ==pink:copies the whole array every time: `O(n²)` in a loop ?? Each call allocates n+1 items and copies n of them. Appending n items one by one costs 1 + 2 + ... + n copies.== ==green:build a list, convert once ?? Append to a Python list (`O(1)*` each), then `np.array(lst)` once at the end (`O(n)`).== |
| Concatenate | `np.concatenate([a, b])`<br>`np.vstack([a, b])` | `O(n+m)` | `O(n+m)` | |
| ➖ **Remove** | | | | |
| Insert / delete | `np.insert(a, i, x)`<br>`np.delete(a, i)` | `O(n)` | `O(n)` | always a new array |
| 🔍 **Read and search** | | | | |
| Shape and size | `a.shape`<br>`a.size`<br>`a.ndim`<br>`len(a)` | `O(1)` | `O(1)` | ==blue:`len(a)` is the number of rows only ?? `len` returns the size of the first dimension. For a `(3, 4)` array it is 3. Use `a.size` for all 12 items.== |
| Read / write | `a[i]`<br>`a[r, c]`<br>`a[i] = x` | `O(1)` | `O(1)` | ==pink:writes are cast to the dtype: 3.9 into an int array stores 3 ?? No error and no warning: the value is truncated toward zero to fit the int dtype. `a.astype(float)` first if you need decimals.== |
| Slice | `a[i:j]`<br>`a[:, 0]`<br>`a[::-1]` | `O(1)` | `O(1)` | ==blue:a VIEW of the same memory ?? Basic slices (`a[1:3]`, `a[:, 0]`, `a[::-1]`) share memory with `a`: `O(1)`, no copy. Boolean and list indexing do copy.== ==pink:changing the slice changes `a`: `.copy()` it ?? `row = grid[0]; row[:] = 0` zeroes row 0 of `grid` too. `grid[0].copy()` gives an independent array.== |
| Boolean mask | `a[a > 0]`<br>`a[(a > 0) & (a < 9)]` | `O(n)` | `O(n)` | a copy ==pink:use `&` `\|` `~` with brackets, not `and` / `or` ?? `and` asks for one True/False for the whole array and raises `ValueError`. Element-wise needs `&`, and brackets are required because `&` binds tighter than `>`: `(a > 0) & (a < 9)`.== |
| Fancy index | `a[[0, 2, 4]]` | `O(k)` | `O(k)` | a copy, not a view |
| Membership | `x in a`<br>`(a == x).any()` | `O(n)` | `O(n)` | |
| Find | `np.where(a == x)[0]`<br>`np.argmax(a)` | `O(n)` | `O(n)` | |
| ✏️ **Update and reorder** | | | | |
| Sort | `np.sort(a)`<br>`a.sort()`<br>`np.argsort(a)` | `O(n log n)` | `O(n)` | `argsort` gives the indices that would sort |
| Unique | `np.unique(a)`<br>`np.unique(a, return_counts=True)` | `O(n log n)` | `O(n)` | sorts as a side effect |
| Reshape / transpose | `a.reshape(r, c)`<br>`a.reshape(-1)`<br>`a.T` | `O(1)` | `O(1)` | usually a view; `-1` means "work it out" |
| 📦 **Whole collection** | | | | |
| Element-wise math | `a + b`<br>`a * 2`<br>`a ** 2`<br>`np.sqrt(a)` | `O(n)` | `O(n)` | ==yellow:vectorised: the loop runs in C ?? `a * 2` loops over raw numbers in compiled code with no per-item Python overhead. It's the main reason to use NumPy.== ==pink:on lists, `+` joins and `* 2` repeats ?? `[1, 2] + [3, 4]` is `[1, 2, 3, 4]` and `[1, 2] * 2` is `[1, 2, 1, 2]`. With arrays, the same expressions give `[4, 6]` and `[2, 4]`.== |
| Broadcasting | `a + 10`<br>`matrix - row` | `O(n)` | `O(n)` | smaller shapes stretch to fit |
| Aggregates | `a.sum()`<br>`a.mean()`<br>`a.max()`<br>`a.argmax()` | `O(n)` | `O(1)` | `axis=0` down columns, `axis=1` across rows |
| Copy | `a.copy()` | `O(n)` | `O(n)` | |
| Compare | `a == b`<br>`np.array_equal(a, b)` | `O(n)` | `O(n)` | ==pink:`==` gives an array of True/False ?? Compare whole arrays with `np.array_equal(a, b)`, or `(a == b).all()`.== |
| Truth test | `if a:` | ==off:not allowed ?? This type doesn't support the operation. The notes say which error you get and what to do instead.== | | ==orange:`ValueError` (ambiguous) for 2+ items ?? `if np.array([1, 0]):` raises `ValueError: The truth value of an array with more than one element is ambiguous`. NumPy won't guess whether you mean any or all.== ==green:use `a.any()` or `a.all()` ?? `a.any()` is True if at least one item is truthy; `a.all()` only if every item is. For "is it empty?" use `a.size == 0`.== |
| Back to a list | `a.tolist()` | `O(n)` | `O(n)` | gives plain Python ints and floats |
| Overflow | `np.array([2**62]) * 4` | `O(n)` | `O(n)` | ==pink:fixed-size ints wrap around silently; Python ints never overflow ?? int64 holds up to about 9.2 × 10¹⁸. Past that, values wrap to negative with no error. Python's own `int` just grows bigger.== |

### `heapq` (a min-heap stored in a plain list)

| Operation | Code | Time | Space | Notes |
|---|---|---|---|---|
| 🆕 **Create** | | | | |
| Empty | `heap = []` | `O(1)` | `O(1)` | `import heapq` |
| Heapify | `heapq.heapify(lst)` | `O(n)` | `O(1)` | ==yellow:`O(n)`, not `O(n log n)` ?? Heapify sifts down from the middle of the list. Most nodes are near the bottom and move only a step or two, and the total work sums to `O(n)`.== (section 24), in place |
| ➕ **Add** | | | | |
| Push | `heapq.heappush(heap, x)` | `O(log n)` | `O(1)*` | |
| Push then pop | `heapq.heappushpop(heap, x)` | `O(log n)` | `O(1)` | faster than the two calls |
| ➖ **Remove** | | | | |
| Pop smallest | `heapq.heappop(heap)` | `O(log n)` | `O(1)` | ==orange:`IndexError` on empty ?? Popping from an empty list, deque or heap raises `IndexError`. Check `if stack:` (or `if q:`) first.== |
| 🔍 **Read and search** | | | | |
| Peek smallest | `heap[0]` | `O(1)` | `O(1)` | ==pink:`heap[1]` is NOT the second smallest: a heap is not sorted ?? The heap only promises each parent ≤ its children. The second smallest is `heap[1]` or `heap[2]`, and beyond that there's no order. Pop to get items in order.== |
| Search / remove any item | `x in heap`<br>`heap.remove(x)` + `heapify` | `O(n)` | `O(1)` | heaps only make the minimum fast |
| 📦 **Whole collection** | | | | |
| k smallest / largest | `heapq.nsmallest(k, it)`<br>`heapq.nlargest(k, it)` | `O(n log k)` | `O(k)` | ==purple:top-k: keep a heap of size k ?? For the k largest, keep a MIN-heap of size k. Push each item and pop when the size exceeds k. What remains is the top k, in `O(n log k)`.== |
| Max-heap | `heappush(heap, -x)`<br>`-heappop(heap)` | `O(log n)` | `O(1)` | ==purple:negate on the way in and out ?? heapq only does min-heaps. Push `-x`, and `-heappop(h)` gives the largest. For tuples, negate the priority: `(-score, name)`.== |
| Priority queue | `heappush(heap, (prio, i, item))` | `O(log n)` | `O(1)` | ==pink:on equal priorities the next field is compared: add a counter `i` so items never are ?? `(1, {"a": 1})` vs `(1, {"b": 2})` compares the dicts and raises `TypeError`. `(prio, i, item)` with a unique, increasing i settles every tie first.== |
| Merge sorted inputs | `heapq.merge(a, b, c)` | `O(n log k)` | `O(k)` | k = number of inputs, lazy iterator |

---

## 33. Key Points of Every Data Structure

The short version of everything above: what each structure is, when to reach for it, and the handful of lines worth knowing by heart. Read this the night before an interview.

### `list`: the default, ordered, growable sequence

- A dynamic array of references: ==yellow:`O(1)` to read any index, `O(1)*` to append, `O(n)` to insert or delete anywhere but the end. ?? It all comes from one contiguous array of pointers: jumping to an index is arithmetic, the end has spare room, and anywhere else needs a shift.==
- Create: `nums = []`, `nums = [0] * n`, `grid = [[0] * cols for _ in range(rows)]` ==pink:never `[[0] * cols] * rows` ?? That repeats ONE row object `rows` times, so writing to one cell writes to that column in every row.==
- Stack: `stack.append(x)`, `stack.pop()`, `stack[-1]` to peek, `if stack:` to test for empty.
- ==pink:Not a queue: ?? Taking from the front of a list shifts everything, so each `pop(0)` is `O(n)`.== `lst.pop(0)` is `O(n)`. ==green:Use `deque.popleft()`. ?? `from collections import deque`. `popleft()` is `O(1)`.==
- ==pink:Not a lookup table: ?? `x in lst` checks items one by one. That's fine once, but slow inside a loop.== `x in lst` is `O(n)`. ==green:Use a set or dict. ?? Hash-based membership is `O(1)` on average. Build it once with `set(lst)`.==
- Slicing copies: `lst[i:j]`, `lst[::-1]`, `lst[:]`. Slices never raise `IndexError`.
- `lst.sort()` sorts in place and ==pink:returns `None` ?? `lst.sort()` sorts in place and returns `None`, so `x = lst.sort()` sets x to `None`. Use `sorted(lst)` to get a new list back.==; `sorted(lst)` returns a new list. Both take `key=` and `reverse=True` and are stable.
- `b = a` is the same list under two names; `a.copy()` is a shallow copy (section 30).
- Handy: `enumerate(lst)`, `zip(a, b)`, `lst[-1]`, `sum(lst)`, `max(lst, key=f)`, `lst.index(x)`.

### `tuple`: a fixed, hashable record

- An immutable list: same `O(1)` indexing, ==yellow:no way to add, remove or change items. ?? Tuples have only `count` and `index`. Any "change" means building a new tuple.==
- ==pink:`(5)` is the number 5; `(5,)` is a tuple. ?? The trailing comma is what makes a 1-item tuple. Forgetting it is a common bug when passing `args=(x,)`.== The comma makes the tuple, not the brackets.
- ==green:Hashable, so it can be a dict key or set item: ?? Use tuples for composite keys: grid cells `(r, c)`, memo keys `(i, j)` and edges `(u, v)`.== `seen.add((r, c))`, `memo[(i, j)] = v`. Only if everything inside is hashable too.
- Unpacking: `x, y = point`, `a, b = b, a`, `first, *rest = items`, `for i, (k, v) in enumerate(d.items())`.
- Compared item by item, left to right: ==purple:`sorted(people, key=lambda p: (-p.score, p.name))` sorts by score descending, then name. ?? Negating a number flips its order inside a tuple key, while the name still sorts A to Z.==
- A little smaller and faster to build than a list, because it never reserves spare capacity.

### `str`: an immutable sequence of characters

- ==yellow:Immutable: every "change" builds a new string, `O(n)`. ?? No string method changes the original. Each returns a new string, which is why strings can be dict keys.==
- ==pink:Building with `+=` in a loop is `O(n²)`. ?? Each `+=` copies everything built so far. Over n steps that's about n²/2 character copies.== ==green:Collect pieces in a list, then `"".join(pieces)`. ?? `list.append` is `O(1)*` and `join` is `O(total length)`, so the whole build is linear.==
- `s[i]`, `s[i:j]`, `s[::-1]`, `len(s)`, `sub in s`, `for ch in s`.
- Find: `s.find(sub)` returns -1; `s.index(sub)` raises `ValueError`.
- ==pink:Methods return new strings: ?? `s.strip()` alone does nothing visible. Keep the result: `s = s.strip()`.== write `s = s.strip()`, not just `s.strip()`.
- Split and join: `s.split()` (any whitespace), `s.split(",")`, `",".join(words)`.
- Tests: `s.isdigit()`, `s.isalpha()`, `s.isalnum()`, `s.isspace()`, `s.startswith(p)`.
- Characters as numbers: `ord(c) - ord("a")` gives 0–25, `chr(ord("a") + i)` goes back.
- ==purple:Palindrome: `s == s[::-1]`. Anagram: `Counter(a) == Counter(b)` or `sorted(a) == sorted(b)`. ?? `s[::-1]` builds a reversed copy in `O(n)`. For a two-pointer palindrome check with `O(1)` extra space, compare `s[i]` and `s[~i]`.==
- Change many characters: `chars = list(s)`, edit `chars[i]`, then `"".join(chars)`.

### `dict`: key → value lookup in `O(1)`

- A hash table: ==yellow:`O(1)` average to get, set, delete and test `k in d`. ?? The key's hash points almost straight at its slot. Only with many hash collisions does it degrade toward `O(n)`.== Costs more memory than a list.
- ==blue:Keeps insertion order (Python 3.7+) ?? Iteration, `keys()`, `items()` and `popitem()` all follow insertion order. Older Pythons gave no such guarantee.==, but has no index: `d[0]` means the key `0`.
- ==orange:`d[k]` raises `KeyError` for a missing key. ?? Use `d.get(k)`, `k in d`, `setdefault`, or a `defaultdict`/`Counter` when keys may be missing.== ==green:`d.get(k, default)` doesn't. ?? It returns the default and doesn't insert anything.==
- Counting: `counts[x] = counts.get(x, 0) + 1`, or simply `Counter(items)`.
- Grouping: `groups = defaultdict(list)`, then `groups[key].append(item)`. ==pink:Reading a missing key on a defaultdict creates it. ?? `if dd[k]:` adds `k` with an empty list or 0. Check with `k in dd` when you only want to look.==
- Loop: `for k in d`, `for v in d.values()`, `for k, v in d.items()`. ==orange:Don't add or delete keys while looping over the dict itself. ?? Python raises `RuntimeError: dictionary changed size during iteration`. Loop over `list(d)` instead.==
- ==pink:`k in d` checks keys; `v in d.values()` is an `O(n)` scan. ?? Only keys are hashed. Values are just stored next to them.==
- Keys must be hashable: str, int, tuple, frozenset. Never a list, dict or set.
- Merge: `d.update(other)`, `a | b` (3.9+). Best key: `max(d, key=d.get)`.
- ==purple:Two-sum pattern: store `value → index` and look up `target - x` in `O(1)`. ?? `seen = {}`, then for each `i, x`: if `target - x in seen`, return `seen[target - x], i`; otherwise set `seen[x] = i`. One pass, `O(n)`.==

### `set`: unique items, `O(1)` membership

- A hash table with keys only: ==yellow:`O(1)` average add, remove and `x in st`. ?? Same hash table idea as a dict, but with keys only.==
- ==pink:`{}` is an empty dict. An empty set is `set()`. ?? `type({})` is `dict`. This is one of the most common beginner bugs with sets.==
- ==pink:No order and no indexing: ?? Items are placed by hash, so there's no "first" item and no `st[i]`.== `st[0]` is a `TypeError`, and iteration order is arbitrary.
- `st.add(x)`, `st.discard(x)` (silent), `st.remove(x)` (==orange:`KeyError` ?? `st.remove(x)` and `d[k]` raise `KeyError` when the item or key isn't there.==), `st.pop()` (arbitrary item).
- Set algebra: `a | b` union, `a & b` intersection, `a - b` difference, `a ^ b` in exactly one, `a <= b` subset.
- Dedupe: `set(lst)` loses order; `list(dict.fromkeys(lst))` keeps it.
- ==purple:"Have I seen this before?" (duplicates, cycles, visited nodes in BFS/DFS) is almost always a set. ?? Every graph search keeps a `visited` set, so each node is processed once.==
- Items must be hashable; use `frozenset` for a set of sets. ==pink:`{1, True}` has one item. ?? `True == 1` and `hash(True) == hash(1)`, so the set treats them as the same item. The same goes for `0` and `False`.==

### `collections.deque`: fast at both ends

- A doubly linked list of blocks: ==yellow:`O(1)` append and pop at BOTH ends, `O(n)` in the middle. ?? A chain of 64-item blocks: the ends are always at hand, but the middle has to be walked to.==
- `from collections import deque`; `q = deque([start])`.
- ==green:Queue / BFS: ?? The deque is the standard queue: `append` to enqueue, `popleft` to dequeue.== `q.append(x)` to enqueue, `q.popleft()` to dequeue, `while q:` to loop.
- Stack too: `append` + `pop`. Both ends: `appendleft`, `popleft`.
- ==purple:`deque(maxlen=k)` keeps only the last k items; a monotonic deque gives sliding window max in `O(n)`. ?? Both are classic sliding-window tools. The monotonic deque stores indexes in decreasing value order, so its front is always the window's max.==
- `dq.rotate(k)` shifts right by k; `dq[0]` and `dq[-1]` peek.
- ==pink:No slicing, and `extendleft` reverses its input. ?? `dq[1:3]` is a `TypeError` (use `itertools.islice`). `extendleft([1, 2])` adds 2 in front of 1.==

### NumPy `ndarray`: fixed-size, one dtype, maths in bulk

- A block of raw numbers of ONE dtype: ==green:much less memory than a list, and maths runs in C. ?? There's no Python object per number: 8 bytes per int64 against about 36 for a list item, and loops run as compiled code.==
- Create: `np.array(lst)`, `np.zeros((r, c), dtype=int)`, `np.arange(n)`, `np.linspace(0, 1, 5)`.
- ==yellow:Vectorise: ?? Write operations on whole arrays instead of Python loops. It's shorter and much faster.== `a * 2`, `a + b`, `a[a > 0]`, `a.sum(axis=0)` instead of Python loops.
- ==pink:Same symbols, different meaning than lists: ?? `+`, `*` and `==` work item by item on arrays, but join, repeat and compare-as-a-whole on lists.== `a + b` adds element-wise (lists join), `a * 2` doubles values (lists repeat), `a == b` gives an array of bools.
- ==blue:Slices are views: ?? Basic slicing shares memory with the original, which is fast but means writes go both ways.== `b = a[1:4]; b[0] = 99` also changes `a`. Use `.copy()` when you need a separate array.
- ==pink:`np.append` copies the whole array. ?? Arrays can't grow in place. Calling `np.append` in a loop is `O(n²)`.== Build a Python list in a loop, then call `np.array` once.
- 2-D: `a[r, c]`, `a[:, 0]` (a column), `a.shape`, `a.reshape(r, c)`, `a.T`.
- ==orange:`if a:` raises `ValueError` for 2+ items. ?? NumPy won't guess whether you mean any or all, so say which.== Use `a.any()` or `a.all()`.
- Back to Python: `a.tolist()`.

### `heapq`: always know the smallest

- A min-heap kept inside a normal list: ==yellow:`O(log n)` push and pop, `O(1)` peek at `heap[0]`, `O(n)` heapify. ?? The heap is a binary tree stored in a list. Push and pop fix one root-to-leaf path, which has log n levels.==
- `heapq.heappush(h, x)`, `heapq.heappop(h)`, `heapq.heapify(lst)`, `h[0]`.
- ==purple:Max-heap: push `-x` and negate what you pop. ?? Python's heapq is min-only, and negation turns largest into smallest.==
- ==purple:Top k: keep a heap of size k, or use `heapq.nlargest(k, items)` in `O(n log k)`. ?? Better than sorting (`O(n log n)`) when k is much smaller than n.==
- Priority queue: push `(priority, counter, item)` tuples. ==pink:Without the counter, ties compare the items themselves. ?? If the items aren't comparable (dicts, custom objects), a tie raises `TypeError`. The counter also keeps ties in insertion order.==
- ==pink:Only `heap[0]` is guaranteed; the rest of the list is not sorted. ?? Printing the heap list shows a partial order. `sorted(heap)` or repeated `heappop` gives the real order.==

### Picking the right one

| You need to… | Reach for | Why |
|---|---|---|
| Keep items in order and read by position | `list` | `O(1)` index, `O(1)*` append |
| Push and pop from one end (undo, matching brackets, DFS) | `list` as a stack | `append` / `pop()` are `O(1)` |
| Add at one end, remove from the other (BFS, queues) | `deque` | `popleft()` is `O(1)`, `list.pop(0)` is `O(n)` |
| Check "have I seen x?" many times | `set` | `x in st` is `O(1)`, `x in lst` is `O(n)` |
| Look up a value by a key, count, or group | `dict`, `Counter` or `defaultdict` | `O(1)` get and set |
| Use a group of values as a key, or freeze a record | `tuple`<br>`frozenset` | hashable |
| Repeatedly take the smallest or largest | `heapq` | `O(log n)` per push and pop |
| Keep a list sorted while searching it | `list` + `bisect` | `O(log n)` search, `O(n)` insert |
| Build text from many pieces | `list` + `"".join` | `O(n)` instead of `O(n²)` |
| Do maths on lots of numbers at once | NumPy array | vectorised in C, compact memory |

> ==yellow:**The two families to remember:** ?? Nearly every cost in this lesson comes from one of two layouts: a contiguous array (sequences) or a hash table (dict and set).== sequences (`list`, `tuple`, `str`, `deque`, NumPy arrays) are ==green:fast by position ?? Arrays jump straight to index i: `O(1)`.== and ==pink:slow to search ?? Finding a value means checking items one by one: `O(n)`.==; hash tables (`dict`, `set`) are ==green:fast by key or value ?? Hashing jumps almost straight to the item: `O(1)` on average.== and ==pink:have no positions ?? Hash tables place items by hash, so there's no index i, no slicing and (for sets) no order.==. Ask "do I need position, or do I need lookup?" and the right structure, and its costs, follow.

