---
id: drill-lists
title: Drill: every list operation
topic: Lesson drills
difficulty: easy
lesson: 7
layout: cells
---

## Prompt
Every list operation from this section and the big summary table, one cell each.

Write each function, then press **▶ Run** (or Shift+Enter). The cell calls it with fixed inputs and shows what it returned next to what was expected, then says **Correct** or **Wrong**. Functions marked **in place** change the argument and need no `return`; the check shows what the argument became. **Show answer** reveals one cell, **Reveal all answers** shows every answer.

## Starter
```python
# ---------- create ----------
def list_empty():    # return an empty list
    pass
def list_from_range(n):    # return the list [0, 1, ..., n-1]
    pass
def list_of_zeros(n):    # return a list of n zeros
    pass
def list_grid(rows, cols):    # return a rows x cols grid of 0s, every row a separate list
    pass
# ---------- add ----------
def list_append(lst, x):    # add x at the end, in place (no return needed)
    pass
def list_extend(lst, items):    # add every item of items at the end, in place (no return needed)
    pass
def list_insert_front(lst, x):    # add x at the front, in place (no return needed)
    pass
def list_insert_at(lst, i, x):    # add x at index i, in place (no return needed)
    pass
def list_concat(a, b):    # return a NEW list: a's items then b's (a and b unchanged)
    pass
# ---------- remove ----------
def list_pop_last(lst):    # remove the last item and return it
    pass
def list_pop_at(lst, i):    # remove the item at index i and return it
    pass
def list_delete_at(lst, i):    # delete the item at index i, in place (no return needed)
    pass
def list_remove_value(lst, x):    # remove the first x (by value), in place (no return needed)
    pass
def list_delete_slice(lst, i, j):    # delete the items from index i up to (not including) j, in place (no return needed)
    pass
def list_clear(lst):    # remove every item, in place (no return needed)
    pass
# ---------- read and search ----------
def list_len(lst):    # return the number of items
    pass
def list_get(lst, i):    # return the item at index i
    pass
def list_last(lst):    # return the last item
    pass
def list_set(lst, i, x):    # overwrite the item at index i with x, in place (no return needed)
    pass
def list_contains(lst, x):    # return True if x is in lst
    pass
def list_index_of(lst, x):    # return the index of the first x
    pass
def list_count(lst, x):    # return how many times x appears
    pass
def list_slice(lst, i, j):    # return the items from index i up to (not including) j
    pass
def list_every_other(lst):    # return every second item, starting with the first
    pass
# ---------- update and reorder ----------
def list_replace_slice(lst, i, j, items):    # replace lst[i:j] with the items, in place (no return needed)
    pass
def list_sort_in_place(lst):    # sort lst, in place (no return needed)
    pass
def list_sort_desc(lst):    # sort lst from largest to smallest, in place (no return needed)
    pass
def list_sort_by_len(words):    # sort words by length, shortest first, in place (no return needed)
    pass
def list_sorted_copy(lst):    # return a sorted copy (lst unchanged)
    pass
def list_reverse_in_place(lst):    # reverse lst, in place (no return needed)
    pass
def list_reversed_copy(lst):    # return a reversed copy (lst unchanged)
    pass
# ---------- whole list ----------
def list_copy(lst):    # return a shallow copy
    pass
def list_min_max_sum(lst):    # return (smallest, largest, total) as a tuple
    pass
def list_longest(words):    # return the longest word (use max with a key)
    pass
def list_index_pairs(lst):    # return a list of (index, item) pairs
    pass
def list_squares(nums):    # list comprehension: the square of every number
    pass
def list_evens(nums):    # list comprehension: only the even numbers
    pass
```

## Examples
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj
def rows_are_separate(grid):
    grid[0][0] = 1
    return grid

assert list_empty() == []
assert list_from_range(4) == [0, 1, 2, 3]
assert list_of_zeros(3) == [0, 0, 0]
assert list_grid(2, 3) == [[0, 0, 0], [0, 0, 0]]
assert after(list_append, [1, 2], 3) == [1, 2, 3]
assert after(list_extend, [1], [2, 3]) == [1, 2, 3]
assert after(list_insert_front, [2, 3], 1) == [1, 2, 3]
assert after(list_insert_at, [1, 3], 1, 2) == [1, 2, 3]
assert list_concat([1], [2, 3]) == [1, 2, 3]
assert list_pop_last([1, 2, 3]) == 3
assert list_pop_at([1, 2, 3], 0) == 1
assert after(list_delete_at, [1, 2, 3], 1) == [1, 3]
assert after(list_remove_value, [1, 2, 1], 1) == [2, 1]  # only the first match
assert after(list_delete_slice, [0, 1, 2, 3, 4], 1, 3) == [0, 3, 4]
assert after(list_clear, [1, 2, 3]) == []
assert list_len([1, 2, 3]) == 3
assert list_get([10, 20, 30], 1) == 20
assert list_last([10, 20, 30]) == 30
assert after(list_set, [1, 2, 3], 0, 9) == [9, 2, 3]
assert list_contains([1, 2], 2) == True
assert list_index_of(["a", "b", "b"], "b") == 1
assert list_count([1, 2, 1, 1], 1) == 3
assert list_slice([0, 1, 2, 3, 4], 1, 3) == [1, 2]
assert list_every_other([0, 1, 2, 3, 4]) == [0, 2, 4]
assert after(list_replace_slice, [0, 1, 2, 3], 1, 3, [9]) == [0, 9, 3]  # a slice can shrink the list
assert after(list_sort_in_place, [3, 1, 2]) == [1, 2, 3]
assert after(list_sort_desc, [3, 1, 2]) == [3, 2, 1]
assert after(list_sort_by_len, ["ccc", "a", "bb"]) == ["a", "bb", "ccc"]
assert list_sorted_copy([3, 1, 2]) == [1, 2, 3]
assert after(list_reverse_in_place, [1, 2, 3]) == [3, 2, 1]
assert list_reversed_copy([1, 2, 3]) == [3, 2, 1]
assert list_copy([1, 2]) == [1, 2]
assert list_min_max_sum([3, 1, 2]) == (1, 3, 6)
assert list_longest(["a", "ccc", "bb"]) == "ccc"
assert list_index_pairs(["a", "b"]) == [(0, "a"), (1, "b")]
assert list_squares([1, 2, 3]) == [1, 4, 9]
assert list_evens([1, 2, 3, 4]) == [2, 4]
```

## Tests
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj
def rows_are_separate(grid):
    grid[0][0] = 1
    return grid

assert type(list_empty()) is list  # must be a list
assert list_from_range(0) == []
assert rows_are_separate(list_grid(2, 3)) == [[1, 0, 0], [0, 0, 0]]  # [[0] * cols] * rows shares one row
assert after(list_append, [1], [2, 3]) == [1, [2, 3]]  # append adds ONE item, even a list
assert after(list_insert_at, [1], 99, 2) == [1, 2]  # an index past the end just appends
assert after(list_pop_last, [1, 2, 3]) == [1, 2]  # the item is gone
assert after(list_pop_at, [1, 2, 3], 0) == [2, 3]  # the item is gone
assert list_len([]) == 0
assert list_contains([1, 2], 5) == False
assert list_count([1, 2], 9) == 0
assert list_slice([1, 2], 5, 9) == []  # slices never raise IndexError
assert after(list_sorted_copy, [3, 1, 2]) == [3, 1, 2]  # the original keeps its order
assert after(list_reversed_copy, [1, 2, 3]) == [1, 2, 3]  # the original is unchanged
assert list_copy([1, 2]) is not list_copy([1, 2])  # a new list, not the same one
```

## Hints
- In-place operations are methods or assignments that change the object and return `None`. Everything else returns a value.

## Solution
```python
# ---------- create ----------
def list_empty():    # return an empty list
    return []
def list_from_range(n):    # return the list [0, 1, ..., n-1]
    return list(range(n))
def list_of_zeros(n):    # return a list of n zeros
    return [0] * n
def list_grid(rows, cols):    # return a rows x cols grid of 0s, every row a separate list
    return [[0] * cols for _ in range(rows)]
# ---------- add ----------
def list_append(lst, x):    # add x at the end, in place (no return needed)
    lst.append(x)
def list_extend(lst, items):    # add every item of items at the end, in place (no return needed)
    lst.extend(items)
def list_insert_front(lst, x):    # add x at the front, in place (no return needed)
    lst.insert(0, x)
def list_insert_at(lst, i, x):    # add x at index i, in place (no return needed)
    lst.insert(i, x)
def list_concat(a, b):    # return a NEW list: a's items then b's (a and b unchanged)
    return a + b
# ---------- remove ----------
def list_pop_last(lst):    # remove the last item and return it
    return lst.pop()
def list_pop_at(lst, i):    # remove the item at index i and return it
    return lst.pop(i)
def list_delete_at(lst, i):    # delete the item at index i, in place (no return needed)
    del lst[i]
def list_remove_value(lst, x):    # remove the first x (by value), in place (no return needed)
    lst.remove(x)
def list_delete_slice(lst, i, j):    # delete the items from index i up to (not including) j, in place (no return needed)
    del lst[i:j]
def list_clear(lst):    # remove every item, in place (no return needed)
    lst.clear()
# ---------- read and search ----------
def list_len(lst):    # return the number of items
    return len(lst)
def list_get(lst, i):    # return the item at index i
    return lst[i]
def list_last(lst):    # return the last item
    return lst[-1]
def list_set(lst, i, x):    # overwrite the item at index i with x, in place (no return needed)
    lst[i] = x
def list_contains(lst, x):    # return True if x is in lst
    return x in lst
def list_index_of(lst, x):    # return the index of the first x
    return lst.index(x)
def list_count(lst, x):    # return how many times x appears
    return lst.count(x)
def list_slice(lst, i, j):    # return the items from index i up to (not including) j
    return lst[i:j]
def list_every_other(lst):    # return every second item, starting with the first
    return lst[::2]
# ---------- update and reorder ----------
def list_replace_slice(lst, i, j, items):    # replace lst[i:j] with the items, in place (no return needed)
    lst[i:j] = items
def list_sort_in_place(lst):    # sort lst, in place (no return needed)
    lst.sort()
def list_sort_desc(lst):    # sort lst from largest to smallest, in place (no return needed)
    lst.sort(reverse=True)
def list_sort_by_len(words):    # sort words by length, shortest first, in place (no return needed)
    words.sort(key=len)
def list_sorted_copy(lst):    # return a sorted copy (lst unchanged)
    return sorted(lst)
def list_reverse_in_place(lst):    # reverse lst, in place (no return needed)
    lst.reverse()
def list_reversed_copy(lst):    # return a reversed copy (lst unchanged)
    return lst[::-1]
# ---------- whole list ----------
def list_copy(lst):    # return a shallow copy
    return lst.copy()
def list_min_max_sum(lst):    # return (smallest, largest, total) as a tuple
    return min(lst), max(lst), sum(lst)
def list_longest(words):    # return the longest word (use max with a key)
    return max(words, key=len)
def list_index_pairs(lst):    # return a list of (index, item) pairs
    return list(enumerate(lst))
def list_squares(nums):    # list comprehension: the square of every number
    return [n * n for n in nums]
def list_evens(nums):    # list comprehension: only the even numbers
    return [n for n in nums if n % 2 == 0]
```
