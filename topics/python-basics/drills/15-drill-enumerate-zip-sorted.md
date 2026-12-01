---
id: drill-enumerate-zip-sorted
title: Drill: enumerate, zip and sorted
topic: Lesson drills
difficulty: easy
lesson: 15
layout: cells
---

## Prompt
Every `enumerate`, `zip` and `sorted` pattern from this section, one cell each.

Write each function, then press **▶ Run** (or Shift+Enter). The cell calls it with fixed inputs and shows what it returned next to what was expected, then says **Correct** or **Wrong**. Functions marked **in place** change the argument and need no `return`; the check shows what the argument became. **Show answer** reveals one cell, **Reveal all answers** shows every answer.

## Starter
```python
# ---------- enumerate ----------
def indexed(items):    # return a list of (index, item) pairs
    pass
def numbered(items):    # return ["1. a", "2. b", ...], counting from 1
    pass
def positions_of(items, x):    # return every index where x appears
    pass
# ---------- zip ----------
def pair_up(a, b):    # return a list of (a[i], b[i]) pairs
    pass
def dot(a, b):    # return the sum of a[i] * b[i]
    pass
def unzip(pairs):    # turn [(1, 'a'), (2, 'b')] into ([1, 2], ['a', 'b'])
    pass
def neighbours(nums):    # return each (nums[i], nums[i+1]) pair
    pass
# ---------- sorted ----------
def sorted_desc(nums):    # return nums sorted largest first
    pass
def by_length(words):    # return words sorted by length
    pass
def by_second(pairs):    # return the pairs sorted by their second item
    pass
def ignore_case(words):    # return words sorted A to Z ignoring case
    pass
def score_then_name(people):    # people are (name, score): sort by score high to low, then name A to Z
    pass
```

## Examples
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj

assert indexed(["a", "b"]) == [(0, "a"), (1, "b")]
assert numbered(["a", "b"]) == ["1. a", "2. b"]
assert positions_of([1, 2, 1], 1) == [0, 2]
assert pair_up([1, 2], ["x", "y"]) == [(1, "x"), (2, "y")]
assert dot([1, 2], [3, 4]) == 11
assert unzip([(1, "a"), (2, "b")]) == ([1, 2], ["a", "b"])
assert neighbours([1, 2, 3]) == [(1, 2), (2, 3)]
assert sorted_desc([3, 1, 2]) == [3, 2, 1]
assert by_length(["banana", "kiwi", "fig"]) == ["fig", "kiwi", "banana"]
assert by_second([("a", 3), ("b", 1)]) == [("b", 1), ("a", 3)]
assert ignore_case(["b", "A", "c"]) == ["A", "b", "c"]
assert score_then_name([("b", 5), ("a", 5), ("c", 9)]) == [("c", 9), ("a", 5), ("b", 5)]
```

## Tests
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj

assert pair_up([1, 2, 3], ["x"]) == [(1, "x")]  # stops at the shortest
```

## Hints
- In-place operations are methods or assignments that change the object and return `None`. Everything else returns a value.

## Solution
```python
# ---------- enumerate ----------
def indexed(items):    # return a list of (index, item) pairs
    return list(enumerate(items))
def numbered(items):    # return ["1. a", "2. b", ...], counting from 1
    return [f"{i}. {x}" for i, x in enumerate(items, 1)]
def positions_of(items, x):    # return every index where x appears
    return [i for i, v in enumerate(items) if v == x]
# ---------- zip ----------
def pair_up(a, b):    # return a list of (a[i], b[i]) pairs
    return list(zip(a, b))
def dot(a, b):    # return the sum of a[i] * b[i]
    return sum(x * y for x, y in zip(a, b))
def unzip(pairs):    # turn [(1, 'a'), (2, 'b')] into ([1, 2], ['a', 'b'])
    nums, letters = zip(*pairs)
    return list(nums), list(letters)
def neighbours(nums):    # return each (nums[i], nums[i+1]) pair
    return list(zip(nums, nums[1:]))
# ---------- sorted ----------
def sorted_desc(nums):    # return nums sorted largest first
    return sorted(nums, reverse=True)
def by_length(words):    # return words sorted by length
    return sorted(words, key=len)
def by_second(pairs):    # return the pairs sorted by their second item
    return sorted(pairs, key=lambda p: p[1])
def ignore_case(words):    # return words sorted A to Z ignoring case
    return sorted(words, key=str.lower)
def score_then_name(people):    # people are (name, score): sort by score high to low, then name A to Z
    return sorted(people, key=lambda p: (-p[1], p[0]))
```
