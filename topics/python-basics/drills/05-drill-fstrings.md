---
id: drill-fstrings
title: Drill: f-strings and formatting
topic: Lesson drills
difficulty: easy
lesson: 5
layout: cells
---

## Prompt
Every f-string and formatting trick from this section, one cell each. (`input()` can't be checked automatically, so it isn't here.)

Write each function, then press **▶ Run** (or Shift+Enter). The cell calls it with fixed inputs and shows what it returned next to what was expected, then says **Correct** or **Wrong**. Functions marked **in place** change the argument and need no `return`; the check shows what the argument became. **Show answer** reveals one cell, **Reveal all answers** shows every answer.

## Starter
```python
# ---------- f-strings ----------
def greet(name):    # return "Hello, NAME!" using an f-string
    pass
def next_year(age):    # return "Next year: N" where N is age + 1
    pass
def money(x):    # return x with exactly 2 decimal places, as a string
    pass
def pad_number(n):    # return n as a 3-digit string with leading zeros
    pass
def thousands(n):    # return n with commas between thousands
    pass
def percent(x):    # return the fraction x as a whole percentage, like 25%
    pass
def debug(x):    # return "x=VALUE" using the f-string = shortcut
    pass
def right_align(s, width):    # return s right-aligned in a field of the given width
    pass
```

## Examples
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj

assert greet("Ann") == "Hello, Ann!"
assert next_year(27) == "Next year: 28"
assert money(3.14159) == "3.14"
assert pad_number(7) == "007"
assert thousands(1234567) == "1,234,567"
assert percent(0.25) == "25%"
assert debug(5) == "x=5"
assert right_align("ab", 5) == "   ab"
```

## Tests
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj

assert money(2) == "2.00"
```

## Hints
- In-place operations are methods or assignments that change the object and return `None`. Everything else returns a value.

## Solution
```python
# ---------- f-strings ----------
def greet(name):    # return "Hello, NAME!" using an f-string
    return f"Hello, {name}!"
def next_year(age):    # return "Next year: N" where N is age + 1
    return f"Next year: {age + 1}"
def money(x):    # return x with exactly 2 decimal places, as a string
    return f"{x:.2f}"
def pad_number(n):    # return n as a 3-digit string with leading zeros
    return f"{n:03d}"
def thousands(n):    # return n with commas between thousands
    return f"{n:,}"
def percent(x):    # return the fraction x as a whole percentage, like 25%
    return f"{x:.0%}"
def debug(x):    # return "x=VALUE" using the f-string = shortcut
    return f"{x=}"
def right_align(s, width):    # return s right-aligned in a field of the given width
    return f"{s:>{width}}"
```
