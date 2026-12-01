---
id: drill-bisect
title: Drill: bisect
topic: Lesson drills
difficulty: easy
lesson: 25
layout: cells
---

## Prompt
Every `bisect` operation from this section, one cell each. `bisect` is already imported. Every list here is already sorted.

Write each function, then press **▶ Run** (or Shift+Enter). The cell calls it with fixed inputs and shows what it returned next to what was expected, then says **Correct** or **Wrong**. Functions marked **in place** change the argument and need no `return`; the check shows what the argument became. **Show answer** reveals one cell, **Reveal all answers** shows every answer.

## Starter
```python
import bisect

# ---------- find a position ----------
def left_pos(nums, x):    # return the leftmost index where x could go
    pass
def right_pos(nums, x):    # return the rightmost index where x could go (after equal items)
    pass
def contains_sorted(nums, x):    # return True if x is in sorted nums, in O(log n)
    pass
def count_less(nums, x):    # return how many items are smaller than x
    pass
def count_equal(nums, x):    # return how many items equal x, in O(log n)
    pass
# ---------- insert ----------
def insert_sorted(nums, x):    # insert x and keep nums sorted, in place (no return needed)
    pass
def grade(score):    # return the letter for score: below 60 F, 60+ D, 70+ C, 80+ B, 90+ A (use bisect on [60, 70, 80, 90])
    pass
```

## Examples
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj

assert left_pos([1, 3, 3, 5], 3) == 1
assert right_pos([1, 3, 3, 5], 3) == 3
assert contains_sorted([1, 3, 5], 3) == True
assert count_less([1, 3, 3, 5], 3) == 1
assert count_equal([1, 3, 3, 5], 3) == 2
assert after(insert_sorted, [1, 3, 5], 4) == [1, 3, 4, 5]
assert grade(59) == "F"
```

## Tests
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj

assert left_pos([1, 3], 9) == 2
assert contains_sorted([1, 3, 5], 4) == False
assert contains_sorted([1, 3, 5], 9) == False  # past the end
assert count_equal([1, 5], 3) == 0
assert grade(60) == "D"
assert grade(95) == "A"
```

## Hints
- In-place operations are methods or assignments that change the object and return `None`. Everything else returns a value.

## Solution
```python
import bisect

# ---------- find a position ----------
def left_pos(nums, x):    # return the leftmost index where x could go
    return bisect.bisect_left(nums, x)
def right_pos(nums, x):    # return the rightmost index where x could go (after equal items)
    return bisect.bisect_right(nums, x)
def contains_sorted(nums, x):    # return True if x is in sorted nums, in O(log n)
    i = bisect.bisect_left(nums, x)
    return i < len(nums) and nums[i] == x
def count_less(nums, x):    # return how many items are smaller than x
    return bisect.bisect_left(nums, x)
def count_equal(nums, x):    # return how many items equal x, in O(log n)
    return bisect.bisect_right(nums, x) - bisect.bisect_left(nums, x)
# ---------- insert ----------
def insert_sorted(nums, x):    # insert x and keep nums sorted, in place (no return needed)
    bisect.insort(nums, x)
def grade(score):    # return the letter for score: below 60 F, 60+ D, 70+ C, 80+ B, 90+ A (use bisect on [60, 70, 80, 90])
    return "FDCBA"[bisect.bisect_right([60, 70, 80, 90], score)]
```
