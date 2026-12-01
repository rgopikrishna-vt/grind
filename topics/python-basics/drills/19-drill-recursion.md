---
id: drill-recursion
title: Drill: recursion
topic: Lesson drills
difficulty: easy
lesson: 19
layout: cells
---

## Prompt
Every recursion pattern from this section, one cell each. Each answer calls itself; no loops.

Write each function, then press **▶ Run** (or Shift+Enter). The cell calls it with fixed inputs and shows what it returned next to what was expected, then says **Correct** or **Wrong**. Functions marked **in place** change the argument and need no `return`; the check shows what the argument became. **Show answer** reveals one cell, **Reveal all answers** shows every answer.

## Starter
```python
# ---------- simple ----------
def factorial(n):    # return n! recursively
    pass
def fib(n):    # return the nth Fibonacci number (fib(0)=0, fib(1)=1) recursively
    pass
def sum_list(nums):    # return the sum of nums recursively
    pass
def reverse_str(s):    # return s reversed, recursively
    pass
def power(b, e):    # return b ** e recursively for e >= 0
    pass
# ---------- trees and lists ----------
def depth(nested):    # return how deeply lists are nested: [] is 1, [[]] is 2, [1, [2, [3]]] is 3
    pass
def flatten(nested):    # return every non-list item of arbitrarily nested lists, in order
    pass
def subsets(items):    # return every subset of items (as lists), in any order
    pass
def binary_search(nums, x, lo=0, hi=None):    # return the index of x in sorted nums, or -1, recursively
    pass
```

## Examples
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj

assert factorial(5) == 120
assert fib(10) == 55
assert sum_list([1, 2, 3]) == 6
assert reverse_str("abc") == "cba"
assert power(2, 10) == 1024
assert depth([1, [2, [3]]]) == 3
assert flatten([1, [2, [3, 4]], 5]) == [1, 2, 3, 4, 5]
assert sorted(subsets([1, 2])) == [[], [1], [1, 2], [2]]
assert binary_search([1, 3, 5, 7], 5) == 2
```

## Tests
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj

assert factorial(0) == 1
assert fib(1) == 1
assert sum_list([]) == 0
assert depth([]) == 1
assert binary_search([1, 3, 5, 7], 4) == -1
```

## Hints
- In-place operations are methods or assignments that change the object and return `None`. Everything else returns a value.

## Solution
```python
# ---------- simple ----------
def factorial(n):    # return n! recursively
    if n <= 1:
        return 1
    return n * factorial(n - 1)
def fib(n):    # return the nth Fibonacci number (fib(0)=0, fib(1)=1) recursively
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)
def sum_list(nums):    # return the sum of nums recursively
    if not nums:
        return 0
    return nums[0] + sum_list(nums[1:])
def reverse_str(s):    # return s reversed, recursively
    if len(s) <= 1:
        return s
    return reverse_str(s[1:]) + s[0]
def power(b, e):    # return b ** e recursively for e >= 0
    if e == 0:
        return 1
    return b * power(b, e - 1)
# ---------- trees and lists ----------
def depth(nested):    # return how deeply lists are nested: [] is 1, [[]] is 2, [1, [2, [3]]] is 3
    return 1 + max((depth(x) for x in nested if isinstance(x, list)), default=0)
def flatten(nested):    # return every non-list item of arbitrarily nested lists, in order
    out = []
    for x in nested:
        if isinstance(x, list):
            out.extend(flatten(x))
        else:
            out.append(x)
    return out
def subsets(items):    # return every subset of items (as lists), in any order
    if not items:
        return [[]]
    rest = subsets(items[1:])
    return rest + [[items[0]] + s for s in rest]
def binary_search(nums, x, lo=0, hi=None):    # return the index of x in sorted nums, or -1, recursively
    if hi is None:
        hi = len(nums) - 1
    if lo > hi:
        return -1
    mid = (lo + hi) // 2
    if nums[mid] == x:
        return mid
    if nums[mid] < x:
        return binary_search(nums, x, mid + 1, hi)
    return binary_search(nums, x, lo, mid - 1)
```
