---
id: drill-ternary-lambda
title: Drill: ternary expressions and lambda
topic: Lesson drills
difficulty: easy
lesson: 16
layout: cells
---

## Prompt
Every ternary and lambda pattern from this section, one cell each.

Write each function, then press **▶ Run** (or Shift+Enter). The cell calls it with fixed inputs and shows what it returned next to what was expected, then says **Correct** or **Wrong**. Functions marked **in place** change the argument and need no `return`; the check shows what the argument became. **Show answer** reveals one cell, **Reveal all answers** shows every answer.

## Starter
```python
# ---------- ternary ----------
def abs_value(n):    # return n if n >= 0 else -n, in one line
    pass
def parity(n):    # return "even" or "odd" with a ternary
    pass
def clamp(x, lo, hi):    # return x limited to the range lo..hi
    pass
# ---------- lambda ----------
def make_square():    # return a lambda that squares its argument
    pass
def make_adder(n):    # return a lambda that adds n to its argument
    pass
def sort_by_last_char(words):    # return words sorted by their last character
    pass
def max_by_value(d):    # return the key of d with the biggest value, using max and a lambda
    pass
def double_all(nums):    # return every number doubled, using map and a lambda
    pass
def only_positive(nums):    # return the positive numbers, using filter and a lambda
    pass
```

## Examples
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj

assert abs_value(-4) == 4
assert parity(4) == "even"
assert clamp(5, 0, 10) == 5
assert make_square()(5) == 25
assert make_adder(3)(4) == 7
assert sort_by_last_char(["ab", "ca", "bc"]) == ["ca", "ab", "bc"]
assert max_by_value({"a": 1, "b": 5}) == "b"
assert double_all([1, 2]) == [2, 4]
assert only_positive([-1, 2, 0, 3]) == [2, 3]
```

## Tests
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj

assert abs_value(3) == 3
assert parity(7) == "odd"
assert clamp(-3, 0, 10) == 0
assert clamp(99, 0, 10) == 10
```

## Hints
- In-place operations are methods or assignments that change the object and return `None`. Everything else returns a value.

## Solution
```python
# ---------- ternary ----------
def abs_value(n):    # return n if n >= 0 else -n, in one line
    return n if n >= 0 else -n
def parity(n):    # return "even" or "odd" with a ternary
    return "even" if n % 2 == 0 else "odd"
def clamp(x, lo, hi):    # return x limited to the range lo..hi
    return lo if x < lo else hi if x > hi else x
# ---------- lambda ----------
def make_square():    # return a lambda that squares its argument
    return lambda x: x * x
def make_adder(n):    # return a lambda that adds n to its argument
    return lambda x: x + n
def sort_by_last_char(words):    # return words sorted by their last character
    return sorted(words, key=lambda w: w[-1])
def max_by_value(d):    # return the key of d with the biggest value, using max and a lambda
    return max(d, key=lambda k: d[k])
def double_all(nums):    # return every number doubled, using map and a lambda
    return list(map(lambda x: x * 2, nums))
def only_positive(nums):    # return the positive numbers, using filter and a lambda
    return list(filter(lambda x: x > 0, nums))
```
