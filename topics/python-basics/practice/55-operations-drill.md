---
id: operations-drill
title: Drill: basic operations on every data type
topic: Data type operations
difficulty: easy
lesson: 32
layout: cells
---

## Prompt
A syntax drill for the big summary table in section 32. Each cell is one function, and each needs **one line**: the syntax for the operation it names. No algorithms, nothing clever.

Write the line, then press **▶ Run** (or Shift+Enter). The cell calls your function with fixed inputs and shows what it returned next to what was expected, then says **Correct** or **Wrong**.

- Functions that say **in place** change the argument and return nothing. For those, the check shows what the argument became.
- Every other function **returns** the result.
- Stuck? **Show answer** reveals the one line for that cell.

## Starter
```python
from collections import deque

# ---------- list ----------
def list_empty():                 # return an empty list
    pass
def list_append(lst, x):          # add x at the end, in place
    pass
def list_extend(lst, items):      # add every item of items at the end, in place
    pass
def list_insert_front(lst, x):    # add x at the front, in place
    pass
def list_insert_at(lst, i, x):    # add x at index i, in place
    pass
def list_get(lst, i):             # return the item at index i
    pass
def list_last(lst):               # return the last item
    pass
def list_set(lst, i, x):          # overwrite the item at index i with x, in place
    pass
def list_pop_last(lst):           # remove the last item and return it
    pass
def list_pop_at(lst, i):          # remove the item at index i and return it
    pass
def list_remove_value(lst, x):    # remove the first x, in place
    pass
def list_contains(lst, x):        # return True if x is in lst
    pass
def list_index_of(lst, x):        # return the index of the first x
    pass
def list_count(lst, x):           # return how many times x appears
    pass
def list_slice(lst, i, j):        # return the items from index i up to (not including) j
    pass
def list_reversed_copy(lst):      # return a reversed copy (lst unchanged)
    pass
def list_sort_in_place(lst):      # sort lst in place
    pass
def list_sorted_copy(lst):        # return a sorted copy (lst unchanged)
    pass
def list_copy(lst):               # return a shallow copy
    pass
def list_squares(nums):           # list comprehension: the square of every number
    pass
def list_evens(nums):             # list comprehension: only the even numbers
    pass
def list_grid(rows, cols):        # rows x cols grid of 0s, every row a separate list
    pass

# ---------- tuple ----------
def tuple_empty():                # return an empty tuple
    pass
def tuple_one(x):                 # return a tuple holding just x
    pass
def tuple_get(t, i):              # return the item at index i
    pass
def tuple_add(t, x):              # return a NEW tuple with x added at the end
    pass
def tuple_swap(pair):             # pair is (a, b): return (b, a) using unpacking
    pass

# ---------- str ----------
def str_empty():                  # return an empty string
    pass
def str_get(s, i):                # return the character at index i
    pass
def str_add(s, c):                # return a new string with c added at the end
    pass
def str_join(words):              # join the words with a single space between them
    pass
def str_split(s):                 # split s on whitespace into a list of words
    pass
def str_find(s, sub):             # return the index of sub, or -1 if it isn't there
    pass
def str_replace(s, old, new):     # replace every old with new
    pass
def str_reverse(s):               # return s reversed
    pass
def str_without_index(s, i):      # return s without the character at index i
    pass

# ---------- dict ----------
def dict_empty():                 # return an empty dict
    pass
def dict_set(d, k, v):            # add or update key k with value v, in place
    pass
def dict_get(d, k):               # return the value for k (k is always present)
    pass
def dict_get_or(d, k, default):   # return the value for k, or default if k is missing
    pass
def dict_delete(d, k):            # delete key k, in place
    pass
def dict_pop_or_none(d, k):       # remove k and return its value, or None if missing
    pass
def dict_has(d, k):               # return True if k is a key
    pass
def dict_keys(d):                 # return a list of the keys
    pass
def dict_items(d):                # return a list of (key, value) pairs
    pass
def dict_merge(a, b):             # return a NEW dict with a's and b's keys (b wins)
    pass
def dict_count_up(d, x):          # add 1 to d[x], starting from 0 if missing, in place
    pass
def dict_squares(nums):           # dict comprehension: {n: n * n} for every n
    pass
def dict_invert(d):               # dict comprehension: swap keys and values
    pass
def dict_from_lists(keys, vals):  # build a dict pairing keys[i] with vals[i]
    pass

# ---------- set ----------
def set_empty():                  # return an empty set (careful!)
    pass
def set_add(st, x):               # add x, in place
    pass
def set_discard(st, x):           # remove x if present, no error if missing, in place
    pass
def set_has(st, x):               # return True if x is in the set
    pass
def set_union(a, b):              # return the items in a or b
    pass
def set_intersection(a, b):       # return the items in both a and b
    pass
def set_difference(a, b):         # return the items in a but not in b
    pass
def set_dedupe(lst):              # return the distinct items of lst as a set
    pass

# ---------- deque ----------
def deque_empty():                # return an empty deque
    pass
def deque_append(dq, x):          # add x at the right end, in place
    pass
def deque_append_left(dq, x):     # add x at the left end, in place
    pass
def deque_pop(dq):                # remove and return the rightmost item
    pass
def deque_pop_left(dq):           # remove and return the leftmost item
    pass
def deque_peek_left(dq):          # return the leftmost item without removing it
    pass
def deque_last_k(k):              # return an empty deque that keeps only the last k items
    pass
```

## Examples
```python
# One check per function: each runs with the cell for that function.
# after(fn, obj, *args) calls fn(obj, *args) and returns obj, to check in-place changes.
def after(fn, obj, *args):
    fn(obj, *args)
    return obj

assert list_empty() == []
assert after(list_append, [1, 2], 3) == [1, 2, 3]
assert after(list_extend, [1], [2, 3]) == [1, 2, 3]
assert after(list_insert_front, [2, 3], 1) == [1, 2, 3]
assert after(list_insert_at, [1, 3], 1, 2) == [1, 2, 3]
assert list_get([10, 20, 30], 1) == 20
assert list_last([10, 20, 30]) == 30
assert after(list_set, [1, 2, 3], 0, 9) == [9, 2, 3]
assert list_pop_last([1, 2, 3]) == 3
assert list_pop_at([1, 2, 3], 0) == 1
assert after(list_remove_value, [1, 2, 1], 1) == [2, 1]
assert list_contains([1, 2], 2) == True
assert list_index_of(["a", "b", "b"], "b") == 1
assert list_count([1, 2, 1, 1], 1) == 3
assert list_slice([0, 1, 2, 3, 4], 1, 3) == [1, 2]
assert list_reversed_copy([1, 2, 3]) == [3, 2, 1]
assert after(list_sort_in_place, [3, 1, 2]) == [1, 2, 3]
assert list_sorted_copy([3, 1, 2]) == [1, 2, 3]
assert list_copy([1, 2]) == [1, 2]
assert list_squares([1, 2, 3]) == [1, 4, 9]
assert list_evens([1, 2, 3, 4]) == [2, 4]
assert list_grid(2, 3) == [[0, 0, 0], [0, 0, 0]]

assert tuple_empty() == ()
assert tuple_one(5) == (5,)
assert tuple_get((7, 8, 9), 2) == 9
assert tuple_add((1, 2), 3) == (1, 2, 3)
assert tuple_swap((1, 2)) == (2, 1)

assert str_empty() == ""
assert str_get("hello", 1) == "e"
assert str_add("ab", "c") == "abc"
assert str_join(["a", "b", "c"]) == "a b c"
assert str_split("  to be  or ") == ["to", "be", "or"]
assert str_find("hello", "ll") == 2
assert str_replace("a-b-c", "-", "+") == "a+b+c"
assert str_reverse("abc") == "cba"
assert str_without_index("abcd", 1) == "acd"

assert dict_empty() == {}
assert after(dict_set, {"a": 1}, "b", 2) == {"a": 1, "b": 2}
assert dict_get({"a": 1}, "a") == 1
assert dict_get_or({"a": 1}, "z", 0) == 0
assert after(dict_delete, {"a": 1, "b": 2}, "a") == {"b": 2}
assert dict_pop_or_none({"a": 1}, "a") == 1
assert dict_has({"a": 1}, "a") == True
assert dict_keys({"a": 1, "b": 2}) == ["a", "b"]
assert dict_items({"a": 1, "b": 2}) == [("a", 1), ("b", 2)]
assert dict_merge({"x": 1, "y": 2}, {"y": 9, "z": 3}) == {"x": 1, "y": 9, "z": 3}
assert after(dict_count_up, {"a": 1}, "a") == {"a": 2}
assert dict_squares([1, 2, 3]) == {1: 1, 2: 4, 3: 9}
assert dict_invert({"a": 1, "b": 2}) == {1: "a", 2: "b"}
assert dict_from_lists(["a", "b"], [1, 2]) == {"a": 1, "b": 2}

assert set_empty() == set()
assert after(set_add, {1}, 2) == {1, 2}
assert after(set_discard, {1, 2}, 2) == {1}
assert set_has({1, 2}, 2) == True
assert set_union({1, 2}, {2, 3}) == {1, 2, 3}
assert set_intersection({1, 2}, {2, 3}) == {2}
assert set_difference({1, 2}, {2, 3}) == {1}
assert set_dedupe([1, 1, 2, 3, 3]) == {1, 2, 3}

assert deque_empty() == deque()
assert after(deque_append, deque([1]), 2) == deque([1, 2])
assert after(deque_append_left, deque([1]), 0) == deque([0, 1])
assert deque_pop(deque([1, 2, 3])) == 3
assert deque_pop_left(deque([1, 2, 3])) == 1
assert deque_peek_left(deque([1, 2, 3])) == 1
assert deque_last_k(2).maxlen == 2
```

## Tests
```python
# Edge cases, checked after the examples.
def after(fn, obj, *args):
    fn(obj, *args)
    return obj

def rows_are_separate(grid):
    grid[0][0] = 1
    return grid

assert type(list_empty()) is list  # must be a list, not just something empty
assert after(list_append, [1], [2, 3]) == [1, [2, 3]]  # append adds one item, even a list
assert after(list_pop_last, [1, 2, 3]) == [1, 2]  # the item is gone from the list
assert after(list_pop_at, [1, 2, 3], 0) == [2, 3]  # the item is gone from the list
assert list_contains([1, 2], 5) == False  # missing item
assert list_copy([1, 2]) is not list_copy([1, 2])  # a new list each time
assert rows_are_separate(list_grid(2, 3)) == [[1, 0, 0], [0, 0, 0]]  # [[0] * cols] * rows shares one row
assert type(tuple_empty()) is tuple  # must be a tuple
assert str_find("hello", "z") == -1  # missing gives -1, not an error
assert after(dict_set, {"a": 1}, "a", 5) == {"a": 5}  # an existing key is updated
assert dict_get_or({"a": 1}, "a", 0) == 1  # a present key ignores the default
assert dict_pop_or_none({}, "a") == None  # missing key: no KeyError
assert after(dict_pop_or_none, {"a": 1}, "a") == {}  # the key is gone
assert dict_has({"a": 1}, 1) == False  # checks keys, not values
assert after(dict_count_up, {}, "a") == {"a": 1}  # a missing key starts from 0
assert type(set_empty()) is set  # {} is a dict, not a set
assert after(set_add, {1}, 1) == {1}  # adding a duplicate changes nothing
assert after(set_discard, {1}, 99) == {1}  # missing item: no error
assert set_has({1, 2}, 3) == False  # missing item
assert type(deque_empty()) is deque  # must be a deque
assert after(deque_pop, deque([1, 2, 3])) == deque([1, 2])  # the item is gone
assert after(deque_pop_left, deque([1, 2, 3])) == deque([2, 3])  # the item is gone
assert after(deque_peek_left, deque([1, 2, 3])) == deque([1, 2, 3])  # peeking must not remove it
```

## Hints
- In-place operations are methods on the object: `lst.append(x)`, `d[k] = v`, `st.add(x)`. They return `None`, so don't `return` them.
- Copies and new values use slicing or built-ins: `lst[::-1]`, `sorted(lst)`, `s[:i] + s[i+1:]`, `a | b`.
- Two traps: `{}` is an empty dict, not a set, and `(x)` is not a tuple, but `(x,)` is.
- Comprehensions: `[expr for x in items if cond]` for lists, `{key: value for x in items}` for dicts.

## Solution
```python
from collections import deque

# ---------- list ----------
def list_empty():                 # return an empty list
    return []
def list_append(lst, x):          # add x at the end, in place
    lst.append(x)
def list_extend(lst, items):      # add every item of items at the end, in place
    lst.extend(items)
def list_insert_front(lst, x):    # add x at the front, in place
    lst.insert(0, x)
def list_insert_at(lst, i, x):    # add x at index i, in place
    lst.insert(i, x)
def list_get(lst, i):             # return the item at index i
    return lst[i]
def list_last(lst):               # return the last item
    return lst[-1]
def list_set(lst, i, x):          # overwrite the item at index i with x, in place
    lst[i] = x
def list_pop_last(lst):           # remove the last item and return it
    return lst.pop()
def list_pop_at(lst, i):          # remove the item at index i and return it
    return lst.pop(i)
def list_remove_value(lst, x):    # remove the first x, in place
    lst.remove(x)
def list_contains(lst, x):        # return True if x is in lst
    return x in lst
def list_index_of(lst, x):        # return the index of the first x
    return lst.index(x)
def list_count(lst, x):           # return how many times x appears
    return lst.count(x)
def list_slice(lst, i, j):        # return the items from index i up to (not including) j
    return lst[i:j]
def list_reversed_copy(lst):      # return a reversed copy (lst unchanged)
    return lst[::-1]
def list_sort_in_place(lst):      # sort lst in place
    lst.sort()
def list_sorted_copy(lst):        # return a sorted copy (lst unchanged)
    return sorted(lst)
def list_copy(lst):               # return a shallow copy
    return lst.copy()
def list_squares(nums):           # list comprehension: the square of every number
    return [n * n for n in nums]
def list_evens(nums):             # list comprehension: only the even numbers
    return [n for n in nums if n % 2 == 0]
def list_grid(rows, cols):        # rows x cols grid of 0s, every row a separate list
    return [[0] * cols for _ in range(rows)]

# ---------- tuple ----------
def tuple_empty():                # return an empty tuple
    return ()
def tuple_one(x):                 # return a tuple holding just x
    return (x,)
def tuple_get(t, i):              # return the item at index i
    return t[i]
def tuple_add(t, x):              # return a NEW tuple with x added at the end
    return t + (x,)
def tuple_swap(pair):             # pair is (a, b): return (b, a) using unpacking
    a, b = pair
    return b, a

# ---------- str ----------
def str_empty():                  # return an empty string
    return ""
def str_get(s, i):                # return the character at index i
    return s[i]
def str_add(s, c):                # return a new string with c added at the end
    return s + c
def str_join(words):              # join the words with a single space between them
    return " ".join(words)
def str_split(s):                 # split s on whitespace into a list of words
    return s.split()
def str_find(s, sub):             # return the index of sub, or -1 if it isn't there
    return s.find(sub)
def str_replace(s, old, new):     # replace every old with new
    return s.replace(old, new)
def str_reverse(s):               # return s reversed
    return s[::-1]
def str_without_index(s, i):      # return s without the character at index i
    return s[:i] + s[i + 1:]

# ---------- dict ----------
def dict_empty():                 # return an empty dict
    return {}
def dict_set(d, k, v):            # add or update key k with value v, in place
    d[k] = v
def dict_get(d, k):               # return the value for k (k is always present)
    return d[k]
def dict_get_or(d, k, default):   # return the value for k, or default if k is missing
    return d.get(k, default)
def dict_delete(d, k):            # delete key k, in place
    del d[k]
def dict_pop_or_none(d, k):       # remove k and return its value, or None if missing
    return d.pop(k, None)
def dict_has(d, k):               # return True if k is a key
    return k in d
def dict_keys(d):                 # return a list of the keys
    return list(d)
def dict_items(d):                # return a list of (key, value) pairs
    return list(d.items())
def dict_merge(a, b):             # return a NEW dict with a's and b's keys (b wins)
    return a | b
def dict_count_up(d, x):          # add 1 to d[x], starting from 0 if missing, in place
    d[x] = d.get(x, 0) + 1
def dict_squares(nums):           # dict comprehension: {n: n * n} for every n
    return {n: n * n for n in nums}
def dict_invert(d):               # dict comprehension: swap keys and values
    return {v: k for k, v in d.items()}
def dict_from_lists(keys, vals):  # build a dict pairing keys[i] with vals[i]
    return dict(zip(keys, vals))

# ---------- set ----------
def set_empty():                  # return an empty set (careful!)
    return set()
def set_add(st, x):               # add x, in place
    st.add(x)
def set_discard(st, x):           # remove x if present, no error if missing, in place
    st.discard(x)
def set_has(st, x):               # return True if x is in the set
    return x in st
def set_union(a, b):              # return the items in a or b
    return a | b
def set_intersection(a, b):       # return the items in both a and b
    return a & b
def set_difference(a, b):         # return the items in a but not in b
    return a - b
def set_dedupe(lst):              # return the distinct items of lst as a set
    return set(lst)

# ---------- deque ----------
def deque_empty():                # return an empty deque
    return deque()
def deque_append(dq, x):          # add x at the right end, in place
    dq.append(x)
def deque_append_left(dq, x):     # add x at the left end, in place
    dq.appendleft(x)
def deque_pop(dq):                # remove and return the rightmost item
    return dq.pop()
def deque_pop_left(dq):           # remove and return the leftmost item
    return dq.popleft()
def deque_peek_left(dq):          # return the leftmost item without removing it
    return dq[0]
def deque_last_k(k):              # return an empty deque that keeps only the last k items
    return deque(maxlen=k)
```

## Explanation
Every line here is a row of the table in section 32. Worth re-checking the ones that trip people up: `set()` (not `{}`), `(x,)` (not `(x)`), `lst.sort()` returning `None`, `d.get(k, default)` and `d.pop(k, None)` for missing keys, and the grid comprehension, which builds a fresh row each time instead of `[[0] * cols] * rows`.

`tuple_swap` can be one line too: `return pair[::-1]`, or `return pair[1], pair[0]`. `dict_merge` with `a | b` needs Python 3.9+; `{**a, **b}` works everywhere.
