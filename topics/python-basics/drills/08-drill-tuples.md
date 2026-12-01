---
id: drill-tuples
title: Drill: every tuple operation
topic: Lesson drills
difficulty: easy
lesson: 8
layout: cells
---

## Prompt
Every tuple operation from this section, one cell each. Tuples are **immutable**: nothing here changes a tuple in place.

Write each function, then press **▶ Run** (or Shift+Enter). The cell calls it with fixed inputs and shows what it returned next to what was expected, then says **Correct** or **Wrong**. Functions marked **in place** change the argument and need no `return`; the check shows what the argument became. **Show answer** reveals one cell, **Reveal all answers** shows every answer.

## Starter
```python
# ---------- create ----------
def tuple_empty():    # return an empty tuple
    pass
def tuple_one(x):    # return a tuple holding just x
    pass
def tuple_pair(a, b):    # return the tuple (a, b)
    pass
def tuple_from_list(lst):    # return the items of lst as a tuple
    pass
# ---------- read ----------
def tuple_get(t, i):    # return the item at index i
    pass
def tuple_len(t):    # return the number of items
    pass
def tuple_contains(t, x):    # return True if x is in t
    pass
def tuple_index_of(t, x):    # return the index of the first x
    pass
def tuple_count(t, x):    # return how many times x appears
    pass
def tuple_slice(t, i, j):    # return the items from i up to (not including) j, as a tuple
    pass
# ---------- new tuples ----------
def tuple_add(t, x):    # return a NEW tuple with x added at the end
    pass
def tuple_sorted(t):    # return a sorted tuple
    pass
def tuple_reversed(t):    # return t reversed
    pass
# ---------- unpacking ----------
def tuple_swap(pair):    # pair is (a, b): return (b, a) using unpacking
    pass
def tuple_first_rest(t):    # return (first item, list of the rest) using star unpacking
    pass
def swap_values(a, b):    # return (b, a) by swapping a and b in one line, then returning a, b
    pass
# ---------- hashing ----------
def point_lookup(points, r, c):    # points is a dict keyed by (row, col): return the value at (r, c)
    pass
def is_hashable(t):    # return True if t can be hashed (try hash(t); a TypeError means False)
    pass
def tuple_less(a, b):    # return True if tuple a sorts before tuple b
    pass
```

## Examples
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj

assert tuple_empty() == ()
assert tuple_one(5) == (5,)
assert tuple_pair(3, 4) == (3, 4)
assert tuple_from_list([1, 2]) == (1, 2)
assert tuple_get((7, 8, 9), 2) == 9
assert tuple_len((1, 2, 3)) == 3
assert tuple_contains((1, 2), 2) == True
assert tuple_index_of((5, 6, 6), 6) == 1
assert tuple_count((1, 2, 1), 1) == 2
assert tuple_slice((0, 1, 2, 3), 1, 3) == (1, 2)
assert tuple_add((1, 2), 3) == (1, 2, 3)
assert tuple_sorted((3, 1, 2)) == (1, 2, 3)
assert tuple_reversed((1, 2, 3)) == (3, 2, 1)
assert tuple_swap((1, 2)) == (2, 1)
assert tuple_first_rest((1, 2, 3)) == (1, [2, 3])
assert swap_values(1, 2) == (2, 1)
assert point_lookup({(0, 1): "A"}, 0, 1) == "A"
assert is_hashable((1, 2)) == True
assert tuple_less((1, 5), (2, 0)) == True  # compared item by item
```

## Tests
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj

assert type(tuple_empty()) is tuple  # must be a tuple
assert type(tuple_one(5)) is tuple  # (5) is just 5
assert tuple_contains((1, 2), 5) == False
assert type(tuple_sorted((2, 1))) is tuple  # sorted() gives a list
assert tuple_first_rest((1,)) == (1, [])
assert is_hashable((1, [2])) == False  # a list inside makes it unhashable
assert tuple_less((1, 5), (1, 2)) == False
```

## Hints
- In-place operations are methods or assignments that change the object and return `None`. Everything else returns a value.

## Solution
```python
# ---------- create ----------
def tuple_empty():    # return an empty tuple
    return ()
def tuple_one(x):    # return a tuple holding just x
    return (x,)
def tuple_pair(a, b):    # return the tuple (a, b)
    return a, b
def tuple_from_list(lst):    # return the items of lst as a tuple
    return tuple(lst)
# ---------- read ----------
def tuple_get(t, i):    # return the item at index i
    return t[i]
def tuple_len(t):    # return the number of items
    return len(t)
def tuple_contains(t, x):    # return True if x is in t
    return x in t
def tuple_index_of(t, x):    # return the index of the first x
    return t.index(x)
def tuple_count(t, x):    # return how many times x appears
    return t.count(x)
def tuple_slice(t, i, j):    # return the items from i up to (not including) j, as a tuple
    return t[i:j]
# ---------- new tuples ----------
def tuple_add(t, x):    # return a NEW tuple with x added at the end
    return t + (x,)
def tuple_sorted(t):    # return a sorted tuple
    return tuple(sorted(t))
def tuple_reversed(t):    # return t reversed
    return t[::-1]
# ---------- unpacking ----------
def tuple_swap(pair):    # pair is (a, b): return (b, a) using unpacking
    a, b = pair
    return b, a
def tuple_first_rest(t):    # return (first item, list of the rest) using star unpacking
    first, *rest = t
    return first, rest
def swap_values(a, b):    # return (b, a) by swapping a and b in one line, then returning a, b
    a, b = b, a
    return a, b
# ---------- hashing ----------
def point_lookup(points, r, c):    # points is a dict keyed by (row, col): return the value at (r, c)
    return points[(r, c)]
def is_hashable(t):    # return True if t can be hashed (try hash(t); a TypeError means False)
    try:
        hash(t)
        return True
    except TypeError:
        return False
def tuple_less(a, b):    # return True if tuple a sorts before tuple b
    return a < b
```
