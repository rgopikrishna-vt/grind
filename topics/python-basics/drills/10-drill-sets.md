---
id: drill-sets
title: Drill: every set operation
topic: Lesson drills
difficulty: easy
lesson: 10
layout: cells
---

## Prompt
Every set operation from this section and the big summary table, one cell each.

Write each function, then press **▶ Run** (or Shift+Enter). The cell calls it with fixed inputs and shows what it returned next to what was expected, then says **Correct** or **Wrong**. Functions marked **in place** change the argument and need no `return`; the check shows what the argument became. **Show answer** reveals one cell, **Reveal all answers** shows every answer.

## Starter
```python
# ---------- create ----------
def set_empty():    # return an empty set (careful!)
    pass
def set_from_list(lst):    # return the distinct items of lst as a set
    pass
def dedupe_keep_order(lst):    # return lst without duplicates, keeping first-seen order (as a list)
    pass
def set_of_remainders(nums):    # set comprehension: every n % 3
    pass
def frozen(lst):    # return the items of lst as a hashable (frozen) set
    pass
# ---------- add and remove ----------
def set_add(st, x):    # add x, in place (no return needed)
    pass
def set_remove(st, x):    # remove x (it is present), in place (no return needed)
    pass
def set_discard(st, x):    # remove x if present, no error if missing, in place (no return needed)
    pass
def set_update(st, items):    # add every item of items, in place (no return needed)
    pass
def set_clear(st):    # remove every item, in place (no return needed)
    pass
# ---------- read ----------
def set_has(st, x):    # return True if x is in the set
    pass
def set_len(st):    # return the number of items
    pass
def set_sorted(st):    # return the items as a sorted list
    pass
def set_smallest(st):    # return the smallest item
    pass
# ---------- set maths ----------
def set_union(a, b):    # return the items in a or b
    pass
def set_intersection(a, b):    # return the items in both a and b
    pass
def set_difference(a, b):    # return the items in a but not in b
    pass
def set_sym_diff(a, b):    # return the items in exactly one of a and b
    pass
def set_is_subset(a, b):    # return True if every item of a is in b
    pass
def set_no_overlap(a, b):    # return True if a and b share no items
    pass
def set_keep_common(a, b):    # keep only the items of a that are also in b, in place (no return needed)
    pass
# ---------- patterns ----------
def has_duplicates(lst):    # return True if any item appears twice (compare lengths)
    pass
def common_items(a, b):    # return the items two LISTS share, as a sorted list
    pass
```

## Examples
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj

assert set_empty() == set()
assert set_from_list([1, 1, 2]) == {1, 2}
assert dedupe_keep_order([3, 1, 3, 2, 1]) == [3, 1, 2]
assert set_of_remainders([1, 4, 5, 6]) == {0, 1, 2}
assert frozen([1, 2]) == frozenset({1, 2})
assert after(set_add, {1}, 2) == {1, 2}
assert after(set_remove, {1, 2}, 2) == {1}
assert after(set_discard, {1, 2}, 2) == {1}
assert after(set_update, {1}, [2, 3, 2]) == {1, 2, 3}
assert after(set_clear, {1, 2}) == set()
assert set_has({1, 2}, 2) == True
assert set_len({1, 2, 2}) == 2
assert set_sorted({3, 1, 2}) == [1, 2, 3]
assert set_smallest({3, 1, 2}) == 1
assert set_union({1, 2}, {2, 3}) == {1, 2, 3}
assert set_intersection({1, 2}, {2, 3}) == {2}
assert set_difference({1, 2}, {2, 3}) == {1}
assert set_sym_diff({1, 2}, {2, 3}) == {1, 3}
assert set_is_subset({1}, {1, 2}) == True
assert set_no_overlap({1}, {2}) == True
assert after(set_keep_common, {1, 2, 3}, {2, 3, 4}) == {2, 3}
assert has_duplicates([1, 2, 1]) == True
assert common_items([3, 1, 2], [2, 3, 9]) == [2, 3]
```

## Tests
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj

assert type(set_empty()) is set  # {} is a dict, not a set
assert type(frozen([1])) is frozenset  # a set can't go inside a set, a frozenset can
assert after(set_add, {1}, 1) == {1}  # a duplicate changes nothing
assert after(set_discard, {1}, 99) == {1}  # no error
assert set_has({1, 2}, 3) == False
assert set_is_subset({1, 3}, {1, 2}) == False
assert set_no_overlap({1, 2}, {2}) == False
assert has_duplicates([1, 2, 3]) == False
```

## Hints
- In-place operations are methods or assignments that change the object and return `None`. Everything else returns a value.

## Solution
```python
# ---------- create ----------
def set_empty():    # return an empty set (careful!)
    return set()
def set_from_list(lst):    # return the distinct items of lst as a set
    return set(lst)
def dedupe_keep_order(lst):    # return lst without duplicates, keeping first-seen order (as a list)
    return list(dict.fromkeys(lst))
def set_of_remainders(nums):    # set comprehension: every n % 3
    return {n % 3 for n in nums}
def frozen(lst):    # return the items of lst as a hashable (frozen) set
    return frozenset(lst)
# ---------- add and remove ----------
def set_add(st, x):    # add x, in place (no return needed)
    st.add(x)
def set_remove(st, x):    # remove x (it is present), in place (no return needed)
    st.remove(x)
def set_discard(st, x):    # remove x if present, no error if missing, in place (no return needed)
    st.discard(x)
def set_update(st, items):    # add every item of items, in place (no return needed)
    st.update(items)
def set_clear(st):    # remove every item, in place (no return needed)
    st.clear()
# ---------- read ----------
def set_has(st, x):    # return True if x is in the set
    return x in st
def set_len(st):    # return the number of items
    return len(st)
def set_sorted(st):    # return the items as a sorted list
    return sorted(st)
def set_smallest(st):    # return the smallest item
    return min(st)
# ---------- set maths ----------
def set_union(a, b):    # return the items in a or b
    return a | b
def set_intersection(a, b):    # return the items in both a and b
    return a & b
def set_difference(a, b):    # return the items in a but not in b
    return a - b
def set_sym_diff(a, b):    # return the items in exactly one of a and b
    return a ^ b
def set_is_subset(a, b):    # return True if every item of a is in b
    return a <= b
def set_no_overlap(a, b):    # return True if a and b share no items
    return a.isdisjoint(b)
def set_keep_common(a, b):    # keep only the items of a that are also in b, in place (no return needed)
    a &= b
# ---------- patterns ----------
def has_duplicates(lst):    # return True if any item appears twice (compare lengths)
    return len(set(lst)) != len(lst)
def common_items(a, b):    # return the items two LISTS share, as a sorted list
    return sorted(set(a) & set(b))
```
