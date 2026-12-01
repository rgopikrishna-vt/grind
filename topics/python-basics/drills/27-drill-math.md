---
id: drill-math
title: Drill: the math module
topic: Lesson drills
difficulty: easy
lesson: 27
layout: cells
---

## Prompt
Every `math` function from this section, one cell each. `math` is already imported.

Write each function, then press **▶ Run** (or Shift+Enter). The cell calls it with fixed inputs and shows what it returned next to what was expected, then says **Correct** or **Wrong**. Functions marked **in place** change the argument and need no `return`; the check shows what the argument became. **Show answer** reveals one cell, **Reveal all answers** shows every answer.

## Starter
```python
import math

# ---------- rounding ----------
def round_down(x):    # return x rounded down to an int
    pass
def round_up(x):    # return x rounded up to an int
    pass
def pages(items, per_page):    # return how many pages hold all items (ceiling division, no floats)
    pass
def round_2(x):    # return x rounded to 2 decimal places
    pass
# ---------- numbers ----------
def root(x):    # return the square root of x as a float
    pass
def int_root(n):    # return the integer square root of n (rounded down, exact)
    pass
def gcd(a, b):    # return the greatest common divisor
    pass
def lcm(a, b):    # return the least common multiple
    pass
def choose(n, k):    # return the number of ways to choose k items from n
    pass
def fact(n):    # return n! using math
    pass
def close_enough(a, b):    # return True if floats a and b are equal up to rounding error
    pass
def infinity():    # return positive infinity (a starting value for a running minimum)
    pass
def mod_power(b, e, m):    # return (b ** e) % m quickly with the three-argument pow
    pass
```

## Examples
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj

assert round_down(2.7) == 2
assert round_up(2.1) == 3
assert pages(10, 3) == 4
assert round_2(3.14159) == 3.14
assert root(16) == 4.0
assert int_root(17) == 4
assert gcd(12, 18) == 6
assert lcm(4, 6) == 12
assert choose(5, 2) == 10
assert fact(5) == 120
assert close_enough(0.1 + 0.2, 0.3) == True  # 0.1 + 0.2 == 0.3 is False
assert infinity() > 10 ** 100
assert mod_power(2, 10, 1000) == 24
```

## Tests
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj

assert round_down(-2.1) == -3
assert pages(9, 3) == 3
```

## Hints
- In-place operations are methods or assignments that change the object and return `None`. Everything else returns a value.

## Solution
```python
import math

# ---------- rounding ----------
def round_down(x):    # return x rounded down to an int
    return math.floor(x)
def round_up(x):    # return x rounded up to an int
    return math.ceil(x)
def pages(items, per_page):    # return how many pages hold all items (ceiling division, no floats)
    return -(-items // per_page)
def round_2(x):    # return x rounded to 2 decimal places
    return round(x, 2)
# ---------- numbers ----------
def root(x):    # return the square root of x as a float
    return math.sqrt(x)
def int_root(n):    # return the integer square root of n (rounded down, exact)
    return math.isqrt(n)
def gcd(a, b):    # return the greatest common divisor
    return math.gcd(a, b)
def lcm(a, b):    # return the least common multiple
    return math.lcm(a, b)
def choose(n, k):    # return the number of ways to choose k items from n
    return math.comb(n, k)
def fact(n):    # return n! using math
    return math.factorial(n)
def close_enough(a, b):    # return True if floats a and b are equal up to rounding error
    return math.isclose(a, b)
def infinity():    # return positive infinity (a starting value for a running minimum)
    return math.inf
def mod_power(b, e, m):    # return (b ** e) % m quickly with the three-argument pow
    return pow(b, e, m)
```
