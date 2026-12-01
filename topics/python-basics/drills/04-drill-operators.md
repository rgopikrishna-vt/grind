---
id: drill-operators
title: Drill: operators
topic: Lesson drills
difficulty: easy
lesson: 4
layout: cells
---

## Prompt
Every arithmetic, comparison, logical and assignment operator from this section, one cell each.

Write each function, then press **▶ Run** (or Shift+Enter). The cell calls it with fixed inputs and shows what it returned next to what was expected, then says **Correct** or **Wrong**. Functions marked **in place** change the argument and need no `return`; the check shows what the argument became. **Show answer** reveals one cell, **Reveal all answers** shows every answer.

## Starter
```python
# ---------- arithmetic ----------
def add(a, b):    # return a plus b
    pass
def divide(a, b):    # return a divided by b (true division)
    pass
def floor_div(a, b):    # return a divided by b, rounded down
    pass
def remainder(a, b):    # return the remainder of a divided by b
    pass
def power(a, b):    # return a to the power b
    pass
def div_and_mod(a, b):    # return (a // b, a % b) in one call
    pass
def is_even(n):    # return True if n is even
    pass
def last_digit(n):    # return the last digit of the non-negative int n
    pass
# ---------- comparison and logic ----------
def in_range(x, lo, hi):    # return True if lo <= x <= hi (one chained comparison)
    pass
def not_equal(a, b):    # return True if a and b differ
    pass
def both(a, b):    # return True only if a and b are both True
    pass
def either(a, b):    # return True if at least one of a, b is True
    pass
def flip(a):    # return the opposite of the bool a
    pass
def same_object(a, b):    # return True if a and b are the SAME object (not just equal)
    pass
# ---------- assignment operators ----------
def bump(x):    # add 1 to x with += and return it
    pass
def triple(x):    # multiply x by 3 with *= and return it
    pass
```

## Examples
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj

assert add(7, 3) == 10
assert divide(7, 2) == 3.5
assert floor_div(7, 3) == 2
assert remainder(7, 3) == 1
assert power(2, 10) == 1024
assert div_and_mod(17, 5) == (3, 2)
assert is_even(4) == True
assert last_digit(1234) == 4
assert in_range(5, 1, 10) == True
assert not_equal(1, 2) == True
assert both(True, True) == True
assert either(False, True) == True
assert flip(True) == False
assert same_object(None, None) == True
assert bump(5) == 6
assert triple(4) == 12
```

## Tests
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj

assert divide(6, 3) == 2.0  # / always gives a float
assert floor_div(-7, 2) == -4  # rounds DOWN, not toward zero
assert remainder(-1, 3) == 2  # Python's % takes the sign of the divisor
assert power(9, 0.5) == 3.0
assert is_even(7) == False
assert in_range(0, 1, 10) == False
assert not_equal(1, 1) == False
assert both(True, False) == False
assert either(False, False) == False
assert same_object([1], [1]) == False  # equal, but two lists
```

## Hints
- In-place operations are methods or assignments that change the object and return `None`. Everything else returns a value.

## Solution
```python
# ---------- arithmetic ----------
def add(a, b):    # return a plus b
    return a + b
def divide(a, b):    # return a divided by b (true division)
    return a / b
def floor_div(a, b):    # return a divided by b, rounded down
    return a // b
def remainder(a, b):    # return the remainder of a divided by b
    return a % b
def power(a, b):    # return a to the power b
    return a ** b
def div_and_mod(a, b):    # return (a // b, a % b) in one call
    return divmod(a, b)
def is_even(n):    # return True if n is even
    return n % 2 == 0
def last_digit(n):    # return the last digit of the non-negative int n
    return n % 10
# ---------- comparison and logic ----------
def in_range(x, lo, hi):    # return True if lo <= x <= hi (one chained comparison)
    return lo <= x <= hi
def not_equal(a, b):    # return True if a and b differ
    return a != b
def both(a, b):    # return True only if a and b are both True
    return a and b
def either(a, b):    # return True if at least one of a, b is True
    return a or b
def flip(a):    # return the opposite of the bool a
    return not a
def same_object(a, b):    # return True if a and b are the SAME object (not just equal)
    return a is b
# ---------- assignment operators ----------
def bump(x):    # add 1 to x with += and return it
    x += 1
    return x
def triple(x):    # multiply x by 3 with *= and return it
    x *= 3
    return x
```
