---
id: drill-comprehensions
title: Drill: comprehensions and generator expressions
topic: Lesson drills
difficulty: easy
lesson: 17
layout: cells
---

## Prompt
Every comprehension form from this section, one cell each. Each answer is one comprehension.

Write each function, then press **▶ Run** (or Shift+Enter). The cell calls it with fixed inputs and shows what it returned next to what was expected, then says **Correct** or **Wrong**. Functions marked **in place** change the argument and need no `return`; the check shows what the argument became. **Show answer** reveals one cell, **Reveal all answers** shows every answer.

## Starter
```python
# ---------- list ----------
def squares(n):    # list comprehension: the squares of 0..n-1
    pass
def evens(nums):    # list comprehension: only the even numbers
    pass
def labels(nums):    # list comprehension: "even" or "odd" for every number (if/else goes BEFORE for)
    pass
def flatten(grid):    # list comprehension: every item of a list of lists, in order
    pass
def upper_words(words):    # list comprehension: every word in upper case
    pass
# ---------- dict and set ----------
def word_lengths(words):    # dict comprehension: word -> its length
    pass
def invert(d):    # dict comprehension: swap keys and values
    pass
def first_letters(words):    # set comprehension: the distinct first letters
    pass
# ---------- generators ----------
def sum_of_squares(n):    # return the sum of i*i for i in 0..n-1 using a generator expression (no list)
    pass
def any_negative(nums):    # return True if any number is negative (any + generator)
    pass
def all_short(words, k):    # return True if every word is shorter than k (all + generator)
    pass
def gen_squares(n):    # return a GENERATOR (not a list) of the squares of 0..n-1
    pass
```

## Examples
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj

assert squares(4) == [0, 1, 4, 9]
assert evens([1, 2, 3, 4]) == [2, 4]
assert labels([1, 2]) == ["odd", "even"]
assert flatten([[1, 2], [3]]) == [1, 2, 3]
assert upper_words(["a", "b"]) == ["A", "B"]
assert word_lengths(["hi", "yes"]) == {"hi": 2, "yes": 3}
assert invert({"a": 1}) == {1: "a"}
assert first_letters(["apple", "avocado", "kiwi"]) == {"a", "k"}
assert sum_of_squares(4) == 14
assert any_negative([1, -2]) == True
assert all_short(["a", "bb"], 3) == True
assert list(gen_squares(3)) == [0, 1, 4]
```

## Tests
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj

assert any_negative([1, 2]) == False
assert all_short(["abc"], 3) == False
assert not isinstance(gen_squares(3), list)  # round brackets make a generator
```

## Hints
- In-place operations are methods or assignments that change the object and return `None`. Everything else returns a value.

## Solution
```python
# ---------- list ----------
def squares(n):    # list comprehension: the squares of 0..n-1
    return [i * i for i in range(n)]
def evens(nums):    # list comprehension: only the even numbers
    return [n for n in nums if n % 2 == 0]
def labels(nums):    # list comprehension: "even" or "odd" for every number (if/else goes BEFORE for)
    return ["even" if n % 2 == 0 else "odd" for n in nums]
def flatten(grid):    # list comprehension: every item of a list of lists, in order
    return [x for row in grid for x in row]
def upper_words(words):    # list comprehension: every word in upper case
    return [w.upper() for w in words]
# ---------- dict and set ----------
def word_lengths(words):    # dict comprehension: word -> its length
    return {w: len(w) for w in words}
def invert(d):    # dict comprehension: swap keys and values
    return {v: k for k, v in d.items()}
def first_letters(words):    # set comprehension: the distinct first letters
    return {w[0] for w in words}
# ---------- generators ----------
def sum_of_squares(n):    # return the sum of i*i for i in 0..n-1 using a generator expression (no list)
    return sum(i * i for i in range(n))
def any_negative(nums):    # return True if any number is negative (any + generator)
    return any(n < 0 for n in nums)
def all_short(words, k):    # return True if every word is shorter than k (all + generator)
    return all(len(w) < k for w in words)
def gen_squares(n):    # return a GENERATOR (not a list) of the squares of 0..n-1
    return (i * i for i in range(n))
```
